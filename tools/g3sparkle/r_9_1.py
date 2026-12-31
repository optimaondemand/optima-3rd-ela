#!/usr/bin/env python3
"""Refresh 1 · Lesson 9.1 (The Tale of Despereaux, Chapters 8-9; Day 1 of week 9). Reads git HEAD, writes
~/g3w01/pristine.

Day 1 of the week: Word Study teaches (Opti's goal → watch → try one together → your turn → So the rule is…).
Show What You Know is morphology. Writer's Workshop: Develop (the made-up story's problem).

Accuracy and copyright pass (Planning docs/despereaux_ocr.txt; Ch. 8 = lines 753-822, Ch. 9 = 826-906):
  - Copywork printed 23 words of Chapter 8 (lines 765-770); now a locating phrase.
  - Grammar "From the novel" boxes printed two book sentences, one from Chapter 13 (line 1282, a Day 3 chapter);
    the examples are now Clara's sentence and original sentences.
  - Vocabulary used the same four cards all week, from Chapters 10-14 (sacred, dungeon, darkness, whisper). Day 1 now
    has Chapter 8-9 words: commanding (870-872), endangers (776-777), assurance (836-843) and drooping (768-769).
  - DOL model was a compound sentence about Furlough's whiskers (not in the book); now an original possessive sentence.
  - The header quote "Stories are light…" is Chapter 15 (Day 4); now Despereaux's line from Chapter 9.
  - The Writing Connection merges into Writer's Workshop.
  - Reading Q5 asked for a -less word (last week's suffix) and the page had 7 questions + 2 pause boxes; now
    Chapter Thinking: 1 say-it + 2 graded."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-9-1-despereaux.html'
p = Page(F)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote what my character wants and what stands in the way.',
    'I wrote my Show What You Know about the prefix dis.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 8 and 9 of <em>The Tale of Despereaux</em> and tell what each character wants.',
    'Grammar:': 'I will sort <em>possessive nouns</em>, like <em>Lester’s drum</em>, from plural nouns, like <em>two spools</em>.',
    'Spelling:': 'I will learn when to <em>change y to i</em> before an ending, like <em>hurry</em> and <em>hurried</em>.'})
quote_strip(p, '&ldquo;There is somebody who loves me.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 9')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers ask: what does a character <strong>want</strong>? Every character in a story is chasing something. Then ask: what is in the way?',
    [('Want clue:', 'What does the Mouse Council want to do about Despereaux?'),
     ('In-the-way clue:', 'What does Despereaux want? What is in his way?')],
    'Pick one character from Chapters 8 and 9. Write what they want and what is in their way.'),
    sub='What does a character want?')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Maya’s', 'Maya is a name, so it starts with a capital. The ’s shows the brother belongs to Maya.') + ' brother found the ' +
    hl('cat’s', 'The ’s shows the toy belongs to the cat.') + ' toy under the ' +
    hl('couch.', 'The sentence ends with a period.'),
    'jacks dog chewed his sisters shoe',
    '<strong>J</strong>ack<strong>’s</strong> dog chewed his sister<strong>’s</strong> shoe<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 8. Find the two sentences in a row that both start <strong>&ldquo;They listened&hellip;&rdquo;</strong></div></div>\n' +
    journal('Copy both sentences. Then write your own two sentences that start the same way, like <em>We waited…</em>') +
    sayit('The first sentence tells what the mice look like. The second tells how they feel. Which words tell you each one?'),
    sub='Your best handwriting')

# ── Word Study (Day 1 teaches) ──
fill = fill_game([('fill1', '<strong>distrust</strong> → base word', 'trust'), ('fill2', '<strong>disloyal</strong> → base word', 'loyal'),
                  ('fill3', '<strong>disconnect</strong> → base word', 'connect'), ('fill4', '<strong>disorder</strong> → base word', 'order')])
p.set_body('🌱 Morphology: dis-',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti take apart a word', 'Tap <b>Play</b>. Watch Opti find the part at the front of a word.') + host('demo', 'morph') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'morph') +
    '<div class="dol-answer" id="morphNotice">\n<p><strong>The prefix dis</strong> goes at the front of a word. It means <strong>not</strong> or <strong>the opposite of</strong>. To disagree is to not agree. The base word keeps its spelling.</p>\n</div>\n' +
    H('Your turn: find the base word', 'Cover the <b>dis</b> at the front. Type the base word that’s left. Then tap <b>Check My Answers</b>.') + fill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('In your own words, what does <em>dis</em> mean? Write one word that starts with <em>dis</em>, and tell what it means.', placeholder='Dis means ... For example, ...') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'morph'),
    newtitle='🌱 Morphology: The prefix dis', sub='Dis at the front means not')

VOC = [('commanding', 'Giving an order that must be followed.'), ('endangers', 'Puts someone in danger.'),
       ('assurance', 'A promise that something will be okay.'), ('drooping', 'Hanging down low.')]
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti figure out a word', 'Tap <b>Play</b>. Watch Opti use the sentences to figure out <b>commanding</b>.') + host('demo', 'vocab') +
    H('Try one together: hunt for clues', 'Read the sentence. Tap the clue. Then tap what you think <b>endangers</b> means.') +
    '<div class="vocab-grid">\n' + flip_card('endangers', '⚠️', '&ldquo;His behavior <strong>endangers</strong> us all. Humans cannot be trusted.&rdquo;', VOC[1][1]) + '</div>\n' +
    H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') +
    '<div class="vocab-grid">\n' +
    flip_card('assurance', '🤞', '&hellip;he needed some <strong>assurance</strong> that this feeling he had for the Princess Pea, this love, would come to a good end.', VOC[2][1]) +
    flip_card('drooping', '🐭', '&ldquo;They listened with their whiskers <strong>drooping</strong> and their ears flat against their heads.&rdquo;', VOC[3][1]) +
    '</div>\n' +
    '<div class="callout callout-info" style="margin-top:16px;"><span class="callout-icon">🎯</span><p><strong>Quick Match:</strong> Tap a word, then tap its meaning.</p></div>\n' +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'vocab'),
    sub='Four words from Chapters 8 and 9')

OWN, MORE = ['Pea’s room', 'Lester’s drum', 'the mouse’s tail', 'Gregory’s rope'], ['two spools', 'the rats', 'many stairs', 'three hoods']
gsort = sort_game('gramSort', None, 'gramSort-score', "gramSortPick(this,'gramSort')", "gramSortDrop(this,'%s','gramSort')",
                  [('a', 'Shows who owns it'), ('b', 'Just more than one')],
                  [('a', OWN[0]), ('b', MORE[0]), ('b', MORE[1]), ('a', OWN[1]), ('a', OWN[2]), ('b', MORE[2]), ('b', MORE[3]), ('a', OWN[3])], total=8)
p.set_body('✏️ Grammar: Possessive nouns',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Clara and Opti fix two nouns', 'Tap <b>Play</b>. Watch Clara show who owns something.') + host('demo', 'gram') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice">\n<p><strong>The Rule:</strong> A <strong>possessive noun</strong> shows who owns something. Add an <strong>apostrophe and s</strong> (’s) to the owner: <em>the bird’s nest</em>, <em>Sam’s bike</em>. A plural just means more than one, and it has no apostrophe: <em>two birds</em>.</p>\n</div>\n' +
    H('Your turn: owner or more than one?', 'Tap a phrase. Then tap <b>Shows who owns it</b> or <b>Just more than one</b>.') + gsort +
    H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') +
    journal('Pick one phrase that shows who owns it. Write a sentence about the book with it.'),
    newtitle='✏️ Grammar: Who owns it?', sub='Possessive nouns')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('i', 'y changed to i'), ('y', 'y stayed')],
                  [('i', 'worried'), ('y', 'played'), ('i', 'carried'), ('y', 'enjoyed'), ('y', 'crying'), ('i', 'happier'), ('y', 'stayed'), ('i', 'tiniest')])
p.set_body('🔠 Spelling: y to i before suffix',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti add two endings', 'Tap <b>Play</b>. Watch what happens to the y.') + host('demo', 'spell') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'spell') +
    '<div class="dol-answer" id="spellNotice">\n<p><strong>The Rule:</strong> When a word ends in a <strong>consonant + y</strong>, change the y to <strong>i</strong> before an ending: <em>hurry, hurried</em>. Two times the y stays: before <strong>ing</strong> (<em>hurrying</em>), and when a <strong>vowel</strong> comes before the y (<em>play, played</em>).</p>\n</div>\n' +
    H('Your turn: sort the words', 'Find the base word in each one. Tap the word. Then tap <b>y changed to i</b> or <b>y stayed</b>.') + ssort +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'spell'),
    newtitle='🔠 Spelling: Change y to i', sub='Change it or keep it?')

p.drop_activity('🪶 Writing Connection')   # merged into Writer's Workshop

# ── Reading ──
p.set_body('📕 Read: Ch. 8&ndash;9', read_body(
    'Read the Pause and Think question first. Then read Chapters 8 and 9 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when the Mouse Council votes.</strong> Does any mouse say “nay”? What does Lester do while they vote? Say it out loud.',
    'Chapters 8 and 9', 'Open your book to Chapter 8. Read Chapters 8 and 9. Chapter 9 ends when Despereaux follows Furlough to the Mouse Council.',
    deco='🐭', book='The Tale of Despereaux'),
    sub='The Mouse Council Decides')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Where does the Mouse Council meet, and what do they decide to do with Despereaux?',
    'Lester cries, but he doesn’t say one word for his son. Why do you think he stays quiet?', 'I think Lester stays quiet because ...',
    'Furlough finds Despereaux reading in the library. What does Despereaux want most right now? What is in his way?', 'Despereaux wants ... But ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 9 &middot; DEVELOP',
    ww_head('tell what your character wants, and what is in the way', 1, FICTION) +
    H('Your character card', 'Here’s your character card from last week. Don’t see it? That’s okay. Think about your character and what they love most.') + host('carry') +
    H('Clara finds Wren’s problem', 'Tap <b>Play</b>. Watch Clara turn what Wren loves into a problem. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one is a story problem?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: want and what’s in the way', 'Write what your character wants. Then write what stands in the way.') +
    box('journal-writing', 'My character’s problem', 'My character wants ...&#10;But ...', 'dot-writing', 140, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 9 &middot; Develop', sub='What your character wants')

p.save()
