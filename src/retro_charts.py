"""Charts for docs/season_2026_retrospective.md, drawn from season_2026.json."""
import json
from itertools import accumulate
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, PathPatch
from matplotlib.path import Path as MPath

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "docs/img/season_2026"
R = json.loads((ROOT / "data/processed/season_2026.json").read_text())

BLUE, ORANGE, AQUA, RED = "#257de0", "#f47230", "#00b894", "#ec4647"
INK, INK2, GRID, MUTE = "#191919", "#666666", "#e6e6e6", "#c4c4c4"
plt.rcParams.update({
    "font.family": ["Inter", "DejaVu Sans"], "font.size": 10, "text.color": INK,
    "axes.edgecolor": GRID, "axes.labelcolor": INK2, "axes.titlecolor": INK,
    "xtick.color": INK2, "ytick.color": INK2, "xtick.major.size": 0, "ytick.major.size": 0,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "axes.axisbelow": True, "figure.facecolor": "white", "savefig.facecolor": "white",
})


def fig(w, h, title, sub, left, right=0.96, bottom=0.12, ncols=1, **kw):
    f, ax = plt.subplots(1, ncols, figsize=(w, h), **kw)
    top = 1 - 0.95 / h
    f.subplots_adjust(left=left, right=right, bottom=bottom, top=top)
    f.text(0.02, 1 - 0.30 / h, title, fontsize=13.5, fontweight="semibold", va="center")
    f.text(0.02, 1 - 0.57 / h, sub, fontsize=9.5, color=INK2, va="center")
    return f, ax


def legend(f, handles, h, x=0.02):
    f.legend(handles=handles, loc="center left", bbox_to_anchor=(x, 1 - 0.82 / h), ncol=len(handles),
             frameon=False, fontsize=9, handlelength=1.3, columnspacing=1.6, borderpad=0, labelcolor=INK2)


def bar(ax, at, value, thick, color, horizontal=True, r=3.0):
    """Bar from zero with a rounded data end. Set the axis limits first."""
    if abs(value) < 1e-9:
        return
    o, i = ax.transData.transform((0, 0)), ax.transData.inverted()
    px = ax.figure.dpi / 72 * r
    u = ax.transData.transform((1, 1)) - o
    ux, uy = abs(u[0]), abs(u[1])
    s = 1 if value > 0 else -1
    if horizontal:
        a, b = min(px / ux, abs(value)), min(px / uy, thick / 2)
        lo, hi, e = at - thick / 2, at + thick / 2, value
        v = [(0, lo), (e - s * a, lo), (e, lo), (e, lo + b), (e, hi - b), (e, hi), (e - s * a, hi), (0, hi), (0, lo)]
    else:
        a, b = min(px / ux, thick / 2), min(px / uy, abs(value))
        lo, hi, e = at - thick / 2, at + thick / 2, value
        v = [(lo, 0), (lo, e - s * b), (lo, e), (lo + a, e), (hi - a, e), (hi, e), (hi, e - s * b), (hi, 0), (lo, 0)]
    c = [MPath.MOVETO, MPath.LINETO, MPath.CURVE3, MPath.CURVE3, MPath.LINETO, MPath.CURVE3, MPath.CURVE3,
         MPath.LINETO, MPath.CLOSEPOLY]
    ax.add_patch(PathPatch(MPath(v, c), facecolor=color, lw=0))


def signed(v, places=1):
    """+1.6 / −2.2, rounding halves away from zero and dropping the sign on zero."""
    n = int(abs(v) * 10 ** places + 0.5 + 1e-6) / 10 ** places
    return f"{0:.{places}f}" if n == 0 else f"{'+' if v > 0 else '−'}{n:.{places}f}"


def rows(ax, labels, bold=()):
    ax.set_yticks(range(len(labels)), labels)
    ax.set_ylim(len(labels) - 0.4, -0.6)
    for t, l in zip(ax.get_yticklabels(), labels):
        t.set_color(INK)
        if l in bold:
            t.set_fontweight("bold")
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.spines["bottom"].set_visible(False)


def tip(ax, y, v, text, pad=4):
    ax.annotate(text, (v, y), xytext=(pad if v >= 0 else -pad, 0), textcoords="offset points",
                ha="left" if v >= 0 else "right", va="center", fontsize=9, color=INK)


def ref(ax, at, text, horizontal=False, **kw):
    (ax.axhline if horizontal else ax.axvline)(at, color=INK2, lw=1.2, ls=(0, (5, 3)), zorder=1)
    if text:
        ax.text(*((kw.get("x", 0), at) if horizontal else (at, kw.get("y", 0))), text, fontsize=9, color=INK2,
                ha=kw.get("ha", "left"), va=kw.get("va", "bottom"))


