#!/usr/bin/env python3
"""Refresh 1 · Lesson 14.3 (The Tale of Despereaux, Chapters 50-52). Reads git HEAD, writes ~/g3w01/pristine.

Day 3: Word Study is Opti's reminder, then practice. Show What You Know is spelling.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 50 = lines 5183-5208, Ch. 51 = 5209-5331, Ch. 52 = 5332-5404):
  - Copywork printed a book passage; now a locating phrase ("But soup is good," said Despereaux., and the princess's
    answer, Ch. 51). Chapter 50's opening is the week's fluency passage.
  - Vocabulary repeated the week's cards; Day 3 has Chapter 51-52 words: fragile, torment (Ch. 51), mend and atone
    (Ch. 52).
  - Mig's knife and Roscuro's lost tail are told once, plainly; the rats' shouting isn't quoted.
  - Read like a writer: "But, reader, they can be friends." (Ch. 52, 6 words): a short sentence after a long one.
    The 3 RWM boxes become say-it and journal lines.
  - The spelling "reveal" game was self-check only; now a fill-in with hints. The grammar fill became pick-the-right
    sentence rows, with reasons (typing commas into a box was hard to check).
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "You are my knight… with a shining needle." (Ch. 51)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-14-3-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote my final copy with a title.',
    'I wrote my Show What You Know about open syllables.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 50 to 52 of <em>The Tale of Despereaux</em> and tell how the characters <em>change</em>.',
    'Grammar:': 'I will pick the sentence with <em>commas in a series</em> in the right places.',
    'Spelling:': 'I will find the first <em>open syllable</em> in a long word.'})
quote_strip(p, '&ldquo;You are my knight&hellip; with a shining needle.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 51')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice that <strong>more than one character</strong> can change. In these chapters, a mouse, a princess and even a rat make choices nobody expected.',
    [('Needle clue:', 'Despereaux holds his needle to Roscuro’s heart. What does he decide?'),
     ('Soup clue:', 'The princess doesn’t like the rat. What does she offer him anyway?')],
    'Pick one character. Write what they were like earlier in the book, and what they choose to do now.'),
    sub='Everyone can change')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('The', 'The sentence starts with a capital.') + ' puppy was soft' +
    hl(',', 'A comma comes after each thing in the list, except the last one.') + ' warm' +
    hl(', and', 'Put a comma before and.') + ' ' +
    hl('sleepy.', 'The sentence ends with a period.'),
    'on saturday we swam hiked and fished',
    '<strong>O</strong>n <strong>S</strong>aturday we swam<strong>,</strong> hiked<strong>,</strong> and fished<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the lines in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book near the end of Chapter 51. Find <strong>&ldquo;&lsquo;But soup is good,&rsquo; said Despereaux.&rdquo;</strong> Copy it and the princess&rsquo;s answer right after it.</div></div>\n' +
    journal('Copy both lines, with every quotation mark. Then write two lines where two friends agree about something they love, like <em>“Pizza is the best,” said Ana. “Yes,” said Ben. “It is!”</em>') +
    sayit('Soup was against the law. Why is it a big deal that the princess says soup is good?'),
    sub='Your best handwriting')

# ── Word Study (Day 3: Opti's reminder, then practice) ──
mfill = fill_game([('mfill1', 'too crowded', 'overcrowded'), ('mfill2', 'to put too much on something', 'overload'),
                   ('mfill3', 'costing too much', 'overpriced'), ('mfill4', 'too excited', 'overexcited')]).replace('id="fillinGame"', 'id="morphFillinGame"')
p.set_body('🌱 Morphology: over-',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: build the word', 'Read what it means. Find the base word, then put over in front. Type the word. Then tap <b>Check My Answers</b>.') + mfill,
    newtitle='🌱 Morphology: Prefix over', sub='Build the word')

VOC = [('fragile', 'Easy to break or hurt.'), ('torment', 'To make someone suffer on purpose.'),
       ('mend', 'To fix something that was broken.'), ('atone', 'To make up for something wrong you did.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('fragile', '🥚', 'Pea was aware suddenly of how <strong>fragile</strong> her heart was, how much darkness was inside it, fighting, always, with the light.', VOC[0][1]) +
         flip_card('torment', '😣', 'She said, &ldquo;Roscuro, would you like some soup?&rdquo; The rat sniffed. &ldquo;Don&rsquo;t <strong>torment</strong> me,&rdquo; he said.', VOC[1][1]) +
         flip_card('mend', '🩹', '&hellip;the sad fate, I am afraid, of those whose hearts break and then <strong>mend</strong> in crooked ways.', VOC[2][1]) +
         flip_card('atone', '🤲', 'Mig, as you might have guessed, did not get to be a princess. But her father, to <strong>atone</strong> for what he had done, treated her like one for the rest of his days.', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC'),
    sub='Four words from Chapters 51 and 52')

GROWS = [('gspot1', ['I need paper, glue, and tape.', 'I need paper glue, and tape.'], 'I need paper, glue, and tape.'),
         ('gspot2', ['We ate, pizza, salad, and cake.', 'We ate pizza, salad, and cake.'], 'We ate pizza, salad, and cake.'),
         ('gspot3', ['Max, Eva, and Kim are friends.', 'Max Eva and Kim are friends.'], 'Max, Eva, and Kim are friends.'),
         ('gspot4', ['The sky was gray, windy and, cold.', 'The sky was gray, windy, and cold.'], 'The sky was gray, windy, and cold.')]
p.set_body('✏️ Grammar: Commas in a series',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> A comma after each thing in the list, except the last. One before <em>and</em>. None after <em>and</em>.</p></div>\n' +
    H('Your turn: which one is right?', 'Read both sentences. Tap the one with the commas in the right places.') +
    '<div class="spotter-game g3-chips" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    journal('Write a sentence listing three people at the banquet at the end of the book. Use commas.'),
    newtitle='✏️ Grammar: Commas in a series', sub='Pick the right one')

sfill = fill_game([('sfill1', '<strong>student</strong> → first syllable', 'stu'), ('sfill2', '<strong>final</strong> → first syllable', 'fi'),
                   ('sfill3', '<strong>bonus</strong> → first syllable', 'bo'), ('sfill4', '<strong>siren</strong> → first syllable', 'si')]).replace('id="fillinGame"', 'id="spellFillGame"')
p.set_body('🔠 Spelling: Open Syllables',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the first syllable', 'Say the word. Listen for the long vowel. Split right after it, and type the first syllable. Then tap <b>Check My Answers</b>.') + sfill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('What is an open syllable? Pick a long word, split it into syllables, and tell why the first vowel is long.', placeholder='An open syllable ... For example, ... splits into ... The vowel is long because ...'),
    newtitle='🔠 Spelling: Open syllables', sub='Find the first syllable')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence (Chapter 52)</div><div class="task-sentence">&ldquo;But, reader, they can be friends.&rdquo;</div></div>\n'
      + sayit('Who are they? What can’t they do, and what can they do?')
      + '<p>Right before this, the author writes a long sentence about what a mouse and a princess can’t do. Then she stops and says something short and happy. A short sentence after a long one makes you notice it, like a little bell.</p>\n'
      + sayit('Why do you think the author made this sentence so short?')
      + journal('Write a long sentence about something that went wrong. Then write a short, happy sentence after it, like <em>It rained all day, the picnic got soggy, and the cake slid off the table. But we laughed.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 50&ndash;52', read_body(
    'Read the Pause and Think question first. Then read Chapters 50 to 52 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop in Chapter 51, when Despereaux holds his needle to Roscuro’s heart.</strong> What do you think he will do? Say it out loud.',
    'Chapters 50 to 52', 'Open your book to Chapter 50. Read Chapters 50, 51 and 52. Chapter 50 is very short. Chapter 52 is the last chapter of the story.',
    deco='🍲', book='The Tale of Despereaux') + rw,
    sub='Rescue and Forgiveness')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What does the princess offer Roscuro if he leads them out of the dungeon?',
    'Despereaux could hurt Roscuro with his needle. Why doesn’t he?', 'Despereaux doesn’t because ...',
    'What happens to Mig at the end of the story? Use a detail from Chapter 52.', 'At the end, Mig ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 14 &middot; PUBLISH',
    ww_head('write your final copy, with a title', 4, FICTION) +
    H('Your edits', 'Here’s what you edited this week. Don’t see it? That’s okay. Get out your story.') + host('carry') +
    H('Clara picks a title', 'Tap <b>Play</b>. Watch Clara pick a title that makes readers curious. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which title would you want to read?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: your final copy', 'Write your title on the first line. Then write your whole story, with all your fixes, in your neatest writing.') +
    box('journal-writing', 'My final copy', 'My title: ...&#10;My story: ...', 'dot-writing', 220, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 14 &middot; Publish', sub='Final copy')

p.save()
