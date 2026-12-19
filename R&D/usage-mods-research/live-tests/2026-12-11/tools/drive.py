import sys, json, time, re, os, threading
from winpty import PtyProcess
import pyte
cfg = json.load(open(sys.argv[1], encoding='utf-8'))
out = cfg['out']; os.makedirs(out, exist_ok=True)
log = open(os.path.join(out, 'steps.log'), 'w', encoding='utf-8')
def L(s): log.write(s + '\n'); log.flush()
COLS, ROWS = 150, 50
screen = pyte.Screen(COLS, ROWS); stream = pyte.Stream(screen)
lock = threading.Lock()
raw = open(os.path.join(out, 'raw.txt'), 'w', encoding='utf-8')
L('spawning: ' + repr(cfg['cmd']))
p = PtyProcess.spawn(cfg['cmd'], cwd=cfg['cwd'], dimensions=(ROWS, COLS))
L('spawned pid %s' % p.pid)
def reader():
    while True:
        try:
            d = p.read(65536)
        except Exception as e:
            L('reader stop: %r' % e); return
        if d:
            with lock:
                raw.write(d); raw.flush(); stream.feed(d)
threading.Thread(target=reader, daemon=True).start()
def text():
    with lock:
        return '\n'.join(l.rstrip() for l in screen.display)
def snap(name):
    open(os.path.join(out, name + '.txt'), 'w', encoding='utf-8').write(text())
deadline = time.time() + cfg.get('maxSecs', 300)
for st in cfg['steps']:
    if time.time() > deadline: L('deadline'); break
    t0 = time.time()
    if 'wait' in st:
        rx = re.compile(st['wait'], re.S); ok = False
        while time.time() - t0 < st.get('timeout', 60) and time.time() < deadline:
            time.sleep(0.5)
            if rx.search(text()): ok = True; break
            if not p.isalive(): L('process exited'); break
        L(f"wait {st['wait']!r}: {'ok' if ok else 'TIMEOUT'} {time.time()-t0:.1f}s")
        if not ok and st.get('snapOnFail'): snap('fail-' + str(int(t0)))
    elif 'send' in st:
        p.write(st['send']); L(f"send {st['send']!r}"); time.sleep(0.4)
    elif 'sleep' in st:
        time.sleep(st['sleep'])
    elif 'snap' in st:
        time.sleep(0.3); snap(st['snap']); L(f"snap {st['snap']}")
time.sleep(1); snap('final')
try:
    p.terminate(force=True)
except Exception as e:
    L('terminate: %r' % e)
L('done')
os._exit(0)
