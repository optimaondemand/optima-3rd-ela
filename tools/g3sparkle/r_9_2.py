#!/usr/bin/env python3
"""Refresh 1 · Lesson 9.2 (The Tale of Despereaux, Chapters 10-11). Reads git HEAD, writes ~/g3w01/pristine.

Day 2: Word Study is Opti's reminder, then practice. Show What You Know is grammar.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 10 = lines 910-1068, Ch. 11 = 1072-1179):
  - Copywork printed 20 words of Chapter 10 (lines 960-963); now a locating phrase.
  - Poetry: Amy Lowell, "Wind and Silver" (What's O'Clock, 1925, public domain), checked and kept.
  - Vocabulary repeated the week's four cards (two from Chapter 14, a later day). Day 2 has its own Chapter 10-11
    words: renounce (1036-1040), civilized (957-958), defiance (1067) and appreciate (1117).
  - The "You will die, then, with a black heart" line (1064) and the red thread "of death" are not quoted; the thread is
    "the red thread that marks a mouse for the dungeon".
  - Read like a writer keeps the scope's mentor sentence (Ch. 10, line 944-945, 12 words); the 3 RWM text boxes become
    say-it and journal lines.
  - Reading Q5 asked for a -less word (last week's suffix); 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "Be brave for the princess." (Ch. 11)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-9-2-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote who helps my character and who makes it harder.',
    'I wrote my Show What You Know about possessive nouns.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 10 and 11 of <em>The Tale of Despereaux</em> and tell what the Head Mouse and the threadmaster each want.',
    'Grammar:': 'I will find the <em>possessive noun</em> in a sentence and tell who owns what.',
    'Spelling:': 'I will pick the right spelling when an ending is added to a word that ends in <em>y</em>.'})
quote_strip(p, '&ldquo;Be brave for the princess.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 11')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers ask what each <strong>new character</strong> wants. Today you meet two: the Most Very Honored Head Mouse and the threadmaster. They want very different things for Despereaux.',
    [('Head Mouse clue:', 'What does the Head Mouse want Despereaux to say?'),
     ('Threadmaster clue:', 'What does the threadmaster want Despereaux to do?')],
    'Pick the Head Mouse or the threadmaster. Write what he wants, and one thing he says that shows it.'),
    sub='What does a new character want?')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Grandma’s', 'A sentence starts with a capital letter. The ’s shows the garden belongs to Grandma.') + ' garden has a ' +
    hl('bird’s', 'The ’s shows the nest belongs to the bird.') + ' nest in the oak ' +
    hl('tree.', 'The sentence ends with a period.'),
    'ava borrowed her brothers bike on saturday',
    '<strong>A</strong>va borrowed her brother<strong>’s</strong> bike on <strong>S</strong>aturday<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 10. Find where Despereaux looks into the Head Mouse’s eyes. Start at <strong>&ldquo;They were dark eyes&hellip;&rdquo;</strong> and copy to the end of the next sentence.</div></div>\n' +
    journal('Copy both sentences. The author writes <em>deep and sad and frightened</em>, with <em>and</em> two times. Write your own: <em>The ___ was ___ and ___ and ___.</em>') +
    sayit('Why do you think the Head Mouse’s eyes look frightened?'),
    sub='Your best handwriting')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 &ldquo;Wind and Silver&rdquo; by Amy Lowell (1925)</div>\n'
        '<p style="font-size:18px;">Greatly shining,<br>The Autumn moon floats in the thin sky;<br>'
        'And the fish-ponds shake their backs and flash their dragon scales<br>As she passes over them.</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the poem out loud two times. Listen for rhyming words.') + POEM +
    '<p>There aren’t any rhyming words. A poem with no rhyme is called <strong>free verse</strong>. The poet still gives it a shape: the first line is just two words, and the third line is the longest.</p>\n' +
    sayit('The ponds “shake their backs” and flash “dragon scales.” What is really happening to the water when the moon shines on it?'),
    sub='Free verse: a poem with no rhyme')

# ── Word Study (Day 2: Opti's reminder, then practice) ──
p.set_body('🌱 Morphology: dis-',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word that starts with dis. Then tap what it means.') +
    match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick',
               [('disobey', 'to not do what you are told'), ('displease', 'to make someone unhappy'), ('discomfort', 'a feeling of not being comfortable'), ('disable', 'to make something not able to work')], order='CADB'),
    newtitle='🌱 Morphology: The prefix dis', sub='Match each dis word to its meaning')

VOC = [('renounce', 'To say you give something up, or that you were wrong.'), ('civilized', 'Calm, polite and following the rules.'),
       ('defiance', 'Standing up against someone instead of obeying.'), ('appreciate', 'To be thankful for something.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('renounce', '🙅', '&ldquo;<strong>Renounce</strong>?&rdquo; &ldquo;Repent. Say that you are sorry&hellip;&rdquo;', VOC[0][1]) +
         flip_card('civilized', '⚖️', '&ldquo;This trial will be conducted in an orderly fashion. We will act <strong>civilized</strong>.&rdquo;', VOC[1][1]) +
         flip_card('defiance', '✊', '&ldquo;He admired his own <strong>defiance</strong>.&rdquo;', VOC[2][1]) +
         flip_card('appreciate', '🙏', '&ldquo;Thank you,&rdquo; said the mouse. &ldquo;I <strong>appreciate</strong> it.&rdquo;', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='DCAB'),
    sub='Four words from Chapters 10 and 11')

GROWS = [('gspot1', ['The', 'threadmaster', 'tied', 'red', 'thread', 'around', 'Despereaux’s', 'neck.'], 'Despereaux’s'),
         ('gspot2', ['Lester’s', 'drum', 'went', 'boom,', 'boom,', 'boom.'], 'Lester’s'),
         ('gspot3', ['Despereaux', 'looked', 'into', 'the', 'Head', 'Mouse’s', 'eyes.'], 'Mouse’s'),
         ('gspot4', ['Aunt', 'Florence’s', 'voice', 'came', 'from', 'the', 'crowd.'], 'Florence’s')]
p.set_body('✏️ Grammar: Possessive nouns',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> A <strong>possessive noun</strong> shows who owns something. It has an apostrophe and s: <em>the dog’s bone</em>.</p></div>\n' +
    H('Your turn: tap the possessive noun', 'Each sentence is true about the book. Read it. Tap the noun that shows who owns something.') +
    '<div class="spotter-game" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('What does an apostrophe and s show? Write the possessive for <em>the tail of the rat</em> and for <em>the voice of Gregory</em>.', placeholder='An apostrophe and s show ... The rat’s ...'),
    newtitle='✏️ Grammar: Who owns it?', sub='Find the possessive noun')

SROWS = [('spell1', ['copyed', 'copied'], 'copied'), ('spell2', ['funnier', 'funnyer'], 'funnier'),
         ('spell3', ['emptyed', 'emptied'], 'emptied'), ('spell4', ['sprayed', 'spraied'], 'sprayed')]
p.set_body('🔠 Spelling: y to i before suffix',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: tap the right spelling', 'Read both words. Look at the letter before the y in the base word. Tap the one that’s spelled right.') +
    '<div class="spotter-game g3-chips" id="spellGame">\n' + spot_rows(SROWS) + '</div>\n',
    newtitle='🔠 Spelling: Change y to i', sub='Which spelling is right?')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence (Chapter 10)</div><div class="task-sentence">&ldquo;His father met his gaze and then shook his head and looked away.&rdquo;</div></div>\n'
      + sayit('Despereaux is in front of the whole Mouse Council. What does his father do?')
      + '<p>Three actions in a row: <strong>met</strong>, <strong>shook</strong>, <strong>looked away</strong>. First Lester looks at his son. Then he says no without a word. Then he can’t even look. The author never says Lester is ashamed. The three actions show it.</p>\n'
      + sayit('How do you think Despereaux feels when his father looks away?')
      + journal('Write a sentence with three actions in a row that show a feeling without naming it. For example: <em>Mia grabbed her coat and slammed the door and stomped down the steps.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 10&ndash;11', read_body(
    'Read the Pause and Think question first. Then read Chapters 10 and 11 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when the Head Mouse asks Despereaux to say he is sorry.</strong> What does Despereaux say? Why? Say it out loud.',
    'Chapters 10 and 11', 'Open your book to Chapter 10. Read Chapters 10 and 11. Chapter 11 ends when Despereaux decides to be brave for the princess.',
    deco='🧵', book='The Tale of Despereaux') + rw,
    sub='The Trial and the Threadmaster')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What does the Head Mouse ask Despereaux to do at the trial?',
    'Why won’t Despereaux say he is sorry? Use a detail from Chapter 10.', 'Despereaux won’t say he is sorry because ...',
    'The threadmaster whispers to Despereaux while he ties the thread. What does he say? Why is it surprising?', 'The threadmaster says ... It is surprising because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 9 &middot; DEVELOP',
    ww_head('decide who helps your character, and who makes it harder', 1, FICTION) +
    H('Your character’s problem', 'Here’s what you wrote last time. Don’t see it? That’s okay. Think about what your character wants and what’s in the way.') + host('carry') +
    H('Clara adds a helper and a troublemaker', 'Tap <b>Play</b>. Watch Clara show who helps Wren and who makes it harder. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one makes it harder?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: a helper and a troublemaker', 'Write who helps your character and what they do. Then write who makes the problem harder and what they do.') +
    box('journal-writing', 'Who helps and who makes it harder', '... helps by ...&#10;But ... makes it harder when ...', 'dot-writing', 140, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 9 &middot; Develop', sub='Helpers and troublemakers')

p.save()
