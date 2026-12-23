#!/usr/bin/env python3
"""Refresh 1 · Week 15 fluency page (The Tale of Despereaux, reread week). The passage was "inspired by the novel": a
made-up narrator summary of the mouse and the rat ("did not meet face to face until the dungeon…"). It now points to
the student’s book: the end of Chapter 1, from "There's something wrong with him," said the father. to "This is his
story." Five short speakers (the father, the mother, the narrator), so it fits Reader's Theater week, and the week
rereads Chapter 1. The step 3 tip and the reading note match that passage. CPALMS label. No audio on fluency pages."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-15-fluency.html'
p = Page(F)
p.rep('<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>')
p.resub(r'(\.rwm-step-label \{[^}]*?color: )#55C8E8', r'\g<1>#1B7A9A')   # 45e22ee (Bethany's PC): readable label color
i, k = p.block('class="fluency-passage"')
p.s = (p.s[:i] + '<div class="fluency-passage" style="font-style:normal;">📕 Open your book to the end of Chapter 1. '
       'Read from <strong>&ldquo;&lsquo;There&rsquo;s something wrong with him,&rsquo; said the father.&rdquo;</strong> to the last line of the chapter, '
       '<strong>&ldquo;This is his story.&rdquo;</strong> That&rsquo;s Despereaux&rsquo;s family giving up on him, and the narrator telling you he lived.</div>' + p.s[k:])
p.resub(r'This passage holds both characters in view at once\..*?(?=</p>)',
        'Give each speaker a voice: the father is gloomy, the mother is dramatic, and the narrator talks right to you. Slow down for the last two sentences. You know how the story ends, so let them sound proud.')
p.resub(r'Pause after “when everything had already changed\.” Let that sentence sit before you finish\.',
        'Pause after &ldquo;He can&rsquo;t live.&rdquo; Then read &ldquo;But, reader, he did live&rdquo; like good news.')
p.resub(r'(<div class="activity-sub">)A passage inspired by[^<]*', r'\1From Chapter 1 &mdash; But, Reader, He Did Live')
p.rep('<div class="info-value">Inspired by the novel</div>', '<div class="info-value">From Ch. 1</div>')
p.resub(r'(<div class="info-value">From Ch\. 1</div><div class="info-detail">)[^<]*', r'\1One short scene')
p.rep('A Passage Inspired by the Novel', 'A Passage From the Book')
txt = re.sub(r'<script.*?</script>|<style.*?</style>', '', p.s, flags=re.S)
assert 'did not fit where they were born' not in txt and 'inspired' not in txt.lower() and 'already changed' not in txt, 'old passage still on the page'
os.makedirs(OUT, exist_ok=True)
io.open(os.path.join(OUT, F), 'w', encoding='utf-8').write(p.s)
print('ok', F, 'div balance', p.s.count('<div') - p.s.count('</div'))
