"""Refresh 1, week 4 layer piece (Dec 21 2026). Patches every copy of the layer source that holds the anchor
(g3-sparkle.js, tools/g3sparkle/g3mod.js, v3.js), the same way layer_wk01*/wk02 do.

1. Before and after against the whole draft. Week 4 is Revise week, and the arc map's 4.4 ends with "their revised
   story + Before and after". The draft lives in four notebook pages (3.1 beginning, 3.2 middle, 3.3 heart, 3.4
   ending), so a single compareLid can't hold it. DATA.studio.compareNb = ["3.1", "3.2", "3.3", "3.4"] joins those
   notebook pages, in that order, as the "before" text. Pages missing on this computer are skipped; if none are
   there, the panel says there's no earlier draft to compare with (the existing message).
The edit applies on its own, so the script can be re-run after layer_all.sh."""
import io, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(ROOT)

OLD = "    if (S.compareLid) cfg.compare = 'oao.g3ela.st.' + S.compareLid + '.' + id;\n"
NEW = OLD + ("    if (S.compareNb) {   /* layer_wk04: the whole draft from notebook pages, in order */\n"
             "      var nb = Sparkle.get('oao.g3ela.nb', []) || [];\n"
             "      cfg.compare = { text: S.compareNb.map(function (lid) { var p = nb.filter(function (x) { return String(x.lid) === String(lid); })[0]; return p && p.text ? p.text : ''; }).filter(Boolean).join('\\n\\n') };\n"
             "    }\n")
for P in ('g3-sparkle.js', 'tools/g3sparkle/g3mod.js', 'tools/g3sparkle/v3.js'):
    if not os.path.exists(P): continue
    s = io.open(P, encoding='utf-8').read()
    if NEW in s: print('layer_wk04: already in', P); continue
    if OLD not in s: print('layer_wk04: no anchor in', P); continue
    assert s.count(OLD) == 1, P
    io.open(P, 'w', encoding='utf-8').write(s.replace(OLD, NEW, 1)); print('layer_wk04: 1 edit in', P)
