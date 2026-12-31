#!/usr/bin/env python3
"""Refresh 1 · Lesson 8.2 (The Tale of Despereaux, Chapters 3-4). Reads git HEAD, writes ~/g3w01/pristine.

Day 2: Word Study is Opti's reminder, then practice (no re-teaching). Show What You Know is grammar.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 3 = lines 292-411, Ch. 4 = 412-494):
  - DOL model and fix-it were original but taught a comma before but; this week is plural nouns. New sentences.
  - Poetry printed 30 words of Chapter 1 as "a poem". The scope asks for a poem to read aloud and enjoy, so it's now
    a public-domain poem about a mouse: Christina Rossetti, "The city mouse lives in a house" (Sing-Song, 1893 ed.).
  - Vocabulary repeated Day 1's cards (two of them from Chapter 7). Day 2 has its own Chapter 3-4 words: scurried
    (line 325), instructed (298), brilliant (307-308), nearsighted (456-458), as flip cards plus a Quick Match.
  - Grammar spotter: "Despereaux had two brothers and one sister" isn't in the book (he has at least two brothers,
    Furlough and Toulèse, and a sister, Merlot; the book never counts them). Rows are now true to Chapters 2-4.
  - Grammar "From the novel" boxes repeated Day 1's book sentences; Day 2 doesn't re-teach, so they go.
  - Morphology match listed each word right above its meaning (gave every answer away); now mixed, new words.
  - Read like a writer keeps the scope's mentor sentence ("the light pouring in…", 9 words) and the borrowed-verb
    idea; the old RWM's 3 text boxes become say-it and journal lines.
  - Header quote "Stories are light…" is from a later chapter; now "Once upon a time." (Ch. 3)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-8-2-despereaux.html'
p = Page(F)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I gave my character a name, a look and something they do.',
    'I wrote my Show What You Know about plural nouns.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 3 and 4 of <em>The Tale of Despereaux</em> and notice what Despereaux does instead of acting like a mouse.',
    'Grammar:': 'I will find the <em>plural noun</em> in a sentence and tell what it is when there’s only one.',
    'Spelling:': 'I will find words that <em>dropped a silent e</em> before an ending, like <em>bike</em> and <em>biked</em>.'})
quote_swap(p, 'Once upon a time.')
p.rep('Chapter 15 (coming later in Book the First)', 'Chapter 3')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice how an author introduces a character. Today, watch what Despereaux <strong>does</strong>, and what he <strong>loves</strong>.',
    [('Do clue:', 'What does Despereaux do instead of acting like a mouse?'),
     ('Love clue:', 'What does Despereaux love in Chapters 3 and 4?')],
    'Write one thing Despereaux does that other mice don’t. Then write what it shows about him.'),
    sub='How an author introduces a character')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('The', 'A sentence starts with a capital letter.') + ' ' +
    hl('children', 'More than one child is children. Child changes instead of adding s.') + ' carried two ' +
    hl('boxes', 'Box ends in x, so it adds es to mean more than one.') + ' into the ' +
    hl('castle.', 'The sentence ends with a period.'),
    'my sister has two pet mouses named pip and kit',
    '<strong>M</strong>y sister has two pet <strong>mice</strong> named <strong>P</strong>ip and <strong>K</strong>it<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 A poem by Christina Rossetti (1830&ndash;1894)</div>\n'
        '<p style="font-size:18px;">The city mouse lives in a house;&mdash;<br>The garden mouse lives in a bower,<br>'
        'He&rsquo;s friendly with the frogs and toads,<br>And sees the pretty plants in flower.</p>\n'
        '<p style="font-size:18px;">The city mouse eats bread and cheese;&mdash;<br>The garden mouse eats what he can;<br>'
        'We will not grudge him seeds and stalks,<br>Poor little timid furry man.</p>\n'
        '<p style="font-size:15px;color:#5A6888;">A <strong>bower</strong> is a shady spot under trees and vines. To <strong>grudge</strong> something is to not want to give it. <strong>Timid</strong> means shy and easily scared.</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the poem out loud two times. The second time, read the last line softly, like you’re talking about a tiny mouse.') + POEM +
    sayit('The poem calls the garden mouse a timid furry man. Is Despereaux timid? Tell why or why not.'),
    sub='A poem to read aloud and enjoy')

# ── Word Study (Day 2: Opti's reminder, then practice) ──
p.set_body('🌱 Morphology: -less',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word that ends in less. Then tap what it means.') +
    match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick',
               [('helpless', 'without help'), ('painless', 'without pain'), ('colorless', 'without any color'), ('speechless', 'so surprised you can’t speak')], order='DCAB').replace('id="morphMatchFeedback"', 'id="morphMatchFeedback"'),
    newtitle='🌱 Morphology: The suffix less', sub='Match each less word to its meaning')

VOC = [('scurried', 'Ran with quick, short steps.'), ('instructed', 'Told someone how to do something.'),
       ('brilliant', 'Very bright.'), ('nearsighted', 'Not able to see things clearly unless they are close.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('scurried', '🐭', '&ldquo;Merlot <strong>scurried</strong> up a chair and from there hopped onto a table&hellip;&rdquo;', VOC[0][1]) +
         flip_card('instructed', '🗣️', '&ldquo;Move side to side,&rdquo; <strong>instructed</strong> Furlough&hellip;', VOC[1][1]) +
         flip_card('brilliant', '🌈', '&hellip;stared up, up, up into the <strong>brilliant</strong> light.', VOC[2][1]) +
         flip_card('nearsighted', '👓', '&ldquo;The king was <strong>nearsighted</strong>; that is, anything that was not right in front of his eyes was very difficult for him to see.&rdquo;', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC),
    sub='Four words from Chapters 3 and 4')

gg = ('<div class="spotter-game" id="grammarGame">\n' + spot_rows([
    ('gspot1', ['Despereaux', 'read', 'words', 'in', 'a', 'book.'], 'words'),
    ('gspot2', ['The', 'king', 'played', 'songs', 'for', 'his', 'daughter.'], 'songs'),
    ('gspot3', ['Light', 'poured', 'through', 'the', 'windows.'], 'windows'.replace('windows', 'windows.')),
    ('gspot4', ['Despereaux', 'did', 'not', 'hunt', 'for', 'crumbs.'], 'crumbs.')]) + '</div>\n')
p.set_body('✏️ Grammar: Singular and plural nouns',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> A <strong>plural</strong> noun names more than one. Most add <strong>s</strong> or <strong>es</strong>. A few change their middle, like <em>mouse, mice</em>.</p></div>\n' +
    H('Your turn: tap the plural noun', 'Each sentence is true about the book. Read it. Tap the noun that names more than one.') + gg +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('What is a plural noun? Write the plural of <em>box</em> and of <em>mouse</em>, and tell how each one changed.', placeholder='A plural noun ... Box becomes ... Mouse becomes ...'),
    newtitle='✏️ Grammar: One or more than one', sub='Find the plural noun')

SPELL = [('spell1', ['skated', 'jumped', 'rested', 'picked'], 'skated'), ('spell2', ['reading', 'taking', 'sleeping', 'eating'], 'taking'),
         ('spell3', ['fastest', 'longest', 'bravest', 'softest'], 'bravest'), ('spell4', ['helped', 'kicked', 'mixed', 'wiped'], 'wiped')]
sg = '<div class="spotter-game" id="spellGame">\n' + spot_rows(SPELL, label='Tap the word whose base word ended in a <strong>silent e</strong>.') + '</div>\n'
p.set_body('🔠 Spelling: Dropping final e before vowel suffix',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the dropped e', 'Read the four words in a row. Take off each ending. Tap the one whose base word ended in a silent e.') + sg,
    newtitle='🔠 Spelling: Drop the silent e', sub='Which one lost its silent e?')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s words. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s words (Chapter 3)</div><div class="task-sentence">&ldquo;&hellip;the light pouring in through the stained-glass windows&hellip;&rdquo;</div></div>\n'
      + sayit('Furlough is teaching Despereaux to scurry. What is Despereaux doing instead?')
      + '<p>We usually use <strong>pouring</strong> for water, like pouring milk into a cup. The author uses it for light. That makes the light seem thick and bright, like it’s filling up the whole room.</p>\n'
      + sayit('What other water word could show light coming into a room?')
      + journal('Write a sentence about light coming into a room. Use a water word, like <em>pouring</em>, <em>spilling</em> or <em>splashing</em>.'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Chapters 3 &amp; 4', read_body(
    'Read the Pause and Think question first. Then read Chapters 3 and 4 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Despereaux reads the first words in the library book.</strong> Merlot wants him to eat the page. Why won’t he? Say it out loud.',
    'Chapters 3 and 4', 'Open your book to Chapter 3. Read Chapters 3 and 4. Chapter 4 ends with Despereaux sitting at the foot of the king.',
    deco='📖', book='The Tale of Despereaux') + rw,
    sub='Learning to Be a Mouse')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What do Furlough and Merlot try to teach Despereaux?',
    'Merlot wants Despereaux to eat the book. What does he do instead? Why?', 'Instead, Despereaux ... because ...',
    'What rule does Despereaux break in the princess’s room? What made him break it?', 'Despereaux breaks the rule ... He breaks it because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 8 &middot; SEED IDEAS (continued)',
    ww_head('give your character a name and a look', 0, FICTION) +
    H('Your character ideas', 'Here are your ideas from last time. Don’t see them? That’s okay. Pick one character to write about.') + host('carry') +
    H('Clara helps you picture Wren', 'Tap <b>Play</b>. Watch Clara add details so you can picture her character. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one helps you picture Wren?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: name and look', 'Write your character’s name. Then write 2 sentences about how they look, and 1 sentence about something they do that shows they’re different.') +
    box('journal-writing', 'My character', 'My character’s name is ...&#10;...', 'dot-writing', 140, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 8 &middot; Seed Ideas', sub='A name and a look')

p.save()
