#!/usr/bin/env python3
"""After the week's clips are recorded and filed (see audio/manifest-wkNN.json), point each lesson's DATA at every clip
file that exists (demo moves, endings, Clara's question and replies; welcome and teach clips are found by file name
already), then update the DATA block inside each finished page in place, so no rebuild is needed (Dec 18 2026: the
pristine copies build.sh starts from live only in the cloud workspace). Run from the repo root:
python3 tools/g3sparkle/audio_attach.py 1"""
import io, json, os, re, sys, glob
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
def embed(lid, D):
    """swap the page's <script id="oao-data"> for this DATA, written the way tools/inject.py writes it"""
    pages = [f for f in glob.glob(os.path.join(REPO, 'lesson-%s-*.html' % lid))]
    assert len(pages) == 1, 'expected one page for %s, found %s' % (lid, pages)
    s = io.open(pages[0], encoding='utf-8').read()
    m = re.search(r'(<script type="application/json" id="oao-data">\n)(.*?)(\n</script>)', s, re.S)
    assert m, 'no DATA block in ' + pages[0]
    s = s[:m.start(2)] + json.dumps(D, ensure_ascii=False, indent=1) + s[m.end(2):]
    io.open(pages[0], 'w', encoding='utf-8').write(s)
    return os.path.basename(pages[0])
for lid, D in changed.items():
    io.open(os.path.join(REPO, 'data', 'lesson-%s.json' % lid), 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, indent=1))
    print('pointed DATA at clips:', lid, '->', embed(lid, D))
missing = [c['file'] for c in man['clips'] if not os.path.exists(os.path.join(REPO, c['file']))]
print('%d of %d clips are on disk.%s' % (len(man['clips']) - len(missing), len(man['clips']), (' Missing:\n  ' + '\n  '.join(missing)) if missing else ''))
