#!/usr/bin/env python3
"""Refresh 1 · Week 12 fluency page (The Tale of Despereaux, Chapter 38). The passage was "inspired by the novel": an
invented scene of Despereaux's needle catching light, from chapters weeks ahead. It now points to the student's book:
the candle in the dark, sleeping castle (Chapter 38), the week's setting skill (copyright rule). The reading notes match
that passage. CPALMS label. No audio on fluency pages (budget skill)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-12-fluency.html'
p = Page(F)
p.rep('<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>')
p.resub(r'(\.rwm-step-label \{[^}]*?color: )#55C8E8', r'\g<1>#1B7A9A')   # 45e22ee (Bethany's PC): readable label color
i, k = p.block('class="fluency-passage"')
p.s = (p.s[:i] + '<div class="fluency-passage" style="font-style:normal;">📕 Open your book to Chapter 38. '
       'Read from <strong>&ldquo;And in the whole of the darkened, sleeping castle&hellip;&rdquo;</strong> to <strong>&ldquo;&hellip;tried not to be afraid.&rdquo;</strong> '
       'That&rsquo;s the Pea walking down the stairs in the dark, with only one candle lit.</div>' + p.s[k:])
p.resub(r'The passage repeats “it was enough” three times.*?(?=</p>)',
        'The whole castle is dark and quiet. Read softly and slowly, like you don&rsquo;t want to wake anyone. Let the last part, about trying not to be afraid, sound brave.')
p.resub(r'(<div class="activity-sub">)A passage inspired by the novel[^<]*', r'\1From Chapter 38 &mdash; One Candle in the Dark')
p.rep('<div class="info-value">Inspired by the novel</div><div class="info-detail">4–5 sentences', '<div class="info-value">From Ch. 38</div><div class="info-detail">2 sentences')
p.rep('A Passage Inspired by the Book', 'A Passage From the Book')
txt = re.sub(r'<script.*?</script>|<style.*?</style>', '', p.s, flags=re.S)
assert 'needle' not in txt and 'inspired' not in txt.lower(), 'old passage still on the page'
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, F), 'w', encoding='utf-8').write(p.s)
print('ok', F, 'div balance', p.s.count('<div') - p.s.count('</div'))
