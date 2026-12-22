"""Pages with no updateProgress of their own (fluency pages) made the layer's progress hook throw
"Cannot read properties of undefined (reading 'apply')". The hook now does nothing there. Dec 17 2026."""
import io
for P in ('g3-sparkle.js', 'tools/g3sparkle/g3mod.js'):
    s = io.open(P, encoding='utf-8').read()
    o = "  var _orig = window.updateProgress;\n  window.updateProgress = function () {"
    if o not in s: continue
    if 'if (!_orig) return;   /* fluency' in s: raise SystemExit('layer_wk01f: already applied')
    s = s.replace(o, "  var _orig = window.updateProgress;\n  if (!_orig) return;   /* fluency pages have no progress bar */\n  window.updateProgress = function () {", 1)
    io.open(P, 'w', encoding='utf-8').write(s); print('patched', P)
