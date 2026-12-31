#!/usr/bin/env python3
"""Refresh 1 · Lesson 10.3 (The Tale of Despereaux, Chapters 20-21). Reads git HEAD, writes ~/g3w01/pristine.

Day 3: Word Study is Opti's reminder, then practice. Show What You Know is spelling.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 20 = lines 2073-2166, Ch. 21 = 2167-2246):
  - Copywork printed 26 words of Chapter 20; now a locating phrase (the start of Chapter 21). The Chapter 20 opening is
    the week's fluency passage.
  - DOL: the fix-it "everyone at the table stared at him and the queen screamed" retold Chapter 21 (and the queen makes
    a noise "somewhere between the neigh of a horse and the squeal of a pig"; she doesn't scream). Now original
    pronoun sentences.
  - Reading Q3 asked about subject-verb agreement ("Neither the king nor the queen…"), which week 10 doesn't teach.
  - The queen's death is told plainly and briefly, as the book does ("so shocked that she falls over and dies").
  - Vocabulary repeated the week's four cards. Day 3 has its own Chapter 20-21 words: ornate, spectacle, merriment
    (Ch. 20) and masterwork (Ch. 21).
  - Morphology fill-in had no reasons (checkMorphFill), and the spelling "Cover, Write, Check" was self-check only; now
    a real-prefix spotter and a plural fill-in, each with reasons. The vocabulary cloze is replaced by flip cards and a
    match.
  - Read like a writer keeps the scope's sentence (Ch. 21, "every banquet, every lunch, and every dinner", 18 words); the
    3 RWM text boxes become say-it and journal lines.
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "The rat, reader, fell." (Ch. 20)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-10-3-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote the moment when everything goes wrong, slowed down.',
    'I wrote my Show What You Know about plurals.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 20 and 21 of <em>The Tale of Despereaux</em> and tell how one moment looks to the Pea, the queen and Roscuro.',
    'Grammar:': 'I will pick the sentence that uses the right <em>subject</em> or <em>object pronoun</em>.',
    'Spelling:': 'I will write plurals with <em>s</em>, <em>es</em> and <em>ies</em>, and explain the rule.'})
quote_strip(p, '&ldquo;The rat, reader, fell.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 20')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers know that <strong>one moment</strong> can look very different to each character in it. In these chapters, one small rat changes a whole banquet.',
    [('Pea clue:', 'What does the Pea see? What does she shout?'),
     ('Roscuro clue:', 'How does the word the Pea shouts make Roscuro feel?')],
    'Pick the Pea or Roscuro. Tell what happens at the banquet the way that character would tell it.'),
    sub='One moment, different eyes')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('We', 'A sentence starts with a capital letter. We is a subject pronoun. We do the action.') + ' made soup and gave ' +
    hl('her', 'Her is an object pronoun. Her gets the action.') + ' the first ' +
    hl('bowl.', 'The sentence ends with a period.'),
    'my sister and me made soup for him',
    '<strong>M</strong>y sister and <strong>I</strong> made soup for him<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to the start of Chapter 21. Copy the first two sentences, about what the queen loved.</div></div>\n' +
    journal('Copy both sentences. Then write your own, like this: <em>My dog loved ___ more than anything in the world except ___.</em>') +
    sayit('Why do you think the author tells you how much the queen loved soup, right before the rat falls in?'),
    sub='Your best handwriting')

# ── Word Study (Day 3: Opti's reminder, then practice) ──
MROWS = [('mspot1', ['mist', 'miscount'], 'miscount'), ('mspot2', ['misheard', 'mister'], 'misheard'),
         ('mspot3', ['mission', 'misstep'], 'misstep'), ('mspot4', ['mistype', 'misty'], 'mistype')]
p.set_body('🌱 Morphology: Prefix mis- means wrong',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: a real prefix, or just letters?', 'Both words start with m, i, s. Cover the mis. Tap the one where a real word is left.') +
    '<div class="spotter-game g3-chips" id="morphGame">\n' + spot_rows(MROWS) + '</div>\n',
    newtitle='🌱 Morphology: The prefix mis', sub='Real prefix, or just letters?')

VOC = [('ornate', 'Fancy, with lots of decoration.'), ('spectacle', 'An amazing thing to watch.'),
       ('merriment', 'Happy fun and laughing.'), ('masterwork', 'The very best thing someone has made.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('ornate', '💎', 'There was, in the banquet hall, a most beautiful and <strong>ornate</strong> chandelier.', VOC[0][1]) +
         flip_card('spectacle', '🎪', 'Hanging by one paw, he swung back and forth, admiring the <strong>spectacle</strong> below him&hellip;', VOC[1][1]) +
         flip_card('merriment', '🎶', 'No one, in the midst of all this <strong>merriment</strong>, heard the Pea.', VOC[2][1]) +
         flip_card('masterwork', '🍲', 'The soup was a <strong>masterwork</strong>&hellip;', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC'),
    sub='Four words from Chapters 20 and 21')

GROWS = [('gspot1', ['Her shouted, “A rat!”', 'She shouted, “A rat!”'], 'She shouted, “A rat!”'),
         ('gspot2', ['Everyone stared at him.', 'Everyone stared at he.'], 'Everyone stared at him.'),
         ('gspot3', ['The king and queen loved her.', 'The king and queen loved she.'], 'The king and queen loved her.'),
         ('gspot4', ['Them stopped playing music.', 'They stopped playing music.'], 'They stopped playing music.')]
p.set_body('✏️ Grammar: Subject and object pronouns',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> A <strong>subject pronoun</strong> does the action: <em>I, he, she, we, they</em>. An <strong>object pronoun</strong> gets the action: <em>me, him, her, us, them</em>.</p></div>\n' +
    H('Your turn: which one is right?', 'Read both sentences out loud. Tap the one with the right pronoun.') +
    '<div class="spotter-game g3-chips" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    journal('Write two sentences about the banquet. Use a subject pronoun in one and an object pronoun in the other.'),
    newtitle='✏️ Grammar: Subject and object pronouns', sub='Pick the right pronoun')

sfill = fill_game([('sfill1', 'one peach → two', 'peaches'), ('sfill2', 'one baby → two', 'babies'),
                   ('sfill3', 'one glass → two', 'glasses'), ('sfill4', 'one candle → two', 'candles')]).replace('id="fillinGame"', 'id="spellFillGame"')
p.set_body('🔠 Spelling: Plurals: -s, -es, and -ies',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: write the plural', 'Say the word out loud. Look at how it ends. Type the plural. Then tap <b>Check My Answers</b>.') + sfill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('When do you add <em>s</em>? When do you add <em>es</em>? When do you change y to i? Give one plural for each.', placeholder='You add s when ... For example, ... You add es when ... You change y to i when ...'),
    newtitle='🔠 Spelling: Plurals with s, es and ies', sub='Write the plural')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence (Chapter 21)</div><div class="task-sentence">&ldquo;And because the queen loved it, soup was served in the castle for every banquet, every lunch, and every dinner.&rdquo;</div></div>\n'
      + sayit('Why was there so much soup in this castle?')
      + '<p>The author could have written <em>soup was served all the time</em>. Instead she says <strong>every</strong> three times: every banquet, every lunch, every dinner. You can almost see the soup coming out again and again.</p>\n'
      + sayit('Why do you think the author wants you to feel how much soup there was?')
      + journal('Write a sentence that says <em>every</em> three times. For example: <em>My brother wore his cape every morning, every lunch, and every bedtime.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 20&ndash;21', read_body(
    'Read the Pause and Think question first. Then read Chapters 20 and 21 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when the Pea shouts from the table.</strong> What word does Roscuro hear? How does it make him feel? Say it out loud.',
    'Chapters 20 and 21', 'Open your book to Chapter 20. Read Chapters 20 and 21. Chapter 21 ends when Roscuro looks back at the Pea.',
    deco='🍲', book='The Tale of Despereaux') + rw,
    sub='The Chandelier and the Soup')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Where does Roscuro land when he falls from the chandelier?',
    'The Pea shouts the word rat. How does that word make Roscuro feel? Why does he lose his grip?', 'The word rat makes Roscuro feel ... He loses his grip because ...',
    'As he leaves, Roscuro looks back at the Pea. What does her look say to him? What does it do to his heart?', 'Her look says ... It ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 10 &middot; DRAFT',
    ww_head('draft the worst moment, and slow it down', 2, FICTION) +
    H('Your worst moment and your middle', 'Here’s what you wrote. Don’t see it? That’s okay. Think about the moment when everything goes wrong.') + host('carry') +
    H('Clara slows down the worst moment', 'Tap <b>Play</b>. Watch Clara stretch one sentence into a moment you can see, hear and feel. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one is slowed down?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: the worst moment', 'Write the moment when everything goes wrong. Tell what your character sees, hears and feels.') +
    box('journal-writing', 'My worst moment', 'Then ...&#10;My character saw ... heard ... felt ...', 'dot-writing', 160, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 10 &middot; Draft', sub='Slow down the worst moment')

p.save()
