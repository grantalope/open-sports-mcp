# Open Sports MCP & Open-Science Sports Datasets (`open-sports-mcp`)

[![MCP Endpoint](https://img.shields.io/badge/MCP-mcp.sharksnip.com%2Fmcp-047857?style=flat-square)](https://sharksnip.com/mcp)
[![Auth](https://img.shields.io/badge/Auth-Keyless%20(%240%20API%20Keys)-0369A1?style=flat-square)](https://sharksnip.com/api-docs)
[![Tools](https://img.shields.io/badge/Keyless%20MCP-18%20Read--Only%20Tools%20%2B%205%20Resources-2CEAA3?style=flat-square)](#all-18-keyless-read-only-mcp-tools--5-resources)
[![Datasets](https://img.shields.io/badge/Open%20Datasets-CC--BY--4.0%20CSV%2FJSON-047857?style=flat-square)](https://sharksnip.com/data-catalog)
[![Code License: MIT](https://img.shields.io/badge/Code%20License-MIT-9fb0c7?style=flat-square)](LICENSE)

**Free, keyless, read-only sports analytics MCP server (`https://mcp.sharksnip.com/mcp`), CC-BY-4.0 open-science sports datasets, deterministic Monte Carlo evaluation API, and browser betting-math calculators for Claude Code, Claude, Cursor, Windsurf / Devin Local, ChatGPT, and Codex.**

Connect one read-only Streamable HTTP MCP endpoint (`https://mcp.sharksnip.com/mcp`) — **zero API keys, zero credit cards, zero sportsbook affiliate kickbacks** — to query public NFL, NBA, NHL, and MLB projection snapshots, Division I college power ratings and closing-line audits, National Weather Service forecasts across all 32 NFL teams (covering shared venues), player prop previews, DraftKings DFS late-swap & GPP portfolios, NFL fantasy rest-of-season rankings, Kalshi vs. sportsbook comparisons, a 15-minute market pulse and 60-second alpha tape feed, audited sports podcast accountability, and downloadable research CSVs.

> **Keyless vs. Authenticated Scope:** The keyless edge endpoint (`https://mcp.sharksnip.com/mcp`) serves public read-only snapshots, delayed or opening-reference previews on select tools, and a reference-slate scenario simulator. For authenticated apex-host MCP modes and real-time funded-book views, see the [Shark Snip MCP Setup Guide](https://sharksnip.com/mcp).

Built and maintained by **[Shark Snip](https://sharksnip.com)** ([MCP Directory](https://sharksnip.com/mcp) · [Public API Docs](https://sharksnip.com/api-docs) · [Sharp Desk Research Center](https://sharksnip.com/blog/research-center) · [Audited Results Ledger](https://sharksnip.com/results) · [Open Data Catalog](https://sharksnip.com/data-catalog)).

---

## Table of Contents

- [30-Second MCP Install (Claude, Cursor, Windsurf, ChatGPT, Codex)](#30-second-mcp-install)
- [Try These 6 Prompts Immediately](#try-these-6-prompts-immediately)
- [All 18 Keyless Read-Only MCP Tools & 5 Resources](#all-18-keyless-read-only-mcp-tools--5-resources)
- [Free CC-BY-4.0 Open-Science Sports Datasets (CSV & JSON)](#free-cc-by-40-open-science-sports-datasets-csv--json)
- [Deterministic Execution Simulator API & Free Browser Calculators](#deterministic-execution-simulator-api--free-browser-calculators)
- [AI Agent & Crawler Discovery (`llms.txt`)](#ai-agent--crawler-discovery-llmstxt)
- [Zero-Dependency Starter Scripts (Python 3.9+ & Node 20+)](#zero-dependency-starter-scripts)
- [Methodology, Honest Grading & Public Release Boundary](#methodology-honest-grading--public-release-boundary)
- [Cite This Repository](#cite-this-repository)

---

## 30-Second MCP Install

Canonical keyless Streamable HTTP MCP URL: **`https://mcp.sharksnip.com/mcp`** (see [Shark Snip MCP Setup Guide](https://sharksnip.com/mcp) for keyless vs. authenticated apex-host options).

### Claude Code
```bash
claude mcp add --transport http open-sports-mcp https://mcp.sharksnip.com/mcp
```

### Codex CLI
```bash
codex mcp add open-sports-mcp --url https://mcp.sharksnip.com/mcp
```

### Cursor (`.cursor/mcp.json` or `~/.cursor/mcp.json`)
```json
{
  "mcpServers": {
    "open-sports-mcp": {
      "url": "https://mcp.sharksnip.com/mcp"
    }
  }
}
```

### Windsurf (`mcp_config.json`)
```json
{
  "mcpServers": {
    "open-sports-mcp": {
      "serverUrl": "https://mcp.sharksnip.com/mcp"
    }
  }
}
```

### Devin Local (`mcp_config.json`)
```json
{
  "mcpServers": {
    "open-sports-mcp": {
      "url": "https://mcp.sharksnip.com/mcp"
    }
  }
}
```

### Claude (Web & Desktop Custom Connectors)
1. Open **Plugins → Add → Add custom connector** *(accounts awaiting the unified Plugins menu rollout use **Customize → Connectors → + Add**)*
2. Paste `https://mcp.sharksnip.com/mcp` (Keyless / no OAuth required)

### ChatGPT (Web Custom MCP Server)
1. Available on eligible ChatGPT plans and workspaces where custom MCP connectors are permitted by workspace role/settings (no Developer Mode required)
2. Open **Plugins → + → Add custom MCP server**, enter `https://mcp.sharksnip.com/mcp` with Authentication set to **None**, choose **Create as a plugin**, and install it for your chat or workspace

### Agent Skill (`skills/open-sports-mcp/`)
Copy the entire **`skills/open-sports-mcp/` folder** (preserving `open-sports-mcp/SKILL.md` inside its directory) into `.claude/skills/` (Claude Code) or `.agents/skills/` at repository root or `~/.agents/skills/` (Codex / Open Agents) so your agent chains team weather, fair-odds snapshots, prop previews, deterministic execution evaluations, open-science datasets, and honest ledger checks automatically.

---

## Try These 6 Prompts Immediately

1. **NFL Team Weather Physics:** *"Which NFL teams face elevated sustained wind or precipitation this Sunday, and which games are indoors?"* → [NFL Weather Physics](https://sharksnip.com/nfl-weather)
2. **Fair Odds & PICK / SHOP / SKIP Line Shopping:** *"Pull daily projection previews for tonight's NFL, NBA, and NHL slates and explain how to compare fair odds against DraftKings and FanDuel."* → [NFL Picks](https://sharksnip.com/picks/nfl) · [NBA Picks](https://sharksnip.com/picks/nba) · [NHL Picks](https://sharksnip.com/picks/nhl)
3. **Player Props & Right-Skew Unders:** *"Pull passing and receiving yardage ladders and compare model fair prices against posted lines."* → [Player Props Fair-Price Studio](https://sharksnip.com/props)
4. **DFS Stacking & Fantasy Rankings:** *"Show salary-legal DraftKings Classic late-swap options and NFL rest-of-season fantasy consensus gaps."* → [NFL DFS Optimizer](https://sharksnip.com/dfs/nfl) · [NFL Fantasy Hub](https://sharksnip.com/fantasy/nfl)
5. **Prediction Markets vs. Sportsbooks:** *"Compare fee-adjusted Kalshi sports contract probabilities against US sportsbook odds and show the 60-second alpha tape."* → [Live Matchups](https://sharksnip.com/matchups/nfl)
6. **Pundit & Track-Record Accountability:** *"Which sports podcasts actually report concrete injury/role news vs. public chalk, and what is Shark Snip's audited calibration record?"* → [Pundit Tracker](https://sharksnip.com/pundits) · [Audited Results](https://sharksnip.com/results)

---

## All 18 Keyless Read-Only MCP Tools & 5 Resources

Every public tool below is **read-only**, **keyless**, **zero-PII**, and served over Cloudflare Edge (`https://mcp.sharksnip.com/mcp`). Several keyless tools serve delayed or opening-reference previews while full real-time funded-book boards live on [sharksnip.com](https://sharksnip.com).

| # | MCP Tool | What It Returns | Interactive Web Surface |
|---|---|---|---|
| 1 | `get_daily_game_projections` | Calibrated win probabilities, fair odds, and multi-book line previews (NFL, NBA, NHL, MLB) | [NFL](https://sharksnip.com/picks/nfl) · [NBA](https://sharksnip.com/picks/nba) · [NHL](https://sharksnip.com/picks/nhl) |
| 2 | `get_player_prop_projections` | Model-implied player prop probabilities and multi-book fair-price previews | [Props Studio](https://sharksnip.com/props) |
| 3 | `get_alt_line_ladder` | Calibrated passing, rushing, and receiving yardage ladders (floor → main → upside → ceiling) | [Props Studio](https://sharksnip.com/props) |
| 4 | `get_stadium_weather` | Live NWS wind speed, temperature, precipitation chance, and roof status across all 32 NFL teams (covering shared venues) | [NFL Weather](https://sharksnip.com/nfl-weather) |
| 5 | `get_live_market_pulse` | 15-minute pulse combining NWS wind alerts, live scores, Kalshi probabilities, and pick'em lines | [Research Center](https://sharksnip.com/blog/research-center) |
| 6 | `get_realtime_alpha_tape` | 60-second alpha tape of material Kalshi price shocks, market movers, injury wire, and game briefs *(legacy `get_live_odds_movement_feed` stays callable as an alias)* | [Matchups](https://sharksnip.com/matchups/nfl) |
| 7 | `get_exchange_vs_sportsbook_odds` | Fee-adjusted Kalshi sports contract prices vs. regulated US sportsbook odds | [Matchups](https://sharksnip.com/matchups/nfl) |
| 8 | `get_key_number_watchlist` | Upcoming games near NFL/NBA/NHL key numbers alongside fair threshold prices | [NFL Picks](https://sharksnip.com/picks/nfl) |
| 9 | `check_parlay_correlation` | Simulated joint probabilities vs. naive independence assumptions for multi-leg outcomes | [Parlay EV Calculator](https://sharksnip.com/desk/tools/parlay-ev) |
| 10 | `get_slate_correlation_matrix` | Cross-game correlation and exposure matrix across NFL, NBA, NHL, and Soccer | [DFS Optimizer](https://sharksnip.com/dfs/nfl) |
| 11 | `simulate_matchup_scenario` | Deterministic NFL counterfactual scenario simulator on an archived reference slate (wind, temperature, injury, and usage shifts) | [NFL Weather](https://sharksnip.com/nfl-weather) |
| 12 | `get_fantasy_ros_rankings` | NFL fantasy rest-of-season rankings, consensus gaps, and waiver targets across 330+ players | [NFL Fantasy Hub](https://sharksnip.com/fantasy/nfl) |
| 13 | `get_dfs_late_swap_options` | Salary-legal DraftKings Classic late-swap replacements grouped by team and salary tier | [DFS Optimizer](https://sharksnip.com/dfs/nfl) |
| 14 | `get_dfs_gpp_portfolio` | Sample 10-lineup DraftKings Classic NFL GPP portfolio with QB-receiver stacking & overlap caps | [DFS Optimizer](https://sharksnip.com/dfs/nfl) |
| 15 | `get_college_edges` | Separate Division I NCAAB (4,436 games) and NCAAF (702 games) power ratings & closing-line audits | [Research Center](https://sharksnip.com/blog/research-center) |
| 16 | `get_pundit_infogain` | Accountability ledger of 80+ sports podcasts & beat wires on concrete news vs. public chalk | [Pundit Ledger](https://sharksnip.com/pundits) |
| 17 | `get_sports_model_signals` | Catalog of audited situational & empirical sports research studies (Field Effect vs. Book Market) | [Betting Myths Lab](https://sharksnip.com/myths) |
| 18 | `get_verified_ledger` | Public audit ledger of Shark Snip historical calibration, closing-line value (CLV), wins & losses | [Audited Results](https://sharksnip.com/results) |

### 5 Keyless Read-Only MCP Resources (`resources/list`)

- `sharksnip://llms.txt` — Concise agent directory of endpoints, tools, and research routes
- `sharksnip://snapshots/nws-weather` — Live NWS outdoor weather snapshot across all 32 NFL teams
- `sharksnip://snapshots/live-pulse` — 15-minute cross-market pulse snapshot
- `sharksnip://snapshots/alpha-tape` — 60-second Kalshi shock, injury wire, and brief snapshot
- `sharksnip://datasets/public-research` — Machine-readable index of all 6 CC-BY-4.0 datasets (CSV & JSON) plus the zero-upload browser Calibration Audit tool

---

## Free CC-BY-4.0 Open-Science Sports Datasets (CSV & JSON)

Download aggregated empirical datasets directly with `curl` or `pandas.read_csv()` — zero authentication required — or browse checked-in CSV snapshots in [`datasets/`](datasets/README.md) and the [Shark Snip Open Data Catalog](https://sharksnip.com/data-catalog).

| Study Dataset | Honest Empirical Headline | Live CSV | Live JSON | Checked-In CSV | Interactive Page |
|---|---|---|---|---|---|
| **Outdoor NFL Wind Physics** | `-3.76 pts/SD` closing-total residual & `-1.72 pts/SD` favorite-side closing-spread residual in the elevated sustained-wind regime (pregame sustained forecast wind; week-clustered 95% block bootstrap) | [`nfl-wind-physics-m4.csv`](https://sharksnip.com/api/v1/public/datasets/nfl-wind-physics-m4?format=csv) | [JSON](https://sharksnip.com/api/v1/public/datasets/nfl-wind-physics-m4?format=json) | [Snapshot](datasets/nfl-outdoor-wind-physics/summary_dataset.csv) | [NFL Weather](https://sharksnip.com/nfl-weather) |
| **NFL Player Prop Unders Right-Skew (90d)** | 4-market count-implied pooled picks: **`555/968` Unders (`57.33%`, `+32.23u`)** vs. **`863/1,720` Overs (`50.17%`, `-126.80u`)**, `7.16 pp` gap *(live API summary row reports `57.2%`/`49.7%`; combines model selection + right-skew across correlated game/player cards)* | [`nfl-prop-unders-skew-90d.csv`](https://sharksnip.com/api/v1/public/datasets/nfl-prop-unders-skew-90d?format=csv) | [JSON](https://sharksnip.com/api/v1/public/datasets/nfl-prop-unders-skew-90d?format=json) | [Snapshot](datasets/nfl-player-prop-unders-right-skew/summary_dataset.csv) | [Props Studio](https://sharksnip.com/props) |
| **1,030 Sports Betting Myths Tested** | **Dec 9, 2026 audit:** `835` pure myth (`81.07%`) · `191` real on-field impact priced in (`18.54%`) · `3` fades (`0.29%`) · `1` unpriced survivor (`0.10%`) | [`myth-reactor-1030-summary.csv`](https://sharksnip.com/api/v1/public/datasets/myth-reactor-1030-summary?format=csv) | [JSON](https://sharksnip.com/api/v1/public/datasets/myth-reactor-1030-summary?format=json) | — (live API) | [Dec 9 Study](https://sharksnip.com/blog/2026-12-09-we-tested-1030-betting-myths-only-4-beat-vegas) · [Live Myths Lab](https://sharksnip.com/myths) |
| **Dome Teams Outdoors in December** | Cold-weather performance drop vs. closing market spread adjustment | [`dome-teams-december-freeze.csv`](https://sharksnip.com/api/v1/public/datasets/dome-teams-december-freeze?format=csv) | [JSON](https://sharksnip.com/api/v1/public/datasets/dome-teams-december-freeze?format=json) | — (live API) | [Myths Lab](https://sharksnip.com/myths) |
| **Pro Charter Flights & Late Arrivals** | Opponent charter-fatigue top 25% quartile (`n=1,845`, `-2.9%` ROI) & top 10% decile (`n=770`, `-2.4%` ROI) are pure myth; visitors landing after 10 PM destination-local time (`n=34`, `44.1%` ATS) remain under sample watch | [`nfl-charter-flight-fatigue.csv`](https://sharksnip.com/api/v1/public/datasets/nfl-charter-flight-fatigue?format=csv) | [JSON](https://sharksnip.com/api/v1/public/datasets/nfl-charter-flight-fatigue?format=json) | [Snapshot](datasets/nfl-3am-charter-flight-fatigue/summary_dataset.csv) | [Flight Tracker](https://sharksnip.com/flight-tracker) |
| **NFL Red Zone Efficiency Benchmarks** | 2024 team offensive red-zone plays, EPA per play, and success rates for league leaders vs. 32-team average | [`red-zone-efficiency-2024.csv`](https://sharksnip.com/api/v1/public/datasets/red-zone-efficiency-2024?format=csv) | [JSON](https://sharksnip.com/api/v1/public/datasets/red-zone-efficiency-2024?format=json) | — (live API) | [Research Center](https://sharksnip.com/blog/research-center) |

Plus checked-in empirical snapshots in [`datasets/`](datasets/README.md) for [City Wastewater Flu Surveillance](datasets/city-wastewater-flu-sports-performance/summary_dataset.csv), [Kyler Murray Call of Duty Double-XP Splits](datasets/kyler-murray-call-of-duty-double-xp/summary_dataset.csv), and [Party-City Home Splits (New Orleans / Miami / Vegas)](datasets/miami-art-basel-vegas-new-orleans-hangover/summary_dataset.csv), plus live rolling CSV exports for [Results](https://sharksnip.com/results/summary.csv), [NFL Weather](https://sharksnip.com/nfl-weather/summary.csv), [Myths](https://sharksnip.com/myths/summary.csv), and [Flight Tracker](https://sharksnip.com/flight-tracker/summary.csv).

---

## Deterministic Execution Simulator API & Free Browser Calculators

### Keyless Deterministic Monte Carlo & Execution Friction API
Evaluate EV, edge decay, no-vig fair odds, fractional Kelly stake sizing, terminal bankroll percentiles (`P10`/`P50`/`P90`), simulation fan quantiles (`P10`–`P90`), and ruin probability programmatically (`HTTP GET`, zero API key):

```bash
curl -sS "https://sharksnip.com/api/v1/public/monte/evaluate?fairProb=0.58&bookOdds=-110&bankroll=1000&kellyFraction=0.25&numBets=100&edgeDecayBps=25&holdPct=4.5&seed=42"
```

### Free Browser Betting-Math & Calibration Calculators
All calculators run client-side with zero sign-up required at **[sharksnip.com/desk/tools](https://sharksnip.com/desk/tools)**:

| Calculator | What It Computes | Direct Link |
|---|---|---|
| **Execution Simulator (Monte)** | Deterministic Kelly sizing, execution friction, edge decay, bankroll percentiles, and ruin probability | [Open Execution Simulator](https://sharksnip.com/desk/tools/execution-simulator) |
| **Calibration Audit** | Reliability diagram, Brier score, ECE, and Log Loss from pasted CSV predictions (zero upload) | [Open Calibration Audit](https://sharksnip.com/desk/tools/calibration-audit) |
| **No-Vig Fair Odds** | Strips sportsbook hold/vig across 2-way and multi-way markets | [Open No-Vig Calculator](https://sharksnip.com/desk/tools/no-vig) |
| **Kelly Criterion** | Full & fractional bankroll sizing from fair probability and decimal/American odds | [Open Kelly Calculator](https://sharksnip.com/desk/tools/kelly) |
| **Expected Value (EV)** | Exact edge %, breakeven win rate, and expected profit per wager | [Open EV Calculator](https://sharksnip.com/desk/tools/ev) |
| **Parlay EV & Correlation** | Fair multi-leg parlay pricing and vig compounding analysis | [Open Parlay EV](https://sharksnip.com/desk/tools/parlay-ev) |
| **Bankroll Variance Simulator** | Monte Carlo bankroll percentiles, ruin risk, and horizon fan curves | [Open Variance Simulator](https://sharksnip.com/desk/tools/variance) |

---

## AI Agent & Crawler Discovery (`llms.txt`)

- **Concise Agent Index:** [`https://sharksnip.com/llms.txt`](https://sharksnip.com/llms.txt)
- **Full Structured Documentation:** [`https://sharksnip.com/llms-full.txt`](https://sharksnip.com/llms-full.txt)
- **Human MCP Setup & Tool Directory:** [`https://sharksnip.com/mcp`](https://sharksnip.com/mcp)
- **Public REST API Reference:** [`https://sharksnip.com/api-docs`](https://sharksnip.com/api-docs)
- **Open Data Catalog (Schema.org `Dataset` JSON-LD):** [`https://sharksnip.com/data-catalog`](https://sharksnip.com/data-catalog)
- **Keyless MCP Streamable HTTP Endpoint:** [`https://mcp.sharksnip.com/mcp`](https://mcp.sharksnip.com/mcp)

---

## Zero-Dependency Starter Scripts

Run directly — **no `pip install`, no `npm install`, no API keys**:

```bash
# Python 3.9+ (stdlib only): Download live CC-BY-4.0 open-science CSV datasets
python3 examples/open_science_datasets.py

# Python 3.9+ (stdlib only): MCP initialize + Sunday team weather & NFL projection previews
python3 examples/sunday_weather_brief.py

# Node 20+ (built-in fetch): MCP initialize + 60s alpha tape & Kalshi vs. sportsbook scanner
node examples/fair_odds_scanner.mjs

# Node 20+ (built-in fetch): Deterministic Monte Carlo & execution-friction evaluation
node examples/monte_execution_sim.mjs
```

---

## Methodology, Honest Grading & Public Release Boundary

Read [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md) or [How Shark Snip Works](https://sharksnip.com/how-it-works).

- **Zero Sportsbook Kickbacks:** Shark Snip is independent modeling software — never an affiliate funnel.
- **Honest Track Record:** Every graded pick, win, loss, and calibration metric is audited openly on [`sharksnip.com/results`](https://sharksnip.com/results).
- **Public Release & Licensing Boundary:** Repository code, examples, and the agent skill are licensed under **MIT** ([`LICENSE`](LICENSE)). Aggregated empirical summary datasets are licensed under **CC-BY-4.0**. Trained model weights, training pipelines, feature-engineering source code, API credentials, and personal user data are never published here or on the keyless MCP endpoint.

Want the full interactive web board — **live Pick / Shop / Skip calls on your funded books, 1-tap Sleeper fantasy sync, interactive NFL team weather & 124-team flight radars, and DraftKings Classic DFS tools**? Explore **[Shark Snip](https://sharksnip.com)** ([Live Picks](https://sharksnip.com/picks/nfl) · [NFL Fantasy](https://sharksnip.com/fantasy/nfl) · [Research Center](https://sharksnip.com/blog/research-center) · [Plans](https://sharksnip.com/pricing)).

---

## Cite This Repository

See [`CITATION.cff`](CITATION.cff) or use GitHub's **"Cite this repository"** button:

```bibtex
@software{sharksnip_open_sports_mcp_2026,
  author       = {{Shark Snip Research}},
  title        = {Open Sports MCP and Open-Science Sports Analytics Datasets},
  year         = {2026},
  publisher    = {Shark Snip},
  url          = {https://github.com/grantalope/open-sports-mcp},
  note         = {Keyless MCP server at https://mcp.sharksnip.com/mcp and CC-BY-4.0 sports datasets at https://sharksnip.com/data-catalog}
}
```
