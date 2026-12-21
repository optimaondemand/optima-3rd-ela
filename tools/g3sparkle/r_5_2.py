#!/usr/bin/env python3
"""Refresh 1 · Lesson 5.2 (Flat Stanley: summarize the last chapter; edit verbs). Reads git HEAD, writes
~/g3w01/pristine.

Day 2: Word Study is Opti's reminder, then practice. Show What You Know is grammar.

Accuracy and copyright pass (Ch. 5 = lines 385-463):
  - DOL: the model was a misquote of lines 456-457 (the book says "to celebrate the occasion") and the fix-it was
    a close paraphrase of line 439. Both are now original sentences, true to Chapter 5.
  - Morphology match listed each word right above its own base word, which gave every answer away. Now mixed,
    with new words.
  - Grammar rows were made up ("Mrs. Lambchop called everyone to dinner"). New rows are true to the book.
  - Reading and the chapter questions were about the student's own narrative, the same job as Writer's Workshop.
    Reading now summarizes Chapter 5; the questions are about the book. Read like a writer keeps the scope's
    mentor sentence, "Everyone was terribly excited and happy, of course." (8 words, line 456).
  - Writer's Workshop was a reflection; the arc map puts editing verbs (past tense) here."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-5-2-review-revise.html'
p = Page(F)

common(p, [
    'I answered both questions in full sentences.',
    'I checked that my verbs stay in the past.',
    'I wrote my Show What You Know about past-tense verbs.',
    'I copied my work and pasted it in Canvas.'], GATHER)

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers can <strong>summarize</strong> one chapter, too. A short way to do it: <strong>Somebody</strong> wanted something, <strong>but</strong> there was a problem, <strong>so</strong> they did something, <strong>then</strong> it ended.',
    [('Somebody wanted clue:', 'Who is Chapter 5 about, and what does he want?'),
     ('But so then clue:', 'What’s the problem? What does someone do about it? How does it end?')],
    'Write a summary of Chapter 5 with Somebody, Wanted, But, So and Then.'),
    sub='Summarize a chapter')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Arthur', 'Arthur is a name, so it gets a capital letter.') + ' pumped air into ' +
    hl('Stanley.', 'Stanley is a name, so it gets a capital. The sentence ends with a period.'),
    'stanley shook his right foot',
    '<strong>S</strong>tanley shook his right foot<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

i, k = p.activity('🪶 Poetry')
p.s = p.s[:i] + p.s[i:k].replace('<div class="activity-body">', '<div class="activity-body">\n' + do('Read the poem out loud two times. The second time, read it slowly, like you’re giving a friend good advice.'), 1) + p.s[k:]

# ── Word Study (Day 2: Opti's reminder, then practice) ──
mm = match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick', [('floated', 'float'), ('pushed', 'push'), ('smelled', 'smell'), ('tossed', 'toss')])
p.set_body('🌱 Morphology: Suffix -ed shows past action',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its base word', 'Tap a word that ends with ed. Then tap the base word hiding inside it.') + mm,
    newtitle='🌱 Morphology: The ending ed', sub='Find the base word before ed')

VOC = [('marvel', 'To be amazed or surprised by something.'), ('measurements', 'How tall, wide or thick something is.'),
       ('jealous', 'Wanting what someone else has.'), ('expensive', 'Costing a lot of money.')]
p.set_body("🔤 Vocabulary: Words We've Met Before",
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='DCAB'),
    newtitle='🔤 Vocabulary: Words We’ve Met Before', sub='One word from each week')

GR = [('gram1', 'Mrs. Lambchop rapped on the mailbox.', 'rapped'), ('gram2', 'A trapdoor opened in the floor.', 'opened'),
      ('gram3', 'Stanley shouted for the police.', 'shouted'), ('gram4', 'Arthur pumped air into his brother.', 'pumped')]
gg = '<div class="spotter-game" id="grammarGame">\n' + ''.join(spot_rows([(r, s_.split(), a)]) for r, s_, a in GR) + '</div>\n'
p.set_body('✏️ Grammar: Past-tense verbs',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice"><p><strong>Remember:</strong> A <strong>past-tense verb</strong> tells about something that already happened. Most end with <strong>ed</strong>.</p></div>\n' +
    H('Your turn: tap the past-tense verb', 'Read each sentence. Tap the verb that tells what already happened.') + gg +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Write two sentences about something you did last weekend. Then write the two past-tense verbs.', placeholder='Last weekend, I ... The verbs are ... and ...'),
    newtitle='✏️ Grammar: Past-tense verbs', sub='Find the verb that already happened')

SP = [('spell1', ['walked', 'mailed', 'pumped', 'wanted'], 'wanted', 'Tap the word where ed adds a whole <strong>extra beat</strong>.'),
      ('spell2', ['closed', 'returned', 'landed', 'crashed'], 'crashed', 'Tap the word where ed sounds like <strong>t</strong>.'),
      ('spell3', ['wished', 'started', 'helped', 'flattened'], 'flattened', 'Tap the word where ed sounds like <strong>d</strong>.'),
      ('spell4', ['called', 'packed', 'smiled', 'celebrated'], 'celebrated', 'Tap the word where ed adds a whole <strong>extra beat</strong>.')]
sg = '<div class="spotter-game" id="spellGame">\n' + ''.join(spot_rows([(r, ws, a)], label=lab) for r, ws, a, lab in SP) + '</div>\n'
p.set_body('🔠 Spelling: Three sounds of -ed',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: be a sound detective', 'Say all four words out loud. Listen to the end of each one. Then tap the one the row asks for.') + sg,
    newtitle='🔠 Spelling: Three sounds of ed', sub='Listen to the end of the word')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence</div><div class="task-sentence">&ldquo;Everyone was terribly excited and happy, of course.&rdquo;</div></div>\n'
      + sayit('Arthur just made Stanley round again. Why is everyone so happy?')
      + '<p>Look at the last two words: <strong>of course</strong>. The author is winking at you, as if to say, well, obviously they were happy! He could have stopped at <em>happy</em>. Those two words make the sentence sound like a person talking to you.</p>\n'
      + sayit('Say the sentence without of course. How does it sound different?')
      + journal('Write a sentence about something that turned out well for you. End it with <em>of course</em>. For example: <em>We won the game, of course.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
title = '&#9997;&#65039; Reflect on Your Narrative'
p.set_body(title,
    do('Read the Pause and Think question first. Then flip back to Chapter 5. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Flip back to the part where Arthur finds the bicycle pump.</strong> Somebody wanted something, but there was a problem. Who wanted what, and what was the problem? Say it out loud.</p></div>\n</div></div>\n'
    '<div class="open-book-wrap"><div class="open-book-cover"></div><div class="open-book-spine"></div><div class="open-book-pages-3"></div><div class="open-book-pages-2"></div><div class="open-book-pages-1"></div>\n'
    '<div class="open-book"><div class="open-book-left"><div class="open-book-left-deco">📬</div></div>\n'
    '<div class="open-book-right"><div class="open-book-title"><em>Flat Stanley</em></div><div style="height:10px;"></div>\n'
    '<div class="open-book-chapter" style="font-size:14px;color:#7A88A8;font-style:normal;font-family:\'Nunito\',sans-serif;font-weight:700;">Chapter 5 (look back)</div>\n'
    '<div class="open-book-prompt" style="margin-top:8px;">Open your book to Chapter 5, Arthur’s Good Idea. Skim it again. You don’t need to read every word.</div></div></div></div>\n' + rw,
    newtitle='📕 Look Back: Chapter 5', sub='Summarize the last chapter')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Who is Chapter 5 about, and what does he want?',
    'Summarize Chapter 5 in 3 sentences: the problem, what Arthur does and how it ends.', 'Stanley wanted ..., but ... So Arthur ... Then ...',
    'What do the words of course add to the author’s sentence?', 'The words of course make the sentence ...'),
    newtitle='📖 Book Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 5 &middot; PUBLISH',
    ww_head('check that your verbs stay in the past', 4) +
    H('Your edited story', 'Here’s the story you edited last time. Don’t see it? That’s okay. Get out your story.') + host('carry') +
    H('Clara checks her verbs', 'Tap <b>Play</b>. Watch Clara find verbs that slipped into now. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: pick the past-tense verb', 'Read the sentence. Then tap the verb that fits.') + host('guess', 'ww') +
    H('Your turn: check your verbs', 'Type your story below. Find every verb. If it slipped into now, change it to the past, like <em>run</em> to <em>ran</em>.') +
    box('journal-writing', 'My story with verbs checked', 'I ...', 'dot-writing', 220, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 5 &middot; Publish', sub='Edit: past-tense verbs')

p.save()
