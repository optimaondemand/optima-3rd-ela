#!/usr/bin/env python3
"""Refresh 1 · Lesson 16.1 (The Tale of Despereaux, compare week: reread Chapter 4 and the start of Chapter 16; Day 1 of
week 16). Reads git HEAD, writes ~/g3w01/pristine.

Day 1 of the week: Word Study teaches (Opti's goal → watch → try one together → your turn → So the rule is…).
Show What You Know is morphology. Writer's Workshop: Compare, step 1 (alike and different lists).

Accuracy and copyright pass (Planning docs/despereaux_ocr.txt; Ch. 4 = lines 412-494, Ch. 16 = 1623-1776):
  - DOL model and fix-it were summaries that taught compound sentences; now original sentences with talking and a list
    (the scope's "review: dialogue and commas").
  - Copywork printed two Furlough sentences (Ch. 6); now a locating phrase from today's chapter: "And he discovered,
    finally, the source of the honey-sweet sound. The sound was music." (Ch. 4).
  - Vocabulary used "scurried" (week 8) and the same cards all week; Day 1 has reread words: dreamily, revealed (Ch. 4),
    glimmer, longed (Ch. 16).
  - Morphology listed boldest/tallest/cleverest beside their meanings; now find the base word (kindest, softest,
    longest, bravest).
  - The reread of Chapter 16 stops at "the meaning of life is light": Botticelli's lesson on hurting prisoners isn't
    assigned again or retold.
  - Read like a writer uses the scope's mentor sentence: "He was always, in the darkness of the dungeon, on the lookout
    for light, the smallest glimmer, the tiniest shimmer." (Ch. 16).
  - The Writing Connection merges into Writer's Workshop.
  - 7 questions + 2 pause boxes became Chapter Thinking: 1 say-it + 2 graded. The comparative-adjective and hopeful/
    hopeless questions were other weeks' skills.
  - Header quote: "Light," he said aloud. And then he whispered the word again. "Light." (Ch. 16)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-16-1-despereaux.html'
p = Page(F)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I listed how Despereaux and Roscuro are alike and different.',
    'I wrote my Show What You Know about the suffix est.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will reread Chapters 4 and 16 of <em>The Tale of Despereaux</em> and <em>compare</em> Despereaux and Roscuro.',
    'Grammar:': 'I will put commas in the right places in <em>talking</em> and in <em>lists</em>.',
    'Spelling:': 'I will name three kinds of syllables: <em>closed</em>, <em>open</em> and <em>silent e</em>.'})
quote_strip(p, '&ldquo;Light,&rdquo; he said aloud. And then he whispered the word again. &ldquo;Light.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 16')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers <strong>compare</strong> two characters. They ask: how are these two alike, and how are they different? Despereaux is a mouse and Roscuro is a rat, but they have more in common than you might think.',
    [('Love clue:', 'In Chapter 4, what does Despereaux fall in love with? In Chapter 16, what does Roscuro fall in love with?'),
     ('Place clue:', 'Where does each one start his life: in the light upstairs, or in the dark dungeon?')],
    'Write one way Despereaux and Roscuro are alike. Then write one way they are different.'),
    sub='Compare two characters')

p.set_body('✏️ Daily Oral Language', dol_body(
    '&ldquo;' + hl('I', 'The talking starts with a capital.') + ' like apples' +
    hl(',', 'A comma comes after each thing in the list, except the last one.') + ' pears' +
    hl(', and', 'Put a comma before and.') + ' plums' +
    hl(',&rdquo;', 'A comma goes after the talking, inside the quotation marks.') + ' said ' +
    hl('Nia.', 'Nia is a name, so it has a capital. A period ends the sentence.'),
    'we need cups plates and forks said dad',
    '<strong>&ldquo;W</strong>e need cups<strong>,</strong> plates<strong>,</strong> and forks<strong>,&rdquo;</strong> said <strong>D</strong>ad<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 4. Find the sentences <strong>&ldquo;And he discovered, finally, the source of the honey-sweet sound. The sound was music.&rdquo;</strong> Copy them.</div></div>\n' +
    journal('Copy them. Then write two sentences about a sound you love, the same way: first a clue, then the answer, like <em>Something crackled in the kitchen. It was popcorn.</em>') +
    sayit('Despereaux falls in love with music. What does Roscuro fall in love with in Chapter 16?'),
    sub='Your best handwriting')

# ── Word Study (Day 1 teaches) ──
fill = fill_game([('mfill1', '<strong>kindest</strong> → base word', 'kind'), ('mfill2', '<strong>softest</strong> → base word', 'soft'),
                  ('mfill3', '<strong>longest</strong> → base word', 'long'), ('mfill4', '<strong>bravest</strong> → base word', 'brave')]).replace('id="fillinGame"', 'id="morphFillinGame"')
p.set_body('🌱 Morphology: Suffix -est means most',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti compare three things', 'Tap <b>Play</b>. Watch Opti use er and est.') + host('demo', 'morph') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'morph') +
    '<div class="dol-answer" id="morphNotice">\n<p>The suffix <strong>est</strong> means <strong>the most</strong>. Use it to compare <strong>three or more</strong> things: <strong>dark, darker, darkest</strong>. Er compares two things. Est picks the one at the very top.</p>\n</div>\n' +
    H('Your turn: find the base word', 'Cover the est at the end. Type the base word that’s left. If the base word ended in e, put the e back. Then tap <b>Check My Answers</b>.') + fill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Write a sentence that uses a word with est to compare three things. Tell what the word means.', placeholder='... is the ...est. It means the most ...') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'morph'),
    newtitle='🌱 Morphology: Suffix est', sub='Find the base word')

VOC = [('dreamily', 'In a happy, faraway way, like in a dream.'), ('revealed', 'Showed something that was hidden.'),
       ('glimmer', 'A tiny, faint bit of light.'), ('longed', 'Wanted something very, very much.')]
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti figure out a word', 'Tap <b>Play</b>. Watch Opti use the sentence to figure out <b>dreamily</b>.') + host('demo', 'vocab') +
    H('Try one together: hunt for clues', 'Read the sentence. Tap the clue. Then tap what you think <b>revealed</b> means.') +
    '<div class="vocab-grid">\n' + flip_card('revealed', '🙈', '&hellip;and because of this he <strong>revealed</strong> himself; and in no time at all, he was spied by the sharp-eyed Princess Pea.', VOC[1][1]) + '</div>\n' +
    H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') +
    '<div class="vocab-grid">\n' +
    flip_card('glimmer', '✨', 'He was always, in the darkness of the dungeon, on the lookout for light, the smallest <strong>glimmer</strong>, the tiniest shimmer.', VOC[2][1]) +
    flip_card('longed', '💭', 'His rat soul <strong>longed</strong>&hellip; for it; he began to think that light was the only thing that gave life meaning.', VOC[3][1]) +
    '</div>\n' +
    '<div class="callout callout-info" style="margin-top:16px;"><span class="callout-icon">🎯</span><p><strong>Quick Match:</strong> Tap a word, then tap its meaning.</p></div>\n' +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='DACB') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'vocab'),
    sub='Four words from Chapters 4 and 16')

gsort = sort_game('gramSort', None, 'gramSort-score', "gramSortPick(this,'gramSort')", "gramSortDrop(this,'%s','gramSort')",
                  [('a', 'Commas right'), ('b', 'Needs a fix')],
                  [('a', '“Come here,” said Mom.'), ('b', '“Come here” said Mom.'), ('a', 'I ate eggs, toast, and jam.'), ('b', 'I ate eggs toast, and jam.'),
                   ('a', 'Ben said, “I can swim.”'), ('b', 'Ben said “I can swim.”'), ('a', '“We need nails, wood, and glue,” said Pa.'), ('b', '“We need nails, wood, and glue” said Pa.')], total=8)
p.set_body('✏️ Grammar: Review: dialogue and commas',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Clara and Opti fix one sentence', 'Tap <b>Play</b>. Watch Clara fix a sentence that has talking and a list.') + host('demo', 'gram') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice">\n<p><strong>The Rule:</strong> Commas have two big jobs. In <strong>talking</strong>, a comma separates the words someone says from <em>said</em>: <em>“Sit down,” said Mom.</em> or <em>Mom said, “Sit down.”</em> In a <strong>list</strong> of three or more, a comma goes after each thing except the last: <em>red, blue, and green</em>.</p>\n</div>\n' +
    H('Your turn: right, or needs a fix?', 'Read each sentence. Tap it. Then tap <b>Commas right</b> or <b>Needs a fix</b>.') + gsort +
    H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') +
    journal('Write something Despereaux might say about three things he loves, with quotation marks and commas, like <em>“I love ___, ___, and ___,” said Despereaux.</em>'),
    newtitle='✏️ Grammar: Commas in talking and lists', sub='Two jobs for commas')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('c', 'Closed (nap)'), ('o', 'Open (ti)'), ('e', 'Silent e (home)')],
                  [('c', 'basket'), ('o', 'music'), ('e', 'homework'), ('c', 'picnic'), ('o', 'pilot'), ('e', 'baseball'), ('c', 'sudden'), ('o', 'open'), ('e', 'lonely')], total=9)
p.set_body('🔠 Spelling: Review syllable types: closed, open, silent-e',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti name the syllables', 'Tap <b>Play</b>. Watch Opti split a word and name each syllable.') + host('demo', 'spell') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'spell') +
    '<div class="dol-answer" id="spellNotice">\n<p><strong>The Rule:</strong> Three kinds of syllables. A <strong>closed</strong> syllable ends with a consonant, so the vowel is short: <em>nap</em>. An <strong>open</strong> syllable ends with a vowel, so the vowel says its name: <em>ti</em> in <em>tiger</em>. A <strong>silent e</strong> syllable ends with a consonant and an e, so the vowel says its name and the e is quiet: <em>home</em>.</p>\n</div>\n' +
    H('Your turn: what kind is the first syllable?', 'Say each word. Listen to the first syllable. Tap the word. Then tap the column where it belongs.') + ssort +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'spell'),
    newtitle='🔠 Spelling: Three kinds of syllables', sub='Closed, open or silent e?')

p.drop_activity('🪶 Writing Connection')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence (Chapter 16)</div><div class="task-sentence">&ldquo;He was always, in the darkness of the dungeon, on the lookout for light, the smallest glimmer, the tiniest shimmer.&rdquo;</div></div>\n'
      + sayit('Read the end of the sentence slowly. What happens to the light as you read: does it get bigger or smaller?')
      + '<p>The sentence gets <strong>smaller as it goes</strong>: <em>light</em>, then <em>the smallest glimmer</em>, then <em>the tiniest shimmer</em>. Each one is a little bit less. That shows how badly Roscuro wants light: he’ll take even the tiniest bit.</p>\n'
      + sayit('Why does the author end with the tiniest bit, not the biggest?')
      + journal('Write a sentence that gets smaller as it goes, like <em>I wanted cake, a small slice, the tiniest crumb.</em>'))
p.set_body('📕 Read: Comparison', read_body(
    'Read the Pause and Think question first. Then reread Chapter 4 and the start of Chapter 16 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop in Chapter 4 when the Pea says, “Play something, Papa.”</strong> What does Despereaux love here? Say it out loud.',
    'Reread: Chapter 4 and the start of Chapter 16', 'Open your book to Chapter 4 and read it again. Then turn to Chapter 16. Read from the beginning to where Roscuro tells Botticelli that the meaning of life is light. Stop there.',
    deco='🎵', book='The Tale of Despereaux') + rw,
    sub='What They Share')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'In Chapter 16, what does Roscuro see that makes him love light?',
    'Despereaux falls in love with music. Roscuro falls in love with light. How are those two moments alike?', 'Both of them ... Despereaux ... and Roscuro ...',
    'Despereaux starts upstairs in the light. Roscuro starts down in the dark dungeon. Why do you think the author started them in such different places?', 'I think the author ... because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 16 &middot; COMPARE',
    ww_head('list how Despereaux and Roscuro are alike and different', 0, COMPARE) +
    H('Your explanation', 'Here’s what you wrote about how Despereaux changes. Don’t see it? That’s okay. You’ll start fresh.') + host('carry') +
    H('Clara makes two lists', 'Tap <b>Play</b>. Watch Clara list how the mouse and the rat are alike and different. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: alike or different?', 'Read Clara’s idea. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: make your two lists', 'Write two ways they’re alike and two ways they’re different. Put a chapter next to each one.') +
    box('journal-writing', 'My alike and different lists', 'Alike: Both ... (Chapter ...)&#10;Alike: Both ... (Chapter ...)&#10;Different: Despereaux ..., but Roscuro ... (Chapter ...)&#10;Different: Despereaux ..., but Roscuro ... (Chapter ...)', 'dot-writing', 150, True) +
    H('Check your work', 'Tap each line that is true for your lists.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 16 &middot; Compare', sub='Alike and different')

p.save()
