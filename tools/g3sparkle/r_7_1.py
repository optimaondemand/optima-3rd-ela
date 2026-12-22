#!/usr/bin/env python3
"""Refresh 1 · Lesson 7.1 (Nonfiction: Text Features Help Readers; Day 1 of week 7). Reads git HEAD, writes
~/g3w01/pristine.

Week 7 finishes Letters and Maps: four articles written for the course (text features, communication through
history, U.S. regions, travel guides) and the travel guide in Writer's Workshop. The arc comes from the pages:
Plan Your Guide → Draft Section 1 → Draft Sections 2 and 3 → Publish. No fluency page this week (Bethany, Dec 21).

Day 1: Word Study teaches. Show What You Know is morphology.

Accuracy and plain-language pass:
  - Article facts kept (heading, caption, sidebar, table of contents, glossary, diagram; preview, during, after),
    plain words, with a for-example for each feature.
  - Morphology fill had no reasons; spelling sort listed chips by group; grammar sort ("comma or no comma") had no
    reasons and its rule said nothing about dates. All rebuilt with a reason for every wrong tap.
  - Vocabulary match listed every word beside its meaning. Now mixed.
  - Reading had 4 extra graded boxes; the Writing Connection merges into Writer's Workshop. Objectives in plain words."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-7-1-nonfiction-text-features.html'
p = Page(F)
TRAVEL = (['Plan Your Guide', 'Draft Section 1', 'Draft Sections 2 and 3', 'Publish'], 'Your travel guide, step by step')

common6(p, [
    'I answered both questions in full sentences.',
    'I planned my travel guide: my place and notes for all three sections.',
    'I wrote my Show What You Know about the ending ful.',
    'I copied my work and pasted it in Canvas.'], {
    'Reading:': 'I will use text features, like headings and captions, to find information on purpose.',
    'Grammar:': 'I will put commas in dates and between a city and its state.',
    'Spelling:': 'I will double the last letter of a short-vowel word before adding ed or ing.'})

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Nonfiction has <strong>text features</strong>: headings, captions, diagrams and more. Good readers use them <strong>on purpose</strong>. Before reading, they look at the headings to see what’s coming. During reading, they read the captions under the pictures.',
    [('Before clue:', 'Look at the title and headings first. What do you think you’ll learn?'),
     ('During clue:', 'Find one text feature in the article. What did it help you understand?')],
    'Name one text feature and tell how it helps a reader.'),
    sub='Use text features on purpose')

p.set_body('✏️ Daily Oral Language', dol_body(
    'Our trip to ' + hl('Austin,', 'Austin is a city. A comma goes between a city and its state.') + ' ' + hl('Texas,', 'Texas is the state.') + ' began on ' +
    hl('June 5,', 'June is a month, so it gets a capital. A comma goes between the day and the year.') + ' ' +
    hl('2026.', 'The year comes last, and a period ends the sentence.'),
    'we moved to denver colorado on may 2 2025',
    '<strong>W</strong>e moved to <strong>D</strong>enver<strong>,</strong> <strong>C</strong>olorado<strong>,</strong> on <strong>M</strong>ay 2<strong>,</strong> 2025<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Copy the sentence into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📰 From today’s article</div>'
    '<div class="task-sentence">A caption is a sentence under a picture that tells what you are looking at.</div></div>\n' +
    journal('Copy the whole sentence. Check that every word is spelled just like the article.') +
    sayit('Where would you look to find a caption?'),
    sub='Your best handwriting')

# ── Word Study (Day 1 teaches) ──
notice = ('<div class="dol-answer" id="morphNotice">\n<p><strong>The rule:</strong> The suffix <strong>ful</strong> means <strong>full of</strong>. '
          'Put it on the end of a word: <em>joy + ful = joyful</em>, full of joy. Ful has just one l.</p>\n</div>')
p.set_body('🌱 Morphology: -ful',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti take apart a word', 'Tap <b>Play</b>. Watch Opti find the ending of a word.') + host('demo', 'morph') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'morph') + notice + '\n' +
    H('Your turn: build the word', 'Put <b>ful</b> on the end of each word. Type the new word. Then tap <b>Check My Answers</b>.') +
    fill_game([('fill1', 'thank + ful', 'thankful'), ('fill2', 'color + ful', 'colorful'), ('fill3', 'play + ful', 'playful'), ('fill4', 'use + ful', 'useful')]) +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('In your own words, what does <em>ful</em> mean? Write one word that ends with <em>ful</em>, and tell what it means.', placeholder='Ful means ... For example, ...') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'morph'),
    newtitle='🌱 Morphology: The ending ful', sub='Ful means full of')

VOC = [('heading', 'A title for one part of an article that tells what the part is about.'), ('caption', 'A sentence under a picture that tells what you are looking at.'),
       ('glossary', 'A list at the back of a book that tells what important words mean.'), ('diagram', 'A drawing with labels that shows how something works.')]
p.set_body('🔤 Vocabulary: This Week&rsquo;s Words',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti figure out a word', 'Tap <b>Play</b>. Watch Opti use the article to figure out <b>heading</b>.') + host('demo', 'vocab') +
    H('Try one together: hunt for clues', 'Read the sentence. Tap the clue. Then tap what you think <b>caption</b> means.') +
    '<div class="vocab-grid">\n' + flip_card('caption', '🖼️', 'A <strong>caption</strong> is a sentence under a picture that tells what you are looking at.', VOC[1][1]) + '</div>\n' +
    H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') +
    '<div class="vocab-grid">\n' +
    flip_card('glossary', '📖', 'A <strong>glossary</strong> at the back of a book tells what the important words mean.', VOC[2][1]) +
    flip_card('diagram', '📐', 'A <strong>diagram</strong> uses labels and arrows to show how something works.', VOC[3][1]) +
    '</div>\n<div class="callout callout-info" style="margin-top:16px;"><span class="callout-icon">🎯</span><p><strong>Quick Match:</strong> Tap a word, then tap its meaning.</p></div>\n' +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='CADB') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'vocab'),
    newtitle='🔤 Vocabulary', sub='Four text feature words')

GR = [('gram1', ['July 4, 1776', 'July, 4 1776', 'July 4 1776'], 'July 4, 1776'),
      ('gram2', ['Dallas Texas', 'Dallas, Texas', 'Dallas, texas'], 'Dallas, Texas'),
      ('gram3', ['May, 1, 2027', 'May 1 2027', 'May 1, 2027'], 'May 1, 2027'),
      ('gram4', ['Tampa, Florida', 'Tampa Florida,', 'tampa, Florida'], 'Tampa, Florida')]
p.set_body('✏️ Grammar: Commas in dates and places',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Clara and Opti add the commas', 'Tap <b>Play</b>. Watch Opti help Clara with the top of a postcard.') + host('demo', 'gram') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice">\n<p><strong>The rule:</strong> In a date, a comma goes <strong>between the day and the year</strong>: <em>June 5, 2026</em>. '
    'In a place, a comma goes <strong>between the city and the state</strong>: <em>Orlando, Florida</em>.</p>\n</div>\n' +
    H('Your turn: find the one written right', 'Read all three in each row. Tap the one with the comma in the right place.') +
    '<div class="spotter-game g3-chips" id="grammarGame">\n' + ''.join(spot_rows([(r, ws, a)]) for r, ws, a in GR) + '</div>\n' +
    H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') +
    journal('Write your birthday with the year, and the city and state where you live. Put the commas in.'),
    newtitle='✏️ Grammar: Commas in dates and places', sub='Day, year · City, state')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
    [('double', 'Double the last letter'), ('just', 'Just add the ending')],
    [('just', 'melted'), ('double', 'skipped'), ('double', 'patted'), ('just', 'boxing'), ('double', 'trimmed'), ('just', 'painted'),
     ('just', 'spelling'), ('double', 'fattest')], total=None)
p.set_body('🔠 Spelling: Doubling final consonants in short-vowel words',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti add the endings', 'Tap <b>Play</b>. Watch what happens to each word when Opti adds an ending.') + host('demo', 'spell') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'spell') +
    '<div class="dol-answer" id="spellNotice">\n<p><strong>The pattern:</strong> Look at the end of a short word. <strong>One short vowel, then one consonant?</strong> '
    'Double that consonant before you add ed, ing, er or est: <em>hum → humming</em>, <em>red → redder</em>. Two consonants at the end, two vowels, or an x? Just add the ending: '
    '<em>jump → jumping</em>, <em>rain → raining</em>, <em>mix → mixing</em>.</p>\n</div>\n' +
    H('Your turn: sort the words', 'Find each word’s base word. Tap the word. Then tap what happened to the base word.') + ssort +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'spell'),
    newtitle='🔠 Spelling: Double the last letter', sub='Short vowel + one consonant? Double it')

p.drop_activity('🪶 Writing Connection')
chip_rows(p)

# ── Reading ──
art = article('Text Features Help Readers', '🔎', [
    'When you open a nonfiction book or article, you’ll find tools that help you understand it. These tools are called <strong>text features</strong>.',
    'A <strong>heading</strong> is a title for one part of the text. It tells what that part is about. A <strong>caption</strong> is a sentence under a picture that tells what you are looking at. '
    'A <strong>sidebar</strong> is a box of extra facts beside the main text.',
    'Some features help you find your way around a book. A <strong>table of contents</strong> lists the chapters and their page numbers. A <strong>glossary</strong>, at the back, tells what the important words mean. '
    'A <strong>diagram</strong> is a drawing with labels and arrows that shows how something works, like the parts of a bike.',
    'Good readers use these features on purpose. <strong>Before</strong> reading, they look at the headings and pictures to see what’s coming. <strong>During</strong> reading, they read the captions. '
    '<strong>After</strong> reading, they check the glossary for tricky words.'])
p.set_body('📰 Read: Text Features Help Readers',
    do('Read the Pause and Think question first. Then read the article. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Stop after the part about the table of contents and the glossary.</strong> You want to know what a hard word means. Which feature helps you? Say it out loud.</p></div>\n</div></div>\n' + art,
    sub='A true article about text features')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the article.',
    'What is the whole article about?',
    'What is the difference between a heading and a caption?', 'A heading ..., but a caption ...',
    'Pick two text features. Tell how each one helps a reader.', 'A ... helps a reader ... A ... helps ...'),
    newtitle='📖 Article Thinking', sub='Answer in full sentences. Use details from the article.')

p.set_body('Writer&rsquo;s Workshop: Week 7 &middot; Travel Guide',
    ww_head('pick a place you know, and plan your travel guide', 0, TRAVEL) +
    H('Clara plans her guide', 'Tap <b>Play</b>. Watch Clara pick her place and sort her notes into three sections. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: where does the note go?', 'Read the question. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: plan your guide', 'Type the name of your place. Then type a few notes for each section: About the Place, Things to Do and Helpful Tips.') +
    box('journal-writing', 'My travel guide plan', 'My place: ...&#10;About the Place: ...&#10;Things to Do: ...&#10;Helpful Tips: ...', 'dot-writing', 170, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 7 &middot; Travel Guide', sub='Plan your guide')

p.save()
