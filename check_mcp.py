"""Check that this machine reaches SpecStream's MCP server, the way Claude Code, Cursor or Codex will. Free: no tool runs.

    python check_mcp.py                          no key: the server answers 401 and names its OAuth sign-in
    SPECSTREAM_API_KEY=... python check_mcp.py   with a key: initialize, then count the tools your key gets

Standard library only, Python 3.9 or newer.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

MCP = os.environ.get("SPECSTREAM_MCP_URL", "https://api.specstream.ai/mcp")


def post(message: dict, key: str = "", session: str = "") -> tuple[int, dict, dict]:
    headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
               "MCP-Protocol-Version": "2025-06-18", "User-Agent": "headless-gtm-skill-check/1.0"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    if session:
        headers["Mcp-Session-Id"] = session
    request = urllib.request.Request(MCP, data=json.dumps(message).encode(), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=60) as reply:
            raw, kind, status, got = reply.read().decode(), reply.headers.get("Content-Type", ""), reply.status, dict(reply.headers)
    except urllib.error.HTTPError as error:
        return error.code, dict(error.headers), {}
    if "text/event-stream" in kind:
        raw = next((line[5:] for line in raw.splitlines() if line.startswith("data:") and line[5:].strip()), "{}")
    return status, got, json.loads(raw or "{}")


def main() -> int:
    key = os.environ.get("SPECSTREAM_API_KEY", "")
    hello = {"jsonrpc": "2.0", "id": 1, "method": "initialize",
             "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "check", "version": "1"}}}
    status, headers, body = post(hello, key)
    if not key:
        sign_in = next((v for k, v in headers.items() if k.lower() == "www-authenticate"), "")
        print(f"{MCP} answered {status}; sign in with OAuth from your client ({sign_in or 'no WWW-Authenticate header'})")
        return 0 if status == 401 and "resource_metadata" in sign_in else 1
    if status != 200:
        print(f"{MCP} answered {status}: check the key")
        return 1
    session = next((v for k, v in headers.items() if k.lower() == "mcp-session-id"), "")
    post({"jsonrpc": "2.0", "method": "notifications/initialized"}, key, session)
    _, _, listed = post({"jsonrpc": "2.0", "id": 2, "method": "tools/list"}, key, session)
    tools = [t["name"] for t in listed.get("result", {}).get("tools", [])]
    print(f"connected as {body.get('result', {}).get('serverInfo', {}).get('name', 'specstream')}; {len(tools)} tools, "
          f"including {', '.join(t for t in ('find_ready_list', 'search_web', 'read_pages', 'compile') if t in tools)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
