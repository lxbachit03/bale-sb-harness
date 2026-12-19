"""Count jev-hook consults a session would need: distinct action groups per User turn (lower bound)."""
import glob, json, os, statistics, sys

P = r'C:\Users\BALE\.claude\projects\D--repos-base-harness-repo'
G = {'Read': 'file', 'Write': 'file', 'Edit': 'file', 'Grep': 'file', 'Glob': 'file', 'NotebookEdit': 'file',
     'Bash': 'shell', 'PowerShell': 'shell', 'WebSearch': 'web', 'WebFetch': 'web',
     'Agent': 'coord', 'Task': 'coord', 'SendMessage': 'coord'}


def group(name):
    if name in G:
        return G[name]
    if 'start_session' in name or 'send_message' in name:
        return 'coord'
    return 'other'


files = sorted(glob.glob(os.path.join(P, '*.jsonl')), key=os.path.getmtime)[-30:]
per_session = []
for f in files:
    turns, cur, tools = [], None, 0
    for line in open(f, encoding='utf-8', errors='replace'):
        try:
            e = json.loads(line)
        except Exception:
            continue
        if e.get('isSidechain'):
            continue
        m = e.get('message') or {}
        c = m.get('content')
        if e.get('type') == 'user' and m.get('role') == 'user':
            is_result = isinstance(c, list) and any(isinstance(x, dict) and x.get('type') == 'tool_result' for x in c)
            if not is_result and not e.get('isMeta'):
                if cur is not None:
                    turns.append(cur)
                cur = set()
        elif e.get('type') == 'assistant' and isinstance(c, list) and cur is not None:
            for x in c:
                if isinstance(x, dict) and x.get('type') == 'tool_use':
                    cur.add(group(x.get('name', ''))); tools += 1
    if cur is not None:
        turns.append(cur)
    if not turns:
        continue
    per_session.append({'file': os.path.basename(f)[:8], 'turns': len(turns), 'tool_calls': tools,
                        'consults': sum(len(t) for t in turns),
                        'consults_no_other': sum(len(t - {'other'}) for t in turns)})
for s in per_session:
    print(s)
cs = [s['consults'] for s in per_session]
cn = [s['consults_no_other'] for s in per_session]
print('sessions', len(per_session), '| consults/session median', statistics.median(cs), 'mean', round(statistics.mean(cs), 1), 'max', max(cs),
      '| without "other" median', statistics.median(cn), 'mean', round(statistics.mean(cn), 1))
