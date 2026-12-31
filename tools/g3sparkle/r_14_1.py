#!/usr/bin/env python3
"""Refresh 1 · Lesson 14.1 (The Tale of Despereaux, Chapters 46-47; Day 1 of week 14). Reads git HEAD, writes
~/g3w01/pristine.

Day 1 of the week: Word Study teaches (Opti's goal → watch → try one together → your turn → So the rule is…).
Show What You Know is morphology. Writer's Workshop: Publish (edit capitals, end marks and commas in a list).

Accuracy and copyright pass (Planning docs/despereaux_ocr.txt; Ch. 46 = lines 4744-4818, Ch. 47 = 4819-4944):
  - DOL model and fix-it were book retellings; now original sentences with commas in a series.
  - Copywork printed a book passage; now a locating phrase ("I will tell myself a story… I will make some light.",
    Ch. 46).
  - Vocabulary used the same cards all week; Day 1 has Chapter 46-47 words: accustomed, gusto (Ch. 46), dire and
    assistance (Ch. 47).
  - Botticelli's "mouse blood" lines aren't repeated; his trick is told plainly.
  - The Writing Connection merges into Writer's Workshop.
  - 7 questions + 2 pause boxes became Chapter Thinking: 1 say-it + 2 graded.
  - Header quote: "I will tell myself a story… I will make some light." (Ch. 46)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-14-1-despereaux.html'
p = Page(F)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I edited my story for capitals, end marks and commas.',
    'I wrote my Show What You Know about the prefix over.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 46 and 47 of <em>The Tale of Despereaux</em> and tell how Despereaux has <em>changed</em>.',
    'Grammar:': 'I will put <em>commas in a series</em>, a list of three or more things.',
    'Spelling:': 'I will split long words into <em>open syllables</em>, like <em>ti · ger</em>.'})
quote_strip(p, '&ldquo;I will tell myself a story&hellip; I will make some light.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 46')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice how a <strong>character changes</strong> from the beginning of a story to the end. Think back: at the start of the book, Despereaux was a tiny mouse who fainted at loud noises. Look at him now.',
    [('Story clue:', 'Despereaux is alone on the dark stairs. What does he do to feel braver?'),
     ('Choice clue:', 'He says, “I can’t do it.” What does he do next?')],
    'Write one thing Despereaux was like at the beginning of the book. Then write how he is different now.'),
    sub='How a character changes')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Mom', 'The sentence starts with a capital.') + ' bought apples' +
    hl(',', 'A comma comes after each thing in the list, except the last one.') + ' grapes' +
    hl(', and', 'Put a comma before and, the word that joins the last thing.') + ' ' +
    hl('pears.', 'The sentence ends with a period.'),
    'we packed sandwiches chips and juice',
    '<strong>W</strong>e packed sandwiches<strong>,</strong> chips<strong>,</strong> and juice<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 46. Find where Despereaux says, <strong>&ldquo;I will tell myself a story&hellip;&rdquo;</strong> Copy his words up to <strong>&ldquo;I will make some light.&rdquo;</strong></div></div>\n' +
    journal('Copy them. Then write about something you do to feel braver, like <em>When I’m nervous, I hum my favorite song.</em>') +
    sayit('Why does telling a story help Despereaux on the dark stairs?'),
    sub='Your best handwriting')

# ── Word Study (Day 1 teaches) ──
fill = fill_game([('mfill1', '<strong>overeat</strong> → base word', 'eat'), ('mfill2', '<strong>overflow</strong> → base word', 'flow'),
                  ('mfill3', '<strong>overcook</strong> → base word', 'cook'), ('mfill4', '<strong>oversleep</strong> → base word', 'sleep')]).replace('id="fillinGame"', 'id="morphFillinGame"')
p.set_body('🌱 Morphology: Prefix over- means too much',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti take apart a word', 'Tap <b>Play</b>. Watch Opti find the prefix and the base word.') + host('demo', 'morph') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'morph') +
    '<div class="dol-answer" id="morphNotice">\n<p>The prefix <strong>over</strong> can mean <strong>too much</strong>. It goes at the front of a base word: <strong>over + fill = overfill</strong>, to fill too much, so it spills. Cover the over, and a real word is left.</p>\n</div>\n' +
    H('Your turn: find the base word', 'Cover the over at the front. Type the base word that’s left. Then tap <b>Check My Answers</b>.') + fill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Pick a word with the prefix <em>over</em>. Write its base word, and tell what the whole word means.', placeholder='The word ... has the base word ... It means ...') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'morph'),
    newtitle='🌱 Morphology: Prefix over', sub='Find the base word')

VOC = [('accustomed', 'Used to something, so it doesn’t seem strange anymore.'), ('gusto', 'Lots of energy and excitement.'),
       ('dire', 'Very bad and dangerous.'), ('assistance', 'Help.')]
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti figure out a word', 'Tap <b>Play</b>. Watch Opti use the sentences to figure out <b>accustomed</b>.') + host('demo', 'vocab') +
    H('Try one together: hunt for clues', 'Read the sentences. Tap the clue. Then tap what you think <b>gusto</b> means.') +
    '<div class="vocab-grid">\n' + flip_card('gusto', '💥', 'He pushed the spool of thread with a great deal of <strong>gusto</strong>. And the thread&hellip; leapt forward and away from the mouse.', VOC[1][1]) + '</div>\n' +
    H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') +
    '<div class="vocab-grid">\n' +
    flip_card('dire', '⚠️', 'Despereaux&rsquo;s <strong>dire</strong> situation suddenly became quite clear to him. He was a two-ounce mouse alone in a dark, twisting dungeon full of rats.', VOC[2][1]) +
    flip_card('assistance', '🤝', '&ldquo;If you allow me to be of <strong>assistance</strong>, you will be doing me a tremendous favor.&rdquo; &hellip; &ldquo;Will you let me assist you?&rdquo;', VOC[3][1]) +
    '</div>\n' +
    '<div class="callout callout-info" style="margin-top:16px;"><span class="callout-icon">🎯</span><p><strong>Quick Match:</strong> Tap a word, then tap its meaning.</p></div>\n' +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'vocab'),
    sub='Four words from Chapters 46 and 47')

gsort = sort_game('gramSort', None, 'gramSort-score', "gramSortPick(this,'gramSort')", "gramSortDrop(this,'%s','gramSort')",
                  [('a', 'Commas right'), ('b', 'Needs a fix')],
                  [('a', 'We need eggs, milk, and bread.'), ('b', 'We need eggs milk and bread.'), ('a', 'I saw a fox, a deer, and an owl.'), ('b', 'I saw a fox a deer, and an owl.'),
                   ('a', 'Red, blue, and green are colors.'), ('b', 'Red, blue, and, green are colors.'), ('a', 'Sam, Ana, and Leo ran.'), ('b', 'Sam Ana and Leo ran.')], total=8)
p.set_body('✏️ Grammar: Commas in a series',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Clara and Opti fix a list', 'Tap <b>Play</b>. Watch Clara add commas to a list in her story.') + host('demo', 'gram') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice">\n<p><strong>The Rule:</strong> A <strong>series</strong> is a list of three or more things. Put a <strong>comma</strong> after each thing in the list, and one before <em>and</em>: <em>a hat, a scarf, and gloves</em>. No comma after <em>and</em>.</p>\n</div>\n' +
    H('Your turn: right, or needs a fix?', 'Read each sentence. Tap it. Then tap <b>Commas right</b> or <b>Needs a fix</b>.') + gsort +
    H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') +
    journal('Write a sentence that lists three things Despereaux carries or remembers on his way down the stairs. Use commas.'),
    newtitle='✏️ Grammar: Commas in a series', sub='Commas in a list')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('o', 'First syllable open (long vowel)'), ('c', 'First syllable closed (short vowel)')],
                  [('o', 'lady'), ('c', 'cactus'), ('o', 'spider'), ('c', 'window'), ('o', 'frozen'), ('c', 'pumpkin'), ('o', 'tulip'), ('c', 'mascot')], total=8)
p.set_body('🔠 Spelling: Open Syllables in Longer Words',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti split a long word', 'Tap <b>Play</b>. Watch Opti split a word right after the vowel.') + host('demo', 'spell') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'spell') +
    '<div class="dol-answer" id="spellNotice">\n<p><strong>The Rule:</strong> An <strong>open syllable</strong> ends with a vowel. Nothing shuts the vowel in, so it says its name, the long sound: <em>ti</em> in <em>ti · ger</em>. When one consonant sits between two vowels, try splitting <strong>before</strong> it first: <strong>si · lent</strong>, <strong>ba · con</strong>.</p>\n</div>\n' +
    H('Your turn: open or closed?', 'Say each word. Listen to the first vowel. Tap the word. Then tap the column where it belongs.') + ssort +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'spell'),
    newtitle='🔠 Spelling: Open syllables', sub='Split after the vowel')

p.drop_activity('🪶 Writing Connection')

# ── Reading ──
p.set_body('📕 Read: Ch. 46&ndash;47', read_body(
    'Read the Pause and Think question first. Then read Chapters 46 and 47 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when the spool of thread rolls away down the stairs.</strong> What happens to Despereaux’s thread? Who finds it? Say it out loud.',
    'Chapters 46 and 47', 'Open your book to Chapter 46. Read Chapters 46 and 47. Chapter 47 ends when Despereaux takes hold of the rat’s tail.',
    deco='🧵', book='The Tale of Despereaux'),
    sub='Into the Dungeon')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What happens to Despereaux’s spool of thread? Who finds it?',
    'Botticelli offers to take Despereaux to the princess. Is he really trying to help? How do you know?', 'Botticelli is ... I know because ...',
    'Despereaux says, “I can’t do it.” Then he goes down the stairs anyway. Why?', 'He goes anyway because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 14 &middot; PUBLISH',
    ww_head('edit for capitals, end marks and commas', 4, FICTION) +
    H('Your revised story', 'Here’s the story you revised in week 12. Don’t see it? That’s okay. Get out your story.') + host('carry') +
    H('Clara edits her story', 'Tap <b>Play</b>. Watch Clara fix capitals, end marks and commas. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one is right?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: edit your story', 'Write your story again. Fix every capital, end mark and list as you go.') +
    box('journal-writing', 'My edited story', 'My whole story, with capitals, end marks and commas fixed ...', 'dot-writing', 200, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 14 &middot; Publish', sub='Edit')

p.save()
