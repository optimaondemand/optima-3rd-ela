#!/usr/bin/env python3
"""Refresh 1 · Lesson 6.4 (Nonfiction: The Five Parts of a Friendly Letter; closing, signature and the whole letter).
Reads git HEAD, writes ~/g3w01/pristine.

Day 4: Word Study is Opti's reminder, then practice. Show What You Know is vocabulary.

Accuracy pass:
  - Article facts kept (five parts, heading at the top right with address and date, Dear + name + comma, closing
    with a comma, signature under it). Plain words; "With love" → "Love" so both examples are short.
  - Chapter question "Why does the greeting end with a comma and not an exclamation mark?" has no answer in the
    article. Questions now ask what the article tells.
  - Grammar rows (gramSpotFix) had no reasons. Now tap-the-common-noun rows, one common noun per sentence.
  - Spelling dice were self-check only; now a sort with a reason for every wrong drop.
  - Reading had extra graded boxes (Pause and Think, Read like a Reader/Writer, Mimic, What Good Readers Do).
    Now say-it and journal callouts."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-6-4-nonfiction-letter-structure.html'
p = Page(F)

common6(p, [
    'I answered both questions in full sentences.',
    'I wrote my whole letter, with all five parts.',
    'I wrote my Show What You Know about this week’s words.',
    'I copied my work and pasted it in Canvas.'], {
    'Reading:': 'I will explain how a true article is organized, part by part.',
    'Grammar:': 'I will explain the difference between a common noun and a proper noun.',
    'Spelling:': 'I will sort words by what happens when ed or ing is added.'})

# ── Warm-Up ──
p.set_body('✏️ Daily Oral Language', dol_body(
    hl('I', 'The word I is always a capital letter.') + ' will visit you in ' +
    hl('Dallas', 'Dallas is the name of a city, so it gets a capital.') + ' in ' +
    hl('May.', 'Months are names, so May gets a capital. The sentence ends with a period.'),
    'my friend lily moved to atlanta in april',
    '<strong>M</strong>y friend <strong>L</strong>ily moved to <strong>A</strong>tlanta in <strong>A</strong>pril<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

i, k = p.activity('🪶 Poetry')
p.s = p.s[:i] + p.s[i:k].replace('<div class="activity-body">', '<div class="activity-body">\n' + do('Read the poem out loud two times. The second time, read it softly, like you’re writing to a friend far away.'), 1) + p.s[k:]

# ── Word Study (Day 4: Opti's reminder, then practice) ──
p.set_body('🌱 Morphology: Suffix -ing shows action happening',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its base word', 'Tap a word that ends with ing. Then tap the base word hiding inside it.') +
    match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick', [('camping', 'camp'), ('melting', 'melt'), ('blinking', 'blink'), ('hunting', 'hunt')], order='DACB'),
    newtitle='🌱 Morphology: The ending ing', sub='Find the base word before ing')

VOC = [('heading', 'The top part of a letter, with your address and the date.'), ('greeting', 'The part of a letter that says hello, like Dear Grandma.'),
       ('closing', 'The part of a letter that says goodbye, like Your friend.'), ('signature', 'Your name, written at the end of a letter.')]
p.set_body('🔤 Vocabulary: This Week&rsquo;s Words',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means. These are the parts of your letter.') +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='CDBA') +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Pick two words from this week: scale, compass rose, key, symbol, carrier, sort, ZIP code, deliver, souvenir, collect, popular, message, heading, greeting, closing or signature. Use each one in a sentence.',
         placeholder='The ... on my map ... My ...'),
    newtitle='🔤 Vocabulary', sub='The parts of a letter')

GR = [('gram1', 'Leo read a book.', 'book.'), ('gram2', 'Texas has a big river.', 'river.'),
      ('gram3', 'Kim lost her map.', 'map.'), ('gram4', 'Jay fed the cat on Monday.', 'cat')]
p.set_body('✏️ Grammar: Common and proper nouns review',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> A <strong>common noun</strong> could be any person, place or thing, so it stays small. A <strong>proper noun</strong> is a name, so it gets a capital.</p></div>\n' +
    H('Your turn: tap the common noun', 'Each sentence has a name in it. Find the other noun, the one that could be any one. Tap it.') +
    '<div class="spotter-game" id="grammarGame">\n' + ''.join(spot_rows([(r, s_.split(), a)]) for r, s_, a in GR) + '</div>\n' +
    journal('Write a sentence about a pet you know, or one you’d like to have. Use its name, a proper noun, and one common noun.'),
    newtitle='✏️ Grammar: Common and proper nouns', sub='Find the noun that could be any one')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
    [('add', 'Just add the ending'), ('drop', 'Drop the e'), ('double', 'Double the last letter')],
    [('drop', 'closing'), ('double', 'dropped'), ('add', 'called'), ('drop', 'taped'), ('add', 'asking'), ('double', 'grabbed'),
     ('add', 'waited'), ('double', 'planning'), ('drop', 'writing')])
p.set_body('🔠 Spelling: Adding -ed and -ing to base words',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: sort the words', 'Look at each word. Find its base word. Tap the word. Then tap what happened to the base word.') + ssort,
    newtitle='🔠 Spelling: Adding ed and ing', sub='Just add, drop the e, or double')

# ── Reading ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Some articles are organized <strong>part by part</strong>. Each part gets its own few sentences. Good readers find the central idea, then notice how the parts fit together.',
    [('Central idea clue:', 'Ask: what is the whole article about?'),
     ('Parts clue:', 'Count the parts the article explains. What job does each one do?')],
    'Write the central idea of today’s article. Then tell how the author organized it.'),
    sub='Notice how an article is organized')

art = article('The Five Parts of a Friendly Letter', '💌', [
    'A friendly letter has five parts, and each part has a job.',
    'The <strong>heading</strong> goes at the top right. It has your address and the date.',
    'The <strong>greeting</strong> comes next. It says hello. Most greetings start with <em>Dear</em>, then the person’s name and a comma.',
    'The <strong>body</strong> is the biggest part. It’s where you share your news, tell how you feel and ask questions.',
    'The <strong>closing</strong> says goodbye. Two closings you might use are <em>Your friend,</em> and <em>Love,</em>. A comma goes after the closing.',
    'The <strong>signature</strong> is your name, written under the closing.',
    'When all five parts are in the right place, your letter is ready to send!'])
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the question out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📰 The author’s sentence</div><div class="task-sentence">When all five parts are in the right place, your letter is ready to send!</div></div>\n'
      + '<p>This is the article’s last sentence, and it does two jobs. It <strong>sums up</strong> all five parts, and it tells you what comes <strong>next</strong>: sending your letter. The first half starts with <em>When</em>. The second half tells what happens then.</p>\n'
      + sayit('What two jobs does this last sentence do?')
      + journal('Write a last sentence for something that has steps, like making a sandwich. Start with <em>When</em>. For example: <em>When the bread, cheese and ham are stacked, your sandwich is ready to eat!</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📰 Read: The Five Parts of a Friendly Letter',
    do('Read the Pause and Think question first. Then read the article. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Stop after the part about the greeting.</strong> How does a greeting start, and what comes after the name? Say it out loud.</p></div>\n</div></div>\n' + art + rw,
    sub='A true article about letters')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the article.',
    'Why does a letter need a greeting?',
    'List the five parts of a friendly letter, from the top to the bottom.', 'The five parts are ...',
    'Pick two parts of a letter. Tell the job each one does.', 'The ... tells ... The ... is where ...'),
    newtitle='📖 Article Thinking', sub='Answer in full sentences. Use details from the article.')

p.set_body('Writer&rsquo;s Workshop: Week 6 &middot; Friendly Letters',
    ww_head('add the closing and signature, then check your whole letter', 3, LETTER) +
    H('Your letter so far', 'Here’s your heading, greeting and body. Don’t see them? That’s okay. Get out your letter.') + host('carry') +
    H('Clara finishes her letter', 'Tap <b>Play</b>. Watch Clara fix the end of her letter. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: pick the closing', 'Read all three. Then tap the one written the right way.') + host('guess', 'ww') +
    H('Your turn: write your whole letter', 'Type your whole letter: heading, greeting, body, closing and signature. Skip a line between the parts.') +
    box('journal-writing', 'My friendly letter', 'Street address&#10;City, State ZIP&#10;Month Day, Year&#10;&#10;Dear ...,&#10;&#10;...&#10;&#10;Your friend,&#10;...', 'dot-writing', 300, True) +
    H('Check your work', 'Tap each line that is true for your letter.') + host('wwcheck') +
    journal('If you can, copy your letter onto paper, put it in an envelope and mail it. A grown-up can help you with the stamp.'),
    newtitle='Writer&rsquo;s Workshop: Week 6 &middot; Friendly Letters', sub='Closing, signature and check')

p.save()
