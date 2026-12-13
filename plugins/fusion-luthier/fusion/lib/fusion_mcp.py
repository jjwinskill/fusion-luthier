"""Talk to Fusion's local MCP server (Preferences > General > API > Fusion MCP Server; http://127.0.0.1:27182/mcp)
straight from a shell, for sessions where it isn't connected as a Claude connector (12 Dec).

  python fusion_mcp.py read '{"queryType": "document", "operation": "open"}'
  python fusion_mcp.py shot top out.png            # screenshot of the graphics view (direction: current/top/front/iso-top-right...)
  python fusion_mcp.py script my_script.py [--readonly]   # run a Fusion API Python script (def run(_context: str): ...)
  python fusion_mcp.py undo
Fusion's API works in centimetres."""
import base64, json, sys, urllib.request

URL = "http://127.0.0.1:27182/mcp"
HDR = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}


def _post(body, sid=None, timeout=300):
    h = dict(HDR)
    if sid:
        h["MCP-Session-Id"] = sid
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers=h, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read().decode() if r.length != 0 else ""
        sid = r.headers.get("MCP-Session-Id") or sid
    if raw.startswith("event:") or raw.startswith("data:"):
        raw = "\n".join(l[5:].strip() for l in raw.splitlines() if l.startswith("data:"))
    return (json.loads(raw) if raw.strip() else None), sid


def session():
    _, sid = _post({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                    "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "offset-fly", "version": "1"}}})
    _post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)
    return sid


def call(tool, args, sid=None, timeout=600):
    sid = sid or session()
    res, _ = _post({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": tool, "arguments": args}}, sid, timeout)
    if res is None:
        return None
    if "error" in res:
        raise RuntimeError(res["error"])
    return res["result"]


def text_of(result):
    out = []
    for c in result.get("content", []):
        if c.get("type") == "text":
            out.append(c["text"])
    return "\n".join(out)


def screenshot(direction="current", path="shot.png", width=1600, height=1000):
    r = call("fusion_mcp_read", {"queryType": "screenshot", "direction": direction, "width": width, "height": height,
                                 "transparentBackground": False})
    for c in r.get("content", []):
        if c.get("type") == "image":
            open(path, "wb").write(base64.b64decode(c["data"])); return path
        if c.get("type") == "text":
            try:
                j = json.loads(c["text"])
                if "base64Data" in j:
                    open(path, "wb").write(base64.b64decode(j["base64Data"])); return path
            except Exception:
                pass
    raise RuntimeError("no image in reply: " + json.dumps(r)[:500])


def run_script(src, read_only=False):
    obj = {"script": src, "language": "python"}
    if read_only:
        obj["readOnly"] = True
    return text_of(call("fusion_mcp_execute", {"featureType": "script", "object": obj}))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "read":
        print(text_of(call("fusion_mcp_read", json.loads(sys.argv[2]))))
    elif cmd == "shot":
        print(screenshot(sys.argv[2], sys.argv[3]))
    elif cmd == "script":
        print(run_script(open(sys.argv[2]).read(), "--readonly" in sys.argv))
    elif cmd == "undo":
        print(text_of(call("fusion_mcp_update", {"featureType": "undo"})))