def save(f, name):
    IMG.mkdir(parents=True, exist_ok=True)
    f.savefig(IMG / f"{name}.png", dpi=200)
    plt.close(f)


def diverge(name, title, sub, labels, vals, lim, left, places=1, bold=(), xlabel="", h=None):
    h = h or 1.55 + 0.32 * len(labels)
    f, ax = fig(8.2, h, title, sub, left, bottom=0.55 / h)
    rows(ax, labels, bold)
    ax.set_xlim(*lim)
    for i, v in enumerate(vals):
        bar(ax, i, v, 0.58, BLUE if v > 0 else RED)
        tip(ax, i, v, signed(v, places))
    ax.axvline(0, color=INK2, lw=1)
    ax.set_xlabel(xlabel, fontsize=9)
    save(f, name)


def weekly():
    W = R["weeks"]
    h = 4.6
    f, ax = fig(9.6, h, "You outscored your opponent in only 4 of 14 regular-season weeks",
                "Your score, your opponent's score and the league median, by week", 0.06, 0.985, 0.13)
    legend(f, [Line2D([], [], marker="o", ls="", color=BLUE, ms=7, label="You"),
               Line2D([], [], marker="o", ls="", color=ORANGE, ms=7, label="Opponent"),
               Line2D([], [], color=INK2, lw=1.6, label="League median")], h)
    for w in W:
        x = w["week"]
        ax.plot([x, x], sorted((w["score"], w["opp_score"])), color=MUTE, lw=1.6, zorder=2)
        ax.plot([x - 0.27, x + 0.27], [w["median"]] * 2, color=INK2, lw=1.6, zorder=3)
        ax.plot(x, w["opp_score"], "o", color=ORANGE, ms=9, mec="white", mew=1.4, zorder=4)
        ax.plot(x, w["score"], "o", color=BLUE, ms=9, mec="white", mew=1.4, zorder=5)
    ax.set_ylim(70, 243)
    ax.set_xlim(0.4, 16.6)
    ax.axvline(14.5, color=GRID, lw=1)
    ax.text(14.6, 238, "Toilet bowl", fontsize=9, color=INK2, va="center")
    ax.set_xticks(range(1, 17), [f"{w['week']}\n{'W' if w['h2h'] else 'L'}" for w in W])
    for t, w in zip(ax.get_xticklabels(), W):
        t.set_color(INK if w["h2h"] else INK2)
        t.set_fontweight("bold" if w["h2h"] else "normal")
    ax.set_xlabel("Week, with your head-to-head result", fontsize=9)
    ax.grid(axis="y", color=GRID, lw=0.8)
    save(f, "01_weekly_scores")


def luck():
    T = sorted(R["teams"], key=lambda t: -t["luck"])
    diverge("02_schedule_luck", "You had the worst schedule luck in the league",
            "Head-to-head wins above or below what each team's weekly scores earned (weeks 1–14)",
            [t["team"] for t in T], [t["luck"] for t in T], (-2.9, 2.9), 0.19, bold=("bmi8",),
            xlabel="Actual wins minus expected wins against an average opponent")


def slots():
    S = R["slots"]
    lab = {"QB": "Quarterback", "RB": "Running back (2)", "WR": "Wide receiver (2)", "TE": "Tight end",
           "FLEX": "Flex (2)", "DEF": "Defense"}
    diverge("03_position_gaps", "Quarterback and defense beat the league. Every other spot trailed it.",
            "Your starters' points per week compared with the league average (weeks 1–14)",
            [lab[s["slot"]] for s in S], [round(s["me"] - s["league"], 2) for s in S], (-6, 6.2), 0.19,
            xlabel="Points per week vs league average")


def picks():
    P = R["my_picks"]
    h = 5.6
    f, ax = fig(8.6, h, "Rounds 5 to 8 sank the draft",
                "Points above a replacement-level starter, weeks 1–16, for each of your picks", 0.27, bottom=0.1)
    legend(f, [Patch(color=BLUE, label="Your pick, above a replacement starter"), Patch(color=RED, label="Your pick, below"),
               Line2D([], [], color=INK, lw=2, label="Average of the 12 picks around it")], h)
    rows(ax, [f"R{p['round']}  {p['player']}" for p in P])
    ax.set_xlim(-140, 225)
    for i, p in enumerate(P):
        bar(ax, i, p["vor"], 0.55, BLUE if p["vor"] > 0 else RED)
        ax.plot([p["nearby_vor"]] * 2, [i - 0.4, i + 0.4], color="white", lw=4.5, zorder=3)
        ax.plot([p["nearby_vor"]] * 2, [i - 0.38, i + 0.38], color=INK, lw=2, zorder=4)
    ax.axvline(0, color=INK2, lw=1)
    save(f, "04_draft_picks")


