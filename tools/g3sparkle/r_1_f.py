#!/usr/bin/env python3
"""Refresh 1 · Week 1 fluency page. The passage was printed word for word from the novel (about 50 words);
fluency passages now point to the student's book instead (copyright rule). CPALMS label; </head><body> split so
inject can add DATA. No audio on fluency pages (budget skill)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-1-fluency.html'
p = Page(F)
p.rep('<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>')
p.rep('</head><body>', '</head>\n<body>')
i, k = p.block('class="fluency-passage"')
p.s = (p.s[:i] + '<div class="fluency-passage" style="font-style:normal;">📕 Open your book to the first page of Chapter 1. '
       'Read from <strong>&ldquo;Breakfast was ready.&rdquo;</strong> to Arthur&rsquo;s shout, <strong>&ldquo;Hey! Come and look! Hey!&rdquo;</strong> '
       'That&rsquo;s five sentences.</div>' + p.s[k:])
p.rep('Read the first sentence calmly. Then let Arthur&rsquo;s voice sound excited and worried. Notice how &ldquo;Hey!&rdquo; is repeated &mdash; each one should get a little louder.',
      'Read the first sentence calmly. When Arthur shouts, let your voice sound excited. He says &ldquo;Hey!&rdquo; two times, so make the second one a little louder.')
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, F), 'w', encoding='utf-8').write(p.s)
print('ok', F, 'div balance', p.s.count('<div') - p.s.count('</div'))
