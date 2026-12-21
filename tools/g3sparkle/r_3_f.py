#!/usr/bin/env python3
"""Refresh 1 · Week 3 fluency page. The passage was 28 words of Chapter 3 printed word for word
(flat_stanley_text.txt lines 212-214); it now points to the student's book (copyright rule). CPALMS label;
</head><body> split so inject can add DATA. No audio on fluency pages (budget skill)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-3-fluency.html'
p = Page(F)
p.rep('<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>')
p.rep('</head><body>', '</head>\n<body>')
i, k = p.block('class="fluency-passage"')
p.s = (p.s[:i] + '<div class="fluency-passage" style="font-style:normal;">📕 Open your book to Chapter 3, at the park. '
       'Read from <strong>&ldquo;He attached the string to himself&hellip;&rdquo;</strong> to <strong>&ldquo;&hellip;being a kite.&rdquo;</strong> '
       'That&rsquo;s three sentences.</div>' + p.s[k:])
p.rep('Build excitement as Stanley goes up! Read &ldquo;Up, up, up&rdquo; with growing energy, and let &ldquo;UP!&rdquo; be the loudest. The last part should sound amazed.',
      'Start in a calm voice while Stanley gets ready. Then get a little louder on each &ldquo;up,&rdquo; because Stanley is rising higher and higher. Make the big UP the loudest of all.')
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, F), 'w', encoding='utf-8').write(p.s)
print('ok', F, 'div balance', p.s.count('<div') - p.s.count('</div'))
