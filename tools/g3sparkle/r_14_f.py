#!/usr/bin/env python3
"""Refresh 1 · Week 14 fluency page (The Tale of Despereaux, Chapter 50). The passage was "inspired by the novel": a
made-up narrator summary ("He did it with a needle…"). It now points to the student’s book: the start of Chapter 50,
from "Princess!" Despereaux shouted… to "…back into it again." (the princess says his name), a short, expressive
chapter. The step 3 tip and the reading note match that passage. CPALMS label. No audio on fluency pages."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-14-fluency.html'
p = Page(F)
p.rep('<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>')
p.resub(r'(\.rwm-step-label \{[^}]*?color: )#55C8E8', r'\g<1>#1B7A9A')   # 45e22ee (Bethany's PC): readable label color
i, k = p.block('class="fluency-passage"')
p.s = (p.s[:i] + '<div class="fluency-passage" style="font-style:normal;">📕 Open your book to Chapter 50. '
       'Read from the very first word, <strong>&ldquo;Princess!&rdquo;</strong>, to <strong>&ldquo;&hellip;and back into it again.&rdquo;</strong> '
       'That&rsquo;s Despereaux finding the princess, and the princess calling his name.</div>' + p.s[k:])
p.resub(r'This is the end of the whole story\..*?(?=</p>)',
        'Shout Despereaux&rsquo;s first line. Whisper the princess&rsquo;s first &ldquo;Despereaux,&rdquo; then shout the second one. Slow down for the sentence about someone you love calling your name.')
p.resub(r'Let the last three short sentences.*?last beat\.', 'Make the princess&rsquo;s whisper soft and her shout loud and happy, so a listener can hear the difference.')
p.resub(r'(<div class="activity-sub">)A passage inspired by[^<]*', r'\1From Chapter 50 &mdash; The Princess Says His Name')
p.rep('<div class="info-value">Inspired by Ch. 46–Coda</div>', '<div class="info-value">From Ch. 50</div>')
p.resub(r'(<div class="info-value">From Ch\. 50</div><div class="info-detail">)[^<]*', r'\1One short scene')
p.rep('A Passage Inspired by the Book', 'A Passage From the Book')
txt = re.sub(r'<script.*?</script>|<style.*?</style>', '', p.s, flags=re.S)
assert 'He did it with a needle' not in txt and 'inspired' not in txt.lower() and 'drumbeat' not in txt, 'old passage still on the page'
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, F), 'w', encoding='utf-8').write(p.s)
print('ok', F, 'div balance', p.s.count('<div') - p.s.count('</div'))