def projected():
    T = R["draft_teams"]
    h = 4.8
    f, ax = fig(7.6, h, "The AI ranked your draft 1st. You finished 8th in points.",
                "Each team's starters as projected on draft day, against the points it actually scored", 0.1, 0.95, 0.12)
    off = {"kaushalpartani": (8, 5), "djj66": (-8, -4), "june3573": (-8, 4),
           "ruchor": (8, -4), "fleaflicker47": (8, 4), "jefegreen": (-8, -4)}
    for t in T:
        me = t["team"] == "bmi8"
        ax.plot(t["projected"], t["pf"], "o", ms=11 if me else 8.5, color=BLUE if me else MUTE, mec="white", mew=1.4)
        dx, dy = (-9, 0) if me else off.get(t["team"], (8, 0))
        ax.annotate(t["team"], (t["projected"], t["pf"]), xytext=(dx, dy),
                    textcoords="offset points", ha="right" if dx < 0 else "left", va="center", fontsize=9,
                    color=INK if me else INK2, fontweight="bold" if me else "normal")
    ax.set_xlim(1995, 2335)
    ax.set_ylim(1570, 2030)
    ax.grid(color=GRID, lw=0.8)
    ax.spines["bottom"].set_visible(False)
    ax.set_xticks(range(2000, 2331, 50), [f"{x:,}" for x in range(2000, 2331, 50)])
    ax.set_yticks(range(1600, 2001, 100), [f"{y:,}" for y in range(1600, 2001, 100)])
    ax.set_xlabel("AI projection for drafted starters (season points)", fontsize=9)
    ax.set_ylabel("Actual points, weeks 1–14", fontsize=9)
    save(f, "05_projected_vs_actual")


def model():
    D = R["model"]
    h = 2.75
    f, ax = fig(7.6, h, "The custom draft model was no better than free rankings",
                f"How well each ranking matched actual value, {R['model_n']} drafted players (1 = perfect, 0 = random)",
                0.2, bottom=0.2)
    rows(ax, list(D))
    ax.set_xlim(0, 1)
    for i, (k, v) in enumerate(D.items()):
        bar(ax, i, v, 0.5, BLUE if k == "AI draft board" else MUTE)
        tip(ax, i, v, f"{v:.2f}")
    ax.set_xlabel("Rank correlation", fontsize=9)
    save(f, "06_model_vs_rankings")


def allen_burrow():
    a, b = R["lines"]["Josh Allen"][9:], R["lines"]["Joe Burrow"][9:]
    x = range(10, 17)
    ca, cb = list(accumulate(a)), list(accumulate(b))
    h = 4.2
    f, ax = fig(7.8, h, "Burrow for Allen: ahead at first, slightly behind by week 16",
                "Running point total from the first week after the trade", 0.08, 0.88, 0.13)
    legend(f, [Line2D([], [], color=BLUE, lw=2, label="Joe Burrow (you got)"),
               Line2D([], [], color=ORANGE, lw=2, label="Josh Allen (you gave)")], h)
    for y, c, n, dy in ((cb, BLUE, "Burrow", -7), (ca, ORANGE, "Allen", 7)):
        ax.plot(x, y, color=c, lw=2, solid_capstyle="round")
        ax.plot(16, y[-1], "o", color=c, ms=8, mec="white", mew=1.4)
        ax.annotate(f"{n} {y[-1]:.0f}", (16, y[-1]), xytext=(9, dy), textcoords="offset points", va="center", fontsize=9.5)
    ax.set_xlim(9.8, 16.2)
    ax.set_ylim(0, 200)
    ax.set_xticks(list(x))
    ax.set_xlabel("Week", fontsize=9)
    ax.grid(axis="y", color=GRID, lw=0.8)
    save(f, "07_allen_burrow")


def pickups():
    P = [p for p in R["my_pickups"] if p["points"] > 0]
    z = [p for p in R["my_pickups"] if p["points"] == 0]
    lab = [f"{p['player']}  ${p['spent']}" for p in P] + [f"{len(z)} others, never started  ${sum(p['spent'] for p in z)}"]
    h = 1.5 + 0.29 * len(lab)
    f, ax = fig(8.2, h, "The best pickups cost almost nothing",
                "Points each waiver or free-agent pickup scored in your starting lineup, with FAAB spent", 0.35, bottom=0.45 / h)
    rows(ax, lab)
    ax.set_xlim(0, 122)
    for i, p in enumerate(P):
        bar(ax, i, p["points"], 0.58, BLUE)
        tip(ax, i, p["points"], f"{p['points']:.0f}")
    tip(ax, len(P), 0, "0")
    ax.axvline(0, color=INK2, lw=1)
    save(f, "08_pickups")


