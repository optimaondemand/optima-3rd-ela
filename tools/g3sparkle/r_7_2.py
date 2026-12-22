#!/usr/bin/env python3
"""Refresh 1 · Lesson 7.2 (Nonfiction: How People Communicate Across Distance; Draft Section 1). Reads git HEAD,
writes ~/g3w01/pristine.

Day 2: Word Study is Opti's reminder, then practice. Show What You Know is grammar.

Accuracy pass: article facts kept (signal fires and drums, runners, writing on clay tablets and scrolls, mail
routes, the telegraph in the 1800s, the telephone, email and texts). Plain words, with the telegraph's date
(1840s) and the first phone call (Alexander Graham Bell, Boston, March 10, 1876) used in the DOL.
  - Morphology match listed each word beside its base word; mixed with new words. Spelling and grammar spotter rows
    had no reasons; rebuilt with a reason for every wrong tap.
  - Reading had 4 extra graded boxes (Pause and Think, Read like a Reader/Writer, Mimic). The scope's mentor note
    ("a heading sentence doing its job in the middle of a paragraph") stays with the same sentence."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-7-2-nonfiction-communication.html'
p = Page(F)
TRAVEL = (['Plan Your Guide', 'Draft Section 1', 'Draft Sections 2 and 3', 'Publish'], 'Your travel guide, step by step')

common6(p, [
    'I answered both questions in full sentences.',
    'I wrote the About the Place section of my travel guide.',
    'I wrote my Show What You Know about commas in dates and places.',
    'I copied my work and pasted it in Canvas.'], {
    'Reading:': 'I will find the central idea of an article that tells how something changed over time.',
    'Grammar:': 'I will find the sentence with the commas in the right places.',
    'Spelling:': 'I will pick the right spelling when a last letter doubles.'})

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Some articles tell how something changed <strong>over time</strong>, from long ago to today. Good readers find the central idea, then find the sentence that <strong>pulls the facts together</strong>.',
    [('Central idea clue:', 'Ask: what is the whole article about?'),
     ('Pull-together clue:', 'Find a sentence that doesn’t add a new fact, but tells what all the facts add up to.')],
    'Write the central idea of today’s article in one sentence.'),
    sub='Find the central idea')

p.set_body('✏️ Daily Oral Language', dol_body(
    'The first phone call was made in ' + hl('Boston,', 'Boston is a city. A comma goes between a city and its state.') + ' ' +
    hl('Massachusetts,', 'Massachusetts is the state. In the middle of a sentence, a comma goes after the state too.') + ' on ' +
    hl('March 10,', 'A comma goes between the day and the year.') + ' ' + hl('1876.', 'The year comes last, and a period ends the sentence.'),
    'my pen pal lives in salem oregon',
    '<strong>M</strong>y pen pal lives in <strong>S</strong>alem<strong>,</strong> <strong>O</strong>regon<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

i, k = p.activity('🪶 Poetry')
p.s = p.s[:i] + p.s[i:k].replace('<div class="activity-body">', '<div class="activity-body">\n' + do('Read the poem out loud two times. The second time, read it slowly, so every line is easy to hear.'), 1) + p.s[k:]

# ── Word Study (Day 2: Opti's reminder, then practice) ──
p.set_body('🌱 Morphology: -ful',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its base word', 'Tap a word that ends with ful. Then tap the base word hiding inside it.') +
    match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick', [('cheerful', 'cheer'), ('fearful', 'fear'), ('restful', 'rest'), ('harmful', 'harm')]),
    newtitle='🌱 Morphology: The ending ful', sub='Find the base word before ful')

VOC = [('telegraph', 'A machine that sent messages as signals along wires.'), ('invention', 'Something new that someone made for the first time.'),
       ('scroll', 'A long piece of paper that people wrote on and rolled up.'), ('instant', 'Right away, with no waiting.')]
p.set_body('🔤 Vocabulary: This Week&rsquo;s Words',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means. You’ll see all four words in today’s article.') +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='DCAB'),
    newtitle='🔤 Vocabulary', sub='Four words about sending messages')

GR = [('gram1', ['We visited Atlanta, Georgia, in May.', 'We visited Atlanta Georgia in May.', 'We visited, Atlanta Georgia in May.'], 'We visited Atlanta, Georgia, in May.'),
      ('gram2', ['My cousin was born on April, 9 2019.', 'My cousin was born on April 9, 2019.', 'My cousin was born on April 9 2019.'], 'My cousin was born on April 9, 2019.'),
      ('gram3', ['The parade is in Mobile Alabama.', 'The parade is in Mobile, alabama.', 'The parade is in Mobile, Alabama.'], 'The parade is in Mobile, Alabama.')]
p.set_body('✏️ Grammar: Commas in dates and places',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice"><p><strong>Remember:</strong> A comma goes between the day and the year, and between a city and its state. In the middle of a sentence, a comma goes after the state, too.</p></div>\n' +
    H('Your turn: find the sentence written right', 'Read all three sentences in each row. Tap the one with every comma in the right place.') +
    '<div class="spotter-game g3-chips" id="grammarGame">\n' + ''.join(spot_rows([(r, ws, a)]) for r, ws, a in GR) + '</div>\n' +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Write one sentence that has a date and a city and state in it. Put in all the commas.', placeholder='On ..., I want to visit ..., ...'),
    newtitle='✏️ Grammar: Commas in dates and places', sub='Day, year · City, state')

SP = [('spell1', ['biger', 'bigger', 'bigeer'], 'bigger'), ('spell2', ['diging', 'diggin', 'digging'], 'digging'),
      ('spell3', ['wettest', 'wetest', 'wetttest'], 'wettest'), ('spell4', ['helpped', 'helped', 'helpd'], 'helped')]
p.set_body('🔠 Spelling: Doubling final consonants in short-vowel words',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: pick the right spelling', 'Find the base word first. Then tap the word that is spelled right.') +
    '<div class="spotter-game g3-chips" id="spellGame">\n' + ''.join(spot_rows([(r, ws, a)]) for r, ws, a in SP) + '</div>\n',
    newtitle='🔠 Spelling: Double the last letter', sub='Short vowel + one consonant? Double it')
chip_rows(p)

# ── Reading ──
art = article('How People Communicate Across Distance', '📡', [
    'People have always found ways to send messages far away. Long ago, people used <strong>signal fires</strong> and <strong>drums</strong> to send a message quickly. Runners carried messages on foot from one city to another.',
    'After writing was invented, people wrote on clay tablets and on long rolls called scrolls, and messengers carried them. Later, mail systems sent workers along set routes to carry letters.',
    'In the 1800s, the <strong>telegraph</strong> sent messages as signals along wires. It was faster than any horse. Then the <strong>telephone</strong> let people talk to someone far away. Today, <strong>email</strong> and text messages arrive almost instantly.',
    'Each invention changed how quickly and easily people could share news.',
    'But even today, a handwritten letter feels special. It says: I took the time to write these words just for you.'])
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the question out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📰 The author’s sentence</div><div class="task-sentence">Each invention changed how quickly and easily people could share news.</div></div>\n'
      + '<p>This sentence doesn’t add a new fact. It works like a <strong>heading in the middle of a paragraph</strong>: it tells you what all the facts before it add up to. Fires, runners, the telegraph, the phone: each one made sharing news faster.</p>\n'
      + sayit('What do all the inventions in the article have in common?')
      + journal('Think of three things you know about one topic, like three kinds of shoes. Write one sentence that says what they add up to. For example: <em>Each kind of shoe helps your feet do a different job.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📰 Read: How People Communicate Across Distance',
    do('Read the Pause and Think question first. Then read the article. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Stop after the part about the telegraph and the telephone.</strong> Put three ways of sending messages in order, from oldest to newest. Say it out loud.</p></div>\n</div></div>\n' + art + rw,
    sub='A true article about sending messages')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the article.',
    'What did people use to send messages long ago?',
    'What is the central idea of the article? Write it in one sentence.', 'The central idea is ...',
    'Pick two inventions from the article. Tell how each one made sharing news easier.', 'The ... let people ... The ...'),
    newtitle='📖 Article Thinking', sub='Answer in full sentences. Use details from the article.')

p.set_body('Writer&rsquo;s Workshop: Week 7 &middot; Travel Guide',
    ww_head('write the About the Place section', 1, TRAVEL) +
    H('Your plan', 'Here’s the plan you wrote last time. Don’t see it? That’s okay. Think of your place.') + host('carry') +
    H('Clara paints a picture', 'Tap <b>Play</b>. Watch Clara turn a plain sentence into one her reader can picture. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one paints a picture?', 'Read all three. Then tap the sentence that helps you see the place.') + host('guess', 'ww') +
    H('Your turn: write About the Place', 'Type the heading About the Place. Then write 3 or more sentences: where your place is, and what it looks, sounds or feels like.') +
    box('journal-writing', 'About the Place', 'About the Place&#10;... is in ..., ... It has ...', 'dot-writing', 170, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 7 &middot; Travel Guide', sub='Draft Section 1: About the Place')

p.save()
