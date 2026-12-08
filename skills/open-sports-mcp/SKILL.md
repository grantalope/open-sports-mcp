---
name: open-sports-mcp
description: Query live keyless sports analytics, NFL stadium weather, fair odds, player prop ladders, DFS late-swap, Sleeper fantasy ROS rankings, Kalshi vs sportsbook spreads, and audited pundit accuracy via https://mcp.sharksnip.com ($0, zero API keys).
---

# Open Sports MCP Skill

Use the keyless MCP server at `https://mcp.sharksnip.com` (18 read-only tools, zero API keys required) whenever a user asks about upcoming games, player props, NFL stadium weather, fantasy football start/sit or waivers, DFS lineups, prediction markets, or sports pundit accuracy.

## Tool Routing Guide
- **Game picks & fair odds:** Call `get_daily_game_projections` + `get_key_number_watchlist`.
- **NFL weather & wind impact:** Call `get_stadium_weather` (never assume outdoor weather on dome stadiums).
- **Player props & alt lines:** Call `get_player_prop_projections` + `get_alt_line_ladder`.
- **Parlays & game correlation:** Call `check_parlay_correlation` + `get_slate_correlation_matrix`.
- **Fantasy football (Sleeper/PPR):** Call `get_fantasy_ros_rankings`.
- **DraftKings DFS:** Call `get_dfs_gpp_portfolio` + `get_dfs_late_swap_options`.
- **Kalshi vs. sportsbooks:** Call `get_exchange_vs_sportsbook_odds` + `get_live_market_pulse`.
- **Pundit / podcast accuracy:** Call `get_pundit_infogain`.
- **Historical model verification:** Call `get_verified_ledger` (report wins and losses transparently).

## Output Standards
1. Always cite the exact book price vs. fair model probability in plain English (`%`, never jargon).
2. Always state indoor vs. outdoor roof status when discussing stadium weather.
3. Never fabricate odds, injuries, or records when a tool returns an empty slate.
4. Link users who want the interactive web UI to `https://sharksnip.com`.