def defense():
    D = [d for d in R["defense"] if d["week"] >= 4]
    x = [d["week"] for d in D]
    s = [("Your streamed defenses", BLUE, [d["points"] for d in D]),
         ("Average NFL defense", ORANGE, [d["nfl_avg"] for d in D]),
         ("Eagles, if you had held them", AQUA, [d["eagles"] or 0 for d in D])]
    h = 4.2
    f, ax = fig(7.8, h, "Streaming defenses was the best AI advice of the year",
                "Running defense points from week 4, when you started streaming", 0.08, 0.93, 0.13)
    legend(f, [Line2D([], [], color=c, lw=2, label=n) for n, c, _ in s], h)
    for n, c, v in s:
        y = list(accumulate(v))
        ax.plot(x, y, color=c, lw=2, solid_capstyle="round")
        ax.plot(x[-1], y[-1], "o", color=c, ms=8, mec="white", mew=1.4)
        ax.annotate(f"{y[-1]:.0f}", (x[-1], y[-1]), xytext=(9, 0), textcoords="offset points", va="center", fontsize=9.5)
    ax.set_xticks(x)
    ax.set_xlim(3.8, 16.2)
    ax.set_ylim(-2, 160)
    ax.set_xlabel("Week", fontsize=9)
    ax.grid(axis="y", color=GRID, lw=0.8)
    save(f, "09_defense")


def calls():
    A = [c for k in ("DEF", "Skill") for c in R["ai_calls"] if c["kind"] == k]
    n = sum(c["kind"] == "DEF" for c in A)
    y = [i + (i >= n) * 1.3 for i in range(len(A))]
    h = 7.6
    f, ax = fig(8.6, h, "AI start/sit calls: good on defenses, a coin flip on players",
                "Points gained or lost by following each call, recommended player over the alternative", 0.39, 0.95, 0.07)
    ax.set_yticks(y, [f"W{c['week']}  {c['start']} over {c['sit']}" for c in A])
    ax.set_ylim(y[-1] + 0.6, -1.3)
    ax.set_xlim(-26, 19)
    for t in ax.get_yticklabels():
        t.set_color(INK)
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.spines["bottom"].set_visible(False)
    for i, c in zip(y, A):
        bar(ax, i, c["gain"], 0.58, BLUE if c["gain"] > 0 else RED)
        tip(ax, i, c["gain"], signed(c["gain"]))
    for at, k, l in ((-0.95, "DEF", "Defenses"), (n + 0.35, "Skill", "Players")):
        s = R["ai_summary"][k]
        ax.text(-26, at, f"{l}: {s['right']} of {s['calls']} right, net {signed(s['net'], 0)} points", fontsize=9.5,
                fontweight="semibold", va="center", bbox={"fc": "white", "ec": "none", "pad": 2})
    ax.axvline(0, color=INK2, lw=1)
    save(f, "10_ai_start_sit")


def autopilot():
    T = sorted(R["teams"], key=lambda t: -t["vs_autopilot"])
    diverge("11_vs_autopilot", "Only two teams beat just starting Sleeper's projections",
            "Points gained or lost against an automatic lineup, all of weeks 1–14",
            [t["team"] for t in T], [t["vs_autopilot"] for t in T], (-122, 76), 0.19, places=0, bold=("bmi8",),
            xlabel="Actual points minus the points from always starting Sleeper's highest projection")


def whatifs():
    W = sorted(R["whatifs"], key=lambda x: (x["case"] != "What happened", -x["wins"], -x["pf"]))
    h = 1.75 + 0.34 * len(W)
    f, ax = fig(8.2, h, "None of these changes would have made the playoffs",
                "Regular-season wins out of 28 if one thing had gone differently", 0.36, bottom=0.6 / h)
    rows(ax, [w["case"] for w in W], bold=("What happened",))
    ax.set_xlim(0, 16)
    for i, w in enumerate(W):
        bar(ax, i, w["wins"], 0.55, BLUE if w["case"] == "What happened" else MUTE)
        tip(ax, i, w["wins"], str(w["wins"]))
    ref(ax, 14, None)
    ax.text(14, -0.72, "Last playoff spot: 14", fontsize=9, color=INK2, ha="center", va="bottom")
    ax.set_xlabel("Wins", fontsize=9)
    save(f, "12_what_ifs")


if __name__ == "__main__":
    for c in (weekly, luck, slots, picks, projected, model, allen_burrow, pickups, defense, calls, autopilot, whatifs):
        c()
    print("wrote", len(list(IMG.glob("*.png"))), "charts to", IMG.relative_to(ROOT))
