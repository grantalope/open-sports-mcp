# Methodology, Field-vs-Market Separation & Public Release Boundary

Shark Snip is independent sports modeling software with **zero sportsbook affiliate kickbacks**. Every public study, live board verdict, and MCP output follows four non-negotiable rules:

## 1. Field Effect vs. Book Market (Two Different Questions)

Most sports media conflates two completely different questions:
1. **Field Effect:** Does a physical or situational factor (e.g., elevated stadium wind, cross-country late arrivals, cold weather, city illness surges) actually move on-field scoring or performance?
2. **Book Market Edge:** After closing sportsbook lines adjust for that factor, is there still repeatable out-of-sample closing-line value (CLV) or ROI?

Our empirical studies separate both questions explicitly:
- **Outdoor NFL Wind Physics (`nfl-wind-physics-m4`):** Measured against closing markets in the **elevated sustained-wind regime** using pregame sustained forecast wind (week-clustered 95% block bootstrap), the audited benchmark records **`-3.76 pts/SD` closing-total residual** and **`-1.72 pts/SD` favorite-side closing-spread residual** across outdoor NFL games — separating pregame forecast wind effects from stale post-game weather narratives. See [NFL Weather Physics](https://sharksnip.com/nfl-weather) and [`datasets/nfl-outdoor-wind-physics/summary_dataset.csv`](../datasets/nfl-outdoor-wind-physics/summary_dataset.csv).
- **NFL Player Prop Unders Right-Skew (`nfl-prop-unders-skew-90d`):** Across 2,688 audited 90-day NFL player props (`Receptions`, `Receiving Yards`, `Passing TDs`, `Rushing Yards`), the four published market rows imply **`555/968` Unders (`57.33%`, `+32.23u`)** vs. **`863/1,720` Overs (`50.17%`, `-126.80u`)**, a **`7.16 pp` gap** (the live API's pooled summary row reports `57.2%` / `49.7%` without separate win/loss/push counts). Hard zero-floor truncation (early benchings, blowouts, injuries), right-skewed yardage tails, retail Over shading, and audited model card selection all contribute; same-player and same-game picks also correlate across observations, so these audited card figures should not be read as independent blind market-wide coin flips. See [Player Props Fair-Price Studio](https://sharksnip.com/props).
- **1,030 Sports Betting Myths Tested (`myth-reactor-1030-summary`, Dec 9, 2026 audit):** Out of 1,030 popular betting narratives tested walk-forward as of December 9, 2026, **`835` (`81.07%`) were pure myth**, **`191` (`18.54%`) moved on-field outcomes but were already priced into closing lines**, **`3` (`0.29%`) were fade signals**, and only **`1` (`0.10%`) survived as real and unpriced** under false-discovery controls. See the [December 9, 2026 study](https://sharksnip.com/blog/2026-12-09-we-tested-1030-betting-myths-only-4-beat-vegas) and live [Betting Myths Lab](https://sharksnip.com/myths).
- **Charter Fatigue & Party-City Splits (`nfl-charter-flight-fatigue`):** Separate opponent charter-fatigue cuts — the **top 25% quartile (`n=1,845`, `-2.9%` ROI)** and **top 10% decile (`n=770`, `-2.4%` ROI)** — are pure myth. The separate late-arrival watch split covers **visitors landing after 10 PM destination-local time (`n=34`, `44.1%` ATS)** and remains under ongoing sample watch. Our nightlife study separates **New Orleans Overs (`n=235`, priced in)**, **New Orleans home ATS (`n=229`)**, **Miami home ATS (all `217` home games)**, **Las Vegas home ATS (`n=55`)**, and **NBA party-city favorites (`n=235`, real margin effect priced in)** rather than single-weekend anecdotes. See [Charter Flight Tracker](https://sharksnip.com/flight-tracker).

## 2. Honest PICK / SHOP / SKIP Verdicts & Deterministic Execution Math

Live calls on [NFL Picks](https://sharksnip.com/picks/nfl), [NBA Picks](https://sharksnip.com/picks/nba), and [NHL Picks](https://sharksnip.com/picks/nhl) compare fair model probabilities against real multi-book posted lines and output one of three honest actions:
- **PICK:** Model edge clears vig and execution friction at a live available sportsbook price.
- **SHOP:** Model sees edge versus consensus fair probability, but the currently selected book price is too steep — check alternate books or wait for a better number.
- **SKIP:** No verified mathematical edge after vig.

Anyone can evaluate EV, edge decay, fractional Kelly stake sizing, terminal bankroll percentiles (`P10`/`P50`/`P90`), simulation fan quantiles (`P10`–`P90`), and ruin probability deterministically via our keyless JSON endpoint [`/api/v1/public/monte/evaluate`](https://sharksnip.com/api-docs) or interactive browser [Execution Simulator](https://sharksnip.com/desk/tools/execution-simulator).

## 3. Transparent Public Grading

Every live pick, win, loss, push, calibration curve, and closing-line value benchmark is logged openly on the [Shark Snip Results Ledger](https://sharksnip.com/results) (`https://sharksnip.com/results/summary.csv`) and can be independently audited locally with our zero-upload browser [Calibration Audit Calculator](https://sharksnip.com/desk/tools/calibration-audit).

## 4. Public Release & Licensing Boundary

- **Repository Code, Starter Scripts & Skill (`MIT`):** Example scripts, documentation, and `skills/open-sports-mcp/SKILL.md`.
- **Published Aggregated Datasets (`CC-BY-4.0`):** Aggregated empirical summary CSVs and JSON summaries at `/api/v1/public/datasets/[slug]`.
- **What Is Never Published:** Trained model weights, training pipelines, feature-engineering source code, API credentials, and personal user data are never published in this repository or on the public MCP endpoint. Keyless edge MCP tools serve read-only public snapshots, delayed/opening-reference previews, and reference-slate counterfactuals rather than private model internals.

Learn more at [How Shark Snip Works](https://sharksnip.com/how-it-works), [MCP Directory](https://sharksnip.com/mcp), [Public API Docs](https://sharksnip.com/api-docs), and [Sharp Desk Research Center](https://sharksnip.com/blog/research-center).
