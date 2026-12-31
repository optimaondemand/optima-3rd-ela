#!/usr/bin/env python3
"""Refresh 1 · Lesson 12.2 (The Tale of Despereaux, Chapters 33-34). Reads git HEAD, writes ~/g3w01/pristine.

Day 2: Word Study is Opti's reminder, then practice. Show What You Know is grammar.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 33 = lines 3290-3457, Ch. 34 = 3458-3568):
  - Copywork printed a book passage; now a locating phrase ("Reader, he scurried…", Ch. 34).
  - Poetry: Christina Rossetti, "Who Has Seen the Wind?" (Sing-Song, 1872, public domain), checked and kept.
  - Vocabulary repeated the week's four cards. Day 2 has its own Chapter 33-34 words: aspirations, triumph, diabolical
    (Ch. 33) and skedaddle (Ch. 34).
  - Read like a writer keeps the scope's mentor sentence, "We two are perfectly suited, each to the other." (Ch. 33,
    9 words); the 3 RWM text boxes become say-it and journal lines.
  - Chapter 34 (Cook's "kill 'em" and the knife that takes Despereaux's tail) is told briefly: "Mig cuts off his tail,
    and he escapes into the pantry." Cook's lines aren't quoted.
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "A rat who knows my name!" (Ch. 33)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-12-2-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I used my setting to show a feeling.',
    'I wrote my Show What You Know about punctuating dialogue.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 33 and 34 of <em>The Tale of Despereaux</em> and tell where each part happens.',
    'Grammar:': 'I will pick the sentence where the <em>dialogue</em> is punctuated right.',
    'Spelling:': 'I will pick the right spelling for long words with suffixes.'})
quote_strip(p, '&ldquo;A rat who knows my name!&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 33')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice when the <strong>setting changes</strong>. In these chapters, the story moves from the dark dungeon stairs to the bright kitchen. Each place feels different.',
    [('Stairs clue:', 'Where does Roscuro talk to Mig? What light is there?'),
     ('Kitchen clue:', 'What does Despereaux see when he lands in the kitchen?')],
    'Write the two places. Then write one detail that shows how each one feels.'),
    sub='When the setting changes')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Grandpa', 'Grandpa is used as a name, so it needs a capital.') + ' said, ' +
    hl('“Look', 'A comma goes after said. Quotation marks go before the first spoken word, and it starts with a capital.') + ' at the ' +
    hl('stars.”', 'The period goes inside the closing quotation marks.'),
    'where is my hat asked lily',
    '<strong>&ldquo;W</strong>here is my hat<strong>?&rdquo;</strong> asked <strong>L</strong>ily<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book near the end of Chapter 34. Find <strong>&ldquo;Reader, he scurried.&rdquo;</strong> Copy it and the next three short sentences.</div></div>\n' +
    journal('Copy all four. They’re short and quick, like a mouse running. Write three short, quick sentences about something fast, like <em>The cat pounced. She missed. The bug flew away.</em>') +
    sayit('Why do you think the author uses such short sentences here?'),
    sub='Your best handwriting')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 &ldquo;Who Has Seen the Wind?&rdquo; by Christina Rossetti (1872)</div>\n'
        '<p style="font-size:18px;">Who has seen the wind?<br>Neither I nor you:<br>But when the leaves hang trembling<br>The wind is passing thro&rsquo;.</p>\n'
        '<p style="font-size:18px;">Who has seen the wind?<br>Neither you nor I:<br>But when the trees bow down their heads<br>The wind is passing by.</p>\n'
        '<p style="font-size:15px;color:#5A6888;"><strong>Thro’</strong> is an old way to write <strong>through</strong>.</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the poem out loud two times. Listen for the question that comes back.') + POEM +
    '<p>The poet asks the same question two times: <strong>Who has seen the wind?</strong> And the second and fourth lines of each part rhyme: <strong>you</strong> and <strong>thro’</strong>, <strong>I</strong> and <strong>by</strong>. The repeated question and the rhyme make the poem feel like a song.</p>\n' +
    sayit('Nobody can see the wind. So how do we know it’s there? Find the two clues in the poem.'),
    sub='Rhymed verse, and a question repeated')

# ── Word Study (Day 2: Opti's reminder, then practice) ──
p.set_body('🌱 Morphology: base + suffix',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Find its base word and suffix. Then tap what it means.') +
    match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick',
               [('fearless', 'without fear'), ('painter', 'one who paints'), ('softly', 'in a soft way'), ('colorful', 'full of color')], order='CADB'),
    newtitle='🌱 Morphology: Base word + suffix', sub='Match each word to its meaning')

VOC = [('aspirations', 'Big hopes and dreams for what you want to be.'), ('triumph', 'A big win or success.'),
       ('diabolical', 'Very wicked and evil.'), ('skedaddle', 'To run away fast.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('aspirations', '🌟', '&ldquo;<strong>Aspirations</strong>, my dear, are those things that would make a serving girl wish to be a princess.&rdquo;', VOC[0][1]) +
         flip_card('triumph', '🏆', '&ldquo;Perhaps it is time for you to make the acquaintance of <strong>triumph</strong> and glory.&rdquo;', VOC[1][1]) +
         flip_card('diabolical', '😈', '&hellip;his <strong>diabolical</strong> plan to bring the princess to darkness.', VOC[2][1]) +
         flip_card('skedaddle', '🐭', '&ldquo;Little meecy,&rdquo; she said, &ldquo;ain&rsquo;t you going to <strong>skedaddle</strong>?&rdquo;', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='DCAB'),
    sub='Four words from Chapters 33 and 34')

GROWS = [('gspot1', ['“Gor,” said Mig.', '“Gor” said Mig.'], '“Gor,” said Mig.'),
         ('gspot2', ['Roscuro said “How do you do?”', 'Roscuro said, “How do you do?”'], 'Roscuro said, “How do you do?”'),
         ('gspot3', ['“A rat with manners!” said Mig.', '“A rat with manners”! said Mig.'], '“A rat with manners!” said Mig.'),
         ('gspot4', ['“you must clear the tray,” said Cook.', '“You must clear the tray,” said Cook.'], '“You must clear the tray,” said Cook.')]
p.set_body('✏️ Grammar: Punctuating dialogue',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> Quotation marks go around the exact words. The first spoken word gets a capital. A comma, question mark or exclamation point goes <strong>inside</strong> the closing marks: <em>“Hi,” said Max.</em></p></div>\n' +
    H('Your turn: which one is right?', 'Both lines have the same words. Read both. Tap the one that’s punctuated right.') +
    '<div class="spotter-game g3-chips" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Where do the quotation marks go? Where does the comma go? Write one thing Roscuro says to Mig, punctuated the right way.', placeholder='The quotation marks go ... The comma goes ... “...,” said Roscuro.'),
    newtitle='✏️ Grammar: Punctuating dialogue', sub='Pick the right one')

SROWS = [('spell1', ['hopefull', 'hopeful'], 'hopeful'), ('spell2', ['careless', 'carless'], 'careless'),
         ('spell3', ['enjoyment', 'enjoymint'], 'enjoyment'), ('spell4', ['sadnes', 'sadness'], 'sadness')]
p.set_body('🔠 Spelling: Multisyllabic words with familiar suffixes',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: tap the right spelling', 'Find the base word. Then check the suffix. Tap the word that’s spelled right.') +
    '<div class="spotter-game g3-chips" id="spellGame">\n' + spot_rows(SROWS) + '</div>\n',
    newtitle='🔠 Spelling: Long words with suffixes', sub='Which spelling is right?')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read Roscuro’s words out loud. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s words (Chapter 33)</div><div class="task-sentence">&ldquo;We two are perfectly suited, each to the other.&rdquo;</div></div>\n'
      + sayit('Who is Roscuro talking to? Why does he say they are perfectly suited?')
      + '<p>Read it out loud again, slowly: <em>We two… each to the other.</em> Roscuro sounds polite and fancy, like a gentleman. But he’s a rat with a plan. The fancy words are how he wins Mig over. The author lets you hear how he talks, so you can tell what kind of character he is.</p>\n'
      + sayit('Mig talks very differently from Roscuro. Say one thing Mig says, the way she would say it.')
      + journal('Write one line that a sneaky character might say to sound very polite. Punctuate it with quotation marks.'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 33&ndash;34', read_body(
    'Read the Pause and Think question first. Then read Chapters 33 and 34 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop at the end of Chapter 33.</strong> What does Roscuro promise Mig? Who is hiding in the napkin, listening? Say it out loud.',
    'Chapters 33 and 34', 'Open your book to Chapter 33. Read Chapters 33 and 34. Chapter 33 is the end of Book the Third, and Chapter 34 begins Book the Fourth. In Chapter 34, Despereaux escapes, but he loses his tail.',
    deco='🍽️', book='The Tale of Despereaux') + rw,
    sub='The Napkin Moves')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Why can Mig hear Roscuro so well, when she can’t hear other people?',
    'Roscuro promises Mig something. What is it? Why does Mig want it so much?', 'Roscuro promises ... Mig wants it because ...',
    'In Chapter 34, Despereaux lands in the bright kitchen. How is it different from the dungeon? Use one detail from each place.', 'The dungeon is ... But the kitchen ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 12 &middot; REVISE',
    ww_head('use your setting to show a feeling', 3, FICTION) +
    H('Your setting details', 'Here’s what you wrote. Don’t see it? That’s okay. Think about the scariest or saddest part of your story.') + host('carry') +
    H('Clara makes the setting match the feeling', 'Tap <b>Play</b>. Watch Clara change the setting so it feels like the worst moment. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which setting feels scary?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: a setting that shows a feeling', 'Pick one moment in your story. Add setting details that make the reader feel what your character feels.') +
    box('journal-writing', 'My setting that shows a feeling', 'The feeling: ...&#10;My setting details: ...', 'dot-writing', 150, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 12 &middot; Revise', sub='A setting with a feeling')

p.save()
