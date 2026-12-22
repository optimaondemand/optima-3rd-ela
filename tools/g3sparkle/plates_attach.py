#!/usr/bin/env python3
"""Put each lesson's plate (tools/g3sparkle/plates_s1.py) into its DATA and into the DATA block of the finished page, in
place, the same way audio_attach.py does (no rebuild, so recorded audio already attached stays put). Run from the repo
root: python3 tools/g3sparkle/plates_attach.py 2 3 4 5 6"""
import io, json, os, re, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plates_s1 import PLATES
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
for wk in sys.argv[1:]:
    for lid in sorted(k for k in PLATES if k.split('-')[0] == wk):
        P = PLATES[lid]
        assert os.path.exists(os.path.join(REPO, 'assets', P['src'])), 'missing picture ' + P['src']
        dp = os.path.join(REPO, 'data', 'lesson-%s.json' % lid)
        D = json.load(io.open(dp, encoding='utf-8')); D['plate'] = P
        io.open(dp, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, indent=1))
        pages = glob.glob(os.path.join(REPO, 'lesson-%s-*.html' % lid)); assert len(pages) == 1, pages
        s = io.open(pages[0], encoding='utf-8').read()
        m = re.search(r'(<script type="application/json" id="oao-data">\n)(.*?)(\n</script>)', s, re.S); assert m, pages[0]
        old = json.loads(m.group(2)); old['plate'] = P
        s = s[:m.start(2)] + json.dumps(old, ensure_ascii=False, indent=1) + s[m.end(2):]
        io.open(pages[0], 'w', encoding='utf-8').write(s)
        print('plate', lid, '->', os.path.basename(pages[0]), P['src'])
