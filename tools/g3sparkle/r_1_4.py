#!/usr/bin/env python3
"""Refresh 1 · Lesson 1.4 (Flat Stanley, Chapter 1 review). Reads git HEAD, writes ~/g3w01/pristine.

Accuracy pass (flat_stanley_text.txt, Ch. 1 = lines 45-78):
  - DOL: the model quoted the book (Dr. Dan's "keep an eye on this young fellow"), and the fix-it reworded a
    book line. Both are now original sentences.
  - Grammar: "After the letter arrived in California." is a Chapter 2 event, so it became "After the doctor came in."
  - Word Study's graded Show What You Know rotates to vocabulary on Day 4: the four "Your sentence" boxes become one
    graded box (two words, one sentence each); the grammar box becomes a journal line."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-1-4-launch-explain.html'
p = Page(F)

common(p, [
    'I answered both chapter questions in full sentences.',
    'I checked my moment and wrote why it will make a good story.',
    'I wrote my own sentences with two of our words.',
    'I copied my work and pasted it in Canvas.'], GATHER)

# ── Warm-Up ──
p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Dr.', 'Dr. is short for doctor, so it ends with a period.') + ' Dan ' +
    hl('said,', 'A comma comes after said, before the spoken words start.') + ' ' +
    hl('&ldquo;Let&rsquo;s', 'An opening quotation mark and a capital letter. Let’s has an apostrophe: it is short for let us.') + ' take a ' +
    hl('look.&rdquo;', 'The period goes INSIDE the closing quotation mark.'),
    'mrs lambchop said lets go home',
    '<strong>M</strong>rs<strong>.</strong> <strong>L</strong>ambchop said<strong>,</strong> <strong>&ldquo;L</strong>et<strong>&rsquo;</strong>s go home<strong>.&rdquo;</strong>'),
    sub='Study the model. Then fix a sentence.')

i, k = p.activity('🪶 Poetry')
p.s = p.s[:i] + p.s[i:k].replace('<div class="activity-body">', '<div class="activity-body">\n' + do('Read the poem out loud two times. The second time, read it with expression, like you’re telling a friend.'), 1) + p.s[k:]

# ── Word Study (Day 4: review; Show What You Know is vocabulary) ──
p.set_body('🌱 Morphology: What is a base word?',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its base word', 'Tap a long word. Then tap the base word hiding inside it.') +
    p.get('id="morphMatch"'),
    sub='Match words to their base words')

p.set_body("🔤 Vocabulary: This Week's Words",
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: use the words', 'Pick two of our words. Write your own sentence for each one. Your sentence should show what the word means.') +
    '<div class="callout callout-info"><span class="callout-icon">📚</span><p><strong>Our words:</strong> <strong>bulletin</strong> (a board where you pin up messages and pictures) &middot; <strong>examined</strong> (looked at very carefully) &middot; <strong>enormous</strong> (very, very big) &middot; <strong>marvel</strong> (to be amazed)</p></div>\n' +
    swyk('Pick two of our words. Write your own sentence for each one. Make each sentence show what the word means.', placeholder='1. ...&#10;2. ...'),
    newtitle='🔤 Vocabulary', sub='Write your own sentences')

g = p.get('id="grammarGame"')
assert g.count('After') >= 1
import re as _re
g = _re.sub(r'(<div class="spotter-sentence" id="gspot4">)(.*?)(<div class="spotter-result")',
            lambda m: m.group(1) + ' '.join('<span class="spotter-word" onclick="gramSpotFix(this,\'gspot4\')" data-correct="%s">%s</span>' % ('true' if w == 'After' else 'false', w) for w in 'After the doctor came in.'.split()) + m.group(3), g, flags=re.S)
assert 'California' not in g
p.set_body('✏️ Grammar: Complete sentences',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read both. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice"><p><strong>The Rule:</strong> A complete sentence needs a <em>subject</em> (who or what) and a <em>predicate</em> (what happened). If either part is missing, or the thought isn’t finished, it’s not a complete sentence.</p></div>\n' +
    H('Your turn: find the word that breaks it', 'Each of these was a whole sentence until one word went at the front. Tap the word that has to go.') + g +
    p.get('id="gramFix"').replace('<em>Because the board fell on Stanley, he was flat.</em>', '<em>Because it rained, we stayed inside.</em>') +
    journal('Pick one of the four. Fix it two ways: once by taking off the front word, once by finishing the thought.'),
    sub='Who or what, plus what happened')

sp = body_of(p, '🔠 Spelling')
sp = sp[sp.find('<div style="text-align:center;margin:14px 0;">'):]
p.set_body('🔠 Spelling: Closed syllables and short vowels review',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: roll the dice', 'Tap <b>Roll the dice</b>. Say the word out loud. Decide if the vowel is short and the syllable is closed. Then tap to check.') + sp,
    newtitle='🔠 Spelling: Closed syllables', sub='Roll, say and decide')

# ── Reading ──
p.set_body('📚 What Good Readers Do', lens_body(
    'On Day 1 you previewed the book and made a guess. Good readers look back and check their guesses.',
    [('Prediction check:', 'Think about your guess from Lesson 1.1. Did it match what happened in Chapter 1?'),
     ('Question check:', 'Think about the questions you asked this week. Which ones did Chapter 1 answer?')],
    'Write one sentence: how did previewing the book help you read Chapter 1?'),
    sub='Look back at your guesses')

i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence</div><div class="task-sentence">&ldquo;It had fallen, during the night, on top of Stanley.&rdquo;</div></div>\n'
      + sayit('What happened while everyone was asleep?')
      + '<p>Read it without the middle part: <em>It had fallen on top of Stanley.</em> It’s still a whole sentence. The author tucked <strong>during the night</strong> into the middle to tell you <strong>when</strong>, and put commas around it so you hear a little pause.</p>\n'
      + sayit('What do the words <em>during the night</em> add to the sentence?')
      + journal('Write your own sentence with a <em>when</em> part in the middle, with commas around it. For example: <em>My dog, after dinner, fell asleep on my bed.</em>'))
p.set_body('📕 Read: Chapter 1 Review', read_body(
    'Read the Pause and Think question first. Then skim Chapter 1 in your book. Stop at the last line and say your answer out loud.',
    '<strong>Stop at the last line of the chapter.</strong> Which of your questions did Chapter 1 answer? Which one is still open? Say it out loud.',
    'Chapter 1 review', 'Open your book to Chapter 1. Skim the whole chapter. Look at what happens first, next and last.') + rw,
    sub='Look back at the whole chapter')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Retell Chapter 1 out loud first. Then answer the two questions in full sentences.',
    'Retell Chapter 1 in three parts: beginning, middle and end.',
    'Why do you think the author made Stanley cheerful instead of scared?', 'I think the author made Stanley cheerful because ...',
    'If you could ask Stanley one question about being flat, what would it be? Why would you ask it?', 'I would ask Stanley ... because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 1 &middot; SEED IDEAS',
    ww_head('check that your moment will make a good story') +
    H('Your week 1 work', 'Here’s everything you’ve written this week. Don’t see it? That’s okay. Picture your moment now.') + host('carry') +
    H('Clara checks her moment', 'Tap <b>Play</b>. Watch Clara check her moment three ways. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: check Clara’s ideas', 'Read each one. Tap <b>Yes</b> or <b>Not yet</b>.') + host('guess', 'ww') +
    H('Your turn: why will your moment make a good story?', 'Type two sentences. Tell why your moment is small, how you felt, or how it started.') +
    box('journal-writing', 'Why my moment works', 'My moment is a good story because ...', 'dot-writing', 110, True) +
    H('Check your moment', 'Tap each line that is true for your moment and your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 1 &middot; Seed Ideas', sub='Check your moment')

p.save()
