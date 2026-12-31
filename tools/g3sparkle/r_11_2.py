#!/usr/bin/env python3
"""Refresh 1 · Lesson 11.2 (The Tale of Despereaux, Chapters 26-27). Reads git HEAD, writes ~/g3w01/pristine.

Day 2: Word Study is Opti's reminder, then practice. Show What You Know is grammar.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 26 = lines 2566-2660, Ch. 27 = 2661-2713):
  - Copywork printed a book passage; now a locating phrase ("hope is like love", Ch. 26).
  - Poetry: Robert Louis Stevenson, "The Swing" (A Child's Garden of Verses, 1885, public domain), first stanza, checked
    and kept. (The old note said "shining armour"; American spelling now.)
  - Vocabulary repeated the week's four cards. Day 2 has its own Chapter 26-27 words: horizon, daintily, slumbering
    (Ch. 26) and nonsense (Ch. 27).
  - Read like a writer keeps the book's sentence "She thought for a moment that it was the sun." (Ch. 26, 10 words);
    the 3 RWM text boxes become say-it and journal lines.
  - Uncle's insults ("ugly, dumb thing") are not quoted; "Uncle laughs at her" is enough.
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "For the first time in her life, reader, Mig hoped." (Ch. 26)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-11-2-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I revised my story so one event causes the next.',
    'I wrote my Show What You Know about subject-verb agreement.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 26 and 27 of <em>The Tale of Despereaux</em> and tell what causes Mig to start hoping.',
    'Grammar:': 'I will pick the verb that <em>agrees</em> with its subject.',
    'Spelling:': 'I will pick the right spelling: a <em>possessive</em> with ’s, or a <em>plural</em>.'})
quote_strip(p, '&ldquo;For the first time in her life, reader, Mig hoped.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 26')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers ask what <strong>causes</strong> a character to change. On her seventh birthday, Mig sees something that makes her feel something new.',
    [('Cause clue:', 'What does Mig see in the field?'),
     ('Effect clue:', 'What new feeling does it light up inside her?')],
    'Write what Mig sees. Then write how it changes her. Use the word <em>because</em>.'),
    sub='What causes a change?')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('My', 'A sentence starts with a capital letter.') + ' ' +
    hl('brother plays', 'Brother is one, so the verb gets an s: plays.') + ' soccer on ' +
    hl('Saturday.', 'Days of the week start with a capital letter. The sentence ends with a period.'),
    'the dogs barks at the mail carrier on monday',
    '<strong>T</strong>he dogs <strong>bark</strong> at the mail carrier on <strong>M</strong>onday<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 26. Find the sentence that begins <strong>&ldquo;And hope is like love&hellip;&rdquo;</strong> Copy the whole sentence.</div></div>\n' +
    journal('Copy the sentence. The author says hope is like love, and then gives three describing words. Write your own: <em>___ is like ___: a ___, ___, ___ thing.</em>') +
    sayit('What does Mig feel for the first time in her life?'),
    sub='Your best handwriting')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 &ldquo;The Swing&rdquo; by Robert Louis Stevenson (1885), first stanza</div>\n'
        '<p style="font-size:18px;">How do you like to go up in a swing,<br>Up in the air so blue?<br>Oh, I do think it the pleasantest thing<br>Ever a child can do!</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the poem out loud two times. Listen to the last word of each line.') + POEM +
    '<p>Listen to the ends of the lines: <strong>swing</strong> and <strong>thing</strong>, <strong>blue</strong> and <strong>do</strong>. When line endings sound alike, the poem is <strong>rhymed verse</strong>. Free verse, like the poems you read last week, doesn’t rhyme.</p>\n' +
    sayit('Say the four last words out loud. Which two rhyme? Which other two rhyme?'),
    sub='Rhymed verse: words that chime')

# ── Word Study (Day 2: Opti's reminder, then practice) ──
p.set_body('🌱 Morphology: -ness',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word that ends in ness. Then tap what it means.') +
    match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick',
               [('kindness', 'being kind'), ('fairness', 'being fair'), ('illness', 'being sick'), ('stillness', 'being quiet and not moving')], order='CADB'),
    newtitle='🌱 Morphology: The suffix ness', sub='Match each ness word to its meaning')

VOC = [('horizon', 'The line far away where the land seems to meet the sky.'), ('daintily', 'In a small, careful, delicate way.'),
       ('slumbering', 'Sleeping, or quietly waiting to wake up.'), ('nonsense', 'Silly talk that doesn’t make sense.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('horizon', '🌅', '&hellip;she saw something glittering and glowing on the <strong>horizon</strong>.', VOC[0][1]) +
         flip_card('daintily', '🐴', '&hellip;a white horse that picked up its legs very high and set them down very <strong>daintily</strong>.', VOC[1][1]) +
         flip_card('slumbering', '💤', 'Looking at the royal family had awakened some deep and <strong>slumbering</strong> need in her&hellip;', VOC[2][1]) +
         flip_card('nonsense', '🙄', '&ldquo;Do ye want a good clout to the ear for such <strong>nonsense</strong>?&rdquo;', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='DCAB'),
    sub='Four words from Chapters 26 and 27')

GROWS = [('gspot1', ['wants', 'want'], 'wants'), ('gspot2', ['ride', 'rides'], 'ride'),
         ('gspot3', ['wave', 'waves'], 'waves'), ('gspot4', ['laugh', 'laughs'], 'laughs')]
p.set_body('✏️ Grammar: Subject-verb agreement',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> One subject? The verb usually ends in <strong>s</strong>: <em>Mig hopes</em>. More than one? <strong>No s</strong>: <em>the girls hope</em>.</p></div>\n' +
    H('Your turn: tap the verb that agrees', 'Each sentence is true about the book. Read the subject. Then tap the verb that matches it.') +
    '<div class="spotter-game g3-chips" id="grammarGame">\n' +
    '<p style="font-size:17px;margin:10px 0 2px;"><strong>Mig</strong> ___ to be a princess.</p>\n' + spot_rows(GROWS[:1]) +
    '<p style="font-size:17px;margin:10px 0 2px;">The <strong>knights</strong> ___ past the field.</p>\n' + spot_rows(GROWS[1:2]) +
    '<p style="font-size:17px;margin:10px 0 2px;">The <strong>princess</strong> ___ to Mig.</p>\n' + spot_rows(GROWS[2:3]) +
    '<p style="font-size:17px;margin:10px 0 2px;"><strong>Uncle</strong> ___ at Mig’s wish.</p>\n' + spot_rows(GROWS[3:]) +
    '</div>\n' +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('How do you know if a verb should end in s? Write one sentence about the princess and one about the knights.', placeholder='When the subject is one, ... The princess ... The knights ...'),
    newtitle='✏️ Grammar: Subject-verb agreement', sub='Pick the verb that matches')

SROWS = [('spell1', ['the horse’s legs', 'the horses legs'], 'the horse’s legs'), ('spell2', ['two crown’s', 'two crowns'], 'two crowns'),
         ('spell3', ['Uncles kettle', 'Uncle’s kettle'], 'Uncle’s kettle'), ('spell4', ['many knights', 'many knight’s'], 'many knights')]
p.set_body('🔠 Spelling: Possessives vs. plurals',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: tap the right spelling', 'Ask: does it show who owns something, or does it just mean more than one? Tap the one that’s spelled right.') +
    '<div class="spotter-game g3-chips" id="spellGame">\n' + spot_rows(SROWS) + '</div>\n',
    newtitle='🔠 Spelling: Possessive or plural?', sub='Which spelling is right?')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence (Chapter 26)</div><div class="task-sentence">&ldquo;She thought for a moment that it was the sun.&rdquo;</div></div>\n'
      + sayit('What is the bright thing Mig sees? Why might she think it’s the sun?')
      + '<p>The author doesn’t tell you right away what Mig sees. First she lets you think what Mig thinks: <em>the sun</em>. Then she shows you it’s the royal family, glittering. That tells you how bright they are, and how amazing they look to a girl who has never seen anything beautiful.</p>\n'
      + sayit('Have you ever thought something was one thing, and it turned out to be something else?')
      + journal('Write a sentence where someone thinks they see one thing, but it’s really another. For example: <em>For a moment, I thought the white shape in the yard was a ghost. It was a sheet on the line.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 26&ndash;27', read_body(
    'Read the Pause and Think question first. Then read Chapters 26 and 27 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when the royal family has passed Mig in the field.</strong> What does the Pea do? What does Mig do at first, and what does she do later? Say it out loud.',
    'Chapters 26 and 27', 'Open your book to Chapter 26. Read Chapters 26 and 27. Chapter 27 ends when Uncle asks who ever asked Mig what she wanted.',
    deco='👑', book='The Tale of Despereaux') + rw,
    sub='Mig Sees the Royal Family')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What does Mig see in the field on her seventh birthday?',
    'Seeing the royal family causes a change in Mig. What new feeling does she have? Use a detail from Chapter 26.', 'Seeing the royal family makes Mig feel ... because ...',
    'Mig tells Uncle she wishes to be a princess. What does Uncle do? Why do you think he does that?', 'Uncle ... I think he does that because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 11 &middot; REVISE',
    ww_head('make one event cause the next', 3, FICTION) +
    H('Your draft and your revision', 'Here’s what you wrote. Don’t see it? That’s okay. Think about the middle of your story.') + host('carry') +
    H('Clara links her events', 'Tap <b>Play</b>. Watch Clara connect two events so one causes the other. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which events are linked?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: link two events', 'Find two events in your story that sit next to each other. Rewrite them so the first one causes the second.') +
    box('journal-writing', 'My linked events', 'Because ..., ...&#10;So ...', 'dot-writing', 150, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 11 &middot; Revise', sub='One event causes the next')

p.save()
