"""Semester Refresh 1 layer change (Dec 16 2026): the refresh look (buildRefresh, refresh3.js/.css),
on only for lessons whose DATA has "refresh": 1. Sticky direction strip + sticky step bar (the fit-on-screen fix),
icon chips, calmer cards, bigger type. Edits g3-sparkle.js / .css AND g3mod.js / g3.css. Refuses to run twice."""
import io, os, sys
H = os.path.dirname(os.path.abspath(__file__))
def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
JS, CSS = rd(os.path.join(H, 'refresh3.js')), rd(os.path.join(H, 'refresh3.css'))
js = rd('g3-sparkle.js')
if 'function buildRefresh' in js: sys.exit('already applied')
A = "function buildSeed3() {"
assert js.count(A) == 1
js = js.replace(A, JS + '\n' + A)
S = "    ['seedcarry',   buildSeedCarry],\n"
assert js.count(S) == 1
js = js.replace(S, S + "    ['refresh',     buildRefresh],\n")
wr('g3-sparkle.js', js)
wr('g3-sparkle.css', rd('g3-sparkle.css').rstrip('\n') + '\n\n' + CSS)
m = os.path.join(H, 'g3mod.js'); wr(m, rd(m).rstrip('\n') + '\n\n' + JS)
c = os.path.join(H, 'g3.css'); wr(c, rd(c).rstrip('\n') + '\n\n' + CSS)
print('ok')
