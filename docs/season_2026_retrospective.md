# 2026 season retrospective

**Team:** bmi8 · **Result:** 10–18, 10th of 12, last place avoided · **Written:** December 29, 2026, before week 17

## The short version

1. **The draft decided the season.** You got strong value from Ja'Marr Chase, Josh Allen and Javonte Williams. Rounds 5–8 (Terry McLaurin, Tyler Warren, Rico Dowdle, Michael Pittman) gave you almost nothing.
2. **You were also unlucky.** Your schedule cost you about two wins, the worst luck in the league. With average luck you finish around 12–16, still short of the 14–14 record that took the last playoff spot.
3. **Lineup decisions barely mattered.** All the start/sit work left you 10 points *behind* simply starting Sleeper's highest projections for 14 weeks.
4. **The AI advice was mixed.** It was very good on defenses, useful for research and for turning down bad trades, and no better than a coin flip on which players to start. The custom draft model did no better than free rankings.
5. **The AI's biggest problem was confidence, not effort.** It called close decisions "decisive", ranked your team 1st, and missed league rules and injuries that you had to point out.

## 1. How the season went

Each week counted twice: once against your opponent and once against the league median. That makes 28 results over 14 weeks. You went **4–10 against opponents** and **6–8 against the median**.

![Weekly scores](img/season_2026/01_weekly_scores.png)

| Team | Record | vs opponent | vs median | Points per week | Schedule luck (wins) |
|---|---|---|---|---|---|
| kaushalpartani | 20–8 | 10–4 | 10–4 | 142.3 | +0.5 |
| june3573 | 19–9 | 10–4 | 9–5 | 141.8 | +1.6 |
| kseth100 | 19–9 | 8–6 | 11–3 | 140.6 | −1.2 |
| karpunch2 | 19–9 | 9–5 | 10–4 | 138.4 | +0.7 |
| ruchor | 17–11 | 10–4 | 7–7 | 139.1 | +2.2 |
| djj66 | 14–14 | 8–6 | 6–8 | 140.9 | −0.4 |
| pandanz | 12–16 | 6–8 | 6–8 | 126.7 | 0.0 |
| fleaflicker47 | 11–17 | 6–8 | 5–9 | 121.1 | +0.9 |
| nav1999 | 11–17 | 5–9 | 6–8 | 119.1 | −0.1 |
| **bmi8** | **10–18** | **4–10** | **6–8** | **125.0** | **−2.2** |
| jefegreen | 9–19 | 4–10 | 5–9 | 120.4 | −1.6 |
| mk1123 | 7–21 | 4–10 | 3–11 | 115.0 | −0.4 |

The league split into two groups. All six playoff teams averaged 138 or more points a week, and nobody else reached 127. You averaged 125, so you were about 13 points a week short of the weakest playoff offense.

In the toilet bowl, you lost week 15 to pandanz by 4.7 points, then beat jefegreen by 61 in week 16. That win kept you out of last place.

## 2. Luck: real, but not the whole story

![Schedule luck](img/season_2026/02_schedule_luck.png)

- Your scores would have won about **6.2** games against an average opponent. You won 4.
- Opponents scored **14.5 points a week above their own season average** when they played you. Six times in 14 weeks, you faced one of the top two scores in the league.
- With another team's schedule, you would have won between 4 and 8 of those games.
- A team with your scores wins 4 or fewer about 14% of the time.

Your median record has no schedule luck in it, and it was also below average at 6–8. That is the best sign that the roster itself was short.

## 3. Where the points went missing

![Position gaps](img/season_2026/03_position_gaps.png)

Quarterback was a real strength (3rd in the league) and so was defense (3rd). Receiver was the biggest hole: 9th in the league, even with Chase. Running back, tight end and flex were all below average too. Overall you were 6 points a week below the league average.

## 4. The draft

"Replacement" below means the best player who would not start in a 12-team league. A negative number means the pick did worse than a freely available starter.

![Draft picks](img/season_2026/04_draft_picks.png)

