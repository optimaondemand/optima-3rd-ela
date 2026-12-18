#!/usr/bin/env python3
"""Refresh 1 · Week 2 fluency page. The passage was the first 53 words of Chapter 2 printed word for word
(flat_stanley_text.txt lines 88-90); it now points to the student's book (copyright rule). CPALMS label;
</head><body> split so inject can add DATA. No audio on fluency pages (budget skill)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-2-fluency.html'
p = Page(F)
p.rep('<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>')
p.rep('</head><body>', '</head>\n<body>')
i, k = p.block('class="fluency-passage"')
p.s = (p.s[:i] + '<div class="fluency-passage" style="font-style:normal;">📕 Open your book to the first page of Chapter 2. '
       'Read from <strong>&ldquo;When Stanley got used to being flat&hellip;&rdquo;</strong> to <strong>&ldquo;&hellip;quite proud of him.&rdquo;</strong> '
       'That&rsquo;s three sentences.</div>' + p.s[k:])
p.rep('Read with a light, fun tone. Stanley is enjoying himself! The last sentence should sound warm &mdash; his parents are proud.',
      'Read with a light, happy voice, because Stanley is having fun. Slow down a little on the last sentence. His parents are proud of him, so let your voice sound warm.')
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, F), 'w', encoding='utf-8').write(p.s)
print('ok', F, 'div balance', p.s.count('<div') - p.s.count('</div'))
