"""Season retrospective for the 2026 league: fetch, score, and summarise.

Pulls every matchup, transaction, stat line and projection from the public
Sleeper API (cached under data/raw/, which is not committed), applies the
league's own scoring, and writes the numbers behind
docs/season_2026_retrospective.md to data/processed/season_2026.json.

    python src/retro_2026.py            # uses the cache if present
    python src/retro_charts.py          # draws docs/img/season_2026/*.png
"""
import collections
import csv
import json
import random
import re
import statistics as st
import sys
import unicodedata
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data/raw/sleeper_2026"
OUT = ROOT / "data/processed/season_2026.json"
LEAGUE = "1400640299776094208"
ME = 12                      # bmi8's roster id
REG = range(1, 15)           # regular season
ALLWK = range(1, 17)         # weeks played when this was written
SLOTS = ["QB", "RB", "RB", "WR", "WR", "TE", "FLEX", "FLEX", "DEF"]
SKILL = ("QB", "RB", "WR", "TE")
V1 = f"https://api.sleeper.app/v1/league/{LEAGUE}"
POSQ = "&".join(f"position[]={p}" for p in SKILL + ("DEF",))


# ---------------------------------------------------------------- loading
def get(name, url):
    f = RAW / f"{name}.json"
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(url, headers={"User-Agent": "season-retro"})
        with urllib.request.urlopen(req, timeout=120) as r:
            f.write_bytes(r.read())
    return json.loads(f.read_text())


league = get("league", V1)
SC = league["scoring_settings"]
players = get("players", "https://api.sleeper.app/v1/players/nfl")
users = {u["user_id"]: u["display_name"] for u in get("users", f"{V1}/users")}
rosters = get("rosters", f"{V1}/rosters")
TEAM = {r["roster_id"]: users[r["owner_id"]] for r in rosters}
picks = get("picks", f"https://api.sleeper.app/v1/draft/{league['draft_id']}/picks")
M = {w: get(f"m{w}", f"{V1}/matchups/{w}") for w in ALLWK}
TX = [dict(t, week=w) for w in range(1, 18)
      for t in get(f"t{w}", f"{V1}/transactions/{w}") or []]
TX = sorted((t for t in TX if t["status"] == "complete"), key=lambda t: t["status_updated"])
_s = "https://api.sleeper.com/{}/nfl/2026/{}?season_type=regular&" + POSQ
STATS = {w: {x["player_id"]: x["stats"] for x in get(f"st{w}", _s.format("stats", w))} for w in ALLWK}
PROJ = {w: {x["player_id"]: x["stats"] for x in get(f"pj{w}", _s.format("projections", w))} for w in ALLWK}
PRE = {x["player_id"]: x["stats"] for x in
       get("pj_season", f"https://api.sleeper.com/projections/nfl/2026?season_type=regular&{POSQ}")}


def name(p):
    x = players.get(p, {})
    return x.get("full_name") or f"{x.get('first_name', '')} {x.get('last_name', '')}".strip() or p


def pos(p):
    x = players.get(p, {})
    return (x.get("fantasy_positions") or [x.get("position")])[0]


def score(stats):
    return round(sum(v * SC[k] for k, v in stats.items() if k in SC and v is not None), 2)


OFFICIAL = {w: {p: v for m in M[w] for p, v in (m["players_points"] or {}).items()} for w in ALLWK}


def pts(p, w):
    if p in OFFICIAL[w]:
        return OFFICIAL[w][p]
    return score(STATS[w][p]) if p in STATS[w] else 0.0


def proj(p, w):
    return score(PROJ[w].get(p) or {})


def played(p, w):
    s = STATS[w].get(p) or {}
    return p in STATS[w] if pos(p) == "DEF" else bool(s.get("gp") or s.get("off_snp"))


def total(p, weeks=ALLWK):
    return round(sum(pts(p, w) for w in weeks), 2)


