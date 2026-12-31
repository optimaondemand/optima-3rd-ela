#!/usr/bin/env python3
"""Refresh 1 · Lesson 8.3 (The Tale of Despereaux, Chapters 5-7). Reads git HEAD, writes ~/g3w01/pristine.

Day 3: Word Study is Opti's reminder, then practice. Show What You Know is spelling.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 5 = lines 495-585, Ch. 6 = 586-645, Ch. 7 = 646-752):
  - Copywork printed 27 words of Chapter 5 (lines 571-573); now a locating phrase.
  - Vocabulary repeated Day 1's cards. Day 3 has Chapter 5-7 words: adoringly (565), council (612-614),
    velvet (657-658) and honor (729-731).
  - The Pause and Think said Furlough shouts "He's nuts!" in Chapters 6-7; it's Chapter 5 (line 577).
  - The king's "I have you killed" line (719-720) is never quoted or paraphrased; the king is "angry" and says "Scat."
  - The king's reason ("our own dark history with rats", the queen) is left as the book leaves it; nothing from later
    chapters is told.
  - Grammar "From the novel" boxes repeated Day 1's sentences (Day 3 doesn't re-teach); the fill-in now has a reason
    for every miss.
  - Spelling word ladder was self-check only (no reasons); now a fill-in with reasons, and Show What You Know.
  - Morphology fill (hope + less…) repeated Day 1's words; now "full of or without?" rows with reasons.
  - Read like a writer keeps the book's colon sentence (11 words) from the old page.
  - Header quote "Stories are light…" is from a later chapter; now "I honor you" (Ch. 7)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-8-3-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote how two characters react to mine: one unkind, one kind.',
    'I wrote my Show What You Know about dropping the silent e.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 5, 6 and 7 of <em>The Tale of Despereaux</em> and compare how different characters treat Despereaux.',
    'Grammar:': 'I will write the <em>plural</em> of nouns that do something different, like <em>wish</em>, <em>berry</em> and <em>child</em>.',
    'Spelling:': 'I will add endings to words with a silent e, and explain when the e drops.'})
quote_swap(p, 'I honor you.')
p.rep('Chapter 15 (coming later in Book the First)', 'Chapter 7')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice how other characters <strong>react</strong> to a character. How someone treats Despereaux tells you about both of them.',
    [('Kind clue:', 'Who is kind to Despereaux? What do they say or do?'),
     ('Unkind clue:', 'Who is unkind to him? What do they say or do?')],
    'Pick one character. Write how they treat Despereaux, and what that tells you about them.'),
    sub='How others react to a character')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Grandpa', 'A sentence starts with a capital letter.') + ' planted three ' +
    hl('bushes', 'Bush ends in sh, so it adds es to mean more than one.') + ' and two cherry ' +
    hl('trees.', 'Tree just adds s. The sentence ends with a period.'),
    'our class read four storys about brave knights',
    '<strong>O</strong>ur class read four <strong>stories</strong> about brave knights<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 5. Find the two sentences in a row that start <strong>&ldquo;What Furlough saw&hellip;&rdquo;</strong></div></div>\n' +
    journal('Copy both sentences. They start with the same four words.') +
    sayit('Read both sentences out loud. Why do you think the author starts them the same way?'),
    sub='Your best handwriting')

# ── Word Study (Day 3: Opti's reminder, then practice) ──
MROWS = [('mspot1', ['restful', 'restless'], 'restless'), ('mspot2', ['powerless', 'powerful'], 'powerless'),
         ('mspot3', ['thoughtful', 'thoughtless'], 'thoughtless'), ('mspot4', ['tasteless', 'tasteful'], 'tasteless')]
p.set_body('🌱 Morphology: -less',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: full of, or without?', 'Read both words. Tap the one that means <b>without</b>.') +
    '<div class="spotter-game g3-chips" id="morphGame">\n' + spot_rows(MROWS) + '</div>\n',
    newtitle='🌱 Morphology: The suffix less', sub='Full of, or without?')

VOC = [('adoringly', 'In a way that shows great love.'), ('council', 'A group of people (or mice!) who meet to make decisions.'),
       ('velvet', 'A very soft, smooth cloth.'), ('honor', 'To show someone great respect.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('adoringly', '😍', '&ldquo;As Despereaux looked up at her <strong>adoringly</strong>&hellip;&rdquo;', VOC[0][1]) +
         flip_card('council', '🐭', '&ldquo;I will call a special meeting of the Mouse <strong>Council</strong>. Together, we will decide what must be done.&rdquo;', VOC[1][1]) +
         flip_card('velvet', '🧶', '&ldquo;You have lovely ears,&rdquo; the Pea said to him. &ldquo;They are like small pieces of <strong>velvet</strong>.&rdquo;', VOC[2][1]) +
         flip_card('honor', '🛡️', '&ldquo;I <strong>honor</strong> you&rdquo; was what the knight said to the fair maiden&hellip;', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC'),
    sub='Four words from Chapters 5, 6 and 7')

gfill = fill_game([('gfill1', 'one wish, two', 'wishes'), ('gfill2', 'one berry, two', 'berries'),
                   ('gfill3', 'one child, two', 'children'), ('gfill4', 'one tooth, two', 'teeth')]).replace('id="fillinGame"', 'id="gramFillGame"').replace(' = <input', ' <input')
p.set_body('✏️ Grammar: Singular and plural nouns',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> Most plurals add <strong>s</strong>. After s, x, ch or sh, add <strong>es</strong>. When a word ends in a consonant and <strong>y</strong>, change the y to i and add es: <em>fly, flies</em>. A few change their middle: <em>man, men</em>.</p></div>\n' +
    H('Your turn: write the plural', 'Type the word that means more than one. Then tap <b>Check My Answers</b>.') + gfill +
    journal('Write two sentences about Chapters 5 to 7. Put a plural noun in each one.'),
    newtitle='✏️ Grammar: One or more than one', sub='Write the plural')

sfill = fill_game([('sfill1', 'dance + ing', 'dancing'), ('sfill2', 'love + ly', 'lovely'),
                   ('sfill3', 'rake + ed', 'raked'), ('sfill4', 'nice + est', 'nicest')]).replace('id="fillinGame"', 'id="spellFillGame"')
p.set_body('🔠 Spelling: Dropping final e before vowel suffix',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: add the ending', 'Put the two parts together. Drop the silent e only if the ending starts with a vowel. Then tap <b>Check My Answers</b>.') + sfill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('When do you drop the silent e, and when do you keep it? Use one word from above to show each one.', placeholder='You drop the e when ... For example, ... You keep it when ... For example, ...'),
    newtitle='🔠 Spelling: Drop the silent e', sub='Add the ending')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence (Chapter 5)</div><div class="task-sentence">&ldquo;And then, something incredible happened: The mouse fell in love.&rdquo;</div></div>\n'
      + sayit('What did the Pea do right before Despereaux fell in love?')
      + '<p>The author makes you wait. First she says <em>something incredible happened</em>. Then come two dots, called a <strong>colon</strong>. The colon is like a door. She opens it, and you find out what happened.</p>\n'
      + sayit('Read the sentence out loud. Where do you pause? Why?')
      + journal('Write your own sentence that makes your reader wait. Start with <em>And then, something amazing happened:</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Chapters 5–7', read_body(
    'Read the Pause and Think question first. Then read Chapters 5, 6 and 7 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Furlough runs off to tell his father.</strong> What did Furlough see? Why is he so upset? Say it out loud.',
    'Chapters 5, 6 and 7', 'Open your book to Chapter 5. Read Chapters 5, 6 and 7. Chapter 7 ends with Despereaux bowing to the princess.',
    deco='👑', book='The Tale of Despereaux') + rw,
    sub='A Mouse Falls in Love')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Who sees Despereaux at the foot of the king? What does that mouse do next?',
    'The Princess Pea and King Phillip both see Despereaux. How does each one treat him?', 'The Pea ... But the king ...',
    'What does Despereaux do when the princess cries? What does that show about him?', 'When the princess cries, Despereaux ... This shows that ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 8 &middot; SEED IDEAS (continued)',
    ww_head('show how other characters react to yours', 0, FICTION) +
    H('Your character so far', 'Here’s what you wrote about your character. Don’t see it? That’s okay. Think about your character’s name and look.') + host('carry') +
    H('Clara shows how others treat Wren', 'Tap <b>Play</b>. Watch Clara turn a telling sentence into a showing one. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one shows?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: two reactions', 'Write how two characters react to yours: one who is unkind, and one who is kind. Show what each one says or does.') +
    box('journal-writing', 'How others treat my character', 'One day, ...&#10;But ...', 'dot-writing', 140, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 8 &middot; Seed Ideas', sub='How others react')

p.save()
