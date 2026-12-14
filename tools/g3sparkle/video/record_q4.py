#!/usr/bin/env python3
"""Batch-record G3 ELA Q4 (weeks 25-32) teach clips with ElevenLabs.

  python record_q4.py --dry-run [--week 25]     list every clip, what is sent, chars, weekly totals (no network, no key)
  python record_q4.py --clip g3ela-25-1-teach-morph     record ONE clip
  python record_q4.py --week 25                  record a week (skips clips whose mp3 already exists)

Rules: key only from ELEVENLABS_API_KEY (never printed); one API call per clip, never retried;
a clip whose mp3 already exists is skipped; a script ending word-for-word with a saved
g3ela-how-*.mp3 clip sends ONLY the opening and is joined with that clip via ffmpeg.
"""
import os, re, sys, json, argparse, subprocess, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
OUT = os.path.join(ROOT, 'assets', 'audio', 'guide', 'opti')
import glob
for _d in glob.glob(os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Microsoft', 'WinGet', 'Packages', 'Gyan.FFmpeg*', 'ffmpeg-*', 'bin')):
    os.environ['PATH'] = _d + os.pathsep + os.environ.get('PATH', '')   # ffmpeg without a shell restart
VOICE = 'LRkukhGJZOFsyrZCwQaZ'
MODEL = 'eleven_v4'
WEEKS = range(25, 33)

def tokens(t):
    t = re.sub(r'\[[^\]]*\]', ' ', t).replace('’', "'")
    return [(m.start(), re.sub(r"[^a-z0-9']", '', m.group().lower())) for m in re.finditer(r'\S+', t)], t

def how_clips():
    log = json.load(open(os.path.join(ROOT, 'clip-log.json'), encoding='utf8'))
    out = []
    for r in log:
        if r.get('voice') == 'opti' and os.path.basename(r['file']).startswith('g3ela-how-'):
            out.append((os.path.splitext(os.path.basename(r['file']))[0], r['text']))
    return out

def split_script(script, hows):
    """-> (head_to_send, how_name or None). Longest how clip that the script ends with."""
    best = None
    for name, htext in hows:
        ht = [w for _, w in tokens(htext)[0] if w]
        if len(ht) < 5: continue
        toks, clean = tokens(script)
        words = [(p, w) for p, w in toks if w]
        if len(words) <= len(ht) or [w for _, w in words[-len(ht):]] != ht: continue
        # cut position in the ORIGINAL script string: tokens() blanked tags with a space, same offsets only if lengths match
        start_clean = words[-len(ht)][0]
        head = clean[:start_clean].rstrip()
        # recover original text (keep leading audio tag): re-map by dropping the same tail from the original
        cut = len(script)
        for _ in range(len(ht)):
            cut = script.rstrip()[:cut].rstrip().rfind(' ') if False else cut
        orig_words = list(re.finditer(r'\S+', script))
        # orig word index of first how word: count real (non-tag-only) tokens
        real = [m for m in orig_words if re.sub(r"[^a-z0-9']", '', re.sub(r'\[[^\]]*\]', '', m.group().lower().replace('’', "'")))]
        first = real[-len(ht)]
        head = script[:first.start()].rstrip()
        if best is None or len(ht) > best[2]: best = (head, name, len(ht))
    return (best[0], best[1]) if best else (script, None)

def plan(weeks):
    hows = how_clips(); rows = []
    for w in weeks:
        scripts = json.load(open(os.path.join(HERE, 'scripts_wk%d.json' % w), encoding='utf8'))
        for clip, script in scripts.items():
            head, how = split_script(script, hows)
            exists = os.path.exists(os.path.join(OUT, clip + '.mp3'))
            rows.append(dict(week=w, clip=clip, send=head, how=how, chars=len(head), full=len(script), exists=exists))
    return rows

def dry_run(rows):
    for w in sorted({r['week'] for r in rows}):
        wr = [r for r in rows if r['week'] == w]
        print('=== WEEK %d ===' % w)
        for r in wr:
            tag = 'EXISTS-skip' if r['exists'] else ('send opening + join %s' % r['how'] if r['how'] else 'send whole script')
            paid = 0 if r['exists'] else r['chars']
            print('%-26s %4d chars (full %d)  %s' % (r['clip'], paid, r['full'], tag))
            print('    SEND: ' + r['send'])
        tot = sum(r['chars'] for r in wr if not r['exists'])
        print('--- week %d total: %d chars across %d clips (saved by joins: %d)\n' % (
            w, tot, sum(1 for r in wr if not r['exists']), sum(r['full'] - r['chars'] for r in wr if not r['exists'])))
    print('GRAND TOTAL: %d chars' % sum(r['chars'] for r in rows if not r['exists']))

def record(r):
    path = os.path.join(OUT, r['clip'] + '.mp3')
    if os.path.exists(path):
        print('skip (exists):', r['clip']); return 0
    paid = 0
    key = os.environ.get('ELEVENLABS_API_KEY')
    if not key: sys.exit('ELEVENLABS_API_KEY is not set')
    req = urllib.request.Request('https://api.elevenlabs.io/v1/text-to-speech/%s?output_format=mp3_44100_128' % VOICE,
        data=json.dumps({'text': r['send'], 'model_id': MODEL}).encode(),
        headers={'xi-api-key': key, 'Content-Type': 'application/json', 'Accept': 'audio/mpeg'})
    head = path + '.head.mp3'
    if r['how'] and os.path.exists(head):
        print('reusing saved opening (already paid):', r['clip'])
        audio = None
    else:
        try:
            audio = urllib.request.urlopen(req, timeout=180).read()   # ONE call, no retry
        except urllib.error.HTTPError as e:
            sys.exit('API error %s for %s (not retried): %s' % (e.code, r['clip'], e.read()[:200]))
        paid = r['chars']
    if r['how']:
        if audio is not None: open(head, 'wb').write(audio)
        how = os.path.join(OUT, r['how'] + '.mp3')
        subprocess.run(['ffmpeg', '-y', '-i', head, '-f', 'lavfi', '-t', '0.25', '-i', 'anullsrc=r=44100:cl=mono', '-i', how,
            '-filter_complex', '[0:a]aresample=44100,aformat=channel_layouts=mono[a];[2:a]aresample=44100,aformat=channel_layouts=mono[c];[a][1:a][c]concat=n=3:v=0:a=1',
            '-c:a', 'libmp3lame', '-b:a', '128k', path], check=True, capture_output=True)
        os.remove(head)
    else:
        open(path, 'wb').write(audio)
    print('recorded %s (%d chars)' % (r['clip'], r['chars']))
    return paid

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true'); ap.add_argument('--week', type=int); ap.add_argument('--clip')
    a = ap.parse_args()
    rows = plan([a.week] if a.week else WEEKS)
    if a.clip: rows = [r for r in rows if r['clip'] == a.clip]
    if a.dry_run: dry_run(rows); sys.exit()
    if not (a.week or a.clip): sys.exit('give --week N or --clip NAME (or --dry-run)')
    print('credits (chars) used:', sum(record(r) for r in rows))
