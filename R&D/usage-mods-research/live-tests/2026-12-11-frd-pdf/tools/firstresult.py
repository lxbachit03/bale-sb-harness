import json, sys
for line in open(sys.argv[1], encoding='utf-8', errors='replace'):
    ev = json.loads(line)
    if ev.get('type') == 'user':
        c = ev.get('message', {}).get('content')
        if isinstance(c, list):
            for b in c:
                if b.get('type') == 'tool_result':
                    body = b.get('content')
                    txt = ''.join(x.get('text','') for x in body) if isinstance(body, list) else str(body)
                    print(txt.encode('ascii', 'backslashreplace').decode()[:int(sys.argv[2]) if len(sys.argv) > 2 else 8000]); sys.exit()
