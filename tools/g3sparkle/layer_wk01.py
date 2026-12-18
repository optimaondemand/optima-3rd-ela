"""Semester Refresh 1 layer change (Dec 16 2026): the Seed Ideas tool for Writer's Workshop
(buildSeed3) and the starred moment carried into later personal-narrative lessons
(buildSeedCarry). Source: tools/g3sparkle/seed3.js + seed3.css.
Edits g3-sparkle.js / g3-sparkle.css AND tools/g3sparkle/g3mod.js / g3.css.
Run once from the repo root: python tools/g3sparkle/layer_wk01.py  (refuses to run twice)"""
import io, os, sys
H = os.path.dirname(os.path.abspath(__file__))
def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
JS, CSS = rd(os.path.join(H, 'seed3.js')), rd(os.path.join(H, 'seed3.css'))
js = rd('g3-sparkle.js')
if 'function buildSeed3' in js: sys.exit('already applied')
A = "/* ══════════════════════════════════════════════════════════════\n   COURAGE WATCH, 3rd-grade size"
assert js.count(A) == 1, js.count(A)
js = js.replace(A, JS + '\n' + A)
S = "    ['virtue',      buildVirtue3],\n"
assert js.count(S) == 1
js = js.replace(S, S + "    ['seed',        buildSeed3],\n    ['seedcarry',   buildSeedCarry],\n")
T = "var G3_TAP_BTN = 'button.dol-check-btn, "
assert js.count(T) == 1
js = js.replace(T, "var G3_TAP_BTN = 'button.g3-seed-star, button.dol-check-btn, ")
wr('g3-sparkle.js', js)
wr('g3-sparkle.css', rd('g3-sparkle.css').rstrip('\n') + '\n\n' + CSS)
m = os.path.join(H, 'g3mod.js'); g = rd(m); assert g.count(T) == 1; wr(m, g.replace(T, "var G3_TAP_BTN = 'button.g3-seed-star, button.dol-check-btn, ").rstrip('\n') + '\n\n' + JS)
c = os.path.join(H, 'g3.css'); wr(c, rd(c).rstrip('\n') + '\n\n' + CSS)
print('ok')
