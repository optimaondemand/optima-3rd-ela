#!/usr/bin/env python3
"""Refresh 1 · Week 10 fluency page (The Tale of Despereaux, Chapter 20). The passage was "inspired by Chapters 16-23"
but was a near-copy of Miggery Sow's introduction from Book the Third (Chapter 24), a chapter this week doesn't read.
It now points to the student's book, the Chapter 20 opening (copyright rule; the chandelier), and the reading notes
match that passage. CPALMS label. No audio on fluency pages (budget skill)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-10-fluency.html'
p = Page(F)
p.rep('<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>')
p.resub(r'(\.rwm-step-label \{[^}]*?color: )#55C8E8', r'\g<1>#1B7A9A')   # 45e22ee (Bethany's PC): readable label color
i, k = p.block('class="fluency-passage"')
p.s = (p.s[:i] + '<div class="fluency-passage" style="font-style:normal;">📕 Open your book to the start of Chapter 20. '
       'Read from <strong>&ldquo;There was, in the banquet hall&hellip;&rdquo;</strong> to <strong>&ldquo;&hellip;all this beauty?&rdquo;</strong> '
       'That&rsquo;s the chandelier Roscuro is about to climb.</div>' + p.s[k:])
p.resub(r'Mig rides into the story at the very end of Book the Second.*?(?=</p>)',
        'The chandelier is the most beautiful thing in the room. Read the long sentence about the crystals smoothly, and let the last question sound full of wonder.')
p.resub(r'Let the final sentence sound like the most important thing Mig has ever believed, even though she never says it aloud\.',
        'Let the last question sound like Roscuro is asking it, amazed by all that light.')
p.rep('A passage inspired by Chapters 16&ndash;23', 'From Chapter 20 &mdash; The Chandelier') if 'A passage inspired by Chapters 16&ndash;23' in p.s else p.rep('A passage inspired by Chapters 16–23', 'From Chapter 20 — The Chandelier')
assert 'Mig' not in re.sub(r'<script.*?</script>', '', p.s, flags=re.S), 'Mig still on the page'
p.rep('<div class="info-value">Inspired by Ch. 16&ndash;23</div><div class="info-detail">4–5 sentences', '<div class="info-value">From Ch. 20</div><div class="info-detail">3 sentences')
p.rep('A Passage Inspired by the Book', 'A Passage From the Book')
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, F), 'w', encoding='utf-8').write(p.s)
print('ok', F, 'div balance', p.s.count('<div') - p.s.count('</div'))
