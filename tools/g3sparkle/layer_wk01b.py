"""Semester Refresh 1 layer change (Dec 16 2026): Mail Stanley, the Flat Stanley themed word game
(WORDGAME.mail, tools/g3sparkle/mail3.js). Edits g3-sparkle.js / .css AND g3mod.js / g3.css.
Run once from the repo root (refuses to run twice)."""
import io, os, sys
H = os.path.dirname(os.path.abspath(__file__))
def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
JS = rd(os.path.join(H, 'mail3.js'))
CSS = ".g3-mail-art { display: flex; align-items: center; justify-content: center; }\n.g3-mail-art svg { filter: drop-shadow(0 3px 6px rgba(14,28,66,.15)); }\n"
def patch(js):
    if 'WORDGAME.mail' in js: sys.exit('already applied')
    A = "WORDGAME.wagon = function (cfg) {"
    assert js.count(A) == 1
    i = js.find(A); i = js.rfind('\nfunction wagonSVG', 0, i) + 1 if js.rfind('\nfunction wagonSVG', 0, i) > 0 else i
    js = js[:i] + JS + '\n' + js[i:]
    B = "cfg.type === 'row' || cfg.type === 'pillars')"
    if B in js: js = js.replace(B, "cfg.type === 'row' || cfg.type === 'pillars' || cfg.type === 'mail')")
    C = "'g3card-wagon': 'wagon', "
    if C in js: js = js.replace(C, C + "'g3card-mail': 'mail', ")
    return js
js = patch(rd('g3-sparkle.js')); assert "cfg.type === 'mail')" in js and "'g3card-mail'" in js
wr('g3-sparkle.js', js)
wr('g3-sparkle.css', rd('g3-sparkle.css').rstrip('\n') + '\n' + CSS)
m = os.path.join(H, 'g3mod.js'); wr(m, patch(rd(m)))
c = os.path.join(H, 'g3.css'); wr(c, rd(c).rstrip('\n') + '\n' + CSS)
print('ok')
