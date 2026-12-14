#!/usr/bin/env python3
"""Record the NEW G3 ELA VR clips (weeks 25-32) listed as NEW in tools/vr/_q4_check.txt.
One ElevenLabs call per clip, never retried, skips clips whose mp3 exists. Key from ELEVENLABS_API_KEY (never printed)."""
import os, sys, json, collections, urllib.request, urllib.error
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'assets', 'audio', 'guide', 'opti')
S = json.load(open(os.path.join(ROOT, 'tools', 'vr', '_q4_vr_all.json'), encoding='utf8'))
new = [l.split()[1] for l in open(os.path.join(ROOT, 'tools', 'vr', '_q4_check.txt'), encoding='utf8') if l.startswith('NEW')]
key = os.environ.get('ELEVENLABS_API_KEY') or sys.exit('ELEVENLABS_API_KEY not set')
used = collections.defaultdict(int)
for c in new:
    p = os.path.join(OUT, c + '.mp3')
    if os.path.exists(p): print('skip (exists):', c); continue
    req = urllib.request.Request('https://api.elevenlabs.io/v1/text-to-speech/LRkukhGJZOFsyrZCwQaZ?output_format=mp3_44100_128',
        data=json.dumps({'text': S[c], 'model_id': 'eleven_v4'}).encode(),
        headers={'xi-api-key': key, 'Content-Type': 'application/json', 'Accept': 'audio/mpeg'})
    try: audio = urllib.request.urlopen(req, timeout=180).read()   # one call, no retry
    except urllib.error.HTTPError as e: sys.exit('API error %s for %s (not retried)' % (e.code, c))
    open(p, 'wb').write(audio); used[c.split('-')[2]] += len(S[c]); print('recorded', c, len(S[c]))
for w in sorted(used): print('week', w, used[w], 'credits')
print('total', sum(used.values()))
