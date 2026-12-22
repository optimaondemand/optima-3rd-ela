#!/usr/bin/env python3
"""Refresh 1 · Lesson 1.2 (Flat Stanley, all of Chapter 1). Reads git HEAD, writes ~/g3w01/pristine.

Checked against Planning docs/flat_stanley_text.txt: Chapter 1 runs from "Breakfast was ready." to
"…half an inch thick." (lines 45-78). Nothing here comes from later chapters. The old grammar example
"Arthur could only blush and apologize." is a Chapter 2 line (text line 192), so it was replaced with
original sentences. The DOL model and fix-its are original sentences (no book wording)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-1-2-launch-preview.html'
p = Page(F)

common(p, [
    'I answered both chapter questions in full sentences.',
    'I told my story out loud and wrote what happened first.',
    'I wrote my Show What You Know about whole sentences.',
    'I copied my work and pasted it in Canvas.'], GATHER)

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers ask questions before they read. Then they read to find the answers.',
    [('Title clue:', 'Read the chapter title, <em>The Big Bulletin Board</em>. What do you think will happen?'),
     ('Question clue:', 'Think of one question you hope Chapter 1 answers. For example: How did Stanley get flat?')],
    'Write one question you hope Chapter 1 answers.',
    [('Skim the first page.', 'Who is in the story? Where are they?')]),
    sub='Ask questions before you read')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('&ldquo;Come', 'An opening quotation mark, then a capital letter to start the spoken words.') + ' ' +
    hl('quick!&rdquo;', 'The exclamation point goes INSIDE the closing quotation mark.') + ' ' +
    hl('Arthur', 'A name, so it starts with a capital letter.') + ' shouted. ' +
    hl('He ran', 'A whole sentence: who (He) and what happened (ran).') + ' down the hall<strong>.</strong>',
    'oh no said mrs lambchop',
    '<strong>&ldquo;O</strong>h no<strong>!&rdquo;</strong> said <strong>M</strong>rs<strong>.</strong> <strong>L</strong>ambchop<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

i, k = p.activity('🪶 Poetry')
p.s = p.s[:i] + p.s[i:k].replace('<div class="activity-body">', '<div class="activity-body">\n' + do('Read the poem out loud two times. The second time, read it with expression, like you’re telling a friend.'), 1) + p.s[k:]

# ── Word Study (Day 2: a short reminder from Opti, then practice; the ideas were taught on Day 1) ──
p.set_body('🌱 Morphology: What is a base word?',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its base word', 'Tap a long word. Then tap the base word hiding inside it.') +
    p.get('id="morphMatch"'),
    sub='Find the base word')

p.set_body("🔤 Vocabulary: This Week's Words",
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') +
    p.get('id="vocabMatch"'),
    newtitle='🔤 Vocabulary', sub='Four words from Chapter 1')

gram_game = p.get('id="grammarGame"')
gram_game = gram_game.replace('Arthur blew his brother up.', 'Arthur laughed at the flat boy.').replace('Arthur with the bicycle pump.', 'Arthur with a big grin.')
p.set_body('✏️ Grammar: Complete sentences',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read both. Then tap your answer.') + host('guess', 'gram') +
    p.get('id="gramNotice"').replace(
        p.get('id="gramNotice"')[p.get('id="gramNotice"').find('>') + 1:-6],
        '\n<p><strong>The Rule:</strong> A <strong>complete sentence</strong> has a <em>subject</em> (who or what) and a <em>predicate</em> (what happened). Both parts must be there.</p>\n') +
    H('Your turn: find the one that’s missing a part', 'Read each row. Tap the word group that is not a whole sentence.') +
    gram_game +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Pick one row above. Write the word group that is not a sentence. Then add what it needs to make it a whole sentence.', placeholder='Not a sentence: ... Fixed: ...'),
    sub='Who or what, plus what happened')

p.set_body('🔠 Spelling: Closed syllables and short vowels review',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: be a sound detective', 'Say all four words in a row out loud. Tap the one with the vowel sound you hear in the example.') +
    p.get('id="spellGame"'),
    newtitle='🔠 Spelling: Closed syllables', sub='Listen for the short vowel')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence</div><div class="task-sentence">&ldquo;Breakfast was ready.&rdquo;</div></div>\n'
      + sayit('What is happening in the Lambchop house when the book starts?')
      + '<p>It’s only three words, but it’s a whole sentence. It tells <strong>what</strong> (breakfast) and <strong>what happened</strong> (was ready). Now read this: <em>When breakfast was ready.</em> Something is missing. You’re left waiting.</p>\n'
      + sayit('How do you know <em>Breakfast was ready.</em> is a whole sentence?')
      + journal('Write your own short sentence about a morning at your house, like <em>Breakfast was ready.</em> Make sure it has a who or what, and what happened.'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]   # the old RWM box (3 more text boxes) becomes the Read like a writer step below
p.set_body('📕 Read: Chapter 1', read_body(
    'Read the Pause and Think question first. Then read all of Chapter 1 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Dr. Dan says he will &ldquo;keep an eye on this young fellow.&rdquo;</strong> Dr. Dan never explains why Stanley is flat. If you were in his office, what would you ask him? Say it out loud.',
    'Chapter 1', 'Open your book to Chapter 1. Read the whole chapter. It ends when the nurse measures Stanley.') + rw,
    sub='The Big Bulletin Board')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say the answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Where does Chapter 1 happen? Name two places.',
    'What is the problem in Chapter 1? How did it happen?', 'The problem is ...',
    'How does Stanley feel about being flat? Use a detail from the book.', 'Stanley feels ... I know because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 1 &middot; SEED IDEAS',
    ww_head('tell your story out loud') +
    H('Your small moment', 'Here’s the moment you starred last time. Don’t see it? That’s okay. Think of one small moment now.') + host('carry') +
    H('Clara tells her story', 'Tap <b>Play</b>. Listen to Clara tell her story in three parts. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: put Clara’s story in order', 'Tap what happened first. Then tap what happened next, and last.') + host('guess', 'ww') +
    H('Your turn: tell it out loud', 'Tap <b>Record</b>. Tell your moment in three parts: first, next, last. Tap <b>Stop</b>, then listen.') + host('record') +
    H('Your turn: write what happened first', 'Type one sentence about the very first thing that happened. Start with <b>I</b>.') +
    box('journal-writing', 'What happened first', 'I ...', 'dot-writing', 90, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 1 &middot; Seed Ideas', sub='Tell your story out loud')

p.save()
