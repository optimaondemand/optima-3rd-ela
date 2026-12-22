#!/usr/bin/env python3
"""Refresh 1 · Lesson 5.3 (Flat Stanley: summarize Chapter 4; final copy). Reads git HEAD, writes ~/g3w01/pristine.

Day 3: Word Study is Opti's reminder, then practice. Show What You Know is spelling.

Accuracy and copyright pass:
  - DOL: the model was book lines (449) and the fix-it was the book's next sentence (450-451). Both are now
    original sentences, true to Chapter 5.
  - Copywork printed a book line (115); now a locating phrase.
  - Vocabulary cards repeated the week 1-2 book excerpts (21 and 25 words) and the made-up week 3 sentence. Day 3 is
    now a fill-in with original sentences.
  - Spelling "word builder" was tap-to-reveal only; now each word gets "t, d or extra beat?" with a reason for every
    wrong tap.
  - Reading and the chapter questions were about the student's own narrative, the same job as Writer's Workshop.
    Reading now summarizes Chapter 4; Read like a writer uses "Mrs. Lambchop made hot chocolate to celebrate the
    occasion." (9 words, lines 456-457).
  - Writer's Workshop was "share your story"; the arc map puts the final copy with a title here."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-5-3-review-edit.html'
p = Page(F)

common(p, [
    'I answered both questions in full sentences.',
    'I wrote my final copy with a title.',
    'I wrote my Show What You Know about the sounds of ed.',
    'I copied my work and pasted it in Canvas.'], GATHER)

def fill(fid, before, ans, after, n=12):
    return '<div class="fillin-item">%s<input class="fillin-input" id="%s" data-answer="%s" maxlength="%d" placeholder="______">%s</div>\n' % (before, fid, ans, n, after)

# ── Warm-Up ──
p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Mrs. Lambchop', 'A name gets capitals. Mrs. has a period.') + ' made hot ' +
    hl('chocolate.', 'The sentence ends with a period. Made already happened, so it tells about the past.'),
    'stanley and arthur shook hands',
    '<strong>S</strong>tanley and <strong>A</strong>rthur shook hands<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 2. Find where Stanley finds his mother’s ring and the policemen are rude. It starts <strong>&ldquo;Good for you, Stanley,&rdquo;</strong></div></div>\n' +
    journal('Copy both sentences. Look for the comma before Stanley’s name, and the word that shows how she turned.') +
    sayit('Why do you think Mrs. Lambchop turned angrily to the policemen?'),
    sub='Your best handwriting')

# ── Word Study (Day 3: Opti's reminder, then practice) ──
fg = ('<div class="fillin-game" id="fillinGame">\n' +
      fill('fill1', 'The base word in <em>celebrated</em> is ', 'celebrate', '.') +
      fill('fill2', 'The base word in <em>shouted</em> is ', 'shout', '.') +
      fill('fill3', 'The base word in <em>flattened</em> is ', 'flatten', '.') +
      fill('fill4', 'The base word in <em>returned</em> is ', 'return', '.') +
      '<button class="fillin-check-btn" onclick="checkMorphFill(this)">Check My Answers</button>\n<div class="fillin-feedback">🌱 All correct!</div></div>\n')
p.set_body('🌱 Morphology: Suffix -ed shows past action',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the base word', 'Cover the <b>ed</b>. Type the base word in each box. Then tap <b>Check My Answers</b>.') + fg,
    newtitle='🌱 Morphology: The ending ed', sub='Type the base word')

voc = ('<div class="fillin-game" id="vocabFillin">\n'
       '<div class="callout callout-info"><span class="callout-icon">📚</span><p><strong>Word bank:</strong> marvel · measurements · jealous · expensive</p></div>\n' +
       fill('vfill1', 'The magic trick was so amazing that we could only ', 'marvel', ' at it.', 15) +
       fill('vfill2', 'Before we bought the curtains, Dad took the ', 'measurements', ' of the window.', 15) +
       fill('vfill3', 'My friend got a puppy, and I felt ', 'jealous', ', because I wanted one too.', 15) +
       fill('vfill4', 'That video game costs a lot of money. It’s too ', 'expensive', ' for me.', 15) +
       '<button class="fillin-check-btn" onclick="checkMorphFill(this)">Check My Answers</button>\n<div class="fillin-feedback">🌱 All correct!</div></div>\n')
p.set_body("🔤 Vocabulary: Words We've Met Before",
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: finish each sentence', 'Read each sentence. Type the word that fits. Then tap <b>Check My Answers</b>.') + voc,
    newtitle='🔤 Vocabulary: Words We’ve Met Before', sub='Use the old words in new sentences')

gf = ('<div class="fillin-game" id="gramFill">\n' +
      fill('gfill1', 'walk &rarr; ', 'walked', ' <span style="color:#7A88A8;font-size:13px;">(yesterday)</span>', 18) +
      fill('gfill2', 'help &rarr; ', 'helped', '', 18) +
      fill('gfill3', 'plan &rarr; ', 'planned', ' <span style="color:#7A88A8;font-size:13px;">(watch the last letter)</span>', 18) +
      fill('gfill4', 'carry &rarr; ', 'carried', ' <span style="color:#7A88A8;font-size:13px;">(watch the y)</span>', 18) +
      '<button class="fillin-check-btn" onclick="gramFillCheck(\'gramFill\')">Check My Answers</button>\n<div class="fillin-feedback" id="gramFill-fb">🌱 All correct!</div></div>\n')
p.set_body('✏️ Grammar: Past-tense verbs',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice"><p><strong>Remember:</strong> Most verbs just add <strong>ed</strong>. Two kinds change first: a short word that ends with one vowel and one consonant doubles the last letter (<em>stop → stopped</em>), and a y after a consonant changes to i (<em>cry → cried</em>).</p></div>\n' +
    H('Your turn: write the past tense', 'Type each verb the way you’d write it about yesterday. Then tap <b>Check My Answers</b>.') + gf +
    journal('Which two verbs changed their spelling? Write what happened to each one.'),
    newtitle='✏️ Grammar: Past-tense verbs', sub='Write it about yesterday')

SND = [('spell1', 'hopped', 't'), ('spell2', 'waited', 'extra beat'), ('spell3', 'cleaned', 'd'), ('spell4', 'laughed', 't')]
sg = '<div class="spotter-game" id="spellGame">\n' + ''.join(
    spot_rows([(r, ['t', 'd', 'extra beat'], a)], label='Say <strong>%s</strong> out loud. What does the ed sound like?' % w) for r, w, a in SND) + '</div>\n'
p.set_body('🔠 Spelling: Three sounds of -ed',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: what does ed sound like?', 'Say each word out loud. Listen to the very end. Then tap <b>t</b>, <b>d</b> or <b>extra beat</b>.') + sg +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Tell the three sounds ed can make. Write one word for each sound.', placeholder='Ed can sound like t, like in ... It can sound like d, like in ... It can add an extra beat, like in ...'),
    newtitle='🔠 Spelling: Three sounds of ed', sub='t, d or an extra beat?')

# ── Reading ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers can <strong>summarize</strong> a chapter in a few sentences: <strong>Somebody</strong> wanted something, <strong>but</strong> there was a problem, <strong>so</strong> they did something, <strong>then</strong> it ended.',
    [('Somebody wanted clue:', 'Who wanted something in Chapter 4, and what did they want?'),
     ('But so then clue:', 'What was the problem? What did Stanley do? How did it end?')],
    'Write a summary of Chapter 4 with Somebody, Wanted, But, So and Then.'),
    sub='Summarize a chapter')

rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence</div><div class="task-sentence">&ldquo;Mrs. Lambchop made hot chocolate to celebrate the occasion.&rdquo;</div></div>\n'
      + sayit('This is from the end of Chapter 5. It’s the middle of the night, and Stanley is round again. How do you think the family feels?')
      + '<p>The author doesn’t write <em>the family was glad</em>. He shows one small thing: hot chocolate in the middle of the night. One real detail lets you feel the happy ending yourself.</p>\n'
      + sayit('Why is hot chocolate a better detail than just saying the family was glad?')
      + journal('Think of the end of a good day. Write one small thing that happened, instead of saying it was good. For example: <em>We roasted marshmallows until the fire went out.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('&#9997;&#65039; Share Your Narrative',
    do('Read the Pause and Think question first. Then flip back to Chapter 4. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Flip back to Chapter 4, to the part where Stanley gets his idea.</strong> Who wanted something, and what was the problem? Say it out loud.</p></div>\n</div></div>\n'
    '<div class="open-book-wrap"><div class="open-book-cover"></div><div class="open-book-spine"></div><div class="open-book-pages-3"></div><div class="open-book-pages-2"></div><div class="open-book-pages-1"></div>\n'
    '<div class="open-book"><div class="open-book-left"><div class="open-book-left-deco">📬</div></div>\n'
    '<div class="open-book-right"><div class="open-book-title"><em>Flat Stanley</em></div><div style="height:10px;"></div>\n'
    '<div class="open-book-chapter" style="font-size:14px;color:#7A88A8;font-style:normal;font-family:\'Nunito\',sans-serif;font-weight:700;">Chapter 4 (look back)</div>\n'
    '<div class="open-book-prompt" style="margin-top:8px;">Open your book to Chapter 4, The Museum Thieves. Skim it again. You don’t need to read every word.</div></div></div></div>\n' + rw,
    newtitle='📕 Look Back: Chapter 4', sub='Summarize a chapter')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What was the problem at the Famous Museum?',
    'Summarize Chapter 4 with Somebody, Wanted, But, So and Then.', 'Mr. Dart wanted ..., but ... So Stanley ... Then ...',
    'Why is hot chocolate a good detail to end Chapter 5 with?', 'Hot chocolate is a good detail because ...'),
    newtitle='📖 Book Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 5 &middot; PUBLISH',
    ww_head('write your final copy, with a title', 4) +
    H('Your edited story', 'Here’s the story you checked last time. Don’t see it? That’s okay. Get out your story.') + host('carry') +
    H('Clara picks a title', 'Tap <b>Play</b>. Watch Clara choose a title for her story. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which title fits best?', 'Read all three. Then tap the one that fits Clara’s story best.') + host('guess', 'ww') +
    H('Your turn: write your final copy', 'Type your title on the first line. Then type your whole story, with every fix you made this week. Don’t add anything new.') +
    box('journal-writing', 'My final copy', 'My title&#10;&#10;I ...', 'dot-writing', 240, True) +
    journal('Draw a picture of the most important moment in your story on paper. Show it to someone at home.') +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 5 &middot; Publish', sub='Final copy and a title')

p.save()
