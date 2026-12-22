#!/usr/bin/env python3
"""Refresh 1 · Lesson 7.3 (Nonfiction: U.S. Regions; Draft Sections 2 and 3). Reads git HEAD, writes ~/g3w01/pristine.

Day 3: Word Study is Opti's reminder, then practice. Show What You Know is spelling.

Accuracy pass:
  - "Boston, Massachusetts, where American history began" isn't so: people lived here for thousands of years before,
    and St. Augustine (1565) and Jamestown (1607) are older. Now: where many events of the American Revolution happened.
  - Great Lakes: "a large share of the world's fresh water" → about one-fifth of the fresh water on the surface of the
    Earth (EPA/NOAA figure: about 21 percent). Grand Canyon "over a mile deep" kept (about 6,000 feet).
  - Morphology fill-in had no reasons; now "which word means full of …?" rows. Grammar fill-in (gramFillCheck) and the
    spelling reveal buttons gave no reasons; grammar is now find-the-missing-comma rows and spelling a fill-in with hints.
  - Reading had 4 extra graded boxes. Read like a writer keeps the four-detail sentence about California."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-7-3-nonfiction-geography.html'
p = Page(F)
TRAVEL = (['Plan Your Guide', 'Draft Section 1', 'Draft Sections 2 and 3', 'Publish'], 'Your travel guide, step by step')

common6(p, [
    'I answered both questions in full sentences.',
    'I wrote the Things to Do and Helpful Tips sections of my travel guide.',
    'I wrote my Show What You Know about doubling the last letter.',
    'I copied my work and pasted it in Canvas.'], {
    'Reading:': 'I will use the headings of an article to find facts about each part of the United States.',
    'Grammar:': 'I will find where a comma is missing in a date or a place.',
    'Spelling:': 'I will add endings to short-vowel words, and explain when the last letter doubles.'})

# ── Warm-Up ──
p.set_body('✏️ Daily Oral Language', dol_body(
    'The Grand Canyon is in ' + hl('Arizona.', 'Arizona is the name of a state, so it gets a capital. The sentence ends with a period.') + ' We saw it on ' +
    hl('July 2,', 'July is a month, so it gets a capital. A comma goes between the day and the year.') + ' ' +
    hl('2025.', 'The year comes last, and a period ends the sentence.'),
    'we flew to boston massachusetts on june 1 2026',
    '<strong>W</strong>e flew to <strong>B</strong>oston<strong>,</strong> <strong>M</strong>assachusetts<strong>,</strong> on <strong>J</strong>une 1<strong>,</strong> 2026<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Copy the sentence into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📰 From today’s article</div>'
    '<div class="task-sentence">California alone has forests, deserts, mountains, and beaches all in one state.</div></div>\n' +
    journal('Copy the whole sentence. It lists four things. Put a comma after each of the first three.') +
    sayit('What four kinds of places does California have?'),
    sub='Your best handwriting')

# ── Word Study (Day 3: Opti's reminder, then practice) ──
MO = [('morph1', ['careful', 'caring', 'cared'], 'careful', 'Tap the word that means <strong>full of care</strong>.'),
      ('morph2', ['wondering', 'wonderful', 'wondered'], 'wonderful', 'Tap the word that means <strong>full of wonder</strong>.'),
      ('morph3', ['powers', 'powered', 'powerful'], 'powerful', 'Tap the word that means <strong>full of power</strong>.'),
      ('morph4', ['peaceful', 'peace', 'pieces'], 'peaceful', 'Tap the word that means <strong>full of peace</strong>.')]
p.set_body('🌱 Morphology: -ful',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: which one means full of?', 'Read the row’s question. Tap the word that means full of something.') +
    '<div class="spotter-game g3-chips" id="morphGame">\n' + ''.join(spot_rows([(r, ws, a)], label=lab) for r, ws, a, lab in MO) + '</div>\n',
    newtitle='🌱 Morphology: The ending ful', sub='Find the word that means full of')

VOC = [('region', 'A big part of a country, with places that are alike.'), ('climate', 'The kind of weather a place usually has.'),
       ('canyon', 'A deep valley with steep sides, often cut by a river.'), ('desert', 'A dry place that gets very little rain.')]
p.set_body('🔤 Vocabulary: This Week&rsquo;s Words',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means. You’ll see these words in today’s article.') +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC'),
    newtitle='🔤 Vocabulary', sub='Four words about places')

GR = [('gram1', ['We', 'moved', 'to', 'Reno', 'Nevada.'], 'Reno', 'Tap the word that needs a comma <strong>after</strong> it.'),
      ('gram2', ['Her', 'party', 'is', 'on', 'May', '9', '2027.'], '9', 'Tap the word that needs a comma <strong>after</strong> it.'),
      ('gram3', ['Grandpa', 'lives', 'in', 'Jackson', 'Mississippi.'], 'Jackson', 'Tap the word that needs a comma <strong>after</strong> it.')]
p.set_body('✏️ Grammar: Commas in dates and places',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> A comma goes after the city, before the state. In a date, a comma goes after the day, before the year.</p></div>\n' +
    H('Your turn: find the missing comma', 'Each sentence is missing one comma. Tap the word the comma should go after.') +
    '<div class="spotter-game" id="grammarGame">\n' + ''.join(spot_rows([(r, ws, a)], label=lab) for r, ws, a, lab in GR) + '</div>\n' +
    journal('Write today’s date the right way, with the comma. Then write it again for a day you’re looking forward to.'),
    newtitle='✏️ Grammar: Commas in dates and places', sub='Find the missing comma')

p.set_body('🔠 Spelling: Doubling final consonants in short-vowel words',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: add the ending', 'Look at the end of each base word. Decide: double the last letter, or just add the ending? Type the new word. Then tap <b>Check My Answers</b>.') +
    fill_game([('fill1', 'shop + ing', 'shopping'), ('fill2', 'thin + er', 'thinner'), ('fill3', 'rest + ed', 'rested'), ('fill4', 'sad + est', 'saddest')]) +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('When do you double the last letter before adding an ending? Use the word <em>sit</em> to explain. Then write one word where you don’t double.', placeholder='You double the last letter when ... Sit becomes ... You don’t double in ... because ...'),
    newtitle='🔠 Spelling: Double the last letter', sub='Short vowel + one consonant? Double it')
chip_rows(p)

# ── Reading ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Some articles split a big topic into parts, with a <strong>heading</strong> or a bold word for each part. Good readers use those headings to <strong>find a fact fast</strong>, without reading every word again.',
    [('Headings clue:', 'Find the bold words. Each one names one part of the United States.'),
     ('Find-it-fast clue:', 'Pick one region. Use its bold word to find one fact about it.')],
    'Write the name of one region and one fact about it from the article.'),
    sub='Use headings to find facts')

art = article('Interesting Places in the United States', '🧭', [
    'The United States is a big country with many different kinds of places. People often split it into five <strong>regions</strong>.',
    '<strong>Northeast:</strong> You can visit old cities like Boston, Massachusetts, where many events of the American Revolution happened.',
    '<strong>Southeast:</strong> Warm weather and beaches make states like Florida popular places to visit.',
    '<strong>Midwest:</strong> This region has wide-open farmland and the Great Lakes. These five huge lakes hold about one-fifth of all the fresh water on the surface of the Earth.',
    '<strong>Southwest:</strong> The Grand Canyon in Arizona is more than a mile deep.',
    '<strong>West:</strong> The West has deserts, mountains and the Pacific Ocean. California alone has forests, deserts, mountains, and beaches all in one state.',
    'No matter where you travel in the United States, you will find something different: a new climate, new food and new history to discover.'])
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the question out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📰 The author’s sentence</div><div class="task-sentence">California alone has forests, deserts, mountains, and beaches all in one state.</div></div>\n'
      + '<p>The author could have said California has many kinds of land. Instead, the author <strong>lists four</strong>: forests, deserts, mountains, beaches. Now you can picture them. The word <em>alone</em> adds something too: all that is in just one state!</p>\n'
      + sayit('Which is easier to picture: many kinds of land, or forests, deserts, mountains and beaches?')
      + journal('Write about a place you know, with four details in a row. For example: <em>Our park has swings, a slide, a pond and a big oak tree.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📰 Read: Interesting Places in the United States',
    do('Read the Pause and Think question first. Then read the article. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Stop after the Midwest.</strong> Without reading again, use the bold words to find which region has the Great Lakes. How did the bold words help? Say it out loud.</p></div>\n</div></div>\n' + art + rw,
    sub='A true article about the regions of the United States')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the article.',
    'What are the five regions in the article?',
    'Pick two regions. Write one fact about each from the article.', 'In the ..., ... In the ..., ...',
    'Which region would you most like to visit? Use a detail from the article to tell why.', 'I would like to visit the ... because the article says ...'),
    newtitle='📖 Article Thinking', sub='Answer in full sentences. Use details from the article.')

p.set_body('Writer&rsquo;s Workshop: Week 7 &middot; Travel Guide',
    ww_head('write the Things to Do and Helpful Tips sections', 2, TRAVEL) +
    H('Your guide so far', 'Here’s your plan and your About the Place section. Don’t see them? That’s okay. Think of your place.') + host('carry') +
    H('Clara makes her tips helpful', 'Tap <b>Play</b>. Watch Clara turn vague tips into helpful ones. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which tip helps most?', 'Read all three. Then tap the most helpful tip.') + host('guess', 'ww') +
    H('Your turn: write two sections', 'Type the heading Things to Do and write 2 or 3 sentences. Then type the heading Helpful Tips and write 2 tips, each with a reason.') +
    box('journal-writing', 'Things to Do and Helpful Tips', 'Things to Do&#10;One of the best things to do is ...&#10;&#10;Helpful Tips&#10;Bring ... because ...', 'dot-writing', 200, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 7 &middot; Travel Guide', sub='Draft Sections 2 and 3')

p.save()
