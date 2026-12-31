#!/usr/bin/env python3
"""Refresh 1 · Lesson 13.3 (The Tale of Despereaux, Chapters 43-44). Reads git HEAD, writes ~/g3w01/pristine.

Day 3: Word Study is Opti's reminder, then practice. Show What You Know is spelling.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 43 = lines 4464-4545, Ch. 44 = 4546-4637):
  - Copywork printed two book sentences (45 words); now a locating phrase ("Despereaux froze." and the three short
    sentences after it, Ch. 43).
  - Vocabulary repeated the week's cards; Day 3 has Chapter 43-44 words: perspective, purpose (Ch. 43), emboldened and
    paralyzed (Ch. 44).
  - Read like a writer: the interrupted sentence "Despereaux, as you well know, was in no way average." (Ch. 43,
    10 words). The 3 RWM boxes become say-it and journal lines.
  - The vocabulary cloze and the tile game had no reasons; the grammar fill and the spelling game are rebuilt as
    fill-ins with hints.
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "For the first time in my life, I am glad to see a mouse in my kitchen." (Ch. 44)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-13-3-despereaux.html'
p = Page(F)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I drafted my literary response: theme, evidence and what it shows.',
    'I wrote my Show What You Know about closed syllables.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 43 and 44 of <em>The Tale of Despereaux</em> and find clues to the story’s <em>theme</em>.',
    'Grammar:': 'I will compare with <em>er</em> and <em>est</em>.',
    'Spelling:': 'I will find the first <em>closed syllable</em> in a long word.'})
quote_strip(p, '&ldquo;For the first time in my life, I am glad to see a mouse in my kitchen.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 44')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice <strong>what helps a character keep going</strong>. When the author shows what gives a character strength, that’s a theme clue.',
    [('Strength clue:', 'Despereaux is tired and full of despair. What helps him keep pushing the thread?'),
     ('Surprise clue:', 'Cook hates mice. What does she do when she finds one?')],
    'Write two things that help Despereaux keep going. Then write what lesson they might teach.'),
    sub='What keeps a character going?')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Grandma', 'The sentence starts with a capital.') + ' makes the ' +
    hl('best', 'Best compares more than two: all the soup in town. Good, better, best is a special set.') + ' soup in ' +
    hl('town.', 'The sentence ends with a period.'),
    'our dog is more faster than your dog',
    '<strong>O</strong>ur dog is <strong>faster</strong> than your dog<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 43. Find the sentence <strong>&ldquo;Despereaux froze.&rdquo;</strong> Copy it and the three short sentences after it.</div></div>\n' +
    journal('Copy all four. Each one is short, so they make you hold your breath. Write four short sentences about a moment when you froze, like <em>I stopped. The floor creaked. Someone was in the hall. It was my dog.</em>') +
    sayit('Why does Despereaux freeze? What is Cook doing?'),
    sub='Your best handwriting')

# ── Word Study (Day 3: Opti's reminder, then practice) ──
mfill = fill_game([('mfill1', 'not toxic, so it won’t make you sick', 'nontoxic'), ('mfill2', 'made so it won’t skid', 'nonskid'),
                   ('mfill3', 'without words', 'nonverbal'), ('mfill4', 'not alive', 'nonliving')]).replace('id="fillinGame"', 'id="morphFillinGame"')
p.set_body('🌱 Morphology: non-',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: build the word', 'Read what it means. Find the base word, then add non to the front. Type the word. Then tap <b>Check My Answers</b>.') + mfill,
    newtitle='🌱 Morphology: Prefix non', sub='Build the word')

VOC = [('perspective', 'A way of seeing or thinking about something.'), ('purpose', 'The reason you do something.'),
       ('emboldened', 'Made braver.'), ('paralyzed', 'Not able to move at all.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('perspective', '🔭', 'Reader, allow me to put this in <strong>perspective</strong> for you: Your average house mouse&hellip; weighs somewhere in the neighborhood of four ounces.', VOC[0][1]) +
         flip_card('purpose', '🎯', 'Even with the love and <strong>purpose</strong> in his heart, Despereaux was very, very tired when he reached the door to the castle kitchen at midnight.', VOC[1][1]) +
         flip_card('emboldened', '💪', 'And Despereaux, feeling <strong>emboldened</strong> by the smell of soup, again set to work pushing the spool of thread.', VOC[2][1]) +
         flip_card('paralyzed', '🧊', 'Despereaux did not move. He could not move. He was <strong>paralyzed</strong> by fear.', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC'),
    sub='Four words from Chapters 43 and 44')

gfill = fill_game([('gfill1', 'A mouse is small. An ant is even ___. (small)', 'smaller'),
                   ('gfill2', 'Of all the mice in the castle, Despereaux is the ___. (small)', 'smallest'),
                   ('gfill3', 'The dungeon is ___ than the kitchen. (dark)', 'darker'),
                   ('gfill4', 'That was the ___ night of the whole year. (long)', 'longest')]).replace('id="fillinGame"', 'id="gramFillGame"')
p.set_body('✏️ Grammar: Adjectives and comparing',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> Comparing two things? Add <strong>er</strong>. Comparing three or more? Add <strong>est</strong>.</p></div>\n' +
    H('Your turn: build the comparing word', 'Read the sentence. Use the word in ( ). Add er or est, and type it. Then tap <b>Check My Answers</b>.') + gfill +
    journal('Write two sentences comparing things in your house. Use an er word in one and an est word in the other.'),
    newtitle='✏️ Grammar: Adjectives and comparing', sub='Add er or est')

sfill = fill_game([('sfill1', '<strong>problem</strong> → first syllable', 'prob'), ('sfill2', '<strong>contest</strong> → first syllable', 'con'),
                   ('sfill3', '<strong>dentist</strong> → first syllable', 'den'), ('sfill4', '<strong>insect</strong> → first syllable', 'in')]).replace('id="fillinGame"', 'id="spellFillGame"')
p.set_body('🔠 Spelling: Closed Syllables',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the first syllable', 'Find the two consonants in the middle. Split between them. Type the first syllable. Then tap <b>Check My Answers</b>.') + sfill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('What is a closed syllable? Pick a long word, split it into syllables, and tell why the first vowel is short.', placeholder='A closed syllable ... For example, ... splits into ... The vowel is short because ...'),
    newtitle='🔠 Spelling: Closed syllables', sub='Find the first syllable')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence (Chapter 43)</div><div class="task-sentence">&ldquo;Despereaux, as you well know, was in no way average.&rdquo;</div></div>\n'
      + sayit('What do you already know about Despereaux that isn’t average? Name one thing.')
      + '<p>Here’s another interrupted sentence. The author stops to say <em>as you well know</em>, as if you two are old friends sharing a secret. Take it out, and the sentence still works: <em>Despereaux was in no way average.</em></p>\n'
      + sayit('Read the sentence once with the middle part and once without. Which one sounds more like a storyteller?')
      + journal('Write an interrupted sentence about a character you know. Put the extra part between two commas, like <em>My little brother, as you can imagine, ate all the cookies.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 43&ndash;44', read_body(
    'Read the Pause and Think question first. Then read Chapters 43 and 44 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop at the end of Chapter 43, when Cook shouts, “Who’s there?”</strong> What is Cook making? Why is that a secret? Say it out loud.',
    'Chapters 43 and 44', 'Open your book to Chapter 43. Read Chapters 43 and 44. Chapter 44 ends with Despereaux sitting on the kitchen floor.',
    deco='🍲', book='The Tale of Despereaux') + rw,
    sub='Cook and the Secret Soup')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'How much does Despereaux weigh? How heavy is the spool of thread?',
    'In Chapter 44, what makes Despereaux feel stronger and braver?', 'Despereaux feels stronger because ...',
    'Cook laughs at Despereaux instead of hurting him. How does he feel about that? Why do you think so?', 'Despereaux feels ... I think so because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 13 &middot; LITERARY RESPONSE',
    ww_head('draft your response: theme, evidence, and what it shows', 2, RESPONSE) +
    H('Your theme and evidence', 'Here’s what you wrote last time. Don’t see it? That’s okay. Think of your theme and one thing from the book that proves it.') + host('carry') +
    H('Clara drafts her paragraph', 'Tap <b>Play</b>. Watch Clara add a sentence that explains her evidence. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one explains?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: draft your paragraph', 'Write your theme first. Then your evidence. Then a sentence that starts <em>This shows…</em>') +
    box('journal-writing', 'My literary response', 'In The Tale of Despereaux, ...&#10;For example, in Chapter ..., ...&#10;This shows ...', 'dot-writing', 180, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 13 &middot; Literary Response', sub='Draft')

p.save()
