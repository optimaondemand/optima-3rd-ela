#!/usr/bin/env python3
"""Refresh 1 · Lesson 16.3 (The Tale of Despereaux, compare week: reread Chapter 52, two endings). Reads git HEAD, writes
~/g3w01/pristine.

Day 3: Word Study is Opti's reminder, then practice. Show What You Know is spelling.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 52 = lines 5332-5404, Coda = 5405-5461):
  - DOL model and fix-it were summaries ("Despereaux chose forgiveness, while Roscuro chose revenge.") that taught the
    contrast comma; now original sentences with talking and a list.
  - Copywork printed Mig's father selling her (Ch. 25, 26 words), which isn't this week's reading; now a locating phrase
    from Ch. 52: "And he was allowed to go back and forth from the darkness of the dungeon to the light of the upstairs."
  - "Look back at your draft" gave no reading. Now a reread of Chapter 52, where the author tells each character's
    ending, Despereaux's and Roscuro's side by side.
  - Vocabulary repeated "scurried" and the week's cards; Day 3 has Chapter 52 words: access, belonged, adventures,
    glowing.
  - Read like a writer: "…did they live happily ever after? Yes… and no." (Ch. 52): one question, two answers, the way a
    comparison works. The 3 RWM boxes become say-it and journal lines.
  - The grammar fill-in, vocabulary cloze and spelling builder had no reasons; now pick-the-sentence (grammar), build
    the word (morphology) and type-the-first-syllable (spelling), each with reasons.
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "…did they live happily ever after? Yes… and no." (Ch. 52)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-16-3-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I revised my comparison and added a strong last sentence.',
    'I wrote my Show What You Know about kinds of syllables.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will reread Chapter 52 of <em>The Tale of Despereaux</em> and compare how Despereaux’s and Roscuro’s stories <em>end</em>.',
    'Grammar:': 'I will pick the sentence with <em>commas</em> in the right places.',
    'Spelling:': 'I will find the first syllable and tell what <em>kind</em> it is.'})
quote_strip(p, '&ldquo;&hellip;did they live happily ever after? Yes&hellip; and no.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 52')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers compare how two characters’ stories <strong>end</strong>. Where does each one end up? Is he happy? Does he belong?',
    [('Despereaux clue:', 'In Chapter 52, what happens to Despereaux and the princess?'),
     ('Roscuro clue:', 'In Chapter 52, where is Roscuro allowed to go? Does he belong there?')],
    'Write how Despereaux’s story ends and how Roscuro’s story ends. Then write one way the endings are different.'),
    sub='Two endings')

p.set_body('✏️ Daily Oral Language', dol_body(
    '&ldquo;' + hl('Let’s', 'The talking starts with a capital.') + ' go to the ' +
    hl('park,&rdquo;', 'A comma goes after the talking, inside the quotation marks.') + ' said ' +
    hl('Leo.', 'Leo is a name, so it has a capital. A period ends the sentence.'),
    'i found a feather a shell and a rock said ana',
    '<strong>&ldquo;I</strong> found a feather<strong>,</strong> a shell<strong>,</strong> and a rock<strong>,&rdquo;</strong> said <strong>A</strong>na<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 52. Find the sentence <strong>&ldquo;And he was allowed to go back and forth from the darkness of the dungeon to the light of the upstairs.&rdquo;</strong> Copy it.</div></div>\n' +
    journal('Copy it. Then write about a place you go back and forth between, like <em>I go back and forth from Mom’s house to Dad’s house.</em>') +
    sayit('Roscuro can go upstairs and down. Does he belong in either place? What does the author say?'),
    sub='Your best handwriting')

# ── Word Study (Day 3: Opti's reminder, then practice) ──
mfill = fill_game([('mfill1', 'bright + est → the most bright', 'brightest'), ('mfill2', 'sweet + est → the most sweet', 'sweetest'),
                   ('mfill3', 'deep + est → the most deep', 'deepest'), ('mfill4', 'cool + est → the most cool', 'coolest')]).replace('id="fillinGame"', 'id="morphFillinGame"')
p.set_body('🌱 Morphology: -est',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: build the word', 'Put the base word and est together. Type the whole word. Then tap <b>Check My Answers</b>.') + mfill,
    newtitle='🌱 Morphology: Suffix est', sub='Build the word')

VOC = [('access', 'Permission to go into a place.'), ('belonged', 'Fit in and felt at home.'),
       ('adventures', 'Exciting trips or events.'), ('glowing', 'Shining with a soft, warm light.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('access', '🚪', '&hellip;the Princess Pea gave him free <strong>access</strong> to the upstairs of the castle.', VOC[0][1]) +
         flip_card('belonged', '🏠', 'But, alas, he never really <strong>belonged</strong> in either place&hellip;', VOC[1][1]) +
         flip_card('adventures', '🗺️', 'But, reader, they can be friends. And they were. Together, they had many <strong>adventures</strong>.', VOC[2][1]) +
         flip_card('glowing', '🌟', 'Imagine an adoring king and a <strong>glowing</strong> princess&hellip;', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='CADB'),
    sub='Four words from Chapter 52')

GROWS = [('gspot1', ['“Soup is good,” said Despereaux.', '“Soup is good” said Despereaux.'], '“Soup is good,” said Despereaux.'),
         ('gspot2', ['Cook made, soup, bread, and pie.', 'Cook made soup, bread, and pie.'], 'Cook made soup, bread, and pie.'),
         ('gspot3', ['The Pea asked “Is it a mouse?”', 'The Pea asked, “Is it a mouse?”'], 'The Pea asked, “Is it a mouse?”'),
         ('gspot4', ['We packed hats, socks, and mittens.', 'We packed hats socks, and mittens.'], 'We packed hats, socks, and mittens.')]
p.set_body('✏️ Grammar: Review: dialogue and commas',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> Talking: a comma between the words someone says and <em>said</em> or <em>asked</em>. Lists: a comma after each thing except the last, and none after <em>and</em>.</p></div>\n' +
    H('Your turn: which one is right?', 'Read both sentences. Tap the one with the commas in the right places.') +
    '<div class="spotter-game g3-chips" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    journal('Write what the princess might say at the banquet, with three things on the table, like <em>“Please pass the ___, the ___, and the ___,” said the Pea.</em>'),
    newtitle='✏️ Grammar: Commas in talking and lists', sub='Pick the right one')

sfill = fill_game([('sfill1', '<strong>pancake</strong> → first syllable', 'pan'), ('sfill2', '<strong>label</strong> → first syllable', 'la'),
                   ('sfill3', '<strong>sunrise</strong> → first syllable', 'sun'), ('sfill4', '<strong>lifeboat</strong> → first syllable', 'life')]).replace('id="fillinGame"', 'id="spellFillGame"')
p.set_body('🔠 Spelling: Review syllable types: closed, open, silent-e',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the first syllable', 'Say the word. Clap the first beat. Type the first syllable. Then tap <b>Check My Answers</b>.') + sfill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Name the three kinds of syllables you know. For each one, tell how it ends and give an example.', placeholder='A closed syllable ... like ... An open syllable ... like ... A silent e syllable ... like ...'),
    newtitle='🔠 Spelling: Three kinds of syllables', sub='Find the first syllable')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s words. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s words (Chapter 52)</div><div class="task-sentence">&ldquo;&hellip;did they live happily ever after? Yes&hellip; and no.&rdquo;</div></div>\n'
      + sayit('Why does the author answer “Yes… and no” instead of just yes?')
      + '<p>The author asks <strong>one question</strong> and gives <strong>two answers</strong>. Then she tells each character’s ending, one at a time. That’s just what a comparison does: it holds two things side by side, and shows how they’re the same and how they’re different.</p>\n'
      + sayit('For Despereaux, is the answer more yes, or more no? For Roscuro?')
      + journal('Write a question with a “yes… and no” answer about your own life, like <em>Did I like moving? Yes… and no. I miss my friends, but I love my new room.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Comparison', read_body(
    'Read the Pause and Think question first. Then reread Chapter 52 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop after the author tells what happens to Roscuro.</strong> Where is he allowed to go? Does he belong? Say it out loud.',
    'Reread: Chapter 52', 'Open your book to Chapter 52, the last chapter. Read it again slowly. The author tells what happens to Roscuro, to Mig and to Despereaux, one at a time.',
    deco='🍲', book='The Tale of Despereaux') + rw,
    sub='Two Endings')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'In Chapter 52, what does Roscuro do for Mig?',
    'How is Roscuro’s ending different from Despereaux’s ending? Use a detail from Chapter 52 for each.', 'Roscuro ... but Despereaux ...',
    'The author says Roscuro never really belonged upstairs or in the dungeon. Why do you think that is?', 'I think Roscuro never belonged because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 16 &middot; COMPARE',
    ww_head('revise: end with what the comparison shows', 2, COMPARE) +
    H('Your draft', 'Here’s the draft you wrote last time. Don’t see it? That’s okay. Get out your draft.') + host('carry') +
    H('Clara revises her last sentence', 'Tap <b>Play</b>. Watch Clara change a weak ending into one that tells what the comparison shows. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which ending is stronger?', 'Read both. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: revise your paragraph', 'Read your draft out loud. Write it again with a last sentence that starts with <em>So</em> and tells what the comparison shows.') +
    box('journal-writing', 'My revised comparison', 'Despereaux and Roscuro are alike in some ways. Both ...&#10;But they are different. Despereaux ..., but Roscuro ...&#10;So ...', 'dot-writing', 200, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 16 &middot; Compare', sub='Revise')

p.save()
