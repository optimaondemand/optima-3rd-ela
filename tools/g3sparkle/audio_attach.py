#!/usr/bin/env python3
"""After the week's clips are recorded and filed (see audio/manifest-wkNN.json), point each lesson's DATA at every clip
file that exists (demo moves, endings, Clara's question and replies; welcome and teach clips are found by file name
already) and rebuild the pages. Run from the repo root: python3 tools/g3sparkle/audio_attach.py 1"""
import io, json, os, re, sys
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
wk = int(sys.argv[1])
man = json.load(io.open(os.path.join(REPO, 'audio', 'manifest-wk%02d.json' % wk), encoding='utf-8'))
changed = {}
for c in man['clips']:
    if c['kind'] != 'demo' or not os.path.exists(os.path.join(REPO, c['file'])): continue
    lid = c['lesson'].replace('.', '-')
    D = changed.get(lid) or json.load(io.open(os.path.join(REPO, 'data', 'lesson-%s.json' % lid), encoding='utf-8'))
    m = re.match(r'(demo|demos\[(\d+)\])\.(.*)', c['key']); dm = D['demo'] if m.group(1) == 'demo' else D['demos'][int(m.group(2))]
    rest, url = m.group(3), c['file'][len('assets/'):] if False else c['file']
    if rest == 'endClip': dm['endClip'] = url
    elif rest == 'ask.clip': dm['ask']['clip'] = url
    else:
        k = int(re.search(r'\[(\d+)\]', rest).group(1)); tgt = dm['ask'] if rest.startswith('ask.') else dm
        arr = tgt.setdefault('clips', []); arr += [None] * (k + 1 - len(arr)); arr[k] = url
    changed[lid] = D
for lid, D in changed.items():
    io.open(os.path.join(REPO, 'data', 'lesson-%s.json' % lid), 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, indent=1))
    print('pointed DATA at clips:', lid)
print('Now rebuild each changed lesson with tools/g3sparkle/build.sh (it re-injects DATA).')
