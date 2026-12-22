#!/usr/bin/env python3
"""Refresh 1 · Lesson 6.3 (Nonfiction: A Short History of Postcards; the body of the letter). Reads git HEAD,
writes ~/g3w01/pristine.

Day 3: Word Study is Opti's reminder, then practice. Show What You Know is spelling.

Accuracy pass:
  - "Postcards are one of the oldest forms of quick communication" isn't so (smoke signals, notes, telegrams).
    Cut. Kept: Austria, 1869, the first government postcards (Austria-Hungary's Correspondenz-Karte, Oct. 1869);
    picture postcards popular in the early 1900s; people collected them; cheaper to mail than a letter (still true
    in 2026). Added what a picture postcard looks like: picture on one side, message and address on the other.
  - "Key terms: Date, Greeting, Message, Signature" were letter words, not words from this article.
  - Morphology: the fill-in became a "real ing ending or just letters?" spotter, with a reason for every wrong tap.
    Grammar fill-in became a tap-the-capital spotter (its hints never showed a reason). Spelling proofreading rows
    gave no reasons; now a fill-in with a hint and a reason for each word.
  - Reading had extra graded boxes (Pause and Think, Read like a Reader/Writer, Mimic, What Good Readers Do).
    Now say-it and journal callouts."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-6-3-nonfiction-postcards.html'
p = Page(F)

common6(p, [
    'I answered both questions in full sentences.',
    'I wrote the body of my letter, with news and a question.',
    'I wrote my Show What You Know about adding ed and ing.',
    'I copied my work and pasted it in Canvas.'], {
    'Reading:': 'I will find the central idea of a true article, and notice how it tells events in time order.',
    'Grammar:': 'I will find the names that need capital letters.',
    'Spelling:': 'I will add ed and ing, and explain when the word changes first.'})
quote_swap(p, 'Each one is like a tiny story from somewhere in the world.')

# ── Warm-Up ──
p.set_body('✏️ Daily Oral Language', dol_body(
    'The postcard came from ' + hl('Paris', 'Paris is the name of a city, so it gets a capital letter.') + ' on ' +
    hl('Tuesday.', 'Days of the week are names, so Tuesday gets a capital. The sentence ends with a period.'),
    'we got a postcard from mexico in july',
    '<strong>W</strong>e got a postcard from <strong>M</strong>exico in <strong>J</strong>uly<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Copy the sentence into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📰 From today’s article</div>'
    '<div class="task-sentence">In the early 1900s, picture postcards became very popular.</div></div>\n' +
    journal('Copy the whole sentence. Look for the comma after <em>1900s</em>. It shows where the time part ends.') +
    sayit('What does the first part of the sentence tell you: who, where or when?'),
    sub='Your best handwriting')

# ── Word Study (Day 3: Opti's reminder, then practice) ──
MO = [('morph1', ['king', 'sleeping', 'thing'], 'sleeping'), ('morph2', ['bring', 'painting', 'spring'], 'painting'),
      ('morph3', ['string', 'sting', 'climbing'], 'climbing'), ('morph4', ['cooking', 'swing', 'wing'], 'cooking')]
p.set_body('🌱 Morphology: Suffix -ing shows action happening',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: real ending or just letters?', 'Cover the ing in each word. Is a real word left? Tap the word where ing is a real ending.') +
    '<div class="spotter-game" id="morphGame">\n' + ''.join(spot_rows([(r, ws, a)]) for r, ws, a in MO) + '</div>\n',
    newtitle='🌱 Morphology: The ending ing', sub='Is ing a real ending, or just letters?')

VOC = [('souvenir', 'Something you keep to remember a place you visited.'), ('collect', 'To save lots of one kind of thing.'),
       ('popular', 'Liked by lots of people.'), ('message', 'Words you send to someone.')]
p.set_body('🔤 Vocabulary: This Week&rsquo;s Words',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means. You’ll see these words in today’s article.') +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC'),
    newtitle='🔤 Vocabulary', sub='Four postcard words')

GR = [('gram1', 'My cousin lives in utah.', 'utah.'), ('gram2', 'The card came on saturday.', 'saturday.'),
      ('gram3', 'Our dog max barks at the mail truck.', 'max'), ('gram4', 'We drove to the beach in july.', 'july.')]
p.set_body('✏️ Grammar: Common and proper nouns review',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> Names of people, pets, places, days and months are proper nouns. They start with a capital letter.</p></div>\n' +
    H('Your turn: find the missing capital', 'Each sentence has one name that forgot its capital letter. Tap it.') +
    '<div class="spotter-game" id="grammarGame">\n' + ''.join(spot_rows([(r, s_.split(), a)]) for r, s_, a in GR) + '</div>\n' +
    journal('Write a sentence about your favorite month. Give the month its capital letter.'),
    newtitle='✏️ Grammar: Proper nouns', sub='Find the name that needs a capital')

p.set_body('🔠 Spelling: Adding -ed and -ing to base words',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: add the ending', 'Look at the end of each base word. Decide: just add, drop the e, or double. Type the new word. Then tap <b>Check My Answers</b>.') +
    fill_game([('fill1', 'hop + ed', 'hopped'), ('fill2', 'wave + ed', 'waved'), ('fill3', 'mix + ed', 'mixed'), ('fill4', 'clap + ed', 'clapped')]) +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Explain how to add <em>ing</em> to a word like <em>ride</em>. Then write two more words that follow the same rule.', placeholder='To add ing to ride, you ... Two more words are ...'),
    newtitle='🔠 Spelling: Adding ed and ing', sub='Just add, drop the e, or double')

# ── Reading ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Some articles tell about something over a long time, in <strong>time order</strong>. Good readers look for dates and time words, like <em>in 1869</em> or <em>today</em>. They help you see how things changed.',
    [('Central idea clue:', 'Ask: what is the whole article about?'),
     ('Time clue:', 'Find a date or a time word. What was happening then?')],
    'Write the central idea of today’s article. Then write one way postcards changed over time.'),
    sub='Notice time order')

art = article('A Short History of Postcards', '🏞️', [
    'A postcard is a card you can mail without an envelope. People have been sending postcards for more than 150 years.',
    'In <strong>1869</strong>, Austria became the first country to sell postcards made by the government. They were plain cards with a little room for a short message.',
    'In the <strong>early 1900s</strong>, picture postcards became very popular. One side had a photo or drawing of a famous building, a beach or a city. The other side had room for a message and an address.',
    'People bought so many postcards that some collected them, the way kids collect trading cards.',
    'Postcards cost less to mail than a letter. So they were an easy way to say, “I’m here, and I’m thinking of you.”',
    '<strong>Today</strong>, many people still send postcards from their trips. Some people keep one as a souvenir. Each one is like a tiny story from somewhere in the world.'])
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the question out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📰 The author’s sentence</div><div class="task-sentence">People bought so many postcards that some collected them, the way kids collect trading cards.</div></div>\n'
      + '<p>You may never have collected postcards. But you know what it’s like to collect something, like trading cards or stickers. The author <strong>compares</strong> something old to something you know, so you understand it right away.</p>\n'
      + sayit('What did the trading cards help you picture?')
      + journal('Explain something from long ago by comparing it to something you know. Start with <em>People</em> and use <em>the way</em>. For example: <em>People wrote letters, the way we send texts today.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📰 Read: A Short History of Postcards',
    do('Read the Pause and Think question first. Then read the article. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Stop after the part about picture postcards.</strong> How were they different from the first postcards in 1869? Say it out loud.</p></div>\n</div></div>\n' + art + rw,
    sub='A true article about postcards')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the article.',
    'When and where were the first government postcards sold?',
    'How did postcards change from 1869 to the early 1900s? Use details from the article.', 'In 1869, postcards were ... In the early 1900s, ...',
    'Why did people like sending postcards? Give two reasons from the article.', 'People liked postcards because ... Also, ...'),
    newtitle='📖 Article Thinking', sub='Answer in full sentences. Use details from the article.')

p.set_body('Writer&rsquo;s Workshop: Week 6 &middot; Friendly Letters',
    ww_head('write the body of your letter', 2, LETTER) +
    H('Your letter so far', 'Here’s your plan and your heading and greeting. Don’t see them? That’s okay. Think of who you’re writing to.') + host('carry') +
    H('Clara grows her body', 'Tap <b>Play</b>. Watch Clara turn two short sentences into a body her reader will love. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: find the question', 'Read all three. Then tap the sentence that asks the reader a question.') + host('guess', 'ww') +
    H('Your turn: write the body', 'Use your plan. Write at least three sentences. Share your news, and ask your reader a question.') +
    box('journal-writing', 'The body of my letter', 'I wanted to tell you that ... Did you ...?', 'dot-writing', 170, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 6 &middot; Friendly Letters', sub='The body')

p.save()
