#!/usr/bin/env python3
"""Refresh 1 · Lesson 6.1 (Nonfiction: What Is a Map?; Day 1 of week 6). Reads git HEAD, writes ~/g3w01/pristine.

Week 6 is the first nonfiction week: four short articles written for the course (maps, how a letter travels,
postcards, the five parts of a friendly letter) and the friendly-letter unit in Writer's Workshop. The arc for
the letter comes from the page itself: Learn the Parts → Heading and Greeting → Body → Closing and Check.

Day 1: Word Study teaches (Opti's goal → watch → try one together → your turn → So the rule is…). Show What You
Know is morphology.

Accuracy and plain-language pass:
  - Article: kept the facts (title, compass rose, scale, key; road, physical and weather maps), rewritten in plain
    words with an example for scale and key.
  - Morphology said ing shows "action happening right now", but "I was reading" happened before. Now: ing tells
    that an action is going on. The fill-in mixed in map → mapping (a spelling rule); now four just-add words.
  - Spelling sort had only add ing / drop e. The scope is adding ed and ing, so it sorts ed and ing words into
    just add, drop the e and double the last letter.
  - Vocabulary match listed every word right beside its meaning. Now mixed; map → symbol.
  - Grammar sort listed the chips group by group. Mixed.
  - The Writing Connection merges into Writer's Workshop. The objectives said "I will define common and proper
    nouns review." Rewritten in plain words."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-6-1-nonfiction-maps.html'
p = Page(F)

common6(p, [
    'I answered both questions in full sentences.',
    'I planned my letter: who it’s to, two things to tell and one question.',
    'I wrote my Show What You Know about the ending ing.',
    'I copied my work and pasted it in Canvas.'], {
    'Reading:': 'I will find the central idea of a true article and the details that support it.',
    'Grammar:': 'I will tell common nouns from proper nouns.',
    'Spelling:': 'I will add ed and ing to words, and learn when the word changes first.'})

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers find the <strong>central idea</strong>: the one big point a whole article is about. Then they find the <strong>details</strong> that support it. Details are the facts that prove the big point.',
    [('Central idea clue:', 'Ask: what is the whole article about? The first and last sentences often tell you.'),
     ('Detail clue:', 'Find two facts that back up the big point.')],
    'Write the central idea of today’s article in one sentence. Then write one detail that supports it.'),
    sub='Find the central idea and details')

p.set_body('✏️ Daily Oral Language', dol_body(
    'Our class made a map of ' + hl('Miami,', 'Miami is the name of a city, so it gets a capital. A comma goes between a city and its state.') + ' ' +
    hl('Florida.', 'Florida is the name of a state, so it gets a capital. The sentence ends with a period.'),
    'my cousin lives in austin texas',
    '<strong>M</strong>y cousin lives in <strong>A</strong>ustin<strong>,</strong> <strong>T</strong>exas<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Copy the sentence into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📰 From today’s article</div>'
    '<div class="task-sentence">Maps help people find where they are, where they want to go, and how far away things are.</div></div>\n' +
    journal('Copy the whole sentence. It lists three things maps help with. Put a comma after each of the first two.') +
    sayit('What are the three things maps help people find?'),
    sub='Your best handwriting')

# ── Word Study (Day 1 teaches) ──
notice = ('<div class="dol-answer" id="morphNotice">\n<p><strong>The rule:</strong> The suffix <strong>ing</strong> goes on the end of an action word. '
          'It tells that the action <strong>is going on</strong>: I am <em>reading</em>. The dog is <em>barking</em>.</p>\n</div>')
p.set_body('🌱 Morphology: Suffix -ing shows action happening',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti take apart a word', 'Tap <b>Play</b>. Watch Opti find the ending of a word.') + host('demo', 'morph') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'morph') + notice + '\n' +
    H('Your turn: build the word', 'Put <b>ing</b> on the end of each word. Type the new word. Then tap <b>Check My Answers</b>.') +
    fill_game([('fill1', 'jump + ing', 'jumping'), ('fill2', 'sing + ing', 'singing'), ('fill3', 'fold + ing', 'folding'), ('fill4', 'rest + ing', 'resting')]) +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('In your own words, what does <em>ing</em> tell you? Write a sentence with an <em>ing</em> word in it.', placeholder='Ing tells ... For example, ...') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'morph'),
    newtitle='🌱 Morphology: The ending ing', sub='Ing tells that an action is going on')

VOC = [('scale', 'The part of a map that shows how far apart real places are.'), ('compass rose', 'The part of a map that shows north, south, east and west.'),
       ('key', 'The box on a map that tells what each symbol means.'), ('symbol', 'A small picture or mark that stands for something else.')]
p.set_body('🔤 Vocabulary: This Week&rsquo;s Words',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti figure out a word', 'Tap <b>Play</b>. Watch Opti use the article to figure out <b>scale</b>.') + host('demo', 'vocab') +
    H('Try one together: hunt for clues', 'Read the sentence. Tap the clue. Then tap what you think <b>compass rose</b> means.') +
    '<div class="vocab-grid">\n' + flip_card('compass rose', '🧭', 'The <strong>compass rose</strong> shows the directions: north, south, east and west.', VOC[1][1]) + '</div>\n' +
    H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') +
    '<div class="vocab-grid">\n' +
    flip_card('key', '🔑', 'The <strong>key</strong> tells what each symbol on the map means.', VOC[2][1]) +
    flip_card('symbol', '🌳', 'A tiny tree is a <strong>symbol</strong> that might stand for a park.', VOC[3][1]) +
    '</div>\n<div class="callout callout-info" style="margin-top:16px;"><span class="callout-icon">🎯</span><p><strong>Quick Match:</strong> Tap a word, then tap its meaning.</p></div>\n' +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='CADB') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'vocab'),
    newtitle='🔤 Vocabulary', sub='Four map words')

gsort = sort_game('gramSort', None, 'gramSort-score', "gramSortPick(this,'gramSort')", "gramSortDrop(this,'%s','gramSort')",
    [('common', 'Could name any one'), ('proper', 'Names one special one')],
    [('proper', 'Arizona'), ('common', 'river'), ('common', 'country'), ('proper', 'Japan'), ('proper', 'Oregon'), ('common', 'city'), ('common', 'mountain'), ('proper', 'Texas')], total=8)
p.set_body('✏️ Grammar: Common and proper nouns review',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Clara and Opti fix the capitals', 'Tap <b>Play</b>. Watch Opti help Clara with the names in her sentence.') + host('demo', 'gram') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice">\n<p><strong>The rule:</strong> A <strong>common noun</strong> names any person, place or thing, like <em>city</em>. '
    'A <strong>proper noun</strong> names one special one, like <em>Orlando</em>. A proper noun starts with a capital letter.</p>\n</div>\n' +
    H('Your turn: sort the nouns', 'Tap a word. Then tap the column it belongs in.') + gsort +
    H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') +
    journal('Write a sentence about where you live. Use one common noun and one proper noun. For example, a sentence about your street and your town.'),
    newtitle='✏️ Grammar: Common and proper nouns', sub='Names get capital letters')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
    [('add', 'Just add the ending'), ('drop', 'Drop the e'), ('double', 'Double the last letter')],
    [('double', 'stopped'), ('add', 'looked'), ('drop', 'baked'), ('add', 'fishing'), ('double', 'sitting'), ('drop', 'hiding'),
     ('drop', 'skated'), ('add', 'rained'), ('double', 'hugged'), ('add', 'helping'), ('drop', 'riding'), ('double', 'running')])
p.set_body('🔠 Spelling: Adding -ed and -ing to base words',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti add the endings', 'Tap <b>Play</b>. Watch what happens to each word when Opti adds ed or ing.') + host('demo', 'spell') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'spell') +
    '<div class="dol-answer" id="spellNotice">\n<p><strong>The pattern:</strong> Before you add <strong>ed</strong> or <strong>ing</strong>, look at the end of the word. '
    'Silent <strong>e</strong> at the end? Drop it: <em>hope → hoping</em>. One short vowel and one last consonant? Double the last letter: <em>run → running</em>. '
    'Anything else? Just add the ending: <em>walk → walked</em>.</p>\n</div>\n' +
    H('Your turn: sort the words', 'Look at each word. Find its base word. Tap the word. Then tap what happened to the base word.') + ssort +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'spell'),
    newtitle='🔠 Spelling: Adding ed and ing', sub='Just add, drop the e, or double')

p.drop_activity('🪶 Writing Connection')   # merged into Writer's Workshop

# ── Reading ──
art = article('What Is a Map?', '🗺️', [
    'A map is a drawing of a place, as if you were looking down on it from the sky. Maps help people find where they are, where they want to go, and how far away things are.',
    'Most maps have four helpful parts. The <strong>title</strong> tells what place the map shows. The <strong>compass rose</strong> shows the directions: north, south, east and west. '
    'The <strong>scale</strong> helps you figure out real distances. For example, one inch on the map might stand for one mile. The <strong>key</strong> tells what each symbol on the map means. A tiny tree might stand for a park.',
    'There are many kinds of maps. A <strong>road map</strong> shows streets and highways. A <strong>physical map</strong> shows land and water, like mountains and rivers. A <strong>weather map</strong> shows where it’s rainy, snowy or sunny.',
    'Every kind of map does the same big job. Maps help us understand our world.'])
p.set_body('📰 Read: What Is a Map?',
    do('Read the Pause and Think question first. Then read the article. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Stop after the part about the four helpful parts.</strong> You want to know how far it is to the park. Which part of the map helps you? Say it out loud.</p></div>\n</div></div>\n' + art,
    sub='A true article about maps')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the article.',
    'What is the whole article about?',
    'What is the central idea of the article? Write it in one sentence.', 'The central idea is ...',
    'Pick one part of a map: the title, compass rose, scale or key. Tell what it does, and when you would use it.', 'The ... shows ... I would use it when ...'),
    newtitle='📖 Article Thinking', sub='Answer in full sentences. Use details from the article.')

p.set_body('Writer&rsquo;s Workshop: Week 6 &middot; Friendly Letters',
    ww_head('meet the five parts of a friendly letter, and plan yours', 0, LETTER) +
    H('Clara’s letter', 'Tap <b>Play</b>. Watch Opti point to each part of Clara’s letter. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: name the part', 'Read the question. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: plan your letter', 'Who will you write to? Type their name, two things you want to tell them and one question you want to ask them.') +
    box('journal-writing', 'My letter plan', 'I will write to ... I want to tell them ... I want to ask ...', 'dot-writing', 140, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 6 &middot; Friendly Letters', sub='Learn the parts and plan')

p.save()
