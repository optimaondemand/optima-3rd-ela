#!/usr/bin/env python3
"""Refresh 1 · Week 16 fluency page (The Tale of Despereaux, compare week). The passage was "inspired by the novel": four
made-up portraits ("braver than anyone expected…") that also named the cigarettes Mig was traded for. It now points to
the student's book: Chapter 4, from "Oh, Papa," she said, "look, a mouse." to "A mouse," said the Pea, who knew that
she was right. A short back-and-forth with two clear voices (the Pea and the king). CPALMS label. No audio."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-16-fluency.html'
p = Page(F)
p.rep('<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>')
p.resub(r'(\.rwm-step-label \{[^}]*?color: )#55C8E8', r'\g<1>#1B7A9A')   # 45e22ee (Bethany's PC): readable label color
i, k = p.block('class="fluency-passage"')
p.s = (p.s[:i] + '<div class="fluency-passage" style="font-style:normal;">📕 Open your book to Chapter 4. '
       'Read from <strong>&ldquo;&lsquo;Oh, Papa,&rsquo; she said, &lsquo;look, a mouse.&rsquo;&rdquo;</strong> to '
       '<strong>&ldquo;&lsquo;A mouse,&rsquo; said the Pea, who knew that she was right.&rdquo;</strong> That&rsquo;s the Pea and the king arguing about whether Despereaux is a mouse or a bug.</div>' + p.s[k:])
p.resub(r'Four characters, each described in one sentence\..*?(?=</p>)',
        'Give the Pea a bright, sure voice and the king a slow, puzzled one. Let the arguing speed up a little: bug, mouse, bug, mouse.')
p.resub(r'Let “To make room\.” land alone, quietly, at the very end — like the final note of a piece of music\.',
        'Read the king&rsquo;s &ldquo;A bug&rdquo; like he&rsquo;s sure, then the Pea&rsquo;s &ldquo;A mouse&rdquo; even surer.')
p.resub(r'(<div class="activity-sub">)A passage inspired by[^<]*', r'\1From Chapter 4 &mdash; A Mouse or a Bug?')
p.rep('<div class="info-value">Inspired by the novel</div>', '<div class="info-value">From Ch. 4</div>')
p.resub(r'(<div class="info-value">From Ch\. 4</div><div class="info-detail">)[^<]*', r'\1One short scene')
p.rep('A Passage Inspired by the Novel', 'A Passage From the Book')
txt = re.sub(r'<script.*?</script>|<style.*?</style>', '', p.s, flags=re.S)
assert 'cigarettes' not in txt and 'inspired' not in txt.lower() and 'To make room' not in txt, 'old passage still on the page'
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, F), 'w', encoding='utf-8').write(p.s)
print('ok', F, 'div balance', p.s.count('<div') - p.s.count('</div'))
