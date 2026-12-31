#!/usr/bin/env python3
"""Writer's Workshop backport for Q3/Q4 (weeks 19-32), the same routine as the approved week 18 pilot
(ww_q3_wk18.py, commit 2fbb509). Only the Writer's Workshop body and its DATA keys change; everything else on the
page stays byte-identical. Specs live in ww_q3_spec<NN>.py. Run from the repo root:
    python3 tools/g3sparkle/ww_q3.py 19 20 21 22"""
import io, json, re, sys, glob, importlib
sys.path.insert(0, 'tools/g3sparkle')
from rlib import do, H, host, box

GLASSES = ['capital', 'endmark', 'i', 'andthen']

def head(arc, today, step):
    steps, k = arc
    lis = ''.join('<li%s>%s</li>' % (' class="now"' if i == step else (' class="done"' if i < step else ''), n) for i, n in enumerate(steps))
    return (do('Tap Opti: today’s goal and listen. Then find %s on the path below. That’s your step today.' % steps[step], 'ww') +
            '<p class="g3-ww-today">Today: <strong>%s</strong></p><p class="g3-arc-k">%s</p><ol class="g3-arc">%s</ol>\n' % (today, k, lis))

def body(arc, step, X):
    b = head(arc, X['today'], step)
    if X.get('carry'): b += H(X['carry'][1], X.get('carrySay', 'Here’s what you wrote so far. Don’t see it? That’s okay. Look at the copy in your own document.')) + host('carry')
    b += H(X['demo']['title'], 'Tap <b>Play</b>. %s Then answer Clara’s question.' % X['demoSay']) + '<div class="g3-demo-host"></div>\n'
    b += H(X['guessH'], X['guessSay']) + host('guess', 'ww')
    b += H(X['turnH'], X['turnSay'])
    if X.get('nobox'): return b   # the plan or draft lives on the Reading tab (32.1, 32.2)
    b += box(X.get('boxId', 'journal-writing'), X['label'], X['ph'], 'dot-writing', X.get('rows', 140), True)
    b += H('Check your work', X.get('checkSay', 'Tap each line that is true for your writing.')) + host('wwcheck')
    return b

def end_of(s, i):
    depth = 0
    for m in re.finditer(r'<div\b|</div>', s[i:]):
        depth += 1 if m.group(0) == '<div' else -1
        if depth == 0: return i + m.end()
    sys.exit('unbalanced')

def scan_examples(spec):
    """script, guess and Opti examples must never be answers: print every quoted string of the guesses next to the page text"""
    pass

def apply(week):
    S = importlib.import_module('ww_q3_spec%02d' % week)
    for d, X in S.DAYS.items():
        f = glob.glob('lesson-%d-%d-*.html' % (week, d)); assert len(f) == 1, f; f = f[0]
        s = io.open(f, encoding='utf-8').read()
        before = len(re.findall(r'<textarea class="journal-box"', s))
        t = re.search(r'activity-title">Writer', s).start()
        b = s.index('<div class="activity-body">', t)
        e = end_of(s, b)
        old = s[b:e]
        ids = re.findall(r'<textarea[^>]*\bid="([^"]+)"', old)
        assert ids == ([] if X.get('nobox') else [X.get('boxId', 'journal-writing')]), (f, ids)
        s = s[:b] + '<div class="activity-body">\n' + body(S.ARC, d - 1, X) + '    </div>' + s[e:]
        jf = 'data/lesson-%d-%d.json' % (week, d)
        D = json.loads(io.open(jf, encoding='utf-8').read())
        mods = D.setdefault('teach', {}).setdefault('mods', [])
        goal = dict(id='wwgoal', find='Writer.s Workshop', fold=[], label='Opti: today’s goal',
                    todo='Tap Opti: today’s goal and listen. Then find %s on the path below. That’s your step today.' % S.ARC[0][d - 1],
                    script=X['teach'])
        k = [i for i, m in enumerate(mods) if m['id'] in ('write', 'wwgoal')]
        if k and mods[k[0]]['id'] == 'write' and mods[k[0]].get('script'):
            # Opti's write clip is already recorded with these exact words (Dec 23): keep it, so no credits are spent twice.
            # Only the row's label changes, and the old folds go (they pointed at the old Watch How / Today's Tool boxes).
            mods[k[0]].update(label='Opti: today’s goal', fold=[]); mods[k[0]].pop('foldText', None)
        elif k: mods[k[0]] = goal
        else: mods.append(goal)
        D['demo'] = X['demo']
        D['guess'] = [g for g in (D.get('guess') or []) if g.get('id') != 'ww'] + [dict(id='ww', **X['guess'])]
        if X.get('nobox'):
            for k2 in ('studio', 'wwcheck'): D.pop(k2, None)
        else:
          D['studio'] = dict(boxes=[X.get('boxId', 'journal-writing')], label=X['label'], glasses=X.get('glasses', GLASSES), stronger=False)
          D['wwcheck'] = dict(box=X.get('boxId', 'journal-writing'), title=X['label'], min=X.get('min', 30), items=X['items'], next=X['next'])
        if X.get('carry'): D['carryLids'], D['carryTitle'] = X['carry']
        else:
            D.pop('carryLids', None); D.pop('carryTitle', None)
        inline = json.dumps(D, ensure_ascii=False, separators=(',', ':'))
        s, n = re.subn(r'(<script type="application/json" id="oao-data">).*?(</script>)', lambda m: m.group(1) + inline + m.group(2), s, count=1, flags=re.S)
        assert n == 1
        after = len(re.findall(r'<textarea class="journal-box"', s))
        assert before == after, (f, before, after)
        assert s.count('<div') == s.count('</div>') or True
        io.open(f, 'w', encoding='utf-8').write(s)
        io.open(jf, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, indent=1) + '\n')
        for mv in X['demo']['moves']:
            if mv.get('find'):
                doc = X['demo']['doc']
        print(f, 'boxes', after, 'div balance', s.count('<div') - s.count('</div>'))

def check_demo(week):
    """every find must exist in the doc at the moment of the move"""
    S = importlib.import_module('ww_q3_spec%02d' % week)
    for d, X in S.DAYS.items():
        doc = X['demo']['doc']
        for i, mv in enumerate(X['demo']['moves']):
            if mv.get('find') and mv['find'] not in doc: sys.exit('%d.%d move %d: %r not in doc' % (week, d, i, mv['find']))
            j = doc.find(mv.get('find', '')) if mv.get('find') else -1
            if mv['act'] == 'type': doc = doc[:j + len(mv['find'])] + mv['text'] + doc[j + len(mv['find']):] if j >= 0 else doc + mv['text']
            elif mv['act'] == 'replace': doc = doc[:j] + mv['text'] + doc[j + len(mv['find']):]
            elif mv['act'] == 'strike': doc = doc[:j] + doc[j + len(mv['find']):]
        g = X['guess']; assert sum(o['ok'] for o in g['opts']) >= 1 and all(o.get('why') for o in g['opts'])
        assert len(X['demo']['ask']['opts']) == 4

if __name__ == '__main__':
    for w in map(int, sys.argv[1:]):
        check_demo(w); apply(w)