def pid(n):
    """Player id from an exact name; team codes are defense ids."""
    if n in players and pos(n) == "DEF":
        return n
    c = [p for p in {q for w in ALLWK for q in STATS[w]} if name(p) == n and pos(p) in SKILL]
    return max(c, key=total)


ROW = {(m["roster_id"], w): m for w in ALLWK for m in M[w]}
SCORE = {w: {m["roster_id"]: m["points"] for m in M[w]} for w in ALLWK}
OPP = {w: {a["roster_id"]: b["roster_id"] for a in M[w] for b in M[w]
           if a is not b and a["matchup_id"] and a["matchup_id"] == b["matchup_id"]} for w in ALLWK}


def lineup(ids, val):
    """Best legal lineup for a value function -> (total, ids)."""
    by = collections.defaultdict(list)
    for p in ids:
        by[pos(p)].append((val(p), p))
    for v in by.values():
        v.sort(reverse=True)
    out = []
    for k, n in (("QB", 1), ("RB", 2), ("WR", 2), ("TE", 1), ("DEF", 1)):
        out += by[k][:n]
        by[k] = by[k][n:]
    out += sorted(by["RB"] + by["WR"] + by["TE"], reverse=True)[:2]
    return sum(v for v, _ in out), [p for _, p in out]


def auto(ids, w, strict=False):
    """Actual points from starting whoever Sleeper projected highest.

    Sleeper leaves a few players with no projection who then played (Chase in
    week 4). Unless strict, those get the mean of nearby weeks, so the
    comparison is not decided by a blank field.
    """
    def val(p):
        v = proj(p, w)
        if v == 0 and not strict and played(p, w):
            near = [proj(p, x) for x in range(max(1, w - 2), min(16, w + 2) + 1) if proj(p, x) > 0]
            v = st.mean(near) if near else 0
        return v
    return sum(pts(p, w) for p in lineup(ids, val)[1])


def ranks(v):
    order = sorted(range(len(v)), key=lambda i: v[i])
    r, i = [0.0] * len(v), 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2
        i = j + 1
    return r