| Round | Pick | Player | Points (wk 1–16) | Games | Verdict |
|---|---|---|---|---|---|
| 1 | 2 | Ja'Marr Chase | 323 | 15 | Good, though Jaxon Smith-Njigba (444) went four picks later |
| 2 | 23 | Josh Allen | 410 | 15 | Very good, twice the value of nearby picks |
| 3 | 35 | Breece Hall | 134 | 10 | Miss, mostly from injury |
| 4 | 38 | Javonte Williams | 277 | 15 | Your best value pick |
| 5 | 59 | Terry McLaurin | 49 | 5 | Bust, injured |
| 6 | 62 | Tyler Warren | 149 | 13 | Average |
| 7 | 83 | Rico Dowdle | 87 | 12 | Bust in a backup role |
| 8 | 86 | Michael Pittman | 28 | 8 | Bust |
| 9 | 107 | Dalton Kincaid | 148 | 14 | Good for the spot |
| 10 | 110 | Josh Downs | 140 | 16 | Good for the spot |
| 11 | 131 | Khalil Shakir | 217 | 15 | Great pick, but you cut him in week 4 |
| 12 | 134 | Denzel Boston | 144 | 14 | Fine |
| 13 | 155 | Eagles defense | 68 | 15 | Poor |
| 14 | 158 | Dalton Schultz | 117 | 15 | Fine, cut right away |

**What stands out**

- **Rounds 5–8 cost you the most.** Those four picks finished a combined 235 points below replacement. The picks made around them averaged 89 *above*. Christian Watson (300 points) went one pick after Warren, and Blake Corum (240) went two picks after Dowdle.
- **These were bad outcomes more than bad decisions.** McLaurin, Dowdle and Pittman all went within a few spots of where both the AI board and expert rankings had them.
- **Drafting well predicted scoring.** Across the league, value drafted tracked regular-season points closely (correlation 0.72). You ranked 8th in value drafted and 8th in points.

## 5. Trades

### Josh Allen and $3 for Joe Burrow (November 13): roughly even

![Allen vs Burrow](img/season_2026/07_allen_burrow.png)

Burrow scored 170 points from weeks 10–16 and Allen scored 180. Timing mattered more than the total:

- Burrow's 50 and 28 points in weeks 10 and 11 won you two median games. Allen's 47 in week 14 would have won one. Net gain: **one regular-season win**.
- Allen's 40 in week 15 would have won the toilet bowl game you lost.

The AI leaned toward keeping Allen. Neither side of that argument was clearly right.

### Warren and Jordan Mason for Braelon Allen and Dallas Goedert (November 25): slight loss

The players you gave up scored 107 points from weeks 12–16, and the two you got scored 78. Goedert was hurt almost immediately. Braelon Allen was the best player in the deal (23 and 27 points in weeks 15–16), but he was on your bench for the 23. The trade did not change the result of any week. The AI told you to take it.

### Small trades: poor use of money

Keon Coleman cost $10 and never started. Dameon Pierce cost $4 and scored 12.6 in his only start before a season-ending injury.

### Trades you turned down or missed

- **Javonte for Cam Skattebo and Ladd McConkey:** the AI said no, and it was right. From week 6 on, Javonte scored 178, against 102 for Skattebo and 100 for McConkey.
- **Dak Prescott for $12:** the AI said "I'd take it". He went to another team that same day for $15, then scored 261 points from weeks 7–16.

## 6. Waivers

![Pickups](img/season_2026/08_pickups.png)

You spent $83 on waivers and $17 in trades.

| What you bought | Cost | Points in your lineup |
|---|---|---|
| Defenses | $10 | 140 |
| Free players (Pat Bryant, Kamara, Mason and others) | $0 | 204 |
| Paid players who started (Robinson, Doubs, Mitchell, Marks) | $43 | 71 |
| Paid players who never started (Kiner, Hurts, Addison, Lemon) | $30 | 0 |

- **Paying for players did not work.** $73 on players bought 71 points. Free pickups gave you almost three times that.
- **Your pickups ranked 9th in the league** in points started (416). Pickups were not what separated good teams, though. june3573 got the least from them and went 19–9.
- **The clearest bid worth making was Braelon Allen in week 4.** He went for $17, then scored 25, 14, 24 and 30 in weeks 5–8. The AI suggested him, took it back, then told you to bid about $33. No bid of yours shows up in the league's records.

### The drop that hurt: Khalil Shakir

