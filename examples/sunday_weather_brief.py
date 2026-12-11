#!/usr/bin/env python3
"""Zero-dependency Python 3.9+ MCP example: strict JSON-RPC 2.0 + MCP initialize handshake + NFL team weather & projection previews."""
from __future__ import annotations

import json
import urllib.request

MCP_URL = "https://mcp.sharksnip.com/mcp"
CLIENT_PROTOCOL_VERSION = "2025-11-25"
_NEGOTIATED_VERSION: str | None = None
_NEXT_ID = 1


def _headers() -> dict[str, str]:
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "open-sports-mcp-example/1.4",
    }
    if _NEGOTIATED_VERSION:
        headers["MCP-Protocol-Version"] = _NEGOTIATED_VERSION
    return headers


def rpc(method: str, params: dict | None = None) -> dict:
    global _NEXT_ID
    req_id = _NEXT_ID
    _NEXT_ID += 1
    payload = {"jsonrpc": "2.0", "id": req_id, "method": method, "params": params or {}}
    req = urllib.request.Request(
        MCP_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers=_headers(),
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        if resp.status >= 400:
            raise RuntimeError(f"MCP HTTP {resp.status} calling {method}")
        raw = resp.read().decode("utf-8", errors="ignore")
    for line in raw.splitlines():
        if line.startswith("data: "):
            raw = line[6:]
            break
    data = json.loads(raw)
    if not isinstance(data, dict) or data.get("jsonrpc") != "2.0":
        raise RuntimeError(f"Malformed JSON-RPC response for {method}: invalid jsonrpc version")
    resp_id = data.get("id")
    if isinstance(resp_id, bool) or resp_id != req_id:
        raise RuntimeError(f"Malformed JSON-RPC response for {method}: expected id={req_id}, got {resp_id!r}")
    if data.get("error") is not None:
        err = data["error"]
        raise RuntimeError(f"MCP JSON-RPC error ({err.get('code')}): {err.get('message')}")
    if "result" not in data or not isinstance(data["result"], dict):
        raise RuntimeError(f"Malformed JSON-RPC response for {method}: missing result object")
    return data["result"]


def notify(method: str, params: dict | None = None) -> None:
    payload = {"jsonrpc": "2.0", "method": method, "params": params or {}}
    req = urllib.request.Request(
        MCP_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers=_headers(),
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        if resp.status >= 400:
            raise RuntimeError(f"MCP HTTP {resp.status} sending notification {method}")


def initialize_mcp() -> None:
    global _NEGOTIATED_VERSION
    init_result = rpc(
        "initialize",
        {
            "protocolVersion": CLIENT_PROTOCOL_VERSION,
            "capabilities": {},
            "clientInfo": {"name": "open-sports-mcp-example", "version": "1.4.0"},
        },
    )
    version = init_result.get("protocolVersion")
    if not isinstance(version, str) or not version.strip():
        raise RuntimeError("Malformed MCP initialize response: missing negotiated protocolVersion")
    _NEGOTIATED_VERSION = version
    notify("notifications/initialized", {})


def call_mcp_tool(tool_name: str, arguments: dict | None = None) -> dict:
    result = rpc("tools/call", {"name": tool_name, "arguments": arguments or {}})
    content = result.get("content") or []
    text = content[0].get("text") if content and isinstance(content[0], dict) else None
    if result.get("isError"):
        raise RuntimeError(f"MCP tool {tool_name} returned error: {text or result}")
    if isinstance(text, str):
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            return {"text": text}
    return result


def main() -> None:
    initialize_mcp()
    print("=== SHARK SNIP OPEN SPORTS MCP — NFL WEATHER & PROJECTION PREVIEWS ===\n")
    weather = call_mcp_tool("get_stadium_weather", {})
    print("[1] NFL Team Weather Snapshot (32 teams, shared venues covered):")
    print(json.dumps(weather, indent=2)[:1200])
    print("\n[2] Daily Game Projections Preview (NFL):")
    picks = call_mcp_tool("get_daily_game_projections", {"sport": "nfl"})
    print(json.dumps(picks, indent=2)[:1200])
    print("\nExplore interactive boards & MCP docs: https://sharksnip.com/nfl-weather | https://sharksnip.com/mcp")


if __name__ == "__main__":
    main()
