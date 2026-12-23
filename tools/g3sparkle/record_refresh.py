#!/usr/bin/env python3
"""Record the G3 ELA Semester Refresh audio listed in audio/manifest-wkNN.json with ElevenLabs.

  python tools/g3sparkle/record_refresh.py 1 2 --dry-run    list every clip, reuse from clip-log.json, chars, credits (no audio)
  python tools/g3sparkle/record_refresh.py 1 2              record (one take per clip, never retried)

Rules: key only from ELEVENLABS_API_KEY (never printed); text sent exactly as written (tags included), no
voice_settings; one API call per clip, never retried (a failure is logged and skipped); a clip whose mp3 already
exists is skipped; a clip whose voice AND exact text is already in clip-log.json is copied from that file instead of
recorded. Every new clip (recorded or copied) is appended to clip-log.json with the same fields as the others.
"""
import os, re, sys, io, json, shutil, hashlib, argparse, glob, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
for _d in glob.glob(os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Microsoft', 'WinGet', 'Packages', 'Gyan.FFmpeg*', 'ffmpeg-*', 'bin')):
    os.environ['PATH'] = _d + os.pathsep + os.environ.get('PATH', '')   # same ffmpeg lookup as video/record_q4.py
LOG = os.path.join(ROOT, 'clip-log.json')

def load_log():
    return json.load(io.open(LOG, encoding='utf-8'))

def norm_key(t):
    return re.sub(r'\s+', ' ', t.replace('\u2019', "'").lower()).strip()

def plan(weeks, prefix='manifest-wk'):
    log = load_log()
    by = {}
    for r in log:
        if os.path.exists(os.path.join(ROOT, r['file'])):
            by.setdefault((r['voice'], r['text']), r['file'])
    rows = []
    for w in weeks:
        mp = os.path.join(ROOT, 'audio', '%s%02d.json' % (prefix, w))
        man = json.load(io.open(mp, encoding='utf-8'))
        assert man.get('model') == 'eleven_v4', 'manifest model is %r' % man.get('model')
        for c in man['clips']:
            src = by.get((c['voice'], c['text']))
            exists = os.path.exists(os.path.join(ROOT, c['file']))
            rows.append(dict(week=w, lesson=c['lesson'], kind=c['kind'], key=c.get('key', ''), voice=c['voice'], voice_id=c['voice_id'],
                             text=c['text'], chars=len(c['text']), file=c['file'], model=man['model'],
                             action='skip' if exists else ('reuse' if src else 'record'), src=src,
                             source='audio\\%s%02d.json' % (prefix, w)))
    return rows

def credits():
    key = os.environ.get('ELEVENLABS_API_KEY')
    if not key: return None
    try:
        req = urllib.request.Request('https://api.elevenlabs.io/v1/user/subscription', headers={'xi-api-key': key})
        s = json.load(urllib.request.urlopen(req, timeout=30))
        return s['character_limit'] - s['character_count'], s['character_limit']
    except Exception as e:
        print('(could not read credits: %s)' % type(e).__name__); return None

def dry_run(rows):
    for w in sorted({r['week'] for r in rows}):
        wr = [r for r in rows if r['week'] == w]
        print('=== WEEK %d ===' % w)
        for r in wr:
            tag = {'skip': 'EXISTS-skip', 'record': 'record', 'reuse': 'REUSE from ' + str(r['src'])}[r['action']]
            print('%s  L%-4s %-6s %5d  %s  [%s]' % (r['week'], r['lesson'], r['voice'], r['chars'], r['file'], tag))
        tot = sum(r['chars'] for r in wr); paid = sum(r['chars'] for r in wr if r['action'] == 'record')
        print('--- week %d: %d clips, %d chars in manifest; to record: %d chars (%d clips); reused: %d; existing: %d\n' % (
            w, len(wr), tot, paid, sum(1 for r in wr if r['action'] == 'record'),
            sum(1 for r in wr if r['action'] == 'reuse'), sum(1 for r in wr if r['action'] == 'skip')))
    print('OVERALL: %d chars in manifests; %d chars to record' % (sum(r['chars'] for r in rows), sum(r['chars'] for r in rows if r['action'] == 'record')))
    c = credits()
    if c: print('ElevenLabs credits remaining: %d of %d' % c)

def add_log(r):
    p = os.path.join(ROOT, r['file']); b = open(p, 'rb').read()
    log = load_log()
    log.append(dict(repo='optima-3rd-ela-fresh', grade='3', subject='ela-fresh', voice=r['voice'], file=r['file'], text=r['text'],
                    key=norm_key(r['text']), chars=r['chars'], kind='speech', script_source=r['source'], bytes=len(b), md5=hashlib.md5(b).hexdigest()))
    tmp = LOG + '.tmp'
    io.open(tmp, 'w', encoding='utf-8', newline='\r\n').write(json.dumps(log, ensure_ascii=False, indent=0))   # same layout as the file already has
    os.replace(tmp, LOG)

def record(r, key):
    req = urllib.request.Request('https://api.elevenlabs.io/v1/text-to-speech/%s?output_format=mp3_44100_128' % r['voice_id'],
        data=json.dumps({'text': r['text'], 'model_id': r['model']}).encode('utf-8'),
        headers={'xi-api-key': key, 'Content-Type': 'application/json', 'Accept': 'audio/mpeg'})
    audio = urllib.request.urlopen(req, timeout=180).read()   # ONE call, no retry
    if len(audio) < 1000: raise RuntimeError('response too small (%d bytes)' % len(audio))
    return audio

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('weeks', nargs='+', type=int); ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--prefix', default='manifest-wk', help='manifest-ww-wk for the Q3/Q4 Writer\'s Workshop demo clips (ww_audio_q3.py)')
    a = ap.parse_args()
    rows = plan(a.weeks, a.prefix)
    if a.dry_run: dry_run(rows); sys.exit()
    key = os.environ.get('ELEVENLABS_API_KEY')
    if not key: sys.exit('ELEVENLABS_API_KEY is not set')
    used = 0; failed = []; done = {}
    for i, r in enumerate(rows, 1):
        dest = os.path.join(ROOT, r['file'])
        tag = 'wk%d L%s' % (r['week'], r['lesson'])
        if r['action'] == 'skip':
            print('[%s] %d/%d skip (exists) %s' % (tag, i, len(rows), r['file'])); continue
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if r['action'] == 'reuse':
            shutil.copyfile(os.path.join(ROOT, r['src']), dest)
            print('[%s] %d/%d reused %s' % (tag, i, len(rows), r['file']))
        else:
            try:
                audio = record(r, key); open(dest, 'wb').write(audio); used += r['chars']   # file only exists once the audio is in hand
                print('[%s] %d/%d recorded %s (%d chars)' % (tag, i, len(rows), r['file'], r['chars']))
            except Exception as e:
                msg = e.read()[:200] if isinstance(e, urllib.error.HTTPError) else str(e)
                failed.append(r['file']); print('[%s] %d/%d FAILED %s: %s (not retried)' % (tag, i, len(rows), r['file'], msg)); continue
        add_log(r)
    print('\ncredits (chars) used: %d; failed: %d' % (used, len(failed)))
    for f in failed: print('  FAILED', f)