You cut Shakir on September 30 to claim Keaton Mitchell for $8. Shakir scored **199 points in his next 12 games** (16.6 a game). Mitchell gave you 18 points in two starts. The AI had named Pittman as the first player to cut, not Shakir.

Shakir had averaged only 6 points through three weeks, so this is clearer now than it was then. Starting him whenever Sleeper projected him highest would not have added a regular-season win, but it would have won week 15.

## 7. Defenses

![Defense streaming](img/season_2026/09_defense.png)

From week 4 you changed defenses based on the opponent. That averaged **10.8 points a week**, against 6.4 for an average NFL defense and 5.0 for the Eagles. It cost $10 in total and was the best process of your season.

The first three weeks show the cost of waiting: the Eagles scored 8 points *combined*.

## 8. Lineups

![Lineups vs autopilot](img/season_2026/11_vs_autopilot.png)

This compares each team with an "autopilot" that always starts the players Sleeper projected highest.

- You finished **10 points behind autopilot** over 14 weeks, less than one point a week. That ranked 4th of 12, and only two teams beat it.
- You got 89.5% of the points a perfect lineup would have scored, 6th in the league.
- Two weeks stand out:
  - **Week 12:** Malachi Fields scored 28.8 on your bench. Autopilot starts him over Downs and wins the median game.
  - **Week 15:** Braelon Allen scored 23.4 on your bench while Downs scored 1.6 and Woody Marks 4.9. Starting him over either one wins the game.

## 9. How good was the AI advice?

You sent the AI more than 200 messages between the draft and Christmas. I checked its advice against what happened.

### The draft model: no edge over free rankings

![Model vs rankings](img/season_2026/06_model_vs_rankings.png)

The custom board matched actual results about as well as expert rankings, Sleeper's average draft position and your league's own picks. When it disagreed with the experts by five or more spots, it was right 230 times out of 421 (55%).

One idea did hold up. The model said accurate quarterbacks were underrated in this scoring, and it named Burrow. He finished as the **top quarterback** with 438 points. The matching adjustment for running backs, receivers and tight ends showed little or no value.

### "You're #1"

![Projected vs actual](img/season_2026/05_projected_vs_actual.png)

After the draft, the AI ranked your team first and gave you a 64% chance of making the playoffs. You finished 8th in points. The ranking used the same projections you had drafted from, so it mostly graded itself. Across the league, projected strength barely tracked actual points (correlation 0.24).

### Chase or Bijan?

You asked whether Chase was really the better pick. The AI called it "decisive". It was not:

- Its own numbers gave Chase about a 62% chance of outscoring Bijan. That is a lean.
- It ran 1,200 simulated drafts, but they reused the same player projections. More simulations could not make those projections more certain.
- It said consensus agreed. One expert source did, but Sleeper's draft position had Bijan ahead, as you had noticed.

**Result:** Chase 323, Bijan 307. Close to even. The pick was fine and the certainty was not.

### Start/sit calls

![AI start/sit calls](img/season_2026/10_ai_start_sit.png)

I found 21 calls where the AI preferred one option over another and both played.

- **Defenses:** 4 of 5 right, worth +32 points.
- **Players:** 8 of 16 right, worth −22 points.

In late November, the AI tested itself on 1,367 player games. Sleeper's projections beat the custom blend it had been giving you for weeks. You had made the same complaint: it added little beyond Sleeper.

### Scorecard

| Advice | Did you follow it? | What happened | Grade |
|---|---|---|---|
| Change defenses weekly by matchup | Yes | 10.8 points a week vs 5.0 for the Eagles | **Right** |
| Cut Pittman | Yes | 28 points all season | **Right** |
| Reject Javonte for Skattebo and McConkey | Yes | Javonte outscored either one by about 75 points | **Right** |
| Buy Dak for $12 | No, he was traded that day | 261 points for another team | **Right** |
| Bid about $33 on Braelon Allen | No | 93 points over weeks 5–8 | **Right**, after reversing itself |
| About a 12% chance of finishing last | n/a | You avoided it | **Reasonable** |
| Take Chase over Bijan | Yes | 323 vs 307 | **Even**, overconfident |
| Keep Allen over Burrow | No | 180 vs 170 | **Even** |
| Add a backup quarterback early, then wait | You waited | Jordan Love went for $11 and finished 5th at the position | **Right first, then talked out of it** |
| Trade Warren and Mason for Allen and Goedert | Yes | 107 points out, 78 in | **Slightly wrong** |
| Claim Jalen Hurts (advice ranged from $2 to $15) | Yes, $11 | Never played for you | **Wrong** |
| Bid $6–8 on Corey Kiner | Yes, $12 | Never started | **Wrong** |
| Cut Pat Bryant for Makai Lemon | Yes, then re-added him | Bryant scored 108 in four starts, Lemon never started | **Wrong** |
| Start Marks over Fields in week 12 | Yes | Lost 19.7 points | **Wrong** |

