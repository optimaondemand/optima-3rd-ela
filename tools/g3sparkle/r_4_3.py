#!/usr/bin/env python3
"""Refresh 1 · Lesson 4.3 (Flat Stanley extension: museums and art). Reads git HEAD, writes ~/g3w01/pristine.

Day 3: Word Study is Opti's reminder, then practice. Show What You Know is spelling.

Accuracy and copyright pass (Ch. 4 = lines 244-384):
  - DOL: the model was a book line (277-278). Now an original sentence true to Chapter 4 (Mr. Dart is the director
    of the Famous Museum of Art, line 251), and an original fix-it (Max and Luther, lines 336-339).
  - Copywork printed the book's elevator line (267, 15 words); now a locating phrase.
  - Morphology and vocabulary fill-ins printed a blank line AND a box after the sentence; the box now sits in the
    blank.
  - Vocabulary: "Stanley wrote a postcard with a picture of California" never happens, and "Mr. Lambchop bought
    insurance in case something happened to Stanley" reads as a book claim. All four sentences are now original,
    with no book claim.
  - Grammar: "arthur lives in ohio" is false (the book never names Stanley's city). Now "my sister lives in ohio."
  - Spelling dice were self-check only; now a fill-in with a reason for every wrong answer.
  - Read like a writer: the book's light-bulb sentence was 19 words; it's cut to the 14-word simile.
  - Writer's Workshop was titled FINAL DRAFT; the arc map puts strong words here, in Revise week."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-4-3-extension-info.html'
p = Page(F)

common(p, [
    'I answered both questions in full sentences.',
    'I swapped two tired words for strong ones.',
    'I wrote my Show What You Know about vowel teams.',
    'I copied my work and pasted it in Canvas.'], GATHER)

def fill(fid, before, ans, after, n=12, cls='fillin-input'):
    return '<div class="fillin-item">%s<input class="%s" id="%s" data-answer="%s" maxlength="%d" placeholder="______">%s</div>\n' % (before, cls, fid, ans, n, after)

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers <strong>compare</strong> a story with a true article. Today it’s the Famous Museum of Art in the story and real museums.',
    [('Same clue:', 'Find one thing the Famous Museum has that real museums have too.'),
     ('Different clue:', 'Find one thing that happens at the Famous Museum that wouldn’t happen at a real one.')],
    'Write one way the story’s museum is like a real museum, and one way it’s different.'),
    sub='Compare a story and a true article')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Mr. Dart', 'Mr. Dart is a person’s name, so both parts get capitals. Mr. has a period.') + ' runs the ' +
    hl('Famous Museum of Art.', 'This is the name of one special museum, so its big words get capitals. Small words like of stay small.'),
    'max and luther tried to steal a painting',
    '<strong>M</strong>ax and <strong>L</strong>uther tried to steal a painting<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 4. Find where Stanley hears Mr. Dart talking to his wife the next morning. It starts <strong>&ldquo;The next morning&hellip;&rdquo;</strong></div></div>\n' +
    journal('Copy the whole sentence. Look for the names. Each one starts with a capital letter, so check yours.') +
    sayit('Where were Mr. and Mrs. Dart when Stanley heard them?'),
    sub='Your best handwriting')

# ── Word Study (Day 3: Opti's reminder, then practice) ──
fg = ('<div class="fillin-game" id="fillinGame">\n'
      '<div class="callout callout-info"><span class="callout-icon">📚</span><p><strong>Word bank:</strong> preheat · preview · prepay · preschool</p></div>\n' +
      fill('fill1', 'Dad will ', 'preheat', ' the oven before he bakes the cookies.') +
      fill('fill2', 'We got to ', 'preview', ' the new movie before everyone else saw it.') +
      fill('fill3', 'You can ', 'prepay', ' for lunch, so you don’t need to bring money.') +
      fill('fill4', 'My little sister goes to ', 'preschool', ' because she is only four.') +
      '<button class="fillin-check-btn" onclick="checkMorphFill(this)">Check My Answers</button>\n<div class="fillin-feedback">🌱 All correct!</div></div>\n')
p.set_body('🌱 Morphology: Prefix pre- means before',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: finish each sentence', 'Read each sentence. Type the pre word that fits. Then tap <b>Check My Answers</b>.') + fg,
    newtitle='🌱 Morphology: The prefix pre', sub='Pick the pre word that fits')

voc = ('<div class="fillin-game" id="vocabFillin">\n'
       '<div class="callout callout-info"><span class="callout-icon">📚</span><p><strong>Word bank:</strong> airmail · insurance · expensive · postcard</p></div>\n' +
       fill('vfill1', 'My uncle sent his letter by ', 'airmail', ', so it flew across the ocean.', 15) +
       fill('vfill2', 'We paid for ', 'insurance', ', so if the package gets lost, we’ll get our money back.', 15) +
       fill('vfill3', 'That bike costs too much money. It’s very ', 'expensive', '.', 15) +
       fill('vfill4', 'I mailed Grandma a ', 'postcard', ' with a picture of a big red barn on the front.', 15) +
       '<button class="fillin-check-btn" onclick="checkMorphFill(this)">Check My Answers</button>\n<div class="fillin-feedback" id="vocabFillinFeedback">🌱 All correct!</div></div>\n')
p.set_body("🔤 Vocabulary: This Week's Words",
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: finish each sentence', 'Read each sentence. Type the word that fits. Then tap <b>Check My Answers</b>.') + voc,
    newtitle='🔤 Vocabulary', sub='Use the mail words')

gf = ('<div class="fillin-game" id="gramFill">\n' +
      fill('gfill1', '<em>Stanley went to school.</em> &mdash; words that need a capital: ', '1', ' <span style="color:#7A88A8;font-size:13px;">(type a number)</span>', 3) +
      fill('gfill2', '<em>my sister lives in ohio.</em> &mdash; words that need a capital: ', '2', '', 3) +
      fill('gfill3', '<em>The boy mailed a letter.</em> &mdash; words that need a capital: ', '1', '', 3) +
      fill('gfill4', '<em>we visited chicago in june.</em> &mdash; words that need a capital: ', '3', '', 3) +
      '<button class="fillin-check-btn" onclick="gramFillCheck(\'gramFill\')">Check My Answers</button>\n<div class="fillin-feedback" id="gramFill-fb">🌱 All correct!</div></div>\n')
p.set_body('✏️ Grammar: Proper nouns and capitalization',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice"><p><strong>Remember:</strong> Two kinds of words get capitals: the <strong>first word</strong> of a sentence, and every <strong>name</strong> (proper noun). Months, like <em>June</em>, are names too.</p></div>\n' +
    H('Your turn: count the capitals', 'Count the words that need a capital in each sentence, the first word too. Type the number. Then tap <b>Check My Answers</b>.') + gf +
    journal('Write the second sentence the right way. Then tell why each capital is there.'),
    newtitle='✏️ Grammar: Proper nouns', sub='Count the capitals')

sf = ('<div class="fillin-game" id="spellFill">\n' +
      fill('sfill1', 'w', 'ai', 't <span style="color:#7A88A8;font-size:13px;">(stay for a while)</span>', 2) +
      fill('sfill2', 's', 'ay', ' <span style="color:#7A88A8;font-size:13px;">(talk)</span>', 2) +
      fill('sfill3', 'fl', 'oa', 't <span style="color:#7A88A8;font-size:13px;">(stay on top of the water)</span>', 2) +
      fill('sfill4', 'kn', 'ow', ' <span style="color:#7A88A8;font-size:13px;">(be sure about something)</span>', 2) +
      '<button class="fillin-check-btn" onclick="checkMorphFill(this)">Check My Answers</button>\n<div class="fillin-feedback">🌱 All correct!</div></div>\n')
p.set_body('🔠 Spelling: Vowel teams ai/ay and oa/ow',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: add the vowel team', 'Read the clue. Say the word. Type the two letters that are missing: <b>ai</b>, <b>ay</b>, <b>oa</b> or <b>ow</b>. Then tap <b>Check My Answers</b>.') + sf +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('When do you use <em>ai</em>, and when do you use <em>ay</em>? Write one word with each.', placeholder='I use ai ... I use ay ... For example, ...'),
    newtitle='🔠 Spelling: Vowel teams', sub='Add the missing team')

# ── Reading ──
art = article('Museums: Where Art and History Live', '🏛️', [
    'In <em>Flat Stanley</em>, Stanley helps catch two sneak thieves at the Famous Museum of Art. But what are real museums like?',
    'A <strong>museum</strong> is a building where special things are kept so people can come and see them. There are many kinds. Art museums show paintings and statues. History museums show old things, like tools, clothes and letters. Science museums show animals, rocks, space and the human body. Some even let you touch things and try experiments!',
    'Art museums take very good care of their art. Some paintings are hundreds of years old. Museums keep the rooms at just the right temperature, and they use soft lights so the colors don’t fade.',
    'Museums also keep art safe from thieves. Guards walk through the rooms, and most museums have security cameras and alarms. In the story, the Famous Museum couldn’t catch its thieves, so Stanley’s plan helped: he stood very still in an empty picture frame, dressed as a shepherdess.',
    'The rooms where art hangs are called <strong>galleries</strong>. Visitors follow rules, like “Please don’t touch” and “No flash photos,” to protect the art.',
    'Museums are for everyone. You can go to look, to learn and to wonder.'])
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s words. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s words</div><div class="task-sentence">&ldquo;&hellip;as if an electric light bulb had lit up in the air above his head&hellip;&rdquo;</div></div>\n'
      + sayit('This is from Chapter 4, the moment Stanley gets his idea. What picture do you see in your head?')
      + '<p>The author compares Stanley’s idea to a light bulb turning on. A comparison with <strong>as if</strong> or <strong>like</strong> is called a simile. It lets you see an idea, even though you can’t really see an idea.</p>\n'
      + sayit('What else could you compare a sudden idea to?')
      + journal('Write a sentence about a time you got an idea. Use as if or like. For example: <em>The idea popped into my head like a piece of popcorn.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Extension Text',
    do('Read the Pause and Think question first. Then read the article. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Stop after the part about guards and cameras.</strong> Real museums have guards and cameras. Why do you think the Famous Museum still needed Stanley’s plan? Say it out loud.</p></div>\n</div></div>\n' + art + rw,
    newtitle='📕 Read: Museums: Where Art and History Live', sub='A true article about museums')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the article and the story.',
    'Name two ways real museums keep art safe.',
    'How is the Famous Museum in the story like a real museum? Use the article.', 'The Famous Museum is like a real museum because ...',
    'How is the Famous Museum different from a real museum? Tell two differences.', 'In the story, ..., but at a real museum ... Also, ...'),
    newtitle='📖 Story and Article', sub='Answer in full sentences. Use details from the article and the story.')

p.set_body('Writer&rsquo;s Workshop: Week 4 &middot; FINAL DRAFT',
    ww_head('swap tired words for strong ones', 3) +
    H('Your draft', 'Here’s your draft and what you revised this week. Don’t see them? That’s okay. Think about your story from beginning to end.') + host('carry') +
    H('Clara swaps her words', 'Tap <b>Play</b>. Watch Clara find two tired words and swap them. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: pick the stronger word', 'Read each sentence. Tap the stronger word for it.') + host('guess', 'ww') +
    H('Your turn: swap two words', 'Type one or two sentences from your story. Then find two tired words, like <em>went</em>, <em>said</em> or <em>good</em>, and swap them for strong ones. The 💪 Stronger words button can help.') +
    box('journal-writing', 'My sentences with stronger words', 'I ...', 'dot-writing', 130, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 4 &middot; Revise', sub='Swap in strong words')

p.save()
