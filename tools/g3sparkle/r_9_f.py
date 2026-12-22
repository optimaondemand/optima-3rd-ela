#!/usr/bin/env python3
"""Refresh 1 · Week 9 fluency page (The Tale of Despereaux, Chapter 14). The passage was a retelling "inspired by"
Chapters 13-14 that added details the book doesn't have ("damp, cold air"; the book's dungeon "stank"). It now points to
the student's book, Chapter 14's opening (copyright rule), and the reading notes match that passage. CPALMS label.
No audio on fluency pages (budget skill)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-9-fluency.html'
p = Page(F)
p.rep('<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>')
p.resub(r'(\.rwm-step-label \{[^}]*?color: )#55C8E8', r'\g<1>#1B7A9A')   # 45e22ee (Bethany's PC): readable label color
i, k = p.block('class="fluency-passage"')
p.s = (p.s[:i] + '<div class="fluency-passage" style="font-style:normal;">📕 Open your book to Chapter 14. '
       'Read from <strong>&ldquo;Despereaux lay on his back at the bottom of the steps&hellip;&rdquo;</strong> to <strong>&ldquo;&hellip;did not even exist.&rdquo;</strong> '
       'That&rsquo;s the moment Despereaux lands in the dark dungeon.</div>' + p.s[k:])
p.resub(r'This is how Despereaux&rsquo;s time in the dungeon begins.*?(?=</p>)',
        'This is how Despereaux&rsquo;s time in the dungeon begins. Read slowly. Make the word &ldquo;stank&rdquo; sound awful, and let the last sentence sound small and scared.')
p.rep('A passage inspired by Chapters 13&ndash;14 — Down the Dungeon Stairs', 'From Chapter 14 — Down in the Dark')
p.rep('<div class="info-value">Inspired by Ch. 13&ndash;14</div><div class="info-detail">4–5 sentences', '<div class="info-value">From Ch. 14</div><div class="info-detail">One paragraph')
p.rep('A Passage Inspired by the Book', 'A Passage From the Book')
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, F), 'w', encoding='utf-8').write(p.s)
print('ok', F, 'div balance', p.s.count('<div') - p.s.count('</div'))