### Patterns to remember

**What it did well**
- Defense matchups, using Vegas lines.
- Pulling and scoring data quickly.
- Turning down lopsided trades.
- Admitting mistakes when you pushed back.

**What it did badly**
- **It missed the league's rules.** The draft model never included the weekly median game, which was half of your record. The in-season chat planned around avoiding last in the regular season until late October, when you told it about the toilet bowl. That bracket was in Sleeper's data the whole time.
- **It missed facts you had to supply.** Examples include DeVonta Smith's return and McLaurin being out for the season.
- **It answered only the question asked.** In week 15 you asked about Marks or Doubs. It argued for Marks at length and never mentioned that Braelon Allen, also on your bench, had a higher final Sleeper projection than either (11.1, against 9.4 and 6.1).
- **It changed its mind under pressure,** sometimes away from good advice, as with Braelon Allen.
- **It sounded equally sure about everything,** so you could not tell a strong call from a guess.

## 10. What would have changed the season?

![What-ifs](img/season_2026/12_what_ifs.png)

I replayed the season with one change at a time. Even a perfect lineup every week gets you to 13 wins, one short of the last playoff spot. No single trade, pickup or start/sit call was the reason you missed.

Week 15 was different. Keeping Shakir, keeping Josh Allen or following Sleeper's projections would each have won it.

## 11. What to do next year

**Draft**
1. **Start from free expert rankings and adjust only quarterbacks** for this league's completion scoring. That is the only custom adjustment that held up.
2. **Give the model the real rules first:** the median game, no kicker, two flex spots and the toilet bowl.
3. **Treat rounds 5–8 as the priority.** That is where you lost the most ground. Look for players with a secure role *and* room to grow.

**In season**

4. **Stream defenses from week 1,** for $0–3 each.
5. **Save FAAB for one big early bid** on a running back who has just become a starter. Avoid $8–17 bids on backups.
6. **Be slow to cut a receiver who is on the field every week,** even after a quiet start.
7. **Default to Sleeper's projections.** Override them only for news such as an injury or a role change.
8. **Check the whole bench just before kickoff.** Compare every bench player with every starter, not two names.

**Using AI**

9. **Ask for a probability, not a verdict,** and ask what would change its mind.
10. **Ask about the full lineup:** "Is anyone on my bench projected above anyone I'm starting?"
11. **Have it confirm injuries and league settings before it gives an opinion.**
12. **Keep a log of its advice and results.** A monthly check would have caught the weak start/sit record by November.

## About the numbers

- **Source:** Sleeper's public data for weeks 1–16. My scoring matched Sleeper's official score for all 2,527 player-weeks checked.
- **Hindsight:** a bad result does not always mean a bad decision. I note above where a choice looked reasonable at the time.
- **Small samples:** one season, 21 start/sit calls. The gap between 8 of 16 and a good record could be chance.
- **Manual step:** I picked out the AI's calls by reading the chats. The list is in [`ai_startsit_2026.csv`](../data/league/ai_startsit_2026.csv) if you want to check it.
- **Projections:** Sleeper's saved projections include late injury news, so autopilot may look slightly better than it could have been in real time. Eleven times across the league, a rostered player had a blank projection but played. I filled those with the average of nearby weeks. One was yours: Chase in week 4.
- **Draft position:** Sleeper's average draft position is the version it shows now, which may differ slightly from draft day.
- **What-ifs:** they assume other teams would have played the same way. For added players, they assume you start whoever Sleeper projected highest.
- **Conflict of interest:** an AI wrote this review of AI advice. The numbers can be rebuilt with `python src/retro_2026.py` and `python src/retro_charts.py`.
