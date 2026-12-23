#!/usr/bin/env python3
"""Refresh 1 · Lesson 15.2 (The Tale of Despereaux, reread Chapters 20 and 51: two turning points). Reads git HEAD,
writes ~/g3w01/pristine.

Day 2: Word Study is Opti's reminder, then practice. Show What You Know is grammar.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 20 = lines 2073-2166, Ch. 51 = 5209-5331):
  - DOL model ("The queen looked down at the rat, and the whole room went silent.") wasn't in the book and the fix-it
    ("roscuro looked up at the queen…") retold it; both taught compound sentences. Now original adverb sentences.
  - Copywork printed the narrator's "everything is related to everything else" lines (Ch. 22, not today's chapters);
    now a locating phrase from Ch. 51: She said, "Roscuro, would you like some soup?"
  - Poetry: Longfellow, "The Arrow and the Song" (1845, public domain), first stanza, kept for the scope's "a metaphor
    you do not notice at first". The whole poem comes back on Day 4.
  - Vocabulary repeated "sacred" and the week's cards; Day 2 has reread-chapter words: beckoning, discovered, insult
    (Ch. 20) and enemy (Ch. 51).
  - Read like a writer uses the scope's mentor idea (DiCamillo writes "you know", not "let me remind you"): "Reader, do
    you know who it was that spotted him?" (Ch. 20). The 3 RWM boxes become say-it and journal lines.
  - In Ch. 51 the threats ("I will kill you") and the rats' "blood" shouts aren't repeated; the scene is told as
    Despereaux lowering his needle and the princess offering soup.
  - The grammar "tap every adverb" rows had no reasons; now one adverb per row, with reasons. The spelling game is now
    "which split is right?".
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "The rat, reader, fell." (Ch. 20)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-15-2-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I drafted how Despereaux changes.',
    'I wrote my Show What You Know about adverbs.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will reread Chapters 20 and 51 of <em>The Tale of Despereaux</em> and explain two <em>turning points</em>.',
    'Grammar:': 'I will find the <em>adverb</em> in a sentence.',
    'Spelling:': 'I will split long words with <em>r-controlled</em> syllables.'})
quote_strip(p, '&ldquo;The rat, reader, fell.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 20')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'A <strong>turning point</strong> is a moment that changes where the whole story goes. Good readers reread turning points and ask what happened because of them.',
    [('Cause clue:', 'In Chapter 20, what makes Roscuro fall? What happens because he falls?'),
     ('Soup clue:', 'Soup shows up in Chapter 20 and in Chapter 51. How is the soup different the second time?')],
    'Write about one turning point. Tell what happened, and what changed because of it.'),
    sub='Turning points')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Sam', 'Sam is a name, and it starts the sentence, so it has a capital.') + ' ran ' +
    hl('quickly', 'Quickly is an adverb. It tells how Sam ran.') + ' to the ' +
    hl('door.', 'The sentence ends with a period.'),
    'my sister read the story slow',
    '<strong>M</strong>y sister read the story <strong>slowly</strong><strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 51. Find where the princess speaks to Roscuro: <strong>She said, &ldquo;Roscuro, would you like some soup?&rdquo;</strong> Copy it.</div></div>\n' +
    journal('Copy it. Then write a kind question you could ask someone you were upset with, like <em>“Do you want to play with us?” I asked.</em>') +
    sayit('The princess doesn’t like Roscuro. Why does she offer him soup anyway?'),
    sub='Your best handwriting')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 &ldquo;The Arrow and the Song&rdquo; by Henry Wadsworth Longfellow (1845), first stanza</div>\n'
        '<p style="font-size:18px;">I shot an arrow into the air,<br>It fell to earth, I knew not where;<br>For, so swiftly it flew, the sight<br>Could not follow it in its flight.</p>\n'
        '<p style="font-size:15px;color:#5A6888;"><strong>I knew not where</strong> means I didn’t know where. <strong>Swiftly</strong> means very fast.</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the poem out loud two times. Picture the arrow flying away.') + POEM +
    '<p>At first, this poem seems to be just about an arrow. But in the next part of the poem, the poet sends a <strong>song</strong> into the air the same way. So the arrow might stand for something bigger: anything you send out without knowing where it lands. Some metaphors hide like that, and you only notice them later.</p>\n' +
    sayit('Find the adverb in the third line. What does it tell you about the arrow?'),
    sub='A metaphor you notice later')

# ── Word Study (Day 2: Opti's reminder, then practice) ──
p.set_body('🌱 Morphology: -er',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Cover the er, and find the base word. Then tap what it means.') +
    match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick',
               [('player', 'one who plays'), ('softer', 'more soft'), ('helper', 'one who helps'), ('older', 'more old')], order='CADB'),
    newtitle='🌱 Morphology: Suffix er', sub='Match each word to its meaning')

VOC = [('beckoning', 'Waving or calling someone to come closer.'), ('discovered', 'Found or seen by someone.'),
       ('insult', 'Something said to hurt someone’s feelings.'), ('enemy', 'Someone who is against you.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('beckoning', '💎', '[The crystals] danced to the rhythm of the minstrels&rsquo; music, swaying back and forth, twinkling and <strong>beckoning</strong>.', VOC[0][1]) +
         flip_card('discovered', '👀', 'Unfortunately, a rat can hang from a chandelier for only so long before he is <strong>discovered</strong>.', VOC[1][1]) +
         flip_card('insult', '😣', 'Rat. He had never before been aware of what an ugly word it was. &hellip;A curse, an <strong>insult</strong>, a word totally without light.', VOC[2][1]) +
         flip_card('enemy', '⚔️', 'And so, here are the words that the princess spoke to her <strong>enemy</strong>.', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='DCAB'),
    sub='Four words from Chapters 20 and 51')

GROWS = [('gspot1', ['Cook', 'stirred', 'the', 'soup', 'slowly.'], 'slowly.'),
         ('gspot2', ['The', 'princess', 'smiled', 'kindly', 'at', 'Mig.'], 'kindly'),
         ('gspot3', ['Soon', 'the', 'candle', 'went', 'out.'], 'Soon'),
         ('gspot4', ['Despereaux', 'bravely', 'held', 'his', 'needle.'], 'bravely')]
p.set_body('✏️ Grammar: Adverbs',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> An adverb tells <strong>how</strong> or <strong>when</strong> an action happens: <em>She sang <strong>softly</strong>. We left <strong>early</strong>.</em></p></div>\n' +
    H('Your turn: find the adverb', 'Find the action word first. Then tap the word that tells how or when.') +
    '<div class="spotter-game" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('What is an adverb? Write a sentence about a character in the book with an adverb that tells how.', placeholder='An adverb tells ... For example: ...'),
    newtitle='✏️ Grammar: Adverbs', sub='Find the adverb')

SROWS = [('spell1', ['ma·rket', 'mar·ket'], 'mar·ket'), ('spell2', ['tur·key', 'tu·rkey'], 'tur·key'),
         ('spell3', ['thi·rteen', 'thir·teen'], 'thir·teen'), ('spell4', ['sur·prise', 'su·rprise'], 'sur·prise')]
p.set_body('🔠 Spelling: r-Controlled Syllables',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: which split is right?', 'Say the word. Find the vowel and the r. Tap the word where they stay together.') +
    '<div class="spotter-game g3-chips" id="spellGame">\n' + spot_rows(SROWS) + '</div>\n',
    newtitle='🔠 Spelling: r-controlled syllables', sub='Keep the vowel and the r together')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentences. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentences (Chapter 20)</div><div class="task-sentence">&ldquo;Reader, do you know who it was that spotted him? You&rsquo;re right.&rdquo;</div></div>\n'
      + sayit('Who is the author talking to here? How does it feel to be asked?')
      + '<p>The author talks <strong>right to you</strong>, as if you’re sitting next to her. She doesn’t say <em>let me remind you</em>. She trusts that you already know the answer, so you feel smart, and you answer in your head.</p>\n'
      + sayit('Who did spot Roscuro? Did you know before she told you?')
      + journal('Write a question to your reader about your favorite book, the way the author does, like <em>Reader, can you guess who ate the last cookie? You’re right. It was the dog.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Key Excerpts', read_body(
    'Read the Pause and Think question first. Then reread Chapters 20 and 51 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop at the end of Chapter 20, when Roscuro falls.</strong> Where does he land? You know what happens next. What does this one fall cause? Say it out loud.',
    'Reread: Chapters 20 and 51', 'Open your book to Chapter 20 and read it again. Then turn to Chapter 51 and read it again. Both chapters have Roscuro, the princess and soup.',
    deco='🍲', book='The Tale of Despereaux') + rw,
    sub='Two Turning Points')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'In Chapter 51, what does the princess offer Roscuro?',
    'In Chapter 20, the Pea shouts, “A rat!” and Roscuro falls. What happens because of that fall? Name two things.', 'Because Roscuro fell, ... Also, ...',
    'Soup is in both chapters. How is the soup in Chapter 51 different from the soup in Chapter 20?', 'In Chapter 20, the soup ... In Chapter 51, the soup ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 15 &middot; SYNTHESIS',
    ww_head('draft how Despereaux changes, with a scene for each part', 1, SYNTHESIS) +
    H('Your plan', 'Here’s the plan you wrote last time. Don’t see it? That’s okay. Pick one scene for the beginning, the middle and the end.') + host('carry') +
    H('Clara drafts her explanation', 'Tap <b>Play</b>. Watch Clara turn her plan into sentences. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one gives proof?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: draft your explanation', 'Write two or three sentences for each part of your plan. Use the words At the beginning, In the middle and At the end. Finish with how he changes.') +
    box('journal-writing', 'My draft', 'At the beginning, Despereaux ...&#10;In the middle, ...&#10;At the end, ...&#10;So Despereaux changes from ... to ...', 'dot-writing', 220, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 15 &middot; How a Character Changes', sub='Draft')

p.save()
