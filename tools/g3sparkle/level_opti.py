#!/usr/bin/env python3
"""Level new Opti clips to the loudness of the existing Opti clips (same method as commit 4054f00: gain + peak
limiter, no re-recording).  Opti reference, measured Dec 23 2026 on weeks 1-2, 18 and 19-22 clips:
median -18.4 LUFS integrated, peaks about -3 dBFS (never above -1.7).

  python tools/g3sparkle/level_opti.py FILE.mp3 [FILE.mp3 ...]     (paths relative to the repo root)

Each file is measured (ffmpeg ebur128), given gain = target - measured, passed through alimiter (ceiling -2 dBFS),
and re-encoded as mp3 44.1 kHz 128 kbps in place. A file already within 0.3 LU of the target is left alone.
clip-log.json bytes/md5 are refreshed for every file it changes."""
import os, re, sys, io, json, glob, hashlib, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
for _d in glob.glob(os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Microsoft', 'WinGet', 'Packages', 'Gyan.FFmpeg*', 'ffmpeg-*', 'bin')):
    os.environ['PATH'] = _d + os.pathsep + os.environ.get('PATH', '')
TARGET = -18.4; CEIL = 10 ** (-2.0 / 20)
def measure(f):
    o = subprocess.run(['ffmpeg', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
def main(files):
    log = json.load(io.open(os.path.join(ROOT, 'clip-log.json'), encoding='utf-8')); idx = {r['file']: r for r in log}; n = 0
    for rel in files:
        p = os.path.join(ROOT, rel); before = measure(p); g = TARGET - before
        if abs(g) < 0.3: print('ok    %6.1f  %s' % (before, rel)); continue
        tmp = p + '.lvl.mp3'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', p, '-af', 'volume=%.2fdB,alimiter=limit=%.4f:level=disabled' % (g, CEIL),
                        '-ar', '44100', '-b:a', '128k', tmp], check=True)
        os.replace(tmp, p); after = measure(p); b = open(p, 'rb').read()
        if rel in idx: idx[rel]['bytes'] = len(b); idx[rel]['md5'] = hashlib.md5(b).hexdigest()
        print('level %6.1f -> %6.1f  %s' % (before, after, rel)); n += 1
    if n: io.open(os.path.join(ROOT, 'clip-log.json'), 'w', encoding='utf-8', newline='\r\n').write(json.dumps(log, ensure_ascii=False, indent=0))
if __name__ == '__main__': main(sys.argv[1:])
