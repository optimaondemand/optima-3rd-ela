"""Semester Refresh v3 layer change (Dec 16 2026): OAOFrame (from G5 math, for Canvas's tall iframe),
Writer's Studio, Watch Opti demo, Since last time + predictions + review, Pin It Up, Record my reading,
My Word Study Week, Opti the helper, and the tall-frame fix for the refresh strip/bar.
Sources: tools/g3sparkle/oaoframe3.js, v3.js, v3.css. Edits g3-sparkle.js / .css AND g3mod.js / g3.css. Refuses to run twice."""
import io, os, sys
H = os.path.dirname(os.path.abspath(__file__))
def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
JS = rd(os.path.join(H, 'oaoframe3.js')) + '\n' + rd(os.path.join(H, 'v3.js'))
CSS = rd(os.path.join(H, 'v3.css'))
js = rd('g3-sparkle.js')
if 'function buildStudio' in js: sys.exit('already applied')
A = "function buildRefresh() {"
assert js.count(A) == 1
i = js.find(A); i = js.rfind('/* ══', 0, i)
js = js[:i] + JS + '\n' + js[i:]
S = "    ['refresh',     buildRefresh],\n"
assert js.count(S) == 1
js = js.replace(S, S + "    ['studio',      buildStudio],\n    ['demo',        buildDemo],\n    ['predict',     buildPredict],\n    ['pinup',       buildPinup],\n    ['record',      buildRecord],\n    ['wsprog',      buildWsProg],\n    ['since',       buildSince],\n    ['helper',      buildHelper],\n    ['tallframe',   refreshTallFrame],\n")
wr('g3-sparkle.js', js)
wr('g3-sparkle.css', rd('g3-sparkle.css').rstrip('\n') + '\n\n' + CSS)
m = os.path.join(H, 'g3mod.js'); wr(m, rd(m).rstrip('\n') + '\n\n' + JS)
c = os.path.join(H, 'g3.css'); wr(c, rd(c).rstrip('\n') + '\n\n' + CSS)
print('ok')
