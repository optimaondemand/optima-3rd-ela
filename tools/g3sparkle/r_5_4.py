#!/usr/bin/env python3
"""Refresh 1 · Lesson 5.4 (Flat Stanley: one-sentence summary; publish day). Reads git HEAD, writes ~/g3w01/pristine.

Day 4: Word Study is Opti's reminder, then practice. Show What You Know is vocabulary.

Accuracy and copyright pass:
  - DOL: the model was the book's last two sentences (461, 15 words) and the fix-it rebuilt lines 458-459. Both are
    now original sentences.
  - Morphology year-review match listed each word right above its base word; now mixed.
  - Grammar: "Stanley folded the letter and mails it" never happens; now "Arthur opened the toy box and pulls out a
    pump" (Arthur does rummage in the storage box, lines 429-434).
  - Spelling dice were self-check only; now "find the odd one out", with a reason for every wrong tap.
  - Reading and questions asked for the final narrative and a reflection again (the 6th-8th boxes on the page).
    Reading is now a one-sentence summary of the book; Read like a writer uses "It had been a long and tiring day."
    (8 words, line 461).
  - Writer's Workshop: publish = read it aloud (recorded on the page) and name the sentence you're proudest of."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-5-4-review-publish.html'
p = Page(F)

common(p, [
    'I answered both questions in full sentences.',
    'I read my story out loud and recorded it.',
    'I wrote my Show What You Know about a vocabulary word.',
    'I copied my work and pasted it in Canvas.'], GATHER)

# ── Warm-Up ──
p.set_body('✏️ Daily Oral Language', dol_body(
    'The ' + hl('Lambchops', 'Lambchops is the family’s name, so it gets a capital letter.') + ' all fell ' +
    hl('asleep.', 'The sentence ends with a period. Fell tells about the past.'),
    'the end of flat stanley is happy',
    '<strong>T</strong>he end of <em><strong>F</strong>lat <strong>S</strong>tanley</em> is happy<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

i, k = p.activity('🪶 Poetry')
p.s = p.s[:i] + p.s[i:k].replace('<div class="activity-body">', '<div class="activity-body">\n' + do('Read the poem out loud two times. The second time, read it proudly, like it’s about you. It is!'), 1) + p.s[k:]

# ── Word Study (Day 4: Opti's reminder, then practice) ──
mm = match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick', [('unhappy', 'happy'), ('reread', 'read'), ('preview', 'view'), ('walked', 'walk')], order='BDAC')
p.set_body('🌱 Morphology: Suffix -ed shows past action',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its base word', 'This week and every week so far: re, un, pre and ed. Tap a word. Then tap the base word hiding inside it.') + mm,
    newtitle='🌱 Morphology: Word parts review', sub='re, un, pre and ed')

VOC = [('marvel', 'To be amazed or surprised by something.'), ('measurements', 'How tall, wide or thick something is.'),
       ('jealous', 'Wanting what someone else has.'), ('expensive', 'Costing a lot of money.')]
p.set_body("🔤 Vocabulary: Words We've Met Before",
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC') +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Pick one of these four words. Tell what it means in your own words. Then use it in a sentence about your own life.', placeholder='My word: ... It means ... My sentence: ...'),
    newtitle='🔤 Vocabulary: Words We’ve Met Before', sub='One word from each week')

GR = [('gspot1', 'Yesterday I pack my bag and walked to school.', 'pack'), ('gspot2', 'Arthur opened the toy box and pulls out a pump.', 'pulls'),
      ('gspot3', 'We planned the trip and pick a date.', 'pick'), ('gspot4', 'She smiles when she opened the box.', 'smiles')]
gg = '<div class="spotter-game" id="grammarGame">\n' + ''.join(spot_rows([(r, s_.split(), a)], fn='gramSpotFix') for r, s_, a in GR) + '</div>\n'
p.set_body('✏️ Grammar: Past-tense verbs',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice"><p><strong>Remember:</strong> A story about something that already happened stays in the past the whole way through. Every verb tells about the past.</p></div>\n' +
    H('Your turn: find the verb that slipped', 'Each sentence starts in the past, then one verb slips into now. Tap it.') + gg +
    journal('Write one of the sentences again, with both verbs in the past.'),
    newtitle='✏️ Grammar: Past-tense verbs', sub='Keep the whole story in the past')

ODD = [('spell1', ['jumped', 'kicked', 'painted'], 'painted'), ('spell2', ['played', 'smelled', 'fixed'], 'fixed'),
       ('spell3', ['needed', 'landed', 'sailed'], 'sailed'), ('spell4', ['baked', 'rolled', 'stuffed'], 'rolled')]
sg = '<div class="spotter-game" id="spellGame">\n' + ''.join(spot_rows([r], label='Two of these end with the same sound. Tap the one that’s <strong>different</strong>.') for r in ODD) + '</div>\n'
p.set_body('🔠 Spelling: Three sounds of -ed',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the odd one out', 'Say the three words out loud. Listen to the end of each one. Tap the one that sounds different.') + sg +
    journal('Write the three sounds of ed, with one word for each.'),
    newtitle='🔠 Spelling: Three sounds of ed', sub='Find the odd one out')

# ── Reading ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers can tell a whole book in <strong>one sentence</strong>. They name the character, the big problem and how it ends.',
    [('Problem clue:', 'What was Stanley’s big problem in the book?'),
     ('Ending clue:', 'How did the problem get solved in the end?')],
    'Write all of Flat Stanley in one sentence.'),
    sub='Summarize in one sentence')

rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence</div><div class="task-sentence">&ldquo;It had been a long and tiring day.&rdquo;</div></div>\n'
      + sayit('This is almost the very end of the book. What makes the day so long and tiring?')
      + '<p>The author doesn’t end with a lesson, like <em>Stanley learned to be himself</em>. He ends with a tired family going to sleep. A quiet ending lets the story come to a gentle stop, like turning off a light.</p>\n'
      + sayit('Why is going to sleep a good way to end this book?')
      + journal('Write a quiet last sentence for a day you remember. For example: <em>By the time we got home, the stars were out.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('&#9997;&#65039; Celebrate Your Narrative',
    do('Read the Pause and Think question first. Then flip to the end of your book. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Flip to the last page of the book.</strong> If you could only use one sentence to tell a friend about Flat Stanley, what would you say? Say it out loud.</p></div>\n</div></div>\n'
    '<div class="open-book-wrap"><div class="open-book-cover"></div><div class="open-book-spine"></div><div class="open-book-pages-3"></div><div class="open-book-pages-2"></div><div class="open-book-pages-1"></div>\n'
    '<div class="open-book"><div class="open-book-left"><div class="open-book-left-deco">📬</div></div>\n'
    '<div class="open-book-right"><div class="open-book-title"><em>Flat Stanley</em></div><div style="height:10px;"></div>\n'
    '<div class="open-book-chapter" style="font-size:14px;color:#7A88A8;font-style:normal;font-family:\'Nunito\',sans-serif;font-weight:700;">The end of the book</div>\n'
    '<div class="open-book-prompt" style="margin-top:8px;">Open your book to the last page of Chapter 5. Read the last few lines again.</div></div></div></div>\n' + rw,
    newtitle='📕 Look Back: The End', sub='The whole book in one sentence')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Would you tell a friend to read Flat Stanley? Why?',
    'Summarize Flat Stanley in one or two sentences. Name the character, the big problem and how it ends.', 'Flat Stanley is about ... who ... In the end, ...',
    'Why is a tired family going to sleep a good way to end the book?', 'It’s a good ending because ...'),
    newtitle='📖 Book Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 5 &middot; PUBLISH',
    ww_head('read your story out loud and celebrate', 4) +
    H('Your final copy', 'Here’s the final copy you wrote last time. Don’t see it? That’s okay. Get out your story.') + host('carry') +
    H('Clara reads hers out loud', 'Tap <b>Play</b>. Listen to Clara read her finished story. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: tell Clara what you liked', 'Tap the part of Clara’s story you liked best. Every answer is a good one.') + host('guess', 'ww') +
    H('Your turn: the sentence you’re proudest of', 'Copy the one sentence in your story you’re proudest of. Then tell why. After that, record yourself reading your whole story below.') +
    box('journal-writing', 'The sentence I’m proudest of', 'My sentence: ...&#10;I’m proud of it because ...', 'dot-writing', 120, True) +
    H('Record your story', 'Tap <b>● Record</b>. Read your whole final copy out loud, with your title first. Tap Stop when you finish. Then play it back.') + '<div class="g3-record-host"></div>\n' +
    H('Check your work', 'Tap each line that is true for you.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 5 &middot; Publish', sub='Read it out loud and celebrate')

p.save()
