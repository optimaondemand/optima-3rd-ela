#!/usr/bin/env python3
"""Refresh 1 · Lesson 13.1 (The Tale of Despereaux, Chapters 39-40; Day 1 of week 13). Reads git HEAD, writes
~/g3w01/pristine.

Day 1 of the week: Word Study teaches (Opti's goal → watch → try one together → your turn → So the rule is…).
Show What You Know is morphology. Writer's Workshop: literary response, step 1 (pick a theme), a break from the
made-up story before it's published in week 14.

Accuracy and copyright pass (Planning docs/despereaux_ocr.txt; Ch. 39 = lines 3986-4063, Ch. 40 = 4064-4195):
  - DOL model and fix-it were book retellings; now original sentences about comparing.
  - Copywork printed a 30-word book sentence; now a locating phrase ("He was crying, reader, because he had been
    forgiven.", Ch. 40), which is also an interrupted sentence (the week's mentor idea).
  - Vocabulary used the same cards all week; Day 1 has Chapter 39-40 words: despair, comfort (Ch. 39), forgiveness and
    repent (Ch. 40).
  - Despereaux's "bloody stub" and Gregory's death are told plainly and once.
  - The Writing Connection merges into Writer's Workshop.
  - 7 questions + 2 pause boxes became Chapter Thinking: 1 say-it + 2 graded.
  - Header quote: "I forgive you, Pa." (Ch. 40)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-13-1-despereaux.html'
p = Page(F)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote two theme ideas and picked one.',
    'I wrote my Show What You Know about the prefix non.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 39 and 40 of <em>The Tale of Despereaux</em> and look for clues to the story’s <em>theme</em>.',
    'Grammar:': 'I will find <em>adjectives</em>, the words that describe nouns.',
    'Spelling:': 'I will split long words into <em>closed syllables</em>, like <em>nap · kin</em>.'})
quote_strip(p, '&ldquo;I forgive you, Pa.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 40')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers look for <strong>theme clues</strong>. A theme is a lesson the whole story teaches, like <em>never give up</em>. Watch what characters choose, and what they learn.',
    [('Choice clue:', 'What does Lester ask Despereaux for? What does Despereaux choose?'),
     ('Author clue:', 'What does the author say forgiveness is like?')],
    'Write what Despereaux chooses to do. Then write what you think the author wants you to learn from it.'),
    sub='Theme clues')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('The', 'The sentence starts with a capital.') + ' tiny mouse is ' +
    hl('braver', 'Braver compares two: the mouse and the cat. Add er to compare two things.') + ' than the big ' +
    hl('cat.', 'The sentence ends with a period.'),
    'my brother is tallest than my sister',
    '<strong>M</strong>y brother is <strong>taller</strong> than my sister<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to the end of Chapter 40. Find the sentence <strong>&ldquo;He was crying, reader, because he had been forgiven.&rdquo;</strong> Copy it.</div></div>\n' +
    journal('Copy it. See how the author stops in the middle to talk to you, with <em>reader</em> between two commas? Write your own sentence that stops to talk to your reader, like <em>The cake, reader, was gone in five minutes.</em>') +
    sayit('Who is crying, and why?'),
    sub='Your best handwriting')

# ── Word Study (Day 1 teaches) ──
fill = fill_game([('mfill1', '<strong>nonliving</strong> → base word', 'living'), ('mfill2', '<strong>nonfiction</strong> → base word', 'fiction'),
                  ('mfill3', '<strong>nonsense</strong> → base word', 'sense'), ('mfill4', '<strong>nonstop</strong> → base word', 'stop')]).replace('id="fillinGame"', 'id="morphFillinGame"')
p.set_body('🌱 Morphology: non-',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti take apart a word', 'Tap <b>Play</b>. Watch Opti find the prefix and the base word.') + host('demo', 'morph') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'morph') +
    '<div class="dol-answer" id="morphNotice">\n<p>The prefix <strong>non</strong> means <strong>not</strong>. It goes at the front of a base word: <strong>non + stick = nonstick</strong>, a pan that food does <em>not</em> stick to. Cover the non, and a real word is left.</p>\n</div>\n' +
    H('Your turn: find the base word', 'Cover the non at the front. Type the base word that’s left. Then tap <b>Check My Answers</b>.') + fill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Pick a word with the prefix <em>non</em>. Write its base word, and tell what the whole word means.', placeholder='The word ... has the base word ... It means ...') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'morph'),
    newtitle='🌱 Morphology: Prefix non', sub='Find the base word')

VOC = [('despair', 'A feeling of having no hope.'), ('comfort', 'To help someone feel better when they are sad.'),
       ('forgiveness', 'Choosing to stop being angry at someone who hurt you.'), ('repent', 'To be truly sorry for something wrong you did.')]
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti figure out a word', 'Tap <b>Play</b>. Watch Opti use the sentences to figure out <b>despair</b>.') + host('demo', 'vocab') +
    H('Try one together: hunt for clues', 'Read the sentences. Tap the clue. Then tap what you think <b>comfort</b> means.') +
    '<div class="vocab-grid">\n' + flip_card('comfort', '🤗', '&ldquo;What kind of world is it, Miss Louise, where princesses are taken from right under our noses and queens drop dead and we cannot even take <strong>comfort</strong> in soup?&rdquo; And with this, Cook started to cry.', VOC[1][1]) + '</div>\n' +
    H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') +
    '<div class="vocab-grid">\n' +
    flip_card('forgiveness', '🕊️', '&ldquo;Forgive me,&rdquo; said Lester again. <strong>Forgiveness</strong>, reader, is, I think, something very much like hope and love, a powerful, wonderful thing.', VOC[2][1]) +
    flip_card('repent', '🙇', '&ldquo;You asked me to renounce my sins; I ask you to renounce yours. You wronged me. <strong>Repent</strong>.&rdquo;', VOC[3][1]) +
    '</div>\n' +
    '<div class="callout callout-info" style="margin-top:16px;"><span class="callout-icon">🎯</span><p><strong>Quick Match:</strong> Tap a word, then tap its meaning.</p></div>\n' +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'vocab'),
    sub='Four words from Chapters 39 and 40')

gsort = sort_game('gramSort', None, 'gramSort-score', "gramSortPick(this,'gramSort')", "gramSortDrop(this,'%s','gramSort')",
                  [('a', 'Adjective (describes)'), ('b', 'Noun (a thing or person)')],
                  [('a', 'small'), ('b', 'mouse'), ('a', 'gray'), ('b', 'thread'), ('b', 'kitchen'), ('a', 'brave'), ('b', 'king'), ('a', 'dark')], total=8)
p.set_body('✏️ Grammar: Adjectives and comparing',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Clara and Opti add describing words', 'Tap <b>Play</b>. Watch Clara add adjectives to a sentence.') + host('demo', 'gram') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice">\n<p><strong>The Rule:</strong> An <strong>adjective</strong> describes a noun. It tells what kind, what color or how many: a <em>small</em> mouse, a <em>red</em> thread, <em>three</em> mice. To compare two things, add <strong>er</strong>: <em>smaller</em>. To compare three or more, add <strong>est</strong>: <em>smallest</em>.</p>\n</div>\n' +
    H('Your turn: adjective or noun?', 'Tap a word. Then tap <b>Adjective</b> or <b>Noun</b>.') + gsort +
    H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') +
    journal('Write a sentence about Despereaux with two adjectives in it.'),
    newtitle='✏️ Grammar: Adjectives and comparing', sub='Words that describe')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('c', 'First syllable closed (short vowel)'), ('o', 'First syllable open (long vowel)')],
                  [('c', 'rabbit'), ('o', 'tiger'), ('c', 'basket'), ('o', 'bacon'), ('c', 'kitten'), ('o', 'music'), ('c', 'helmet'), ('o', 'robot')], total=8)
p.set_body('🔠 Spelling: Closed Syllables in Longer Words',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti split a long word', 'Tap <b>Play</b>. Watch Opti split a word between two consonants.') + host('demo', 'spell') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'spell') +
    '<div class="dol-answer" id="spellNotice">\n<p><strong>The Rule:</strong> A <strong>closed syllable</strong> ends in a consonant. The consonant shuts the vowel in, so it says its short sound: <em>nap</em>. When two consonants stand between two vowels, split the word between them: <strong>nap · kin</strong>, <strong>rab · bit</strong>. Spell one closed syllable at a time.</p>\n</div>\n' +
    H('Your turn: closed or open?', 'Say each word. Listen to the first vowel. Tap the word. Then tap the column where it belongs.') + ssort +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'spell'),
    newtitle='🔠 Spelling: Closed syllables', sub='Split between the consonants')

p.drop_activity('🪶 Writing Connection')

# ── Reading ──
p.set_body('📕 Read: Ch. 39&ndash;40', read_body(
    'Read the Pause and Think question first. Then read Chapters 39 and 40 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Despereaux slips out of the pantry to find the king.</strong> What has happened in the castle while he slept? Why does he go to the king? Say it out loud.',
    'Chapters 39 and 40', 'Open your book to Chapter 39. Read Chapters 39 and 40. Some news in Chapter 39 is sad. Chapter 40 ends with Despereaux’s father, Lester, crying.',
    deco='🕊️', book='The Tale of Despereaux'),
    sub='Despereaux Forgives')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What bad news does Despereaux hear Cook and Louise talking about in the kitchen?',
    'Lester asks Despereaux a question. What does he ask? What does Despereaux say, and why?', 'Lester asks ... Despereaux says ... because ...',
    'Despereaux tells the Mouse Council, “You were wrong.” How is he different from the last time he stood before them?', 'Last time, Despereaux ... This time, he ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 13 &middot; LITERARY RESPONSE',
    ww_head('pick a theme: a lesson the story teaches', 0, RESPONSE) +
    H('Clara thinks about a theme', 'Tap <b>Play</b>. Watch Clara turn a one-word idea into a theme. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one is a theme?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: two theme ideas', 'Think about <em>The Tale of Despereaux</em> so far. Write two lessons the story teaches, each as a whole sentence. Then put a star next to the one you want to write about.') +
    box('journal-writing', 'My theme ideas', 'Theme idea 1: ...&#10;Theme idea 2: ...&#10;⭐ I picked: ...', 'dot-writing', 150, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 13 &middot; Literary Response', sub='Pick a theme')

p.save()
