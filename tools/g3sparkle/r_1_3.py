#!/usr/bin/env python3
"""Refresh 1 · Lesson 1.3 (Flat Stanley, Chapter 1 reread). Reads git HEAD, writes ~/g3w01/pristine.

Fixes found in the accuracy pass (checked against Planning docs/flat_stanley_text.txt, Ch. 1 = lines 45-78):
  - DOL: the model was the book's long Across-it-lay sentence, and its Notice note described a different sentence
    ("fell on Stanley during the night"). The fix-it was the book's "What's going on here?" line. Both are now
    original sentences.
  - Copywork printed a book sentence word for word; it is now a locating phrase that points to the student's book.
  - Vocabulary said "Each sentence comes from Flat Stanley", but two sentences were made up and one put marvel in
    Stanley's mouth (it's Dr. Dan's word). Now four original sentences, with no claim that they come from the book.
  - Grammar: "Slid under the door." is a Chapter 2 event, so it was replaced."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-1-3-launch-apply.html'
p = Page(F)

common(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote two things I saw, one I heard and one I felt in Writer&rsquo;s Workshop.',
    'I wrote my Show What You Know about closed syllables.',
    'I copied my work and pasted it in Canvas.'], GATHER)

# ── Warm-Up ──
p.set_body('✏️ Daily Oral Language', dol_body(
    hl('&ldquo;What', 'An opening quotation mark, then a capital letter to start the spoken words.') + ' ' +
    hl('happened?&rdquo;', 'She is asking, so the question mark goes INSIDE the closing quotation mark.') + ' asked ' +
    hl('Mrs.', 'Mrs. is a short way to write a title, so it ends with a period.') + ' ' +
    hl('Lambchop', 'A name, so it starts with a capital letter.') + '<strong>.</strong>',
    'whats going on asked arthur',
    '<strong>&ldquo;W</strong>hat<strong>&rsquo;</strong>s going on<strong>?&rdquo;</strong> asked <strong>A</strong>rthur<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 1. Find the sentence that starts <strong>&ldquo;Mr. and Mrs. Lambchop were both&hellip;&rdquo;</strong> It tells what the Lambchops care about.</div></div>\n' +
    journal('Copy the whole sentence. Go slowly, and put every capital and period exactly where the author put them.') +
    sayit('What do the Lambchops care about? Say it in your own words.'),
    sub='Your best handwriting')

# ── Word Study (Day 3: a short reminder from Opti, then practice) ──
p.set_body('🌱 Morphology: What is a base word?',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the base word', 'Type the base word in each box. Then tap <b>Check My Answers</b>.') +
    p.get('id="fillinGame"'),
    sub='Type the base word')

voc = p.get('id="vocabClozeGame"')
for old, new in [
    ('Across it lay the <input class="fillin-input" id="vcloze1" data-answer="enormous" maxlength="12" placeholder="______"> bulletin board that Mr. Lambchop had given the boys.',
     'The whale was so <input class="fillin-input" id="vcloze1" data-answer="enormous" maxlength="12" placeholder="______"> that it looked like a little island.'),
    ('Dr. Dan <input class="fillin-input" id="vcloze2" data-answer="examined" maxlength="12" placeholder="______"> Stanley all over and said he was fine.',
     'The vet <input class="fillin-input" id="vcloze2" data-answer="examined" maxlength="12" placeholder="______"> our puppy’s ears and paws.'),
    ('Across it lay the enormous <input class="fillin-input" id="vcloze3" data-answer="bulletin" maxlength="12" placeholder="______"> board that hung on the wall above the boys&rsquo; beds.',
     'Our class pinned the field trip photos on the <input class="fillin-input" id="vcloze3" data-answer="bulletin" maxlength="12" placeholder="______"> board.'),
    ('Stanley could only <input class="fillin-input" id="vcloze4" data-answer="marvel" maxlength="10" placeholder="______"> at how different his life had become since the board fell on him.',
     'We could only <input class="fillin-input" id="vcloze4" data-answer="marvel" maxlength="10" placeholder="______"> at the fireworks lighting up the sky.')]:
    assert voc.count(old) == 1, old[:50]; voc = voc.replace(old, new)
voc = voc.replace('style="font-family:Lora,Georgia,serif;font-style:italic;"', '')
p.set_body("🔤 Vocabulary: This Week's Words",
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: finish each sentence', 'Read each sentence. Type the word from the word bank that fits. Then tap <b>Check My Work</b>.') +
    '<div class="callout callout-info"><span class="callout-icon">📚</span><p><strong>Word bank:</strong> <strong>bulletin</strong> &middot; <strong>examined</strong> &middot; <strong>enormous</strong> &middot; <strong>marvel</strong></p></div>\n' + voc,
    newtitle='🔤 Vocabulary', sub='Use the words in new sentences')

gf = p.get('id="gramFill"')
gf = gf.replace('Rolled up his sleeves.', 'Laughed at the joke.').replace('Slid under the door.', 'Ran down the hall.')
p.set_body('✏️ Grammar: Complete sentences',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read both. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice"><p><strong>The Rule:</strong> A complete sentence needs a <em>subject</em> (who or what) and a <em>predicate</em> (what happened). Check for both parts.</p></div>\n' +
    H('Your turn: what is missing?', 'Read each word group. Type <b>subject</b> if it’s missing who or what. Type <b>predicate</b> if it’s missing what happened.') +
    '<div class="callout callout-info"><span class="callout-icon">📚</span><p><strong>Word bank:</strong> predicate &middot; subject</p></div>\n' + gf +
    journal('Pick one word group above. Add the missing part, and write the whole sentence.'),
    sub='Who or what, plus what happened')

p.set_body('🔠 Spelling: Closed syllables and short vowels review',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: split the words', 'Say each word slowly. Listen for two beats. Tap the word to see where it splits.') +
    p.get('id="spellGrid"') +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('What makes a syllable closed? What does that do to the vowel sound? Write two example words.'),
    newtitle='🔠 Spelling: Closed syllables', sub='Split words into closed syllables')

# ── Reading ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers keep asking questions, even when they read a chapter again.',
    [('Next chapter clue:', 'Find Chapter 2 in the contents. Read its title. What do you think will happen next?'),
     ('Reread clue:', 'As you reread Chapter 1, look for one detail you missed the first time.')],
    'Write one question you want the rest of the book to answer.'),
    sub='Ask questions as you reread')

i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence</div><div class="task-sentence">&ldquo;But Stanley was not hurt.&rdquo;</div></div>\n'
      + sayit('A big board fell on Stanley in the night. What does this sentence tell you?')
      + '<p>The sentence starts with <strong>But</strong>. That little word turns things around. You expect Stanley to be hurt, and <em>but</em> tells you he isn’t.</p>\n'
      + sayit('What does the word <em>But</em> do at the start of this sentence?')
      + journal('Write your own sentence that starts with <em>But</em>. For example: <em>It rained all day. But we still played outside.</em>'))
p.set_body('📕 Read: Chapter 1 (reread)', read_body(
    'Read the Pause and Think question first. Then reread Chapter 1 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop after the nurse measures Stanley:</strong> four feet tall, about a foot wide and half an inch thick. Did you notice those numbers the first time? Say one thing you noticed this time that you missed before.',
    'Chapter 1 (reread)', 'Open your book to Chapter 1. Read the whole chapter again. Look for details you missed the first time.') + rw,
    sub='Read it again and notice more')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What is one question you still have after reading Chapter 1?',
    'Tell three things that happen in Chapter 1, in order. Use the words <em>first</em>, <em>next</em> and <em>last</em>.', 'First, ... Next, ... Last, ...',
    'Why is Stanley cheerful even though a board fell on him? What does that tell you about him?', 'Stanley is cheerful because ... This tells me ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 1 &middot; SEED IDEAS',
    ww_head('find details you saw, heard and felt') +
    H('Your small moment', 'Here’s your moment and what happened first. Don’t see them? That’s okay. Picture your moment now.') + host('carry') +
    H('Clara finds her details', 'Tap <b>Play</b>. Listen to Clara remember what she saw, heard and felt. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which detail can you picture?', 'Read both. Tap the one that helps you see Clara’s bird.') + host('guess', 'ww') +
    H('Your turn: list your details', 'Close your eyes and picture your moment. Type two things you saw, one thing you heard and one thing you felt.') +
    box('journal-writing', 'My details', 'I saw ...&#10;I saw ...&#10;I heard ...&#10;I felt ...', 'dot-writing', 130, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 1 &middot; Seed Ideas', sub='Find details you saw, heard and felt')

p.save()
