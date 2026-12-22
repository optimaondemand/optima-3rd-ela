#!/usr/bin/env python3
"""Refresh 1 · Week 8 fluency page (The Tale of Despereaux, Chapter 1). The passage printed about 70 words of the book
(lines 167-176) and misquoted Furlough ("his eyes are open. Pa, his eyes…"; the book has a comma). It now points to the
student's book (copyright rule). Step 3 said "the cold air, the looking around for food", which is about a different
passage; now it's about this one. CPALMS label. No audio on fluency pages (budget skill)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-8-fluency.html'
p = Page(F)
p.rep('<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>')
p.resub(r'(\.rwm-step-label \{[^}]*?color: )#55C8E8', r'\g<1>#1B7A9A')   # 45e22ee (Bethany's PC): readable label color
i, k = p.block('class="fluency-passage"')
p.s = (p.s[:i] + '<div class="fluency-passage" style="font-style:normal;">📕 Open your book to Chapter 1. '
       'Read from <strong>&ldquo;The April sun, weak but determined&hellip;&rdquo;</strong> to <strong>&ldquo;&hellip;They shouldn&rsquo;t be open.&rdquo;</strong> '
       'That&rsquo;s where Despereaux&rsquo;s brother and sister see him for the first time.</div>' + p.s[k:])
p.resub(r'This is the moment Despereaux is born\. Read the first paragraph slowly.*?(?=</p>)',
        'This is the day Despereaux is born. Read the part about the sun slowly and warmly. Then give each mouse a different voice. Merlot sounds bossy. Furlough sounds worried.')
p.rep('Let your voice show the feeling — the cold air, the looking around for food.',
      'Let your voice show the feeling: the warm sun, then the surprised brother and sister.')
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, F), 'w', encoding='utf-8').write(p.s)
print('ok', F, 'div balance', p.s.count('<div') - p.s.count('</div'))
