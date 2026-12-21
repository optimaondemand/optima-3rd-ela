#!/usr/bin/env python3
"""Refresh 1 · Lesson 6.2 (Nonfiction: How Does a Letter Travel?; heading and greeting). Reads git HEAD, writes
~/g3w01/pristine.

Day 2: Word Study is Opti's reminder, then practice. Show What You Know is grammar.

Accuracy pass (USPS: First-Class Mail service standard is 1-5 days, about.usps.com service-standard fact sheet 2025):
  - "Before email, a letter was the fastest way to share news with someone far away" isn't true: the telegraph and
    the telephone were faster. It was also the header quote. Now: before phones and email, letters were the main way.
  - "One day for nearby mail or a week for mail sent far away" → a day or two nearby, up to five days across the
    country. "Trucks, trains, or airplanes" → trucks and airplanes (mail stopped riding trains in 1977). Sorting by
    machine happens at a big mail center, not the corner post office.
  - Morphology match: four new ing words, meanings mixed. Spelling: the spotter rows had no reasons; new rows,
    each with a reason for every wrong spelling. Grammar spotter rows: one proper noun per sentence.
  - Reading had three extra graded boxes (Pause and Think, Read like a Reader, Read like a Writer, Mimic). Now say-it
    and journal callouts. The mentor sentence uses the scope's point: informational writing puts facts in order.
  - Writer's Workshop asked students to type their home address. Now they may use their own or make one up."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-6-2-nonfiction-mail.html'
p = Page(F)

common6(p, [
    'I answered both questions in full sentences.',
    'I wrote my heading and greeting.',
    'I wrote my Show What You Know about proper nouns.',
    'I copied my work and pasted it in Canvas.'], {
    'Reading:': 'I will follow the steps in a true article, in the order they happen.',
    'Grammar:': 'I will find the proper noun in a sentence.',
    'Spelling:': 'I will pick the right spelling for words with ed and ing.'})
quote_swap(p, 'When you drop a letter in a mailbox, it starts a trip.')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Some articles explain how something happens, <strong>step by step</strong>. Good readers find the central idea, then follow the steps <strong>in order</strong>. Words like <em>first</em>, <em>next</em> and <em>then</em> help.',
    [('Central idea clue:', 'Ask: what is the whole article explaining?'),
     ('Order clue:', 'Find the words first, next and then. What happens at each one?')],
    'Write the central idea of today’s article. Then write the first step.'),
    sub='Follow the steps in order')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Ms.', 'Ms. is a title that goes with a name. It starts with a capital and ends with a period.') + ' ' +
    hl('Park', 'Park is her name, so it gets a capital letter.') + ' mailed a letter to ' +
    hl('Ohio', 'Ohio is the name of a state, so it gets a capital.') + ' on ' +
    hl('Monday.', 'Days of the week are names, so Monday gets a capital. The sentence ends with a period.'),
    'sam got a letter from aunt rosa on friday',
    '<strong>S</strong>am got a letter from <strong>A</strong>unt <strong>R</strong>osa on <strong>F</strong>riday<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

i, k = p.activity('🪶 Poetry')
p.s = p.s[:i] + p.s[i:k].replace('<div class="activity-body">', '<div class="activity-body">\n' + do('Read the poem out loud two times. The second time, read it like you are the letter, telling about your trip.'), 1) + p.s[k:]

# ── Word Study (Day 2: Opti's reminder, then practice) ──
p.set_body('🌱 Morphology: Suffix -ing shows action happening',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its base word', 'Tap a word that ends with ing. Then tap the base word hiding inside it.') +
    match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick', [('dreaming', 'dream'), ('kicking', 'kick'), ('floating', 'float'), ('ringing', 'ring')]),
    newtitle='🌱 Morphology: The ending ing', sub='Find the base word before ing')

VOC = [('carrier', 'A person whose job is to pick up and bring the mail.'), ('sort', 'To put things into groups.'),
       ('ZIP code', 'A five-number code that tells which town and neighborhood mail is going to.'), ('deliver', 'To bring something to the place where it’s going.')]
p.set_body('🔤 Vocabulary: This Week&rsquo;s Words',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means. You’ll see all four words in today’s article.') +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='DCAB'),
    newtitle='🔤 Vocabulary', sub='Four mail words')

GR = [('gram1', 'My letter went to Kansas.', 'Kansas.'), ('gram2', 'The carrier gave Maria a postcard.', 'Maria'),
      ('gram3', 'Our post office is closed on Sunday.', 'Sunday.'), ('gram4', 'My uncle lives near Chicago.', 'Chicago.')]
p.set_body('✏️ Grammar: Common and proper nouns review',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice"><p><strong>Remember:</strong> A <strong>proper noun</strong> names one special person, place or thing. Days of the week are proper nouns too. They all start with a capital letter.</p></div>\n' +
    H('Your turn: tap the proper noun', 'Read each sentence. Tap the word that names one special person, place or day.') +
    '<div class="spotter-game" id="grammarGame">\n' + ''.join(spot_rows([(r, s_.split(), a)]) for r, s_, a in GR) + '</div>\n' +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Write one sentence about a place you would like to visit. Then write the proper noun and one common noun from your sentence.', placeholder='I would like to visit ... The proper noun is ... A common noun is ...'),
    newtitle='✏️ Grammar: Proper nouns', sub='Find the name in each sentence')

SP = [('spell1', ['bakeing', 'baking', 'bakking'], 'baking'), ('spell2', ['swiming', 'swimeing', 'swimming'], 'swimming'),
      ('spell3', ['played', 'playd', 'playyed'], 'played'), ('spell4', ['joged', 'jogged', 'jogeed'], 'jogged')]
p.set_body('🔠 Spelling: Adding -ed and -ing to base words',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: pick the right spelling', 'Find the base word first. Then tap the word that is spelled right.') +
    '<div class="spotter-game" id="spellGame">\n' + ''.join(spot_rows([(r, ws, a)]) for r, ws, a in SP) + '</div>\n',
    newtitle='🔠 Spelling: Adding ed and ing', sub='Just add, drop the e, or double')

# ── Reading ──
art = article('How Does a Letter Travel?', '✉️', [
    'When you drop a letter in a mailbox, it starts a trip. <strong>First</strong>, a mail carrier picks it up and takes it to the post office.',
    '<strong>Next</strong>, the letter goes to a big mail center. There, machines sort the letters by ZIP code. A ZIP code is a five-number code that tells which town and neighborhood a letter is going to.',
    '<strong>Then</strong> the letters ride in trucks. Letters going far away may fly on airplanes.',
    'When a letter gets close to the place it’s going, it goes to the post office in that town. A mail carrier picks it up one last time and delivers it to the right mailbox.',
    'A letter to a nearby town can arrive in a day or two. A letter going across the country can take up to five days.',
    'Long ago, before phones and email, letters were the main way people shared news with someone far away. Today, a letter is still a special thing to find in your mailbox.'])
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the question out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📰 The author’s sentence</div><div class="task-sentence">First, a mail carrier picks it up and takes it to the post office.</div></div>\n'
      + '<p>Look at the first word: <strong>First</strong>. True articles that explain how something happens put the facts <strong>in the order they happen</strong>. Words like <em>first</em>, <em>next</em> and <em>then</em> tell you where you are, so you can follow along.</p>\n'
      + sayit('Find the words Next and Then in the article. What happens at each one?')
      + journal('Think of something you do in steps, like feeding a pet. Write the first step. Start with <em>First</em>. For example: <em>First, I scoop the food into the bowl.</em>'))
i, k = p.block('class="rwm-box')   # the old Read like a Reader / Writer / Mimic boxes (three extra graded boxes)
p.s = p.s[:i] + p.s[k:]
p.set_body('📰 Read: How Does a Letter Travel?',
    do('Read the Pause and Think question first. Then read the article. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Stop after the part about ZIP codes.</strong> What has happened to the letter so far? Say the steps in order.</p></div>\n</div></div>\n' + art + rw,
    sub='A true article about mail')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the article.',
    'Where does a letter go right after the mailbox?',
    'Tell three steps a letter takes, from the mailbox to the right mailbox. Use first, next and then.', 'First, ... Next, ... Then ...',
    'Why does a letter need a ZIP code? Use a detail from the article.', 'A letter needs a ZIP code because ...'),
    newtitle='📖 Article Thinking', sub='Answer in full sentences. Use details from the article.')

p.set_body('Writer&rsquo;s Workshop: Week 6 &middot; Friendly Letters',
    ww_head('write the heading and the greeting', 1, LETTER) +
    H('Your letter plan', 'Here’s the plan you wrote last time. Don’t see it? That’s okay. Think of who you’re writing to.') + host('carry') +
    H('Clara fixes her heading', 'Tap <b>Play</b>. Watch Clara fix the top of her letter. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: pick the greeting', 'Read all three. Then tap the one written the right way.') + host('guess', 'ww') +
    H('Your turn: write your heading and greeting', 'Type your address on two lines, then today’s date. You can use your own address or make one up. Skip a line, then type your greeting.') +
    box('journal-writing', 'My heading and greeting', 'Street address&#10;City, State ZIP&#10;Month Day, Year&#10;&#10;Dear ...,', 'dot-writing', 170, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 6 &middot; Friendly Letters', sub='Heading and greeting')

p.save()
