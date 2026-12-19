"""Simulate jev-hook context cost on real transcripts: each consult adds H tokens that every later API call re-reads."""
import glob, json, os, statistics, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count_groups import group, P
H = 2336
rows = []
for f in sorted(glob.glob(os.path.join(P, '*.jsonl')), key=os.path.getmtime)[-30:]:
    seen_msg, calls, base_in, consult_at, groups_turn = set(), 0, 0, [], None
    for line in open(f, encoding='utf-8', errors='replace'):
        try: e = json.loads(line)
        except Exception: continue
        if e.get('isSidechain'): continue
        m = e.get('message') or {}; c = m.get('content')
        if e.get('type') == 'user' and m.get('role') == 'user':
            if not (isinstance(c, list) and any(isinstance(x, dict) and x.get('type') == 'tool_result' for x in c)) and not e.get('isMeta'):
                groups_turn = set()
        elif e.get('type') == 'assistant':
            mid = m.get('id')
            if mid and mid not in seen_msg:
                seen_msg.add(mid); calls += 1
                u = m.get('usage') or {}
                base_in += u.get('input_tokens', 0) + u.get('cache_creation_input_tokens', 0) + u.get('cache_read_input_tokens', 0)
            if isinstance(c, list) and groups_turn is not None:
                for x in c:
                    if isinstance(x, dict) and x.get('type') == 'tool_use':
                        g = group(x.get('name', ''))
                        if g not in groups_turn:
                            groups_turn.add(g); consult_at.append(calls)
    if not calls or not base_in: continue
    added = sum(H * (calls - k + 1) for k in consult_at)
    rows.append((os.path.basename(f)[:8], calls, len(consult_at), base_in, added, added / base_in))
for r in rows: print(f"{r[0]} calls={r[1]:4} consults={r[2]:4} base_in={r[3]:>11,} added={r[4]:>11,} +{r[5]*100:5.1f}%")
p = [r[5] * 100 for r in rows]
print('sessions', len(rows), '| input-token increase median +%.1f%% mean +%.1f%% min +%.1f%% max +%.1f%%' % (statistics.median(p), statistics.mean(p), min(p), max(p)))
print('context held by consults at session end: median', statistics.median([r[2] * H for r in rows]), 'max', max(r[2] * H for r in rows))
