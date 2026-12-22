#!/usr/bin/env python3
"""Refresh 1 · Lesson 8.1 (The Tale of Despereaux, Chapters 1-2; Day 1 of week 8). Reads git HEAD, writes
~/g3w01/pristine.

Day 1 of the week: Word Study teaches (Opti's goal → watch → try one together → your turn → So the rule is…).
Show What You Know is morphology. First week of the made-up story (fictional narrative): Seed Ideas.

Accuracy and copyright pass (Planning docs/despereaux_ocr.txt; Ch. 1 = lines 128-221, Ch. 2 = 223-291):
  - Copywork printed 34 words of the book (lines 167-170); now a locating phrase.
  - Grammar "From the novel" boxes printed two book sentences, one from Chapter 7 (line 655-656, a Day 3 chapter).
    The examples are now Clara's own sentence and original sentences.
  - Vocabulary: the four words came from Chapters 3 and 7 (scurried, handkerchief, oversize), chapters students
    haven't read yet on Day 1. The Day 1 set now comes from Chapters 1-2: sickly (line 254), ridiculous (229),
    disappointment (140-143) and determined (167), each a short real sentence with a What's happening line.
  - DOL model was an appositive-comma sentence; this week's grammar is singular and plural nouns, so the model and
    fix-it are original plural-noun sentences.
  - Spelling sort mixed -less into the kept-e column (useless) while -less is this week's morphology; new words.
  - The header quote "Stories are light…" is from a later chapter (Gregory, week 9); now the Chapter 1 ending.
  - The Writing Connection merges into Writer's Workshop.
  - Reading summary said his relatives make fun of him "while they eat"; it's his aunt and uncle talking about him.
    Now read through the Pause and Think only."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-8-1-despereaux.html'
p = Page(F)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote three character ideas and starred one.',
    'I wrote my Show What You Know about the suffix less.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 1 and 2 of <em>The Tale of Despereaux</em> and notice the first details the author tells me about Despereaux.',
    'Grammar:': 'I will sort <em>singular nouns</em> (one) and <em>plural nouns</em> (more than one), like <em>castle</em> and <em>mice</em>.',
    'Spelling:': 'I will learn when to <em>drop the silent e</em> before an ending, like <em>hope</em> and <em>hoping</em>.'})
quote_swap(p, 'But, reader, he did live. This is his story.')
p.rep('Chapter 15 (coming later in Book the First)', 'Chapter 1')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice how an author <strong>introduces</strong> a character. The first things the author tells you are clues about who that character is.',
    [('Look clue:', 'What does Despereaux look like? What is special about the day he is born?'),
     ('Talk clue:', 'What do the other mice say about him? Are they kind?')],
    'Write one detail the author tells you about Despereaux. Then write what it tells you about him.'),
    sub='How an author introduces a character')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Ella', 'Ella is a name, so it starts with a capital letter.') + ' saw two ' +
    hl('mice', 'More than one mouse is mice. Mouse changes its middle instead of adding s.') + ' and three ' +
    hl('foxes', 'Fox ends in x. Words that end in x, s, ch or sh add es to mean more than one.') + ' near the ' +
    hl('barn.', 'The sentence ends with a period.'),
    'max found three snakes and two mouses in the shed',
    '<strong>M</strong>ax found three snakes and two <strong>mice</strong> in the shed<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 1. Find where the sun shines through the castle window onto the new mouse. It starts <strong>&ldquo;The April sun, weak but determined&hellip;&rdquo;</strong></div></div>\n' +
    journal('Copy the whole sentence. Look for the two commas around <em>weak but determined</em>. Put yours in the same spots.') +
    sayit('The author says the sun placed one golden finger on the little mouse. Can the sun really have a finger? What is she telling you?'),
    sub='Your best handwriting')

# ── Word Study (Day 1 teaches) ──
fill = fill_game([('fill1', '<strong>fearless</strong> → base word', 'fear'), ('fill2', '<strong>endless</strong> → base word', 'end'),
                  ('fill3', '<strong>harmless</strong> → base word', 'harm'), ('fill4', '<strong>pointless</strong> → base word', 'point')])
p.set_body('🌱 Morphology: -less',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti take apart a word', 'Tap <b>Play</b>. Watch Opti find the part at the end of a word.') + host('demo', 'morph') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'morph') +
    '<div class="dol-answer" id="morphNotice">\n<p><strong>The suffix less</strong> means <strong>without</strong>. A cloudless sky is a sky without clouds. It’s the opposite of <strong>ful</strong>, which means full of.</p>\n</div>\n' +
    H('Your turn: find the base word', 'Cover the <b>less</b> at the end. Type the base word that’s left. Then tap <b>Check My Answers</b>.') + fill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('In your own words, what does <em>less</em> mean? Write one word that ends in <em>less</em>, and tell what it means.', placeholder='Less means ... For example, ...') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'morph'),
    newtitle='🌱 Morphology: The suffix less', sub='Less at the end means without')

VOC = [('sickly', 'Sick a lot of the time.'), ('ridiculous', 'So silly or strange that it’s hard to believe.'),
       ('disappointment', 'A sad feeling when things don’t turn out the way you hoped.'), ('determined', 'Not giving up, even when something is hard.')]
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti figure out a word', 'Tap <b>Play</b>. Watch Opti use the sentences to figure out <b>sickly</b>.') + host('demo', 'vocab') +
    H('Try one together: hunt for clues', 'Read the sentence. Tap the clue. Then tap what you think <b>ridiculous</b> means.') +
    '<div class="vocab-grid">\n' + flip_card('ridiculous', '🤨', '&ldquo;It&rsquo;s <strong>ridiculous</strong>. No mouse has ever, ever been this small.&rdquo;', VOC[1][1]) + '</div>\n' +
    H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') +
    '<div class="vocab-grid">\n' +
    flip_card('disappointment', '😞', '&ldquo;All of that work for nothing,&rdquo; said the mother. &hellip; &ldquo;It is such the <strong>disappointment</strong>.&rdquo;', VOC[2][1]) +
    flip_card('determined', '☀️', '&ldquo;The April sun, weak but <strong>determined</strong>, shone through a castle window&hellip;&rdquo;', VOC[3][1]) +
    '</div>\n' +
    '<div class="callout callout-info" style="margin-top:16px;"><span class="callout-icon">🎯</span><p><strong>Quick Match:</strong> Tap a word, then tap its meaning.</p></div>\n' +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC) +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'vocab'),
    sub='Four words from Chapters 1 and 2')

ONE, MORE = ['castle', 'crumb', 'window', 'tooth'], ['mice', 'feet', 'songs', 'children']
gsort = sort_game('gramSort', None, 'gramSort-score', "gramSortPick(this,'gramSort')", "gramSortDrop(this,'%s','gramSort')",
                  [('a', 'One: singular'), ('b', 'More than one: plural')],
                  [('a', ONE[0]), ('b', MORE[0]), ('b', MORE[2]), ('a', ONE[1]), ('b', MORE[1]), ('a', ONE[3]), ('a', ONE[2]), ('b', MORE[3])], total=8)
p.set_body('✏️ Grammar: Singular and plural nouns',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Clara and Opti fix two nouns', 'Tap <b>Play</b>. Watch Clara fix the nouns that mean more than one.') + host('demo', 'gram') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice">\n<p><strong>The Rule:</strong> A <strong>singular</strong> noun names one: <em>a cat</em>. A <strong>plural</strong> noun names more than one: <em>two cats</em>. Most plurals add <strong>s</strong>. Words that end in s, x, ch or sh add <strong>es</strong>: <em>bus, buses</em>. A few change their middle: <em>man, men</em>.</p>\n</div>\n' +
    H('Your turn: one or more than one?', 'Tap a noun. Then tap <b>One</b> or <b>More than one</b>.') + gsort +
    H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') +
    journal('Two plurals in the sort didn’t add s or es. Write them, and write what each one is when there’s only one.'),
    newtitle='✏️ Grammar: One or more than one', sub='Singular and plural nouns')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('d', 'Dropped the e'), ('k', 'Kept the e')],
                  [('d', 'hiding'), ('k', 'lonely'), ('d', 'baked'), ('k', 'useful'), ('k', 'statement'), ('d', 'wider'), ('k', 'safely'), ('d', 'chased')])
p.set_body('🔠 Spelling: Dropping final e before vowel suffix',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti add two endings', 'Tap <b>Play</b>. Watch what happens to the silent e.') + host('demo', 'spell') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'spell') +
    '<div class="dol-answer" id="spellNotice">\n<p><strong>The Rule:</strong> When a word ends in a <strong>silent e</strong>, look at the first letter of the ending. If it’s a <strong>vowel</strong> (like <em>ing</em>, <em>ed</em>, <em>er</em>), drop the e: <em>hope, hoping</em>. If it’s a <strong>consonant</strong> (like <em>ful</em>, <em>ly</em>, <em>less</em>), keep the e: <em>hope, hopeful</em>.</p>\n</div>\n' +
    H('Your turn: sort the words', 'Find the base word in each one. Tap the word. Then tap <b>Dropped the e</b> or <b>Kept the e</b>.') + ssort +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'spell'),
    newtitle='🔠 Spelling: Drop the silent e', sub='Drop it or keep it?')

p.drop_activity('🪶 Writing Connection')   # merged into Writer's Workshop

# ── Reading ──
p.set_body('📕 Read: Chapters 1 &amp; 2', read_body(
    'Read the Pause and Think question first. Then read Chapters 1 and 2 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop at the end of Chapter 1.</strong> Despereaux’s father says he won’t live. What does the author tell you, the reader, right after that? Say it out loud.',
    'Chapters 1 and 2', 'Open your book to Chapter 1. Read Chapters 1 and 2. Chapter 2 ends with Despereaux listening to a sweet sound.',
    deco='🐭', book='The Tale of Despereaux'),
    sub='A Mouse Is Born')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'How is Despereaux different from the other mice, even on the day he is born?',
    'What do Aunt Florence and Uncle Alfred say about Despereaux? Is it kind? Tell why or why not.', 'Aunt Florence says ... It is (not) kind because ...',
    'What sound does Despereaux hear in Chapter 2? What does his family want him to do instead?', 'Despereaux hears ... His family wants him to ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 8 &middot; SEED IDEAS',
    ww_head('find a character who is different from everyone else', 0, FICTION) +
    H('Clara finds her character', 'Tap <b>Play</b>. Watch Clara turn a plain idea into a character you want to read about. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which character is unusual?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: three character ideas', 'Write three character ideas, one on each line. Tell who it is and what makes them different. Put a star <b>*</b> at the start of the one you like best.') +
    box('journal-writing', 'My character ideas', 'A ... who ...&#10;A ... who ...&#10;A ... who ...', 'dot-writing', 130, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 8 &middot; Seed Ideas', sub='Find your unusual character')

p.save()
