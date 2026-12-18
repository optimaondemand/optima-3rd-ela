#!/usr/bin/env python3
"""Refresh 1 · Lesson 2.2 (Flat Stanley, Chapter 1 reread: character details). Reads git HEAD, writes ~/g3w01/pristine.

Day 2: Word Study is Opti's reminder, then practice (no re-teaching). Show What You Know is grammar.

Accuracy and copyright pass (flat_stanley_text.txt, Ch. 1 = lines 45-81):
  - DOL: the model was the book's "Hay is for horses…" sentence (line 49), and the fix-it was Ralph Jones's
    "Nice to meet you, young feller…", a Chapter 3 line (line 183). Both are now original sentences.
  - What Good Readers Do: "Mr. Lambchop tells Ralph Jones that Stanley is smart" is a Chapter 3 event. Removed.
  - Vocabulary used examination (too close to week 1's examined) and a different word set from Day 1. It now
    matches Day 1: cheerfully, politeness, measurements, altered.
  - Grammar rows: "Mrs. Lambchop measured her son." is wrong (Dr. Dan's nurse takes the measurements, line 79), and
    "Stanley slid under the closed door." is a Chapter 2 event. All four rows are now original Chapter 1 sentences.
  - Show What You Know asked students to "circle the verb", which a text box can't do. It now asks them to write
    the verb after their sentence.
  - Read like a writer keeps the scope's mentor sentence, "Hay is for horses, Arthur, not people." (8 words), and
    the old RWM's 3 text boxes become say-it and journal lines."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-2-2-stanley-ch1-reread.html'
p = Page(F)

common(p, [
    'I answered both chapter questions in full sentences.',
    'I put my events in order with time-order words.',
    'I wrote my Show What You Know about nouns and verbs.',
    'I copied my work and pasted it in Canvas.'], GATHER)

def spot_row(rid, sentence, right, fn='spotterPick'):
    ws = sentence.split()
    assert ws.count(right) == 1, (sentence, right)
    return ('<div class="spotter-sentence" id="%s">' % rid +
            ' '.join('<span class="spotter-word" onclick="%s(this,\'%s\')" data-correct="%s">%s</span>' % (fn, rid, 'true' if w == right else 'false', w) for w in ws) +
            '<div class="spotter-result" id="%s-result"></div></div>\n' % rid)

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers learn what characters are like from what they <strong>say</strong> and what they <strong>do</strong>. The author doesn’t always tell you.',
    [('Say clue:', 'Find one thing a character says in Chapter 1. What does it show about them?'),
     ('Do clue:', 'Find one thing a character does in Chapter 1. What does it show about them?')],
    'Pick one character. Write one thing they say or do, and what it shows about them.'),
    sub='Characters show who they are')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('&ldquo;Please', 'An opening quotation mark, then a capital letter to start the spoken words.') + ' pass the ' +
    hl('jam,&rdquo;', 'A comma ends the spoken words, and it goes INSIDE the closing quotation mark.') + ' said ' +
    hl('Arthur.', 'A name starts with a capital letter. The sentence ends with a period.'),
    'thank you said stanley to the nurse',
    '<strong>&ldquo;T</strong>hank you<strong>,&rdquo;</strong> said <strong>S</strong>tanley to the nurse<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

i, k = p.activity('🪶 Poetry')
p.s = p.s[:i] + p.s[i:k].replace('<div class="activity-body">', '<div class="activity-body">\n' + do('Read the poem out loud two times. The second time, read it with expression, like you’re telling a friend.'), 1) + p.s[k:]

# ── Word Study (Day 2: Opti's reminder, then practice) ──
mm = p.get('id="morphMatch"')
for a, b in [('rebuild', 'reopen'), ('>build<', '>open<'), ('reread', 'reheat'), ('>read<', '>heat<'), ('refill', 'recount'), ('>fill<', '>count<'), ('retell', 'reuse'), ('>tell<', '>use<')]:
    assert mm.count(a) == 1, a; mm = mm.replace(a, b)
p.set_body('🌱 Morphology: Prefix re- means again',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its base word', 'Tap a word that starts with re. Then tap the base word hiding inside it.') + mm,
    newtitle='🌱 Morphology: The prefix re', sub='Find the base word after re')

VOC = [('cheerfully', 'In a happy, bright way.'), ('politeness', 'Good manners: speaking and acting kindly.'),
       ('measurements', 'How tall, wide or thick something is.'), ('altered', 'Changed so it fits or is different.')]
vm = ('<div class="match-game" id="vocabMatch"><div class="match-grid" id="matchGrid">\n' +
      ''.join('<div class="match-item is-word" data-match="%s" onclick="matchClick(this)">%s</div>\n<div class="match-item" data-match="%s" onclick="matchClick(this)">%s</div>\n'
              % (k, w, k2, m2) for (k, (w, m)), (k2, (w2, m2)) in zip(zip('ABCD', VOC), zip('CADB', [VOC[2], VOC[0], VOC[3], VOC[1]]))) +
      '</div><div class="match-feedback" id="matchFeedback">✨ All matched!</div></div>\n')
p.set_body("🔤 Vocabulary: This Week's Words",
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + vm,
    newtitle='🔤 Vocabulary', sub='Four words from Chapter 1')

gg = ('<div class="spotter-game" id="grammarGame">\n' +
      spot_row('gspot1', 'The board fell on the bed.', 'fell') +
      spot_row('gspot2', 'The nurse measured Stanley.', 'measured') +
      spot_row('gspot3', 'Arthur shouted from the bedroom.', 'shouted') +
      spot_row('gspot4', 'Mrs. Lambchop wrote the numbers down.', 'wrote') + '</div>\n')
p.set_body('✏️ Grammar: Nouns and verbs',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice"><p><strong>Remember:</strong> A <strong>noun</strong> names a person, place or thing. A <strong>verb</strong> shows what happened.</p></div>\n' +
    H('Your turn: tap the verb', 'Read each sentence. Tap the word that shows what happened.') + gg +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Write your own sentence about Chapter 1. Then write its verb after it.', placeholder='My sentence: ... The verb is ...'),
    sub='Find the word that shows what happened')

def srow(rid, ws, right):
    return ('<p style="font-size:14px;color:#3A4A6B;margin:10px 0 4px;">Tap the word where the vowel says its <strong>name</strong>.</p>\n'
            '<div class="spotter-sentence" id="%s">\n' % rid +
            ''.join('<span class="spotter-word" onclick="spotterPick(this,\'%s\')" data-correct="%s">%s</span>\n' % (rid, 'true' if w == right else 'false', w) for w in ws) +
            '<div class="spotter-result" id="%s-result"></div></div>\n' % rid)
sg = ('<div class="spotter-game" id="spellGame">\n' + srow('spell1', ['lip', 'sun', 'cake', 'mop'], 'cake') + srow('spell2', ['fog', 'dime', 'tub', 'wet'], 'dime') +
      srow('spell3', ['sad', 'rug', 'pole', 'hid'], 'pole') + srow('spell4', ['lock', 'gum', 'pen', 'hive'], 'hive') + '</div>\n')
p.set_body('🔠 Spelling: CVC, CVCe, open/closed syllable review',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: be a sound detective', 'Say the four words in a row out loud. Tap the one where the vowel says its name.') + sg,
    newtitle='🔠 Spelling: CVC, CVCe and open syllables', sub='Listen for the vowel that says its name')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence</div><div class="task-sentence">&ldquo;Hay is for horses, Arthur, not people,&rdquo; Mr. Lambchop said.</div></div>\n'
      + sayit('Arthur just yelled “Hey!” down the hall. What kind of dad is Mr. Lambchop?')
      + '<p>The author never says <em>Mr. Lambchop cares about good manners.</em> He lets you <strong>hear</strong> Mr. Lambchop say it instead. One line of talking shows you what kind of person he is.</p>\n'
      + sayit('What does this one line show you about Mr. Lambchop?')
      + journal('Think of someone you know who has a saying. Write what they say, and who says it. For example: <em>&ldquo;Shoes off at the door!&rdquo; my grandma always says.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Chapter 1 (reread excerpt)', read_body(
    'Read the Pause and Think question first. Then reread Chapter 1 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop right after Mr. Lambchop tells Arthur what hay is for.</strong> That one line tells you something about the home Stanley lives in. What kind of home is it? Say it out loud.',
    'Chapter 1 (reread)', 'Open your book to Chapter 1. Read it again. Look for what each character says and does.') + rw,
    newtitle='📕 Read: Chapter 1 (reread)', sub='What the characters say and do')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What does Mrs. Lambchop say or do that shows what kind of mom she is?',
    'Find one thing Mr. Lambchop says or does. What does it show about the kind of dad he is?', 'Mr. Lambchop ... This shows that he ...',
    'How is Arthur different from Stanley? Use details from Chapter 1.', 'Arthur ..., but Stanley ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 2 &middot; PLAN',
    ww_head('put your events in order with time-order words', 1) +
    H('Your story map', 'Here’s the map you made last time. Don’t see it? That’s okay. Think about your beginning, middle and end now.') + host('carry') +
    H('Clara adds time-order words', 'Tap <b>Play</b>. Watch Clara put her events in order with time-order words. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: pick the time-order word', 'Read each part of Clara’s story. Tap the word that fits.') + host('guess', 'ww') +
    H('Your turn: put your events in order', 'Type your events in order, one on each line. Start the lines with <b>First</b>, <b>Next</b>, <b>Then</b> and <b>Finally</b>.') +
    box('journal-writing', 'My events in order', 'First, I ...&#10;Next, ...&#10;Then, ...&#10;Finally, ...', 'dot-writing', 140, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 2 &middot; Plan', sub='Put your events in order')

p.save()
