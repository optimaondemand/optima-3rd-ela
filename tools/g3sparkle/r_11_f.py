#!/usr/bin/env python3
"""Refresh 1 · Week 11 fluency page (The Tale of Despereaux, Chapter 29). The passage was "inspired by the novel":
an invented scene of Despereaux with his needle that borrows lines from Book the Fourth (chapters weeks away), not this
week's chapters. It now points to the student's book: Mig at the princess's door in Chapter 29, saying her steps to
herself (copyright rule). The reading notes match that passage. CPALMS label. No audio on fluency pages (budget skill)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-11-fluency.html'
p = Page(F)
p.rep('<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>')
p.resub(r'(\.rwm-step-label \{[^}]*?color: )#55C8E8', r'\g<1>#1B7A9A')   # 45e22ee (Bethany's PC): readable label color
i, k = p.block('class="fluency-passage"')
p.s = (p.s[:i] + '<div class="fluency-passage" style="font-style:normal;">📕 Open your book to Chapter 29. '
       'Mig is standing at the princess&rsquo;s door. Read from <strong>&ldquo;Now, how did that go?&rdquo;</strong> to <strong>&ldquo;&hellip;finish with the thread.&rdquo;</strong> '
       'That&rsquo;s Mig talking to herself, trying to remember what to do.</div>' + p.s[k:])
p.resub(r'This passage imagines Despereaux gathering his courage\..*?(?=</p>)',
        'Mig is nervous and mixed up, so she tries the steps one way, then the other. Read it the way Mig would say it, a little worried at first and sure of herself at the end.')
p.resub(r'(<div class="activity-sub">)A passage inspired by the novel[^<]*', r'\1From Chapter 29 &mdash; At the Princess&rsquo;s Door')
p.rep('<div class="info-value">Inspired by the novel</div><div class="info-detail">4–5 sentences', '<div class="info-value">From Ch. 29</div><div class="info-detail">One short paragraph')
p.rep('A Passage Inspired by the Book', 'A Passage From the Book')
txt = re.sub(r'<script.*?</script>|<style.*?</style>', '', p.s, flags=re.S)
assert 'needle' not in txt and 'inspired' not in txt.lower(), 'old passage still on the page'
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, F), 'w', encoding='utf-8').write(p.s)
print('ok', F, 'div balance', p.s.count('<div') - p.s.count('</div'))
