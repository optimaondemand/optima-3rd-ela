#!/usr/bin/env python3
"""Refresh 1 · Lesson 3.3 (Flat Stanley, Chapter 5: Arthur's Good Idea). Reads git HEAD, writes ~/g3w01/pristine.

Day 3: Word Study is Opti's reminder, then practice. Show What You Know is spelling. Vocabulary meets the four
Chapter 5 words (gloomy, brave, pump, celebrate) with their meanings first.

Accuracy and copyright pass (flat_stanley_text.txt, Ch. 5 = lines 385-463):
  - DOL: the model was three book sentences ("Oh, Stanley," Arthur said… line 421) and the fix-it was a book line
    (453). Both are now original sentences that stay true to the chapter.
  - Copywork printed the book's "Thank you, Arthur" lines (449); now a locating phrase.
  - Morphology: pumping and celebrated are not un words. Now unsure and unbutton.
  - Vocabulary: "You’ll have to be brave," Arthur told his brother is a made-up quote (the book's line is "You're
    brave," 425), and "Arthur … put the end of its tube in Stanley's mouth" is false (Stanley does it, line 437).
    All four sentences are now original, with no book claim.
  - Grammar: "Arthur slept through the whole thing" and "Stanley folded himself into the envelope" are false, and
    "The doctor examined him" is Chapter 1. Four new sentences, true to Chapter 5.
  - Spelling dice were self-check only (no reason on a wrong answer) and used stuck/stone (Day 1) and pump (vocabulary).
    Now a long-vowel sort: which vowel says its name?
  - Writer's Workshop was titled ADD CRAFT; the arc map keeps week 3 on Draft.
  - The old Read like a Reader / Writer / Mimic had 3 text boxes; now say-it and journal lines around the 6-word
    mentor sentence "He took hold of Stanley's hand." (line 426). The Ch. 5 teasing is handled gently."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-3-3-stanley-ch5.html'
p = Page(F)

common(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote the heart of my story, slowed down.',
    'I wrote my Show What You Know about silent e.',
    'I copied my work and pasted it in Canvas.'], GATHER)

# ── Warm-Up ──
p.set_body('✏️ Daily Oral Language', dol_body(
    hl('&ldquo;Wiggle', 'An opening quotation mark, then a capital letter to start the spoken words.') + ' your hand if it ' +
    hl('hurts,&rdquo;', 'The spoken words end with a comma, INSIDE the closing quotation mark, because the sentence keeps going.') + ' said ' +
    hl('Arthur.', 'A name starts with a capital letter, and the sentence ends with a period.'),
    'look at stanley now cried mrs lambchop',
    '<strong>&ldquo;L</strong>ook at Stanley now<strong>!&rdquo;</strong> cried <strong>M</strong>rs<strong>.</strong> <strong>L</strong>ambchop<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to the end of Chapter 5. Find where Stanley’s right foot fills out. Right after that, Stanley thanks Arthur. It starts <strong>&ldquo;Thank you, Arthur&hellip;&rdquo;</strong></div></div>\n' +
    journal('Copy both of Stanley’s sentences. Look for the comma before Arthur’s name, and where the period goes. Put yours in the same spots.') +
    sayit('Why does Stanley say thank you two times?'),
    sub='Your best handwriting')

# ── Word Study (Day 3: Opti's reminder, then practice) ──
fg = p.get('id="fillinGame"')
for a, b in [('<em>pumping</em>', '<em>unsure</em>'), ('data-answer="pump"', 'data-answer="sure"'),
             ('<em>celebrated</em>', '<em>unbutton</em>'), ('data-answer="celebrate"', 'data-answer="button"')]:
    assert fg.count(a) == 1, a; fg = fg.replace(a, b)
p.set_body('🌱 Morphology: Prefix un- means not',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the base word', 'Cover the <b>un</b>. Type the base word in each box. Then tap <b>Check My Answers</b>.') + fg,
    newtitle='🌱 Morphology: The prefix un', sub='Type the base word')

voc = p.get('id="vocabClozeGame"')
for old, new in [
    ('Stanley was beginning to feel <input class="fillin-input" id="vcloze1" data-answer="gloomy" maxlength="10" placeholder="______"> about being flat forever.',
     'Three rainy days in a row made everyone feel <input class="fillin-input" id="vcloze1" data-answer="gloomy" maxlength="10" placeholder="______">.'),
    ('&ldquo;You&rsquo;ll have to be <input class="fillin-input" id="vcloze2" data-answer="brave" maxlength="10" placeholder="______">,&rdquo; Arthur told his brother.',
     'My little sister was <input class="fillin-input" id="vcloze2" data-answer="brave" maxlength="10" placeholder="______"> and didn’t cry when she got her shot.'),
    ('Arthur grabbed the bicycle <input class="fillin-input" id="vcloze3" data-answer="pump" maxlength="8" placeholder="______"> and put the end of its tube in Stanley&rsquo;s mouth.',
     'Dad used a <input class="fillin-input" id="vcloze3" data-answer="pump" maxlength="8" placeholder="______"> to put air in my flat bike tire.'),
    ('When Stanley was round again, the whole family gathered to <input class="fillin-input" id="vcloze4" data-answer="celebrate" maxlength="12" placeholder="______">.',
     'We had cake and balloons to <input class="fillin-input" id="vcloze4" data-answer="celebrate" maxlength="12" placeholder="______"> Grandpa’s birthday.')]:
    assert voc.count(old) == 1, old[:50]; voc = voc.replace(old, new)
voc = voc.replace(' style="font-family:Lora,Georgia,serif;font-style:italic;"', '')
p.set_body('🔤 Vocabulary: Words in Context',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the new words', 'Read each word and what it means. You’ll find all four in Chapter 5 today.') +
    '<div class="callout callout-info"><span class="callout-icon">📚</span><p><strong>gloomy</strong>: sad, with no hope<br><strong>brave</strong>: able to face something hard or scary<br>'
    '<strong>pump</strong>: a tool that pushes air in<br><strong>celebrate</strong>: do something fun because something good happened</p></div>\n' +
    H('Your turn: finish each sentence', 'Read each sentence. Type the word that fits. Then tap <b>Check My Work</b>.') + voc,
    newtitle='🔤 Vocabulary', sub='Four new words from Chapter 5')

gf = ('<div class="fillin-game" id="gramFill">\n'
      '<div class="fillin-item"><em>Arthur</em> found an old bicycle pump. &mdash; the underlined part is the <input class="fillin-input" id="gfill1" data-answer="subject" maxlength="18" placeholder="______"> <span style="color:#7A88A8;font-size:12px;">(subject or predicate)</span></div>\n'
      '<div class="fillin-item">The pajama buttons <em>popped off</em>. &mdash; the underlined part is the <input class="fillin-input" id="gfill2" data-answer="predicate" maxlength="18" placeholder="______"></div>\n'
      '<div class="fillin-item"><em>Mrs. Lambchop</em> made hot chocolate. &mdash; the underlined part is the <input class="fillin-input" id="gfill3" data-answer="subject" maxlength="18" placeholder="______"></div>\n'
      '<div class="fillin-item">The two brothers <em>shook hands</em>. &mdash; the underlined part is the <input class="fillin-input" id="gfill4" data-answer="predicate" maxlength="18" placeholder="______"></div>\n'
      '<button class="fillin-check-btn" onclick="gramFillCheck(\'gramFill\')">Check My Answers</button>\n'
      '<div class="fillin-feedback" id="gramFill-fb">🌱 All correct!</div></div>\n')
assert 'id="gramFill"' in p.s
p.set_body('✏️ Grammar: Subject and predicate',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice"><p><strong>Remember:</strong> The <strong>subject</strong> tells who or what. The <strong>predicate</strong> tells what they did.</p></div>\n' +
    H('Your turn: subject or predicate?', 'Look at the slanted words. Type <b>subject</b> or <b>predicate</b> in each box. Then tap <b>Check My Answers</b>.') + gf +
    journal('Write one sentence about Chapter 5. Then write its subject and its predicate.'),
    sub='Who or what, and what they did')

COLS = [('a', 'Long a, like cake'), ('i', 'Long i, like bike'), ('o', 'Long o, like home')]
CHIPS = [('a', 'shake'), ('i', 'smile'), ('o', 'rope'), ('a', 'flame'), ('i', 'wide'), ('o', 'nose'), ('i', 'prize'), ('a', 'grape')]
ssort = ('<div class="sort-game" id="spellSort"><div class="sort-bank" id="sortBank">\n' +
         ''.join('<span class="sort-chip" data-group="%s" onclick="pickSortChip(this)">%s</span>\n' % c for c in CHIPS) +
         '</div><div class="sort-columns">\n' +
         ''.join('<div class="sort-col"><div class="sort-col-header" style="background:linear-gradient(135deg,#55C8E8,#7FD8F0);">%s</div><div class="sort-col-drop" data-col="%s" onclick="dropSortChip(this,\'%s\')"></div></div>\n' % (t, k, k) for k, t in COLS) +
         '</div><div class="sort-score" id="sortScore"></div></div>\n')
assert len(CHIPS) == 8   # the page's sortTotal is 8
p.set_body('🔠 Spelling: Long vowels and silent-e review',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: which vowel says its name?', 'Say each word. Tap it. Then tap the vowel sound you hear.') + ssort +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Write two words that end with a silent e. Tell what the silent e does in each word.', placeholder='In ..., the silent e makes ... In ..., ...'),
    newtitle='🔠 Spelling: Vowel patterns', sub='Which vowel says its name?')

# ── Reading ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice how an <strong>event</strong> changes how a character <strong>feels</strong>. Sometimes one event changes a feeling, and the next event changes it back.',
    [('Sad clue:', 'Find an event that makes Stanley feel sad in Chapter 5.'),
     ('Happy clue:', 'Find an event that makes Stanley feel better. Who helped?')],
    'Write one event from Chapter 5, and how it changed how Stanley felt.'),
    sub='How events change characters')

rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence</div><div class="task-sentence">&ldquo;He took hold of Stanley&rsquo;s hand.&rdquo;</div></div>\n'
      + sayit('Stanley just told Arthur the truth about how he feels. Why does Arthur take his hand?')
      + '<p>Look at the order the author uses. <strong>First</strong> Stanley tells Arthur what’s wrong. <strong>Next</strong> Arthur takes his hand. <strong>Then</strong> Arthur gets his big idea. The kind moment comes before the idea, so the idea feels like a gift from one brother to the other.</p>\n'
      + sayit('What did Arthur do to show he cared, before he had his idea?')
      + journal('Write about a time someone was kind to you when you felt sad. Tell what happened first, next and then.'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Chapter 5', read_body(
    'Read the Pause and Think question first. Then read all of Chapter 5 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Arthur kneels by Stanley’s bed in the dark.</strong> Stanley has been cheerful since the first page. What events changed how he feels? Say it out loud.',
    'Chapter 5', 'Open your book to Chapter 5. Read the whole chapter, all the way to The End.') + rw,
    sub='Arthur’s Good Idea')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Why is Stanley unhappy at the start of Chapter 5?',
    'How does Arthur’s idea show that he cares about Stanley? Use details from the story.', 'Arthur shows he cares when he ... because ...',
    'How does the Lambchop family feel at the end? What event made them feel that way?', 'At the end, the family feels ... because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 3 &middot; ADD CRAFT',
    ww_head('slow down at the heart of your story', 2) +
    H('Your heart and your details', 'Here’s the heart you found in week 2 and the details you wrote in week 1. Don’t see them? That’s okay. Think about the most important moment in your story.') + host('carry') +
    H('Clara slows down her heart', 'Tap <b>Play</b>. Watch Clara stretch out her most important moment. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one shows the feeling?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: slow down your heart', 'Write the heart of your story in 2 or 3 sentences. Tell what you saw, heard or felt in your body.') +
    box('journal-writing', 'The heart of my story', 'My heart ...', 'dot-writing', 130, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 3 &middot; Draft', sub='Slow down at the heart')

# Header quote: keep it short (was 12 words of line 418).
n = p.s.count('I&rsquo;m just not happy anymore. ')
assert n == 1, n
p.s = p.s.replace('I&rsquo;m just not happy anymore. ', '')

p.save()