def corr(a, b):
    ma, mb = st.mean(a), st.mean(b)
    return (sum((x - ma) * (y - mb) for x, y in zip(a, b))
            / (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5)


def spearman(a, b):
    return corr(ranks(a), ranks(b))


R = {}


# ---------------------------------------------------------------- checks
def check():
    bad = n = 0
    for w in ALLWK:
        for p, v in OFFICIAL[w].items():
            if p in STATS[w]:
                n += 1
                bad += abs(score(STATS[w][p]) - v) > 0.011
    assert bad == 0, f"{bad} of {n} player scores differ from Sleeper"
    R["checks"] = {"player_weeks_rescored": n, "mismatches": bad}


# ---------------------------------------------------------------- season
def season():
    med = {w: st.median(SCORE[w].values()) for w in ALLWK}
    R["weeks"] = [{
        "week": w, "score": SCORE[w][ME], "opp": TEAM[OPP[w][ME]], "opp_score": SCORE[w][OPP[w][ME]],
        "median": round(med[w], 2),
        "rank": sorted(SCORE[w].values(), reverse=True).index(SCORE[w][ME]) + 1,
        "opp_rank": sorted(SCORE[w].values(), reverse=True).index(SCORE[w][OPP[w][ME]]) + 1,
        "h2h": SCORE[w][ME] > SCORE[w][OPP[w][ME]],
        "beat_median": SCORE[w][ME] > med[w] if w <= 14 else None,
        "projected": round(sum(proj(p, w) for p in ROW[ME, w]["starters"]), 1),
    } for w in ALLWK]
    teams = []
    for r in rosters:
        i, s = r["roster_id"], r["settings"]
        allplay = sum(sum(SCORE[w][i] > SCORE[w][o] for o in TEAM if o != i) / 11 for w in REG)
        h2h = sum(SCORE[w][i] > SCORE[w][OPP[w][i]] for w in REG)
        mw = sum(SCORE[w][i] > med[w] for w in REG)
        assert h2h + mw == s["wins"], TEAM[i]
        act = sum(SCORE[w][i] for w in REG)
        opt = sum(lineup(ROW[i, w]["players"], lambda p: pts(p, w))[0] for w in REG)
        ap = sum(auto(ROW[i, w]["players"], w) for w in REG)
        teams.append({
            "team": TEAM[i], "wins": s["wins"], "losses": s["losses"], "h2h": h2h, "median": mw,
            "pf": round(act, 2), "pa": round(sum(SCORE[w][OPP[w][i]] for w in REG), 2),
            "expected_h2h": round(allplay, 2), "luck": round(h2h - allplay, 2),
            "optimal": round(opt, 1), "efficiency": round(act / opt, 3),
            "autopilot": round(ap, 1), "vs_autopilot": round(act - ap, 1),
        })
    R["teams"] = sorted(teams, key=lambda t: (-t["wins"], -t["pf"]))
    R["schedule_swap"] = {TEAM[r]: sum(SCORE[w][ME] > SCORE[w][OPP[w][r] if OPP[w][r] != ME else r] for w in REG)
                          for r in TEAM if r != ME}
    own = {r: st.mean(SCORE[w][r] for w in REG) for r in TEAM}
    R["opp_above_own_avg"] = round(st.mean(SCORE[w][OPP[w][ME]] - own[OPP[w][ME]] for w in REG), 1)
    rng = random.Random(1)
    others = [o for o in TEAM if o != ME]
    sims = [sum(SCORE[w][ME] > SCORE[w][rng.choice(others)] for w in REG) for _ in range(20000)]
    R["p_4_or_fewer_h2h"] = round(sum(s <= 4 for s in sims) / len(sims), 3)

    slot = collections.defaultdict(collections.Counter)
    for w in REG:
        for m in M[w]:
            for s, p in zip(SLOTS, m["starters"]):
                slot[m["roster_id"]][s] += pts(p, w) if p != "0" else 0
    R["slots"] = [{
        "slot": s, "me": round(slot[ME][s] / 14, 2),
        "league": round(st.mean(slot[r][s] for r in TEAM) / 14, 2),
        "rank": sorted(TEAM, key=lambda r: -slot[r][s]).index(ME) + 1,
    } for s in ("QB", "RB", "WR", "TE", "FLEX", "DEF")]


# ---------------------------------------------------------------- draft
def norm(n):
    n = unicodedata.normalize("NFKD", n).lower().replace(".", "").replace("'", "").replace("-", " ")
    return re.sub(r"\s+(jr|sr|ii|iii|iv|v)$", "", n.strip())


def replacement():
    """Points of the first player outside the starters the league needs."""
    pool = {p for w in ALLWK for p in STATS[w]} | {x["player_id"] for x in picks}
    by = collections.defaultdict(list)
    for p in pool:
        if pos(p) in SKILL + ("DEF",):
            by[pos(p)].append(total(p))
    n = {"QB": 12, "RB": 24, "WR": 24, "TE": 12, "DEF": 12}
    for v in by.values():
        v.sort(reverse=True)
    flex = sorted(((v, k) for k in ("RB", "WR", "TE") for v in by[k][n[k]:]), reverse=True)[:24]
    for _, k in flex:
        n[k] += 1
    return {k: by[k][n[k]] for k in n}


REPL = replacement()


def vor(p):
    return total(p) - REPL[pos(p)]


def draft():
    R["replacement"] = REPL
    mine = []
    for x in picks:
        if x["roster_id"] != ME:
            continue
        p, k = x["player_id"], x["pick_no"]
        near = sorted((y for y in picks if y is not x and abs(y["pick_no"] - k) <= 6), key=lambda y: y["pick_no"])
        after = sorted((y for y in picks if k < y["pick_no"] <= k + 10), key=lambda y: -vor(y["player_id"]))
        mine.append({
            "pick": k, "round": x["round"], "player": name(p), "pos": pos(p), "points": total(p),
            "games": sum(played(p, w) for w in ALLWK), "vor": round(vor(p), 1),
            "nearby_vor": round(st.mean(vor(y["player_id"]) for y in near), 1),
            "best_after": [{"player": name(y["player_id"]), "pick": y["pick_no"], "points": total(y["player_id"])}
                           for y in after[:2]],
        })
    R["my_picks"] = mine

    board = list(csv.DictReader(open(ROOT / "data/processed/board_final.csv")))
    idx = collections.defaultdict(list)
    for p in {q for w in ALLWK for q in STATS[w]} | {x["player_id"] for x in picks}:
        idx[norm(name(p)), pos(p)].append(p)
    fix = {"JAC": "JAX", "LA": "LAR", "WSH": "WAS"}
    B = {}
    for b in board:
        c = idx.get((norm(b["player"]), b["pos"]), [])
        if len(c) > 1:
            c = [p for p in c if players[p].get("team") == fix.get(b["team"], b["team"])] or c
        if b["pos"] == "DST":
            c = [fix.get(b["team"], b["team"])]
        if c and b["pos"] in SKILL + ("DST",):
            B[c[0]] = b
    A = [x["player_id"] for x in picks if x["player_id"] in B and pos(x["player_id"]) in SKILL]
    at = {x["player_id"]: x["pick_no"] for x in picks}
    adp = lambda p: PRE.get(p, {}).get("adp_ppr") or 999
    act = [vor(p) for p in A]
    sources = {
        "AI draft board": lambda p: float(B[p]["vorp"]),
        "Expert consensus": lambda p: -float(B[p]["ecr"]),
        "Sleeper ADP": lambda p: -adp(p),
        "Our league's picks": lambda p: -at[p],
    }
    R["model_n"] = len(A)
    R["model"] = {k: round(spearman([f(p) for p in A], act), 3) for k, f in sources.items()}
    R["model_by_pos"] = {q: {k: round(spearman([(float(B[p]["proj_pts"]) if k == "AI draft board" else f(p))
                                               for p in A if pos(p) == q],
                                              [total(p) for p in A if pos(p) == q]), 2)
                             for k, f in sources.items() if k != "Our league's picks"} for q in SKILL}
    rk = lambda key: {p: i for i, p in enumerate(sorted(A, key=key))}
    ra, re_, rv = rk(lambda p: -float(B[p]["vorp"])), rk(lambda p: float(B[p]["ecr"])), rk(lambda p: -vor(p))
    hit = [((ra[a] < ra[b]) == (rv[a] < rv[b])) for i, a in enumerate(A) for b in A[i + 1:]
           if (ra[a] - ra[b]) * (re_[a] - re_[b]) < 0 and abs(ra[a] - ra[b]) >= 5]
    R["model_vs_consensus"] = {"pairs": len(hit), "ai_right": sum(hit)}
    ppr = lambda p: sum((STATS[w].get(p) or {}).get("pts_ppr") or 0 for w in ALLWK)
    R["scoring_ratio_r"] = {q: round(corr([float(B[p]["ratio"]) for p in A if pos(p) == q and ppr(p) > 80],
                                          [total(p) / ppr(p) for p in A if pos(p) == q and ppr(p) > 80]), 2)
                            for q in SKILL}
    pf = {t["team"]: t["pf"] for t in R["teams"]}
    rows = []
    for r in TEAM:
        ids = [x["player_id"] for x in picks if x["roster_id"] == r]
        rows.append({
            "team": TEAM[r], "pf": pf[TEAM[r]],
            "projected": round(lineup(ids, lambda p: float(B[p]["proj_pts"]) if p in B else 0)[0]),
            "draft_vor": round(sum(max(vor(p), 0) for p in ids)),
            "games_missed_top8": sum(15 - min(15, sum(played(x["player_id"], w) for w in ALLWK))
                                     for x in picks if x["roster_id"] == r and x["round"] <= 8),
        })
    R["draft_teams"] = sorted(rows, key=lambda t: -t["projected"])
    R["draft_corr"] = {
        "projected_vs_pf": round(corr([t["projected"] for t in rows], [t["pf"] for t in rows]), 2),
        "draft_vor_vs_pf": round(corr([t["draft_vor"] for t in rows], [t["pf"] for t in rows]), 2)}
    R["qb_totals"] = sorted(({"player": name(p), "points": total(p)} for p in
                             {q for w in ALLWK for q in STATS[w]} if pos(p) == "QB"),
                            key=lambda q: -q["points"])[:12]
    a, b = pid("Ja'Marr Chase"), pid("Bijan Robinson")
    R["chase_bijan"] = {name(p): {"points": total(p), "games": sum(played(p, w) for w in ALLWK),
                                  "reg_points": total(p, REG), "adp_ppr": adp(p), "ecr": float(B[p]["ecr"]),
                                  "ai_proj": round(float(B[p]["proj_pts"])), "ai_sd": round(float(B[p]["proj_sd"]))}
                        for p in (a, b)}


# ---------------------------------------------------------------- moves
def moves():
    def held(p, r, w):
        return p in ROW[r, w]["players"]

    added = collections.defaultdict(set)
    spend, count = collections.Counter(), collections.Counter()
    bids = collections.Counter()
    for t in TX:
        if t["type"] not in ("waiver", "free_agent"):
            continue
        for p, r in (t["adds"] or {}).items():
            bid = (t.get("settings") or {}).get("waiver_bid") or 0
            spend[r] += bid
            count[r] += 1
            added[r].add((p, t["week"]))
            if r == ME:
                bids[p] += bid
    started = collections.defaultdict(dict)
    for r, xs in added.items():
        for p, w0 in xs:
            for w in range(w0, 17):
                if held(p, r, w):
                    if p in ROW[r, w]["starters"]:
                        started[r][p, w] = pts(p, w)
                elif w > w0:
                    break
    R["pickups_by_team"] = sorted(({
        "team": TEAM[r], "adds": count[r], "spent": spend[r],
        "started_points": round(sum(started[r].values()), 1), "starts": len(started[r])} for r in TEAM),
        key=lambda t: -t["started_points"])
    mine = collections.defaultdict(list)
    for (p, w), v in started[ME].items():
        mine[p].append(v)
    R["my_pickups"] = sorted(({
        "player": name(p) if pos(p) != "DEF" else f"{p} defense", "pos": pos(p), "spent": bids[p],
        "starts": len(mine[p]), "points": round(sum(mine[p]), 1)} for p in {q for q, _ in added[ME]}),
        key=lambda t: (-t["points"], -t["spent"]))

    d = []
    for w in ALLWK:
        mydef = next(p for p in ROW[ME, w]["starters"] if pos(p) == "DEF")
        d.append({"week": w, "team": mydef, "points": pts(mydef, w),
                  "eagles": pts("PHI", w) if played("PHI", w) else None,
                  "nfl_avg": round(st.mean(pts(p, w) for p in STATS[w] if pos(p) == "DEF"), 1)})
    R["defense"] = d

    def line(n, weeks=ALLWK):
        return [pts(pid(n), w) if played(pid(n), w) else None for w in weeks]
    R["lines"] = {n: line(n) for n in (
        "Josh Allen", "Joe Burrow", "Khalil Shakir", "Keaton Mitchell", "Braelon Allen", "Tyler Warren",
        "Jordan Mason", "Dallas Goedert", "Pat Bryant", "Dak Prescott", "Javonte Williams", "Cam Skattebo",
        "Ja'Marr Chase", "Bijan Robinson", "Breece Hall", "Terry McLaurin")}


# ---------------------------------------------------------------- what-ifs
def whatifs():
    rid = {v: k for k, v in TEAM.items()}

    def result(s, w):
        return int(s[ME] > s[OPP[w][ME]]) + int(s[ME] > st.median(s.values()))

    def run(label, f):
        wins = sum(result(f(w), w) for w in REG)
        pf = sum(f(w)[ME] for w in REG)
        R["whatifs"].append({
            "case": label, "wins": wins, "pf": round(pf, 1),
            "changed_weeks": [w for w in REG if result(f(w), w) != result(SCORE[w], w)],
            "wk15": round(f(15)[ME], 1), "wk15_opp": SCORE[15][OPP[15][ME]]})

    mine = lambda w: list(ROW[ME, w]["players"])

    def swap(add=(), drop=(), start=1):
        """Change the roster, then apply the change in autopilot points to the real score."""
        def f(w):
            s = dict(SCORE[w])
            if w >= start:
                ids = [p for p in mine(w) if p not in drop] + [p for p in add if p not in mine(w)]
                s[ME] += auto(ids, w) - auto(mine(w), w)
            return s
        return f

    allen, burrow = pid("Josh Allen"), pid("Joe Burrow")
    june = rid["june3573"]

    def keep_allen(w):
        s = dict(SCORE[w])
        if w >= 10:
            for r, has, had in ((ME, burrow, allen), (june, allen, burrow)):
                if has in ROW[r, w]["starters"]:
                    s[r] += pts(had, w) - pts(has, w)
        return s

    chase, bijan = pid("Ja'Marr Chase"), pid("Bijan Robinson")

    def bijan_pick(w):
        s = swap([bijan], [chase])(w)
        k = rid["karpunch2"]
        ids = ROW[k, w]["players"]
        if bijan in ids:
            s[k] += auto([p for p in ids if p != bijan] + [chase], w) - auto(ids, w)
        return s

    R["whatifs"] = []
    run("What happened", lambda w: SCORE[w])
    run("Perfect lineup every week", lambda w: {**SCORE[w], ME: lineup(mine(w), lambda p: pts(p, w))[0]})
    run("Always start Sleeper's projection", lambda w: {**SCORE[w], ME: auto(mine(w), w)})
    run("Never traded Allen for Burrow", keep_allen)
    run("Drafted Bijan, not Chase", bijan_pick)
    run("Kept Shakir", swap([pid("Khalil Shakir")], start=4))
    run("Won Braelon Allen in week 4", swap([pid("Braelon Allen")], start=4))
    run("Never traded Warren and Mason",
        swap([pid("Tyler Warren"), pid("Jordan Mason")], [pid("Braelon Allen"), pid("Dallas Goedert")], 12))


# ---------------------------------------------------------------- AI calls
def ai_calls():
    rows = []
    for c in csv.DictReader(open(ROOT / "data/league/ai_startsit_2026.csv")):
        w, a, b = int(c["week"]), pid(c["recommended"]), pid(c["over"])
        assert played(a, w) and played(b, w), c
        rows.append({"week": w, "kind": c["kind"], "start": c["recommended"], "sit": c["over"],
                     "start_pts": pts(a, w), "sit_pts": pts(b, w), "gain": round(pts(a, w) - pts(b, w), 2),
                     "note": c["note"]})
    R["ai_calls"] = rows
    R["ai_summary"] = {k: {"calls": len(v), "right": sum(x["gain"] > 0 for x in v),
                           "net": round(sum(x["gain"] for x in v), 1)}
                       for k in ("DEF", "Skill") for v in [[x for x in rows if x["kind"] == k]]}
    R["lineups"] = [{
        "week": w, "actual": SCORE[w][ME], "autopilot": round(auto(ROW[ME, w]["players"], w), 1),
        "best": round(lineup(ROW[ME, w]["players"], lambda p: pts(p, w))[0], 1)} for w in ALLWK]


if __name__ == "__main__":
    for step in (check, season, draft, moves, whatifs, ai_calls):
        step()
    OUT.write_text(json.dumps(R, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUT.relative_to(ROOT)}: {R['checks']}", file=sys.stderr)
