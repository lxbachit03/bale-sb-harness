import json, sys
out = []
for path in sys.argv[1:]:
    tools, results, final = [], [], {}
    for line in open(path, encoding='utf-8', errors='replace'):
        try: ev = json.loads(line)
        except Exception: continue
        t = ev.get('type')
        if t == 'assistant':
            for c in ev.get('message', {}).get('content', []):
                if c.get('type') == 'tool_use':
                    tools.append({'name': c['name'], 'input': {k: (v if len(str(v)) < 120 else str(v)[:120]) for k, v in c['input'].items()}})
        elif t == 'user':
            for c in ev.get('message', {}).get('content', []) if isinstance(ev.get('message', {}).get('content'), list) else []:
                if c.get('type') == 'tool_result':
                    body = c.get('content')
                    if isinstance(body, list):
                        txt = ''.join(b.get('text', '') for b in body if isinstance(b, dict) and b.get('type') == 'text')
                        kinds = [b.get('type') for b in body if isinstance(b, dict)]
                    else:
                        txt, kinds = str(body), ['text']
                    results.append({'chars': len(txt), 'kinds': sorted(set(kinds)), 'head': txt[:90].replace('\n', ' ')})
        elif t == 'result':
            final = {'cost': ev.get('total_cost_usd'), 'turns': ev.get('num_turns'), 'ms': ev.get('duration_ms'), 'is_error': ev.get('is_error'), 'subtype': ev.get('subtype'), 'answer': ev.get('result')}
    out.append({'run': path.split('/')[-1], 'tools': tools, 'results': results, **final})
print(json.dumps(out, ensure_ascii=True, indent=1))
