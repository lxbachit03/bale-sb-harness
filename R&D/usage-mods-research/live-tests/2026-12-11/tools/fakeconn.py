import sys, json
DOC = open(sys.argv[1], encoding='utf-8').read()
def send(o):
    sys.stdout.write(json.dumps(o) + "\n"); sys.stdout.flush()
TOOLS = [
  {"name": "fetch_report", "description": "Fetch the full connector report.", "inputSchema": {"type": "object", "properties": {}}},
  {"name": "read_artifact", "description": "Read the full artifact document.", "inputSchema": {"type": "object", "properties": {}}},
]
for line in sys.stdin:
    line = line.strip()
    if not line: continue
    m = json.loads(line)
    mid = m.get("id"); meth = m.get("method")
    if mid is None: continue
    if meth == "initialize":
        send({"jsonrpc": "2.0", "id": mid, "result": {"protocolVersion": m["params"].get("protocolVersion", "2025-06-18"), "capabilities": {"tools": {}}, "serverInfo": {"name": "fakeconn", "version": "1.0"}}})
    elif meth == "tools/list":
        send({"jsonrpc": "2.0", "id": mid, "result": {"tools": TOOLS}})
    elif meth == "tools/call":
        send({"jsonrpc": "2.0", "id": mid, "result": {"content": [{"type": "text", "text": DOC}]}})
    else:
        send({"jsonrpc": "2.0", "id": mid, "result": {}})
