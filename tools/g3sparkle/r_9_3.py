#!/usr/bin/env python3
"""Refresh 1 · Lesson 9.3 (The Tale of Despereaux, Chapters 12-13). Reads git HEAD, writes ~/g3w01/pristine.

Day 3: Word Study is Opti's reminder, then practice. Show What You Know is spelling.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 12 = lines 1183-1274, Ch. 13 = 1278-1391):
  - Copywork printed 21 words of Chapter 12 (lines 1255-1257); now a locating phrase.
  - The old Ch. 12 summary said "Lester keeps drumming, Antoinette faints, and Despereaux is led away from his family";
    true. The Reading question "Despereaux feels that his family has left him all alone" is the page's inference, kept
    as a question, not a claim.
  - "The rats will eat him" (line 1230) is not quoted; the page says the guards tell his mother what the rats will do.
  - Vocabulary repeated the week's cards. Day 3 has Chapter 12-13 words: farewell (1261-1262), unbearable (1300-1302),
    perfidy (1328-1333) and trembling (1213-1214), as flip cards plus Quick Match.
  - Read like a writer keeps the old page's sentence (Ch. 13, lines 1294-1295, 11 words).
  - Header quote shortened to a 10-word piece of the old one (Ch. 13)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-9-3-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote the moment when everything goes wrong for my character.',
    'I wrote my Show What You Know about changing y to i.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 12 and 13 of <em>The Tale of Despereaux</em> and tell what Despereaux wants from his family, and what he gets.',
    'Grammar:': 'I will pick the phrase with an apostrophe that shows who owns something.',
    'Spelling:': 'I will add endings to words that end in <em>y</em>, and explain when the y changes.'})
quote_strip(p, '&ldquo;This, thought Despereaux, was the world he was leaving behind&hellip;&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 13')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers ask what a character wants, and if they get it. In these chapters, Despereaux wants help from his own family.',
    [('Want clue:', 'What does Despereaux want from his mother? From Furlough?'),
     ('Get clue:', 'What does each one actually do?')],
    'Write one thing Despereaux wants in Chapter 12 or 13. Then write what happens instead.'),
    sub='What does a character want?')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('The', 'A sentence starts with a capital letter.') + ' ' +
    hl('baker’s', 'The ’s shows the bread belongs to the baker.') + ' bread smelled sweet on ' +
    hl('Tuesday.', 'Days of the week start with a capital letter. The sentence ends with a period.'),
    'lucys cat sleeps on tylers bed',
    '<strong>L</strong>ucy<strong>’s</strong> cat sleeps on <strong>T</strong>yler<strong>’s</strong> bed<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book near the end of Chapter 12. Find the short sentence <strong>&ldquo;And Despereaux was led away.&rdquo;</strong> Copy it and the sentence after it.</div></div>\n' +
    journal('Copy both sentences. The first one is short. The second one is longer. Why do you think the author put a short one first?') +
    sayit('What word does Antoinette shout to her son?'),
    sub='Your best handwriting')

# ── Word Study (Day 3: Opti's reminder, then practice) ──
MROWS = [('mspot1', ['dish', 'discolor'], 'discolor'), ('mspot2', ['dishonor', 'distance'], 'dishonor'),
         ('mspot3', ['disk', 'disuse'], 'disuse'), ('mspot4', ['disrespect', 'discuss'], 'disrespect')]
p.set_body('🌱 Morphology: dis-',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: a real prefix, or just letters?', 'Both words start with d, i, s. Cover the dis. Tap the one where a real word is left.') +
    '<div class="spotter-game g3-chips" id="morphGame">\n' + spot_rows(MROWS) + '</div>\n',
    newtitle='🌱 Morphology: The prefix dis', sub='Real prefix, or just letters?')

VOC = [('farewell', 'Goodbye, often for a long time.'), ('unbearable', 'Too hard or sad to stand.'),
       ('perfidy', 'Turning against someone who trusted you.'), ('trembling', 'Shaking because you are scared or cold.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('farewell', '👋', '&ldquo;<em>Adieu</em> is the French word for <strong>farewell</strong>.&rdquo;', VOC[0][1]) +
         flip_card('unbearable', '😣', '&hellip;seemed suddenly <strong>unbearable</strong> to the mouse.', VOC[1][1]) +
         flip_card('perfidy', '💔', '&ldquo;<strong>Perfidy</strong>&rdquo; was certainly the word that was in Despereaux&rsquo;s mind&hellip;', VOC[2][1]) +
         flip_card('trembling', '🫨', '&hellip;standing before her without <strong>trembling</strong>&hellip;', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC'),
    sub='Four words from Chapters 12 and 13')

GROWS = [('gspot1', ['the guard’s hood', 'the guards hood'], 'the guard’s hood'), ('gspot2', ['Peas smile', 'Pea’s smile'], 'Pea’s smile'),
         ('gspot3', ['the mouse’s heart', 'the mouses heart'], 'the mouse’s heart'), ('gspot4', ['Gregorys candle', 'Gregory’s candle'], 'Gregory’s candle')]
p.set_body('✏️ Grammar: Possessive nouns',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> To show who owns something, add an <strong>apostrophe and s</strong> to the owner: <em>the boy’s kite</em>.</p></div>\n' +
    H('Your turn: which one shows who owns it?', 'Read both. Tap the one that is written the right way.') +
    '<div class="spotter-game g3-chips" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    journal('Write two sentences about Chapters 12 and 13. Put a possessive noun in each one.'),
    newtitle='✏️ Grammar: Who owns it?', sub='Pick the right one')

sfill = fill_game([('sfill1', 'study + ed', 'studied'), ('sfill2', 'happy + ly', 'happily'),
                   ('sfill3', 'heavy + est', 'heaviest'), ('sfill4', 'dry + ing', 'drying')]).replace('id="fillinGame"', 'id="spellFillGame"')
p.set_body('🔠 Spelling: y to i before suffix',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: add the ending', 'Put the two parts together. Change the y to i, unless the ending is ing. Then tap <b>Check My Answers</b>.') + sfill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('When do you change the y to i? When does the y stay? Use one word from above to show each one.', placeholder='You change the y to i when ... For example, ... The y stays when ... For example, ...'),
    newtitle='🔠 Spelling: Change y to i', sub='Add the ending')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence (Chapter 13)</div><div class="task-sentence">&ldquo;They moved through warm patches of sunlight and dark pools of shade.&rdquo;</div></div>\n'
      + sayit('Where are the hooded mice taking Despereaux? What is he walking past on the way?')
      + '<p>Look at the pairs: <strong>warm</strong> and <strong>dark</strong>, <strong>sunlight</strong> and <strong>shade</strong>. Despereaux loves light. He is walking through light one last time, on his way to the dark.</p>\n'
      + sayit('What does Despereaux think about as he walks?')
      + journal('Write your own sentence with a pair of opposites, like <em>We walked through cold puddles and warm sunny spots.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 12&ndash;13', read_body(
    'Read the Pause and Think question first. Then read Chapters 12 and 13 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Despereaux finds out who the first hood is.</strong> Who is it? What does Despereaux ask him, and what does he say? Say it out loud.',
    'Chapters 12 and 13', 'Open your book to Chapter 12. Read Chapters 12 and 13. Chapter 13 ends as Despereaux falls into the darkness.',
    deco='🕯️', book='The Tale of Despereaux') + rw,
    sub='Farewell and the Dungeon Stairs')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'How does Despereaux’s mother say goodbye to him?',
    'Who is the first hood? What does Despereaux ask him, and what does he answer?', 'The first hood is ... Despereaux asks ... He answers ...',
    'The author says the word <em>perfidy</em> fits better and better. Name two characters who turn against Despereaux in Chapters 8 to 13, and tell what each one does.', 'One is ... who ... Another is ... who ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 9 &middot; DEVELOP',
    ww_head('plan the moment when everything goes wrong', 1, FICTION) +
    H('Your character’s problem so far', 'Here’s what you wrote this week. Don’t see it? That’s okay. Think about your character’s problem and who makes it harder.') + host('carry') +
    H('Clara plans the worst moment', 'Tap <b>Play</b>. Watch Clara plan the moment when everything goes wrong for Wren. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one is a surprise?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: the worst moment', 'Write the moment when everything goes wrong for your character. Tell what happens, and how your character feels.') +
    box('journal-writing', 'When everything goes wrong', 'Then, ...&#10;My character feels ...', 'dot-writing', 140, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 9 &middot; Develop', sub='When everything goes wrong')

p.save()
