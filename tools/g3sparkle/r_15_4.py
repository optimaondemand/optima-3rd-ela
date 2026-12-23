#!/usr/bin/env python3
"""Refresh 1 · Lesson 15.4 (The Tale of Despereaux, performance task: how Despereaux changes). Reads git HEAD, writes
~/g3w01/pristine.

Day 4: Word Study is Opti's reminder, then practice. Show What You Know is vocabulary.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 1 = lines 128-222, Ch. 11 = 1072-1182, Ch. 40 = 4064-4195,
Ch. 51 = 5209-5331):
  - DOL model and fix-it ("despereaux began the novel as a mouse who was told he was wrong…") were summaries that taught
    pronouns, not adverbs; now original adverb sentences.
  - Copywork printed the 33-word April sun sentence (Ch. 1); now a locating phrase from Ch. 40: "Despereaux, reader,
    spoke those words to save himself."
  - Poetry: Longfellow, "The Arrow and the Song" (1845, public domain), now the whole poem, so students see the arrow
    and the song stand for kind words (the scope's "when a metaphor stands for something bigger"). The page printed
    the first stanza only, the same as Day 2.
  - Vocabulary repeated "sacred" and the week's cards; Day 4 has character-change words from across the book:
    determined (Ch. 1), bravery (Ch. 11), forgiveness (Ch. 40), knight (Ch. 51).
  - Read like a writer: "…he realized that he was a different mouse than he had been the last time he faced them."
    (Ch. 40): the author names the change, which is what the performance task asks students to do.
  - The morphology and spelling dice were self-check only; lists emptied. Morphology is a pick-the-word spotter and
    spelling a three-column sort. The grammar "fix every mistake" rows mixed in other skills; now one adverb mistake per
    sentence, with reasons.
  - 7 questions + 5 pause and RWM boxes became 1 say-it + 2 graded.
  - Header quote: "I forgive you, Pa." (Ch. 40)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-15-4-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote the final copy of how Despereaux changes.',
    'I wrote my Show What You Know with two of this week’s words.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will look back across <em>The Tale of Despereaux</em> and explain how Despereaux <em>changes</em>.',
    'Grammar:': 'I will find and fix a mistake with an <em>adverb</em>.',
    'Spelling:': 'I will sort words by their <em>r-controlled</em> sound.'})
quote_strip(p, '&ldquo;I forgive you, Pa.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 40')

for v in ('diceWords', 'spellDice'):
    m = re.search(r"var %s=\[.*?\]" % v, p.s, re.S)
    if m: p.rep(m.group(0), 'var %s=[]' % v)

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers can explain <strong>how a character changes</strong> across a whole book. They pick a moment from the beginning and a moment from the end, and show the difference.',
    [('Beginning clue:', 'In Chapter 1, what does Despereaux’s family think of him?'),
     ('Turning clue:', 'In Chapter 40, Despereaux faces the Mouse Council again. What does he realize about himself?')],
    'Write the one moment you think changed Despereaux the most. Tell why.'),
    sub='Look across the whole book')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Later', 'Later tells when. It starts the sentence, so it has a capital.') +
    hl(',', 'A comma comes after a word like later when it starts the sentence.') + ' the boy walked home ' +
    hl('slowly.', 'Slowly is an adverb. It tells how he walked. A period ends the sentence.'),
    'the girl sang loud at the show',
    '<strong>T</strong>he girl sang <strong>loudly</strong> at the show<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 40. Find the sentence <strong>&ldquo;Despereaux, reader, spoke those words to save himself.&rdquo;</strong> Copy it.</div></div>\n' +
    journal('Copy it. Then write about a time you forgave someone, or someone forgave you, like <em>My brother broke my kite, and I forgave him.</em>') +
    sayit('What words did Despereaux speak? How did saying them save him?'),
    sub='Your best handwriting')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 &ldquo;The Arrow and the Song&rdquo; by Henry Wadsworth Longfellow (1845)</div>\n'
        '<p style="font-size:18px;">I shot an arrow into the air,<br>It fell to earth, I knew not where;<br>For, so swiftly it flew, the sight<br>Could not follow it in its flight.</p>\n'
        '<p style="font-size:18px;">I breathed a song into the air,<br>It fell to earth, I knew not where;<br>For who has sight so keen and strong,<br>That it can follow the flight of song?</p>\n'
        '<p style="font-size:18px;">Long, long afterward, in an oak<br>I found the arrow, still unbroke;<br>And the song, from beginning to end,<br>I found again in the heart of a friend.</p>\n'
        '<p style="font-size:15px;color:#5A6888;"><strong>Keen</strong> means sharp. <strong>Unbroke</strong> means not broken.</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the whole poem out loud two times. Picture where the arrow lands, and where the song lands.') + POEM +
    '<p>The arrow lands in a tree. The song lands in <strong>the heart of a friend</strong>. A song can’t really land in a heart, so the song <strong>stands for something bigger</strong>: kind words you say. You can’t see where they go, but much later, you find them again in someone who remembers.</p>\n' +
    sayit('Despereaux says, “I forgive you, Pa.” How are those words like the song in the poem?'),
    sub='A metaphor that stands for something bigger')

# ── Word Study (Day 4: Opti's reminder, then practice) ──
MROWS = [('mspot1', ['farming', 'farmer'], 'farmer'), ('mspot2', ['faster', 'fastest'], 'faster'),
         ('mspot3', ['swimmer', 'swimming'], 'swimmer'), ('mspot4', ['brightly', 'brighter'], 'brighter')]
p.set_body('🌱 Morphology: -er',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: pick the word that fits', 'Read the meaning. Tap the word that means the same thing.') +
    '<div class="spotter-game g3-chips" id="morphGame">\n' +
    '<p style="font-size:17px;margin:10px 0 2px;">one who farms</p>\n' + spot_rows(MROWS[:1]) +
    '<p style="font-size:17px;margin:10px 0 2px;">more fast</p>\n' + spot_rows(MROWS[1:2]) +
    '<p style="font-size:17px;margin:10px 0 2px;">one who swims</p>\n' + spot_rows(MROWS[2:3]) +
    '<p style="font-size:17px;margin:10px 0 2px;">more bright</p>\n' + spot_rows(MROWS[3:]) + '</div>\n',
    newtitle='🌱 Morphology: Suffix er', sub='Pick the word that fits')

VOC = [('determined', 'Not giving up, even when something is hard.'), ('bravery', 'Doing something scary because it matters.'),
       ('forgiveness', 'Choosing to stop being angry at someone who hurt you.'), ('knight', 'A brave fighter who protects a king, a queen or a princess.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('determined', '☀️', 'The April sun, weak but <strong>determined</strong>, shone through a castle window&hellip; (Chapter 1)', VOC[0][1]) +
         flip_card('bravery', '🦁', 'Despereaux marveled at his own <strong>bravery</strong>. He admired his own defiance. (Chapter 11)', VOC[1][1]) +
         flip_card('forgiveness', '🤝', '<strong>Forgiveness</strong>, reader, is, I think, something very much like hope and love, a powerful, wonderful thing. (Chapter 40)', VOC[2][1]) +
         flip_card('knight', '🛡️', '&ldquo;You are my <strong>knight</strong>,&rdquo; she said to him, &ldquo;with a shining needle.&rdquo; (Chapter 51)', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='CADB') +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Use two of this week’s words in sentences about how Despereaux changes. Pick from <em>determined</em>, <em>bravery</em>, <em>forgiveness</em> and <em>knight</em>.', placeholder='At the beginning, Despereaux ... At the end, ...'),
    sub='Four words about how a character changes')

GROWS = [('gspot1', ['Despereaux', 'walked', 'quiet', 'down', 'the', 'hall.'], 'quiet'),
         ('gspot2', ['The', 'rats', 'laughed', 'loud', 'at', 'the', 'mouse.'], 'loud'),
         ('gspot3', ['Cook', 'happyly', 'stirred', 'the', 'soup.'], 'happyly'),
         ('gspot4', ['The', 'king', 'cried', 'sad', 'for', 'the', 'queen.'], 'sad')]
p.set_body('✏️ Grammar: Adverbs',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the mistake', 'Each sentence has one adverb mistake. Tap the word that should be an adverb, or the adverb that’s spelled wrong.') +
    '<div class="spotter-game" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    journal('Write one sentence about Despereaux at the beginning of the book and one about him at the end. Use an adverb in each.'),
    newtitle='✏️ Grammar: Adverbs', sub='Find the mistake')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('a', 'ar, like car'), ('o', 'or, like corn'), ('e', 'er, ir, ur, like her')],
                  [('a', 'artist'), ('o', 'forty'), ('e', 'thirsty'), ('a', 'partner'), ('o', 'order'), ('e', 'turtle'), ('a', 'marble'), ('o', 'normal'), ('e', 'perfect')], total=9)
p.set_body('🔠 Spelling: r-Controlled Syllables',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: which sound?', 'Say each word. Listen to the first syllable, the vowel and the r. Tap the word. Then tap the column where it belongs.') + ssort,
    newtitle='🔠 Spelling: r-controlled syllables', sub='Sort by sound')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s words. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s words (Chapter 40)</div><div class="task-sentence">&ldquo;&hellip;he realized that he was a different mouse than he had been the last time he faced them.&rdquo;</div></div>\n'
      + sayit('Who is “them”? When did Despereaux face them the first time?')
      + '<p>Here, the author tells you the change straight out: Despereaux is <strong>a different mouse</strong>. She puts the old Despereaux and the new Despereaux side by side in one sentence: who he <em>was</em>, and who he <em>is</em>. That’s what your final copy does, too.</p>\n'
      + sayit('What makes him a different mouse now? Name one thing he did in between.')
      + journal('Write a sentence like the author’s about a time you changed, like <em>I realized I was a different swimmer than I had been last summer.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Performance Task', read_body(
    'Read the Pause and Think question first. Then look back at the three scenes in your plan. Find each one in your book and read it again.',
    '<strong>Stop after you reread your middle scene.</strong> What does Despereaux do there that he couldn’t do at the beginning? Say it out loud.',
    'Look back across the book', 'Open your book to the chapters in your plan: one from the beginning, one from the middle and one from the end. Reread each scene. Check that your explanation tells what really happens.',
    deco='🐭', book='The Tale of Despereaux') + rw,
    newtitle='📕 Read: Look Back', sub='Look Back Across the Book')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'At the very beginning, in Chapter 1, what does Despereaux’s family think of him?',
    'What is the one moment that changes Despereaux the most? Explain why.', 'The moment that changes him most is ... because ...',
    'Light shows up at the beginning and at the end of the book. What do you think light stands for in this story?', 'I think light stands for ... because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 15 &middot; SYNTHESIS',
    ww_head('write your final copy, with a title', 3, SYNTHESIS) +
    H('Your revised explanation', 'Here’s what you revised last time. Don’t see it? That’s okay. Get out your explanation.') + host('carry') +
    H('Clara writes her final copy', 'Tap <b>Play</b>. Watch Clara pick a title and check her last sentence. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which last sentence is stronger?', 'Read both. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: write your final copy', 'Write a title on the first line. Then write your whole explanation neatly, with every fix. End with how Despereaux changes.') +
    box('journal-writing', 'My final copy', 'Title: ...&#10;At the beginning, ...&#10;In the middle, ...&#10;At the end, ...&#10;So Despereaux changes from ... to ...', 'dot-writing', 240, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 15 &middot; How a Character Changes', sub='Final copy')

p.save()
