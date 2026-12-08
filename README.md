# Open Sports MCP (`open-sports-mcp`)

[![MCP Endpoint](https://img.shields.io/badge/MCP-mcp.sharksnip.com-047857?style=flat-square)](https://mcp.sharksnip.com)
[![Auth](https://img.shields.io/badge/Auth-Keyless%20(%240%20API%20Keys)-0369A1?style=flat-square)](https://sharksnip.com)
[![Tools](https://img.shields.io/badge/Live%20Tools-18%20Read--Only-2CEAA3?style=flat-square)](#all-18-live-mcp-tools)
[![License: MIT](https://img.shields.io/badge/License-MIT-9fb0c7?style=flat-square)](LICENSE)

**Free, keyless, live sports analytics for Claude Code, Claude Desktop, Cursor, ChatGPT, and Codex.**

Connect one read-only MCP URL (`https://mcp.sharksnip.com`) — **zero API keys, zero credit cards, zero setup** — and give your AI assistant live NFL/NBA/NHL/MLB/College fair-odds projections, 32-stadium National Weather Service crosswind alerts, player prop ladders, DraftKings DFS late-swap & GPP tools, Sleeper-ready fantasy rest-of-season rankings, Kalshi vs. sportsbook comparisons, and an audited 80+ sports podcast accuracy ledger.

Powered by [Shark Snip](https://sharksnip.com) — independent sports modeling software with **zero sportsbook affiliate kickbacks**.

---

## 30-Second Install

### Claude Code
```bash
claude mcp add --transport http open-sports-mcp https://mcp.sharksnip.com
```

### Cursor / Windsurf / Claude Desktop (`mcp.json`)
```json
{
  "mcpServers": {
    "open-sports-mcp": {
      "url": "https://mcp.sharksnip.com"
    }
  }
}
```

### Codex CLI
```bash
codex mcp add open-sports-mcp --url https://mcp.sharksnip.com
```

### ChatGPT (Connectors / Apps)
1. Open **Settings → Apps & Connectors → Create / Add MCP Server**
2. Paste `https://mcp.sharksnip.com` (Authentication: **None / Keyless**)

### Agent Skill (`SKILL.md`)
Copy [`skills/open-sports-mcp/SKILL.md`](skills/open-sports-mcp/SKILL.md) into your `.claude/skills/`, `.codex/skills/`, or `.agents/skills/` folder so your coding agent knows how to chain stadium weather, fair odds, prop ladders, and fantasy rankings automatically.

---

## Try These 6 Prompts Immediately

1. **Stadium Weather:** *"Which NFL stadiums have 15+ mph wind or rain this Sunday, and which games are indoors?"*
2. **Fair Odds & Line Shopping:** *"Compare model fair odds against DraftKings and FanDuel on today's NFL and NBA games — flag any Pick or Shop spots."*
3. **Player Props & Alt Ladders:** *"Pull calibrated passing and receiving yardage ladders for tonight's slate and highlight mispriced lines."*
4. **Fantasy Start/Sit & Waivers:** *"Show top NFL rest-of-season WR rankings and the biggest consensus gaps for waiver adds."*
5. **Prediction Markets vs. Sportsbooks:** *"Compare fee-adjusted Kalshi sports contract prices against sportsbook odds on upcoming games."*
6. **Pundit Accountability:** *"Which sports podcasts actually report concrete injury/role news vs. pushing public chalk?"*

---

## All 18 Live MCP Tools

Every tool is **read-only**, **keyless**, **zero-PII**, and served over Cloudflare Edge (`<150ms`).

| Tool | What It Returns |
|---|---|
| `get_daily_game_projections` | Calibrated win probabilities, fair odds, and sportsbook line comparisons (NFL, NBA, NHL, MLB) |
| `get_player_prop_projections` | Model-implied player prop probabilities and multi-book price comparisons |
| `get_alt_line_ladder` | Calibrated passing, rushing, and receiving yardage ladders (floor → main → upside → ceiling) |
| `get_stadium_weather` | Live NWS wind speed, temperature, precipitation chance, and roof status across all 32 NFL venues |
| `get_live_market_pulse` | 15-minute feed combining NWS wind alerts, ESPN live scores, Kalshi probabilities, and Underdog lines |
| `get_live_odds_movement_feed` | 60-second feed tracking Kalshi shifts (`>=3%`), cross-book moves, wind updates, and injury news |
| `get_exchange_vs_sportsbook_odds` | Fee-adjusted Kalshi sports contract prices vs. regulated US sportsbook odds |
| `get_key_number_watchlist` | Upcoming games with current market odds alongside model threshold prices |
| `check_parlay_correlation` | Simulated joint probabilities vs. naive independence assumptions for multi-stat outcomes |
| `get_slate_correlation_matrix` | Overlapping game correlation and exposure matrix across NFL, NBA, NHL, and Soccer |
| `simulate_matchup_scenario` | Deterministic NFL matchup simulator applying wind, temperature, injury, and usage adjustments |
| `get_fantasy_ros_rankings` | NFL fantasy rest-of-season rankings, consensus gaps, and waiver targets across 330+ players |
| `get_dfs_late_swap_options` | Salary-legal DraftKings Classic late-swap replacements grouped by team and salary tier |
| `get_dfs_gpp_portfolio` | Sample 10-lineup DraftKings Classic NFL GPP portfolio with QB-receiver stacking and overlap caps |
| `get_college_edges` | Division I NCAAB (4,436 games) and NCAAF (702 games) team power ratings and closing-line audits |
| `get_pundit_infogain` | Ranking of 80+ sports podcasts and beat wires on concrete reporting vs. public chalk pushing |
| `get_sports_model_signals` | Catalog of causal NFL research signals (officiating, coaching, microstructure, physiology) |
| `get_verified_ledger` | Public audit ledger of Shark Snip historical calibration, closing-line value (CLV), wins & losses |

---

## Zero-Dependency Starter Scripts

Run directly — **no `pip install`, no `npm install`, no API keys**:

```bash
# Python 3 (stdlib only): Sunday stadium weather + game projections brief
python3 examples/sunday_weather_brief.py

# Node 20+ (built-in fetch): Fair odds & Kalshi vs. sportsbook scanner
node examples/fair_odds_scanner.mjs
```

---

## Why Free? ("What's the Catch?")

No catch. If you love hacking your own scripts, building AI agents, or querying live sports data from your terminal, use `open-sports-mcp` freely forever.

If you'd rather skip building scripts and want the full interactive web board — **live Pick / Shop / Skip calls on your funded books, 1-tap Sleeper fantasy sync, interactive stadium weather radar, custom what-if model sliders, and DFS lineup tools** — start with a **[100% Free Live Account on Shark Snip](https://sharksnip.com/signup?plan=free)** (zero credit card) or upgrade to **Research Pro ($12.99/mo or $99/yr)**.

*Independent sports analytics & modeling software. Informational only — Shark Snip is not a sportsbook and takes zero sportsbook affiliate commissions.*
