#!/usr/bin/env python3
"""Refresh 1 · Week 5 fluency page. The passage printed 39 words of the book (lines 449-453) and added a line the
book doesn't have ("And Arthur did it!"). It now points to the student's book (copyright rule). CPALMS label;
</head><body> split so inject can add DATA. No audio on fluency pages (budget skill)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-5-fluency.html'
p = Page(F)
p.rep('<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>')
p.rep('</head><body>', '</head>\n<body>')
i, k = p.block('class="fluency-passage"')
p.s = (p.s[:i] + '<div class="fluency-passage" style="font-style:normal;">📕 Open your book near the end of Chapter 5. '
       'Read from <strong>&ldquo;Thank you, Arthur&hellip;&rdquo;</strong> to <strong>&ldquo;&hellip;Stanley&rsquo;s round again!&rdquo;</strong> '
       'That&rsquo;s where Mrs. Lambchop shouts George.</div>' + p.s[k:])
p.rep('Read Stanley&rsquo;s words gently &mdash; he is grateful. Then read Mrs. Lambchop with JOY and excitement. &ldquo;GEORGE!&rdquo; should be a happy shout.',
      'Read Stanley’s thank-you gently, because he’s grateful. Then read Mrs. Lambchop’s words with lots of joy. GEORGE is in capital letters, so make it a happy shout.')
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, F), 'w', encoding='utf-8').write(p.s)
print('ok', F, 'div balance', p.s.count('<div') - p.s.count('</div'))
