#!/usr/bin/env python3
"""Writer's Workshop demo audio for the Q3/Q4 backport (weeks 18-32). Bethany approved the credits Dec 23 2026.

  python tools/g3sparkle/ww_audio_q3.py manifest 18 19 ... 32
      writes audio/manifest-ww-wkNN.json (+ .md) in the same format record_refresh.py reads
  python tools/g3sparkle/record_refresh.py --prefix manifest-ww-wk 18 19 ... 32 --dry-run
  python tools/g3sparkle/record_refresh.py --prefix manifest-ww-wk 18 19 ... 32
      records each clip once (eleven_v4, one take, never retried; clip-log reuse when voice + text match)
  python tools/g3sparkle/ww_audio_q3.py attach 18 19 ... 32
      points each lesson's DATA (data/lesson-W-D.json AND the page's inline oao-data) at every demo clip on disk

Only demo clips are listed: Opti's goal row keeps each lesson's recorded teach-write clip (found by file name).
The Q3/Q4 pages keep their inline DATA on one line, so attach writes it back the same way (audio_attach.py expects
the Semester 1 layout)."""
import io, json, os, re, sys, glob
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
VOICES = json.load(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'voices.json'), encoding='utf-8'))

def clips(w, d, D):
    dm = D['demo']; base = 'assets/audio/guide/demo/g3ela-%d-%d-ww-' % (w, d); out = []
    def add(key, who, text, f):
        out.append(dict(lesson='%d.%d' % (w, d), kind='demo', key=key, voice=who, voice_id=VOICES[who], text=text, chars=len(text), file=base + f))
    for i, mv in enumerate(dm['moves']): add('demo.clips[%d]' % i, mv.get('who', 'opti'), mv['say'], '%d.mp3' % (i + 1))
    add('demo.endClip', dm.get('endWho', 'opti'), dm['end'], 'end.mp3')
    a = dm['ask']; add('demo.ask.clip', a.get('who', 'clara'), a['q'], 'ask.mp3')
    for k, o in enumerate(a['opts']): add('demo.ask.clips[%d]' % k, a.get('who', 'clara'), o['reply'], 'reply-%d.mp3' % (k + 1))
    return out

def manifest(weeks):
    for w in weeks:
        rows = []
        for d in range(1, 5):
            rows += clips(w, d, json.load(io.open(os.path.join(REPO, 'data', 'lesson-%d-%d.json' % (w, d)), encoding='utf-8')))
        man = dict(week=w, model='eleven_v4', takes=1, voices={k: v for k, v in VOICES.items() if not k.startswith('_')}, clips=rows,
                   total_chars=sum(r['chars'] for r in rows))
        io.open(os.path.join(REPO, 'audio', 'manifest-ww-wk%02d.json' % w), 'w', encoding='utf-8').write(json.dumps(man, ensure_ascii=False, indent=1))
        md = ['# Week %d Writer’s Workshop demo clips' % w, '', '| Lesson | Clip | Voice | Characters | File |', '|---|---|---|---|---|']
        md += ['| %s | %s | %s | %d | `%s` |' % (r['lesson'], r['key'], r['voice'], r['chars'], r['file'].split('/')[-1]) for r in rows]
        md += ['', '**Week total: %d characters, %d clips.**' % (man['total_chars'], len(rows))]
        io.open(os.path.join(REPO, 'audio', 'manifest-ww-wk%02d.md' % w), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
        print('week %d: %d clips, %d chars' % (w, len(rows), man['total_chars']))

def attach(weeks):
    for w in weeks:
        man = json.load(io.open(os.path.join(REPO, 'audio', 'manifest-ww-wk%02d.json' % w), encoding='utf-8'))
        for d in range(1, 5):
            jf = os.path.join(REPO, 'data', 'lesson-%d-%d.json' % (w, d)); D = json.load(io.open(jf, encoding='utf-8'))
            dm = D['demo']; n = 0
            for c in man['clips']:
                if c['lesson'] != '%d.%d' % (w, d) or not os.path.exists(os.path.join(REPO, c['file'])): continue
                rest = c['key'][len('demo.'):]; n += 1
                if rest == 'endClip': dm['endClip'] = c['file']
                elif rest == 'ask.clip': dm['ask']['clip'] = c['file']
                else:
                    k = int(re.search(r'\[(\d+)\]', rest).group(1)); tgt = dm['ask'] if rest.startswith('ask.') else dm
                    arr = tgt.setdefault('clips', []); arr += [None] * (k + 1 - len(arr)); arr[k] = c['file']
            if not n: continue
            io.open(jf, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, indent=1) + '\n')
            pages = glob.glob(os.path.join(REPO, 'lesson-%d-%d-*.html' % (w, d))); assert len(pages) == 1, pages
            s = io.open(pages[0], encoding='utf-8').read()
            inline = json.dumps(D, ensure_ascii=False, separators=(',', ':'))
            s, k = re.subn(r'(<script type="application/json" id="oao-data">).*?(</script>)', lambda m: m.group(1) + inline + m.group(2), s, count=1, flags=re.S)
            assert k == 1, pages[0]
            io.open(pages[0], 'w', encoding='utf-8').write(s)
            print('%d.%d: %d clips attached -> %s' % (w, d, n, os.path.basename(pages[0])))
        missing = [c['file'] for c in man['clips'] if not os.path.exists(os.path.join(REPO, c['file']))]
        print('week %d: %d of %d clips on disk' % (w, len(man['clips']) - len(missing), len(man['clips'])))

if __name__ == '__main__':
    cmd, weeks = sys.argv[1], [int(x) for x in sys.argv[2:]]
    {'manifest': manifest, 'attach': attach}[cmd](weeks)
