#!/usr/bin/env python3
"""Refresh 1 · Week 13 fluency page (The Tale of Despereaux, Chapter 44). The passage was "inspired by the novel": it
glued Gregory's Chapter 9 lines to a made-up narrator speech about theme. It now points to the student's book: Cook in
the kitchen at midnight, from "Who's there?" to "...afraid of being caught making soup." (Chapter 44), a good
expression passage (a loud shout, a silent kitchen, Cook muttering to herself). The step 3 tip and the reading note
match that passage. CPALMS label. No audio on fluency pages (budget skill)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-13-fluency.html'
p = Page(F)
p.rep('<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>')
p.resub(r'(\.rwm-step-label \{[^}]*?color: )#55C8E8', r'\g<1>#1B7A9A')   # 45e22ee (Bethany's PC): readable label color
i, k = p.block('class="fluency-passage"')
p.s = (p.s[:i] + '<div class="fluency-passage" style="font-style:normal;">📕 Open your book to the start of Chapter 44. '
       'Read from <strong>&ldquo;&lsquo;Who&rsquo;s there?&rsquo; shouted Cook again.&rdquo;</strong> to <strong>&ldquo;&hellip;afraid of being caught making soup.&rdquo;</strong> '
       'That&rsquo;s Cook in the kitchen at midnight, with Despereaux hiding behind his spool of thread.</div>' + p.s[k:])
p.resub(r'This passage speaks directly to the reader.*?(?=</p>)',
        'Shout Cook&rsquo;s first line. Then let the kitchen go quiet. When Cook talks to herself, read it in a grumbly, mumbly voice, like she&rsquo;s embarrassed.')
p.resub(r'Let the final list.*?separate gifts\.', 'Make Cook sound loud and then grumpy, and leave a real pause after &ldquo;The kitchen was silent.&rdquo;')
p.resub(r'(<div class="activity-sub">)A passage inspired by[^<]*', r'\1From Chapter 44 &mdash; Who&rsquo;s There?')
p.rep('<div class="info-value">Inspired by Ch. 39–45</div><div class="info-detail">4–5 sentences', '<div class="info-value">From Ch. 44</div><div class="info-detail">One short scene')
p.rep('A Passage Inspired by the Book', 'A Passage From the Book')
txt = re.sub(r'<script.*?</script>|<style.*?</style>', '', p.s, flags=re.S)
assert 'Begin at the beginning' not in txt and 'inspired' not in txt.lower() and 'three separate gifts' not in txt, 'old passage still on the page'
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, F), 'w', encoding='utf-8').write(p.s)
print('ok', F, 'div balance', p.s.count('<div') - p.s.count('</div'))
