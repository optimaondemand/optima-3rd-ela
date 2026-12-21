#!/usr/bin/env python3
"""Refresh 1 · Week 4 fluency page. The passage was a rearranged misquote of Chapter 4 (lines 366-370: the book puts
"he shouted in his loudest, most terrifying voice" before the shout). Week 4 reads true articles, so the passage is
now a paragraph from this week's own article (lesson 4.1, written for the course), printed in full. CPALMS label;
</head><body> split so inject can add DATA. No audio on fluency pages (budget skill)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-4-fluency.html'
p = Page(F)
p.rep('<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>')
p.rep('</head><body>', '</head>\n<body>')
i, k = p.block('class="fluency-passage"')
p.s = (p.s[:i] + '<div class="fluency-passage" style="font-style:normal;">First, you drop your letter in a mailbox. A mail carrier picks it up and takes it to a post office. '
       'There, big machines sort the mail by ZIP code. A ZIP code is a number that tells which town and neighborhood the letter is going to.</div>' + p.s[k:])
p.rep('Read Stanley&rsquo;s shout with VOLUME and urgency. The words in capitals are meant to be LOUD. Then read &ldquo;Stanley shouted&rdquo; at a normal level.',
      'This is from the article about mail. Read it like a teacher explaining something: clear and steady. Pause a little at each period, so your listener can follow each step.')
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, F), 'w', encoding='utf-8').write(p.s)
print('ok', F, 'div balance', p.s.count('<div') - p.s.count('</div'))
