#!/usr/bin/env python3
"""Refresh 1 · Lesson 11.3 (The Tale of Despereaux, Chapters 28-29). Reads git HEAD, writes ~/g3w01/pristine.

Day 3: Word Study is Opti's reminder, then practice. Show What You Know is spelling.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 28 = lines 2714-2832, Ch. 29 = 2833-2993):
  - Copywork printed a book passage; now a locating phrase (the question at the end of Chapter 28).
  - Vocabulary repeated the week's four cards. Day 3 has its own Chapter 28-29 words: innumerable, possessions (Ch. 28),
    dour and sympathy (Ch. 29).
  - Read like a writer uses the scope's mentor idea, "DiCamillo gives you Mig's wrong guess instead of the right answer":
    "You want me to paddle?" (Ch. 28, 5 words). The old box used the Pea's tapestry line; the 3 RWM text boxes become
    say-it and journal lines.
  - The soldier's "no human may own another" (Ch. 28) is told as "it is against the law for Uncle to keep Mig".
  - The vocabulary cloze and the proofreading game had no reasons; now a build-the-word fill-in (ness), a
    pick-the-sentence spotter (grammar) and a find-the-mistake spotter (spelling), each with reasons.
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "It's the spirit of the thing that counts." (Ch. 29)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-11-3-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I added cause-and-effect words to my story.',
    'I wrote my Show What You Know about possessives and plurals.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 28 and 29 of <em>The Tale of Despereaux</em> and explain the chain of events that brings Mig to the castle.',
    'Grammar:': 'I will pick the sentence where the verb <em>agrees</em> with its subject.',
    'Spelling:': 'I will find words that need an apostrophe, and words that shouldn’t have one.'})
quote_strip(p, '&ldquo;It&rsquo;s the spirit of the thing that counts.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 29')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice a <strong>chain</strong> of causes and effects. The queen died, so the king made soup against the law. Follow that chain all the way to Mig.',
    [('Chain clue:', 'Why does a soldier come to Uncle’s hut?'),
     ('End-of-chain clue:', 'Where does Mig end up because of it?')],
    'Write the chain: the soup law, the soldier, and where Mig goes. Use <em>so</em> or <em>because</em>.'),
    sub='A chain of causes and effects')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('The', 'A sentence starts with a capital letter.') + ' ' +
    hl('girls ride', 'Girls is more than one, so the verb has no s: ride.') + ' their bikes, and ' +
    hl('Dad walks', 'Dad is one, so the verb gets an s: walks.') + ' ' +
    hl('behind.', 'The sentence ends with a period.'),
    'my cousins visits us every summer',
    '<strong>M</strong>y cousins <strong>visit</strong> us every summer<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to the very end of Chapter 28. Find the question that begins <strong>&ldquo;Reader, do you think&hellip;&rdquo;</strong> Copy the first part, up to the word <strong>&ldquo;all?&rdquo;</strong></div></div>\n' +
    journal('Copy it. The author asks you a question. Answer it: do you think it’s a bad thing to hope, even when there’s no reason to? Why?') +
    sayit('What does Mig hope for, more than anything in the world?'),
    sub='Your best handwriting')

# ── Word Study (Day 3: Opti's reminder, then practice) ──
mfill = fill_game([('mfill1', 'the state of being calm', 'calmness'), ('mfill2', 'the state of being thick', 'thickness'),
                   ('mfill3', 'the state of being cold', 'coldness'), ('mfill4', 'the state of being sore', 'soreness')]).replace('id="fillinGame"', 'id="morphFillinGame"')
p.set_body('🌱 Morphology: -ness',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: build the word', 'Read what it means. Type the word that ends in <b>ness</b>. Then tap <b>Check My Answers</b>.') + mfill,
    newtitle='🌱 Morphology: The suffix ness', sub='Build the ness word')

VOC = [('innumerable', 'Too many to count.'), ('possessions', 'Things that belong to someone.'),
       ('dour', 'Serious and gloomy; never smiling.'), ('sympathy', 'Feeling sorry for someone who is sad or hurt.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('innumerable', '🔢', '&hellip;collecting <strong>innumerable</strong>, uncountable&hellip; clouts to the ear&hellip;', VOC[0][1]) +
         flip_card('possessions', '🎒', '&ldquo;&hellip;seeing as those are the only <strong>possessions</strong> I have left.&rdquo;', VOC[1][1]) +
         flip_card('dour', '😐', '&hellip;the head of the serving staff, a <strong>dour</strong> woman named Louise&hellip;', VOC[2][1]) +
         flip_card('sympathy', '💗', 'She gave Mig a quick, deep look of <strong>sympathy</strong>.', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC'),
    sub='Four words from Chapters 28 and 29')

GROWS = [('gspot1', ['The soldier knocks on the door.', 'The soldier knock on the door.'], 'The soldier knocks on the door.'),
         ('gspot2', ['The kettles goes in the wagon.', 'The kettles go in the wagon.'], 'The kettles go in the wagon.'),
         ('gspot3', ['Mig drop the thread.', 'Mig drops the thread.'], 'Mig drops the thread.'),
         ('gspot4', ['Mig and the Pea are twelve.', 'Mig and the Pea is twelve.'], 'Mig and the Pea are twelve.')]
p.set_body('✏️ Grammar: Subject-verb agreement',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> One subject, the verb gets an s: <em>the dog runs</em>. More than one, no s: <em>the dogs run</em>. Two people joined by <em>and</em> are more than one: <em>Sam and Ana run</em>.</p></div>\n' +
    H('Your turn: which one is right?', 'Read both sentences out loud. Tap the one where the verb matches the subject.') +
    '<div class="spotter-game g3-chips" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    journal('Write two sentences about Chapter 29: one about Mig, and one about Mig and the Pea together. Make each verb match.'),
    newtitle='✏️ Grammar: Subject-verb agreement', sub='Pick the right sentence')

SROWS = [('spell1', ['The', 'soldier’s', 'took', 'the', 'kettles.'], 'soldier’s'),
         ('spell2', ['Mig', 'sat', 'in', 'the', 'soldiers', 'wagon.'], 'soldiers'),
         ('spell3', ['The', 'princess’s', 'tapestry', 'shows', 'her', 'parent’s.'], 'parent’s.'),
         ('spell4', ['Louise', 'gave', 'Mig', 'two', 'job’s', 'to', 'do.'], 'job’s')]
p.set_body('🔠 Spelling: Possessives vs. plurals',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the mistake', 'One word in each sentence is spelled wrong. It needs an apostrophe, or it has one it shouldn’t. Tap it.') +
    '<div class="spotter-game" id="spellGame">\n' + spot_rows(SROWS) + '</div>\n' +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('When does a word need an apostrophe and s? When does it just need an s? Give one example of each.', placeholder='A word needs ’s when ... For example, ... It just needs s when ... For example, ...'),
    newtitle='🔠 Spelling: Possessive or plural?', sub='Find the mistake')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read what Mig says. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s words (Chapter 28)</div><div class="task-sentence">&ldquo;You want me to paddle?&rdquo;</div></div>\n'
      + sayit('What did the soldier really say to Mig? Why did she hear it wrong?')
      + '<p>The soldier says he’ll take Mig to the <strong>castle</strong>. Mig hears <strong>paddle</strong>. The author doesn’t tell you that Mig can’t hear well. She lets you hear Mig’s wrong guess, and you figure it out yourself. It’s funny, and a little sad too.</p>\n'
      + sayit('Find another wrong guess Mig makes in Chapter 29. What did the Pea really say?')
      + journal('Write a short talk between two people where one of them hears a word wrong. For example: <em>“Grab your coat,” said Dad. “A goat?” said Grandpa.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 28&ndash;29', read_body(
    'Read the Pause and Think question first. Then read Chapters 28 and 29 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Mig climbs into the soldier’s wagon.</strong> Why can’t Uncle keep Mig anymore? Where is the soldier taking her? Say it out loud.',
    'Chapters 28 and 29', 'Open your book to Chapter 28. Read Chapters 28 and 29. Chapter 29 ends when Louise says Mig won’t be a star servant.',
    deco='🧵', book='The Tale of Despereaux') + rw,
    sub='Mig Goes to the Castle')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Why does the soldier come to Uncle’s hut?',
    'Explain the chain of events. The king makes soup against the law. How does that lead to Mig going to the castle?', 'First, ... So ... That is why Mig ...',
    'How are Mig and the Pea alike? Use two details from Chapter 29.', 'Mig and the Pea are alike because ... Also, ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 11 &middot; REVISE',
    ww_head('add cause-and-effect words', 3, FICTION) +
    H('Your revisions so far', 'Here’s what you revised. Don’t see it? That’s okay. Think about two events in your story.') + host('carry') +
    H('Clara picks the right linking word', 'Tap <b>Play</b>. Watch Clara use linking words to join a cause and its effect. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: pick the linking word', 'Read the sentence. Then tap the word that fits best.') + host('guess', 'ww') +
    H('Your turn: add linking words', 'Find two or three places in your story where one thing causes another. Join them with <em>because</em>, <em>so</em> or <em>that’s why</em>.') +
    box('journal-writing', 'My sentences with linking words', '... so ...&#10;... because ...', 'dot-writing', 150, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 11 &middot; Revise', sub='Cause-and-effect words')

p.save()
