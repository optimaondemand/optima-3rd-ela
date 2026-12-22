#!/usr/bin/env python3
"""Clip list for one refreshed week, for recording later with Claude Code (Bethany: audio is stitched in at the end
of Semester 1). Writes audio/manifest-wk<NN>.json and .md: every clip's file, voice, exact text, characters, and the
DATA key that points the page at it. Run from the repo root: python3 tools/g3sparkle/audio_manifest.py 1

Recording rules (oao-audio-budget skill): eleven_v4, one take (generations_count 1), check clip-log for an exact
same-voice match first, never go over the week's credit line. Then run audio_attach.py, which points DATA at every
file that exists and rebuilds the pages."""
import io, json, os, sys, glob
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
VOICES = json.load(io.open(os.path.join(os.path.dirname(__file__), 'voices.json'), encoding='utf-8'))
wk = int(sys.argv[1])

def clips_for(lid, D):
    w, d = lid.split('-')
    out = []
    def add(kind, key, who, text, path):
        out.append({"lesson": "%s.%s" % (w, d), "kind": kind, "key": key, "voice": who, "voice_id": VOICES[who],
                    "text": text, "chars": len(text), "file": path})
    base = 'assets/audio/guide/opti/g3ela-%s-%s-' % (w, d)
    if D.get('transcripts', {}).get('welcome'): add('welcome', 'transcripts.welcome', 'opti', D['transcripts']['welcome'], base + 'welcome.mp3')
    for m in D.get('teach', {}).get('mods', []):
        add('teach', 'teach.' + m['id'], 'opti', m['script'], base + 'teach-%s.mp3' % m['id'])
    for di, dm in enumerate([D.get('demo')] + D.get('demos', [])):
        if not dm: continue
        tag = dm.get('id', 'ww'); key = 'demo' if di == 0 else 'demos[%d]' % (di - 1)
        dbase = 'assets/audio/guide/demo/g3ela-%s-%s-%s-' % (w, d, tag)
        for i, mv in enumerate(dm['moves']):
            add('demo', '%s.clips[%d]' % (key, i), mv.get('who', 'opti'), mv['say'], dbase + '%d.mp3' % (i + 1))
        if dm.get('end'): add('demo', key + '.endClip', dm.get('endWho', 'opti'), dm['end'], dbase + 'end.mp3')
        a = dm.get('ask')
        if a:
            add('demo', key + '.ask.clip', a.get('who', 'clara'), a['q'], dbase + 'ask.mp3')
            for k, o in enumerate(a['opts']):
                add('demo', key + '.ask.clips[%d]' % k, a.get('who', 'clara'), o['reply'], dbase + 'reply-%d.mp3' % (k + 1))
    return out

rows = []
for f in sorted(glob.glob(os.path.join(REPO, 'data', 'lesson-%d-[1-4].json' % wk))):
    D = json.load(io.open(f, encoding='utf-8'))
    if not D.get('refresh'): continue
    rows += clips_for(os.path.basename(f)[7:-5], D)
os.makedirs(os.path.join(REPO, 'audio'), exist_ok=True)
man = {"week": wk, "model": "eleven_v4", "takes": 1, "voices": VOICES, "clips": rows,
       "total_chars": sum(r['chars'] for r in rows)}
io.open(os.path.join(REPO, 'audio', 'manifest-wk%02d.json' % wk), 'w', encoding='utf-8').write(json.dumps(man, ensure_ascii=False, indent=1))
md = ['# Week %d clip list (Semester Refresh 1)' % wk, '',
      'Not recorded yet. eleven_v4, one take each. Words in [brackets] are ElevenLabs direction tags. After recording, run `python3 tools/g3sparkle/audio_attach.py %d`.' % wk, '',
      '| Lesson | Clip | Voice | Characters | File |', '|---|---|---|---|---|']
for r in rows: md.append('| %s | %s | %s | %d | `%s` |' % (r['lesson'], r['key'], r['voice'], r['chars'], r['file'].split('/')[-1]))
by = {}
for r in rows: by[r['lesson']] = by.get(r['lesson'], 0) + r['chars']
md += ['', '**Characters by lesson:** ' + ', '.join('%s: %d' % kv for kv in sorted(by.items())) + '. **Week total: %d.**' % man['total_chars']]
io.open(os.path.join(REPO, 'audio', 'manifest-wk%02d.md' % wk), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
print('clips', len(rows), 'chars', man['total_chars'], by)
