#!/usr/bin/env python3
"""Refresh layer fix, Dec 22 2026 (Bethany): in Writer's Workshop's talk, Opti's and Clara's round faces were cut off on
the left, and the word "Done" after the last part looked like a button but wasn't one.
  1. .g3-demo-chat scrolls (overflow-y: auto), so anything outside its box is clipped. The faces have a 2-3px ring
     (box-shadow) and the chat had no left padding, so the ring and the face's left edge were cut. It now has room on
     every side.
  2. The step label shows nothing after the last part. The Play button already reads "↺ Again", and Clara's question
     appears, so the end is clear without a word that looks tappable.
  3. (Bethany, Dec 22) The Start here video starts collapsed everywhere. It is a <details> drawer that opens only when
     tapped, but some viewers (the chat file preview, some embedded browsers) showed the video anyway. A closed drawer now
     hides the video with CSS too, so it can't show until the student taps Start here.
Safe to run more than once: each edit applies only where the old text is still there. Patches the files that carry the
layer: g3-sparkle.js/.css (what pages load) and the sources tools/g3sparkle/v3.js, g3mod.js, v3.css, g3.css.
Run from the repo root."""
import io, os

CSS_OLD = '.g3-demo-chat { display: grid; gap: 10px; max-height: 420px; overflow-y: auto; padding: 2px 4px 2px 0; }'
CSS_NEW = '.g3-demo-chat { display: grid; gap: 10px; max-height: 420px; overflow-y: auto; padding: 5px 6px 5px 5px; }'
JS_OLD = "stepL.textContent = n < 0 ? '' : n >= N ? 'Done' : 'Part ' + (n + 1) + ' of ' + N;"
JS_NEW = "stepL.textContent = n < 0 || n >= N ? '' : 'Part ' + (n + 1) + ' of ' + N;"

def patch(path, old, new):
    if not os.path.exists(path): return 'missing'
    s = io.open(path, encoding='utf-8').read()
    if new in s and old not in s: return 'already'
    n = s.count(old)
    assert n >= 1, (path, 'old text not found')
    io.open(path, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
    return 'patched x%d' % n

for p in ('g3-sparkle.css', 'tools/g3sparkle/v3.css', 'tools/g3sparkle/g3.css'):
    print(p, patch(p, CSS_OLD, CSS_NEW))
for p in ('g3-sparkle.js', 'tools/g3sparkle/v3.js', 'tools/g3sparkle/g3mod.js'):
    print(p, patch(p, JS_OLD, JS_NEW))

ST_OLD = '.g3-start[open] .g3-start-chev { transform:rotate(180deg); }'
ST_NEW = ST_OLD + '\n.g3-start:not([open]) > .g3-howto { display:none !important; }'
for p in ('g3-sparkle.css', 'tools/g3sparkle/g3.css'):
    s = io.open(p, encoding='utf-8').read() if os.path.exists(p) else ''
    if not s: print(p, 'missing'); continue
    if ST_NEW in s: print(p, 'already'); continue
    assert s.count(ST_OLD) == 1, (p, 'start-here anchor')
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(ST_OLD, ST_NEW)); print(p, 'start here patched')
