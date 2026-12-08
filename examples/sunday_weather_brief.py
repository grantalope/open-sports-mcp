#!/usr/bin/env python3
"""Zero-dependency Sunday NFL stadium weather & game projections brief via mcp.sharksnip.com."""
from __future__ import annotations

import json
import urllib.request

MCP_URL = "https://mcp.sharksnip.com"


def call_mcp(tool_name: str, arguments: dict | None = None) -> dict:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments or {}},
    }
    req = urllib.request.Request(
        MCP_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "open-sports-mcp-example/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        raw = resp.read().decode("utf-8", errors="ignore")
    for line in raw.splitlines():
        if line.startswith("data: "):
            raw = line[6:]
            break
    data = json.loads(raw)
    content = data.get("result", {}).get("content", [])
    if content and content[0].get("type") == "text":
        try:
            return json.loads(content[0]["text"])
        except json.JSONDecodeError:
            return {"text": content[0]["text"]}
    return data


def main() -> None:
    print("=== SHARK SNIP OPEN SPORTS MCP — LIVE WEATHER & PROJECTIONS ===\n")
    weather = call_mcp("get_stadium_weather", {})
    print("[1] Stadium Weather Snapshot:")
    print(json.dumps(weather, indent=2)[:1200])
    print("\n[2] Daily Game Projections (NFL):")
    picks = call_mcp("get_daily_game_projections", {"sport": "nfl"})
    print(json.dumps(picks, indent=2)[:1200])
    print("\nExplore full interactive boards free: https://sharksnip.com/signup?plan=free")


if __name__ == "__main__":
    main()
