#!/usr/bin/env python3
"""Refresh 1 · Lesson 13.2 (The Tale of Despereaux, Chapters 41-42). Reads git HEAD, writes ~/g3w01/pristine.

Day 2: Word Study is Opti's reminder, then practice. Show What You Know is grammar.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 41 = lines 4196-4323, Ch. 42 = 4324-4463):
  - Copywork printed two book sentences (30 words); now a locating phrase (Hovis: "You see, you're not going into the
    dungeon because you have to.", Ch. 42).
  - Poetry was Sandburg's "Fog", already 9.4's poem. Now Emily Dickinson, "'Hope' is the thing with feathers" (Poems,
    1891, public domain), first stanza: still a metaphor, and it fits the week's theme clues.
  - Vocabulary repeated the week's cards; Day 2 has Chapter 41-42 words: extraordinary, dismay (Ch. 41), quest and
    disagreeable (Ch. 42).
  - Read like a writer keeps the scope's mentor idea, the interrupted sentence: "The king, as I have already mentioned,
    had several faults." (Ch. 41, 10 words). The 3 RWM boxes become say-it and journal lines.
  - The grammar "tap every adjective" rows had no reasons; now one adjective per row, with reasons. The spelling
    spotter is now "which split is right?".
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "I will be the knight in shining armor." (Ch. 41)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-13-2-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote my theme and two pieces of evidence.',
    'I wrote my Show What You Know about adjectives.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 41 and 42 of <em>The Tale of Despereaux</em> and find clues to the story’s <em>theme</em>.',
    'Grammar:': 'I will find the <em>adjective</em> in a sentence.',
    'Spelling:': 'I will split long words into <em>closed syllables</em>.'})
quote_strip(p, '&ldquo;I will be the knight in shining armor.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 41')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice the <strong>choices</strong> characters make. A big choice is often a theme clue. In these chapters, Despereaux makes a choice nobody else will make.',
    [('King clue:', 'What does the king do when Despereaux tells him where the princess is?'),
     ('Choice clue:', 'Hovis says Despereaux isn’t going because he has to. Why is he going?')],
    'Write the choice Despereaux makes. Then write what lesson you think it teaches.'),
    sub='Choices are clues')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Today', 'The sentence starts with a capital.') + ' is the ' +
    hl('coldest', 'Coldest compares more than two: every day of the year. Add est to compare three or more.') + ' day of the ' +
    hl('year.', 'The sentence ends with a period.'),
    'this is the most biggest pumpkin in the patch',
    '<strong>T</strong>his is the <strong>biggest</strong> pumpkin in the patch<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book near the end of Chapter 42. Find what Hovis says, starting with <strong>&ldquo;You see, you&rsquo;re not going into the dungeon&hellip;&rdquo;</strong> Copy that sentence and the one after it.</div></div>\n' +
    journal('Copy both sentences. Then write about something you chose to do, not because you had to, like <em>I didn’t have to help my neighbor rake leaves. I chose to.</em>') +
    sayit('What does Hovis mean when he says Despereaux is free?'),
    sub='Your best handwriting')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 &ldquo;&lsquo;Hope&rsquo; is the thing with feathers&rdquo; by Emily Dickinson (1891), first stanza</div>\n'
        '<p style="font-size:18px;">&ldquo;Hope&rdquo; is the thing with feathers&mdash;<br>That perches in the soul&mdash;<br>And sings the tune without the words&mdash;<br>And never stops&mdash;at all&mdash;</p>\n'
        '<p style="font-size:15px;color:#5A6888;"><strong>Perches</strong> means sits, the way a bird sits on a branch.</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the poem out loud two times. Picture what the poet is describing.') + POEM +
    '<p>Hope isn’t really a bird. But the poet calls it <strong>the thing with feathers</strong>, a little bird that sits inside you and keeps singing. That’s a <strong>metaphor</strong>: it calls one thing another thing, so you see it in a new way. There’s no <em>like</em> or <em>as</em>.</p>\n' +
    sayit('How is hope like a little bird that never stops singing? Who in this week’s chapters keeps hoping?'),
    sub='A metaphor calls one thing another thing')

# ── Word Study (Day 2: Opti's reminder, then practice) ──
p.set_body('🌱 Morphology: non-',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Cover the non, and find the base word. Then tap what it means.') +
    match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick',
               [('nonfat', 'with no fat in it'), ('nonslip', 'made so it won’t slip'), ('nonhuman', 'not a person'), ('nonmember', 'not part of a club or group')], order='CADB'),
    newtitle='🌱 Morphology: Prefix non', sub='Match each word to its meaning')

VOC = [('extraordinary', 'Very unusual and special.'), ('dismay', 'A sinking feeling of worry and disappointment.'),
       ('quest', 'A long, hard trip to do something important.'), ('disagreeable', 'Not pleasant; something nobody wants to do.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('extraordinary', '✨', 'But there was one <strong>extraordinary</strong>, wonderful, admirable thing about the king. He was a man who was able and willing to love with the whole of his heart.', VOC[0][1]) +
         flip_card('dismay', '😟', 'But the king would not listen. He sat with his hands over his ears&hellip; Despereaux sat and stared at him in <strong>dismay</strong>.', VOC[1][1]) +
         flip_card('quest', '🗺️', '&ldquo;You, friend, are on a <strong>quest</strong>.&rdquo; &ldquo;I don&rsquo;t know what that is,&rdquo; said Despereaux.', VOC[2][1]) +
         flip_card('disagreeable', '😖', '&ldquo;No one to do the really <strong>disagreeable</strong> jobs except oneself.&rdquo;', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='DCAB'),
    sub='Four words from Chapters 41 and 42')

GROWS = [('gspot1', ['The', 'tired', 'mouse', 'pushed', 'the', 'spool.'], 'tired'),
         ('gspot2', ['Cook', 'stirred', 'the', 'hot', 'soup.'], 'hot'),
         ('gspot3', ['The', 'king', 'cried', 'huge', 'tears.'], 'huge'),
         ('gspot4', ['Hovis', 'gave', 'him', 'a', 'sharp', 'needle.'], 'sharp')]
p.set_body('✏️ Grammar: Adjectives and comparing',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> An adjective describes a noun. Ask: <em>what kind?</em> In <em>a red thread</em>, red tells what kind of thread.</p></div>\n' +
    H('Your turn: find the adjective', 'Read each sentence. Tap the word that describes a noun.') +
    '<div class="spotter-game" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('What does an adjective do? Write a sentence about the king with an adjective in it, and tell which noun it describes.', placeholder='An adjective ... The ... king ... The adjective ... describes ...'),
    newtitle='✏️ Grammar: Adjectives and comparing', sub='Find the adjective')

SROWS = [('spell1', ['si·ster', 'sis·ter'], 'sis·ter'), ('spell2', ['gar·den', 'ga·rden'], 'gar·den'),
         ('spell3', ['wi·nter', 'win·ter'], 'win·ter'), ('spell4', ['tun·nel', 'tu·nnel'], 'tun·nel')]
p.set_body('🔠 Spelling: Closed Syllables',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: which split is right?', 'Find the two consonants in the middle. Tap the word that’s split between them.') +
    '<div class="spotter-game g3-chips" id="spellGame">\n' + spot_rows(SROWS) + '</div>\n',
    newtitle='🔠 Spelling: Closed syllables', sub='Split between the consonants')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence (Chapter 41)</div><div class="task-sentence">&ldquo;The king, as I have already mentioned, had several faults.&rdquo;</div></div>\n'
      + sayit('Read it without the middle part. What’s left? Does it still make sense?')
      + '<p>The author stops in the middle of her sentence to talk to you: <em>as I have already mentioned</em>. Two commas hold that extra part, like two hands. Take it out, and the sentence still works: <em>The king had several faults.</em> It’s called an <strong>interrupted sentence</strong>, and it sounds like a storyteller leaning in to whisper.</p>\n'
      + sayit('What are some of the king’s faults? Name one.')
      + journal('Write an interrupted sentence of your own, with an extra part between two commas. For example: <em>My cat, as you might guess, loves to nap.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 41&ndash;42', read_body(
    'Read the Pause and Think question first. Then read Chapters 41 and 42 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when the king puts his hands over his ears and hums.</strong> Why won’t he listen to Despereaux? What will Despereaux do now? Say it out loud.',
    'Chapters 41 and 42', 'Open your book to Chapter 41. Read Chapters 41 and 42. Chapter 42 ends when Hovis says goodbye to Despereaux.',
    deco='🧵', book='The Tale of Despereaux') + rw,
    sub='A Needle and a Thread')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Where does Despereaux find the king, and what is the king holding?',
    'Why won’t the king believe what Despereaux tells him?', 'The king won’t believe him because ...',
    'Hovis gives Despereaux two things. What are they? How will each one help him?', 'Hovis gives him ... and ... The ... will help him ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 13 &middot; LITERARY RESPONSE',
    ww_head('find evidence from the book for your theme', 1, RESPONSE) +
    H('Your theme ideas', 'Here’s what you wrote last time. Don’t see it? That’s okay. Think of one lesson the story teaches.') + host('carry') +
    H('Clara finds her evidence', 'Tap <b>Play</b>. Watch Clara find proof for her theme in the book. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one is evidence?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: your theme and evidence', 'Write your theme as a sentence. Then write two things that happen in the book that prove it.') +
    box('journal-writing', 'My theme and evidence', 'Theme: ...&#10;Evidence 1: In Chapter ..., ...&#10;Evidence 2: In Chapter ..., ...', 'dot-writing', 150, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 13 &middot; Literary Response', sub='Find evidence')

p.save()
