#!/usr/bin/env python3
"""Refresh 1 · Lesson 11.1 (The Tale of Despereaux, Chapters 24-25; Day 1 of week 11, Book the Third begins). Reads
git HEAD, writes ~/g3w01/pristine.

Day 1 of the week: Word Study teaches (Opti's goal → watch → try one together → your turn → So the rule is…).
Show What You Know is morphology. Writer's Workshop: Revise (cause and effect).

Accuracy and copyright pass (Planning docs/despereaux_ocr.txt; Ch. 24 = lines 2448-2508, Ch. 25 = 2509-2565):
  - Copywork printed a book passage; now a locating phrase (the end of Chapter 25).
  - Vocabulary used the same four cards all week (clout, deaf, servant, tablecloth). Day 1 now has Chapter 24-25 words:
    resemble, unconcerned, billowing (Ch. 24-25) and duty (Ch. 24).
  - Mig's hard start (her mother dies, her father sells her, Uncle hits her ears) is told plainly and briefly. "Clout"
    is explained as a hard hit on the ear; it is never a game word or a DOL/grammar example.
  - Grammar "From the novel" boxes printed book sentences; now Clara's sentence and original sentences.
  - The Writing Connection merges into Writer's Workshop.
  - 7 questions + 2 pause boxes became Chapter Thinking: 1 say-it + 2 graded."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-11-1-despereaux.html'
p = Page(F)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I revised one part of my story to show what caused it.',
    'I wrote my Show What You Know about the suffix ness.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 24 and 25 of <em>The Tale of Despereaux</em> and tell what causes what in Mig’s life.',
    'Grammar:': 'I will sort sentences by <em>subject-verb agreement</em>: one subject or more than one.',
    'Spelling:': 'I will tell a <em>possessive</em>, like <em>Mig’s</em>, from a <em>plural</em>, like <em>sheep</em> or <em>ears</em>.'})
quote_strip(p, '&ldquo;Reader, it is your duty.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 24')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers track <strong>cause and effect</strong>. A cause is why something happens. An effect is what happens because of it. This week, Book the Third goes back in time to tell the story of a girl named Miggery Sow.',
    [('Cause clue:', 'Why do Mig’s ears stop working well?'),
     ('Effect clue:', 'What happens because Mig can’t hear well?')],
    'Pick one thing that happens to Mig. Write what caused it, and what happened because of it.'),
    sub='Cause and effect')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('The', 'A sentence starts with a capital letter.') + ' ' +
    hl('puppy wags', 'Puppy is one, so the verb gets an s: wags.') + ' its tail when the ' +
    hl('kids come', 'Kids is more than one, so the verb has no s: come.') + ' ' +
    hl('home.', 'The sentence ends with a period.'),
    'the birds sings in the tree every morning',
    '<strong>T</strong>he birds <strong>sing</strong> in the tree every morning<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to the end of Chapter 25. Find the short sentence <strong>&ldquo;This is what is known as a vicious circle.&rdquo;</strong> Copy it and the sentence after it.</div></div>\n' +
    journal('Copy both sentences. A vicious circle is when one bad thing causes another, and that one causes the first thing again. Write about a circle like that, like <em>I was tired, so I was grumpy, so I couldn’t sleep, so I was tired.</em>') +
    sayit('In Mig’s vicious circle, what keeps going around and around?'),
    sub='Your best handwriting')

# ── Word Study (Day 1 teaches) ──
fill = fill_game([('fill1', '<strong>sickness</strong> → base word', 'sick'), ('fill2', '<strong>weakness</strong> → base word', 'weak'),
                  ('fill3', '<strong>loudness</strong> → base word', 'loud'), ('fill4', '<strong>brightness</strong> → base word', 'bright')])
p.set_body('🌱 Morphology: -ness',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti take apart a word', 'Tap <b>Play</b>. Watch Opti find the part at the end of a word.') + host('demo', 'morph') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'morph') +
    '<div class="dol-answer" id="morphNotice">\n<p><strong>The suffix ness</strong> goes at the end of a word. It turns a describing word into a thing: <strong>the state of being</strong> that way. <em>Sad</em> is how you feel. <em>Sadness</em> is the feeling itself.</p>\n</div>\n' +
    H('Your turn: find the base word', 'Cover the <b>ness</b> at the end. Type the base word that’s left. Then tap <b>Check My Answers</b>.') + fill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('In your own words, what does <em>ness</em> do to a word? Write one word that ends in <em>ness</em>, and tell what it means.', placeholder='Ness ... For example, ...') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'morph'),
    newtitle='🌱 Morphology: The suffix ness', sub='Ness at the end makes a thing')

VOC = [('resemble', 'To look like something else.'), ('unconcerned', 'Not caring or worrying about something.'),
       ('billowing', 'Puffing out in the wind, like a sail.'), ('duty', 'Something you must do because it’s your job.')]
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti figure out a word', 'Tap <b>Play</b>. Watch Opti use the sentence to figure out <b>resemble</b>.') + host('demo', 'vocab') +
    H('Try one together: hunt for clues', 'Read the sentence. Tap the clue. Then tap what you think <b>unconcerned</b> means.') +
    '<div class="vocab-grid">\n' + flip_card('unconcerned', '🤷', '&hellip;Uncle seemed to be as entirely <strong>unconcerned</strong> with what Mig wanted as her mother and father had been.', VOC[1][1]) + '</div>\n' +
    H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') +
    '<div class="vocab-grid">\n' +
    flip_card('billowing', '🚩', 'Mig watched her father walk away, the red tablecloth <strong>billowing</strong> out behind him.', VOC[2][1]) +
    flip_card('duty', '📕', 'You must, frightened though you may be, read on and see for yourself. Reader, it is your <strong>duty</strong>.', VOC[3][1]) +
    '</div>\n' +
    '<div class="callout callout-info" style="margin-top:16px;"><span class="callout-icon">🎯</span><p><strong>Quick Match:</strong> Tap a word, then tap its meaning.</p></div>\n' +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'vocab'),
    sub='Four words from Chapters 24 and 25')

gsort = sort_game('gramSort', None, 'gramSort-score', "gramSortPick(this,'gramSort')", "gramSortDrop(this,'%s','gramSort')",
                  [('a', 'One: the verb gets an s'), ('b', 'More than one: no s')],
                  [('a', 'Mig hopes'), ('b', 'the sheep eat'), ('b', 'the soldiers ride'), ('a', 'Uncle laughs'), ('a', 'the princess waves'), ('b', 'the horses prance'), ('b', 'the girls sing'), ('a', 'Louise shouts')], total=8)
p.set_body('✏️ Grammar: Subject-verb agreement',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Clara and Opti fix two verbs', 'Tap <b>Play</b>. Watch Clara make each verb match its subject.') + host('demo', 'gram') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice">\n<p><strong>The Rule:</strong> The verb has to <strong>agree</strong> with its subject. When the subject is <strong>one</strong> (he, she, it, Mig), the verb usually ends in <strong>s</strong>: <em>Mig hopes</em>. When the subject is <strong>more than one</strong> (they, the girls), the verb has <strong>no s</strong>: <em>the girls hope</em>.</p>\n</div>\n' +
    H('Your turn: one or more than one?', 'Tap a phrase. Then tap the column where it belongs.') + gsort +
    H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') +
    journal('Write one sentence about Mig with a verb that ends in s. Then write one about the sheep with a verb that has no s.'),
    newtitle='✏️ Grammar: Subject-verb agreement', sub='Make the verb match')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('p', 'Shows who owns it (’s)'), ('m', 'Just more than one (s)')],
                  [('p', 'Mig’s ears'), ('m', 'two hens'), ('p', 'Uncle’s hut'), ('m', 'many sheep'), ('m', 'three kettles'), ('p', 'the king’s men'), ('m', 'some cigarettes'), ('p', 'the girl’s hand')])
p.set_body('🔠 Spelling: Possessives vs. plurals',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti spell two words', 'Tap <b>Play</b>. Watch Opti decide: owner, or more than one?') + host('demo', 'spell') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'spell') +
    '<div class="dol-answer" id="spellNotice">\n<p><strong>The Rule:</strong> A <strong>plural</strong> means more than one, and it has <strong>no apostrophe</strong>: <em>two cats</em>. A <strong>possessive</strong> shows who owns something, so it gets an <strong>apostrophe and s</strong>: <em>the cat’s bowl</em>. Some plurals don’t end in s at all, like <em>sheep</em>.</p>\n</div>\n' +
    H('Your turn: sort the phrases', 'Read each phrase. Tap it. Then tap <b>Shows who owns it</b> or <b>Just more than one</b>.') + ssort +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'spell'),
    newtitle='🔠 Spelling: Possessive or plural?', sub='Owner, or more than one?')

p.drop_activity('🪶 Writing Connection')   # merged into Writer's Workshop

# ── Reading ──
p.set_body('📕 Read: Ch. 24&ndash;25', read_body(
    'Read the Pause and Think question first. Then read Chapters 24 and 25 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Mig’s father walks away.</strong> What three things does he get? Where have you seen one of them before in this book? Say it out loud.',
    'Chapters 24 and 25', 'Open your book to Chapter 24. Book the Third starts here, years before Despereaux and Roscuro were born. Read Chapters 24 and 25. Some parts are sad. Chapter 25 ends with the vicious circle.',
    deco='🐑', book='The Tale of Despereaux'),
    sub='Miggery Sow')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Who is Miggery Sow named after?',
    'Mig’s father walks away with a red tablecloth. Where else in the book have you seen a red tablecloth? What does that tell you?', 'I saw a red tablecloth when ... This tells me ...',
    'Explain Mig’s vicious circle. What causes what? Use the word <em>because</em>.', 'Mig can’t hear well because ... Because she can’t hear, ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 11 &middot; REVISE',
    ww_head('show what causes something in your story', 3, FICTION) +
    H('Your draft', 'Here’s the beginning and middle you drafted last week. Don’t see them? That’s okay. Think about one part of your story.') + host('carry') +
    H('Clara shows the cause', 'Tap <b>Play</b>. Watch Clara add a reason to one part of her story. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one shows the cause?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: add the cause', 'Pick one part of your story where something just happens. Rewrite it so the reader knows why. Use <em>because</em> or <em>so</em>.') +
    box('journal-writing', 'My revised part: the cause', 'Before: ...&#10;After: ... because ...', 'dot-writing', 150, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 11 &middot; Revise', sub='Show what caused it')

p.save()
