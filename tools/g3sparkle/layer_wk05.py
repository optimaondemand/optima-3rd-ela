"""Refresh 1, week 5 layer piece (Dec 21 2026). Patches every copy of the layer source that holds the anchor
(g3-sparkle.js, tools/g3sparkle/g3mod.js, v3.js), the same way layer_wk01*/wk02/wk04 do.

1. DATA.record.key: which recordings a recorder card shows and saves under. Recordings were always kept per week
   ('wk5'), so the fluency recorder and lesson 5.4's "read your published story" recorder would have shown each
   other's recordings as "your first and newest". 5.4 sets key "story-wk5". Without a key, nothing changes.
The edit applies on its own, so the script can be re-run after layer_all.sh."""
import io, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(ROOT)

OLD = "var mr = null, chunks = [], t0 = 0, tick = null, WK = 'wk' + LESSON.week;"
NEW = "var mr = null, chunks = [], t0 = 0, tick = null, WK = R.key || ('wk' + LESSON.week);   /* layer_wk05: R.key keeps a story recorder apart from fluency */"
for P in ('g3-sparkle.js', 'tools/g3sparkle/g3mod.js', 'tools/g3sparkle/v3.js'):
    if not os.path.exists(P): continue
    s = io.open(P, encoding='utf-8').read()
    if NEW in s: print('layer_wk05: already in', P); continue
    if OLD not in s: print('layer_wk05: no anchor in', P); continue
    assert s.count(OLD) == 1, P
    io.open(P, 'w', encoding='utf-8').write(s.replace(OLD, NEW, 1)); print('layer_wk05: 1 edit in', P)
