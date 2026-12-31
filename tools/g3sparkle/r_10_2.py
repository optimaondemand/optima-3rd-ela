#!/usr/bin/env python3
"""Refresh 1 · Lesson 10.2 (The Tale of Despereaux, Chapters 18-19). Reads git HEAD, writes ~/g3w01/pristine.

Day 2: Word Study is Opti's reminder, then practice. Show What You Know is grammar.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 18 = lines 1908-2018, Ch. 19 = 2019-2072):
  - Copywork printed 26 words of Chapter 18; now a locating phrase (the Chapter 19 opening, "Imagine, if you will…").
  - DOL: the fix-it "the prisoner told him that he had traded away his own daughter" retold the prisoner's confession;
    now original pronoun sentences. The confession (Ch. 18) is told only as "a secret he is ashamed of".
  - Poetry: Ezra Pound, "In a Station of the Metro" (Lustra, 1916, public domain), checked and kept.
  - Vocabulary repeated the week's four cards (revenge, ridiculous, banquet, soul). Day 2 has its own Chapter 18-19
    words: longingly (Ch. 18), enchanted, glimmered and tapestries (Ch. 19).
  - Spelling "Sound Detective" rows had no reasons; now tap-the-right-spelling rows with a reason for each miss.
  - Read like a writer keeps the scope's mentor ("weeping stones", Ch. 18, a phrase of 9 words); the 3 RWM text
    boxes become say-it and journal lines. "Stones cannot weep." (the scope's line) is the teaching point.
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "Light is the answer." (Ch. 19)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-10-2-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote a middle part where the problem gets harder.',
    'I wrote my Show What You Know about subject and object pronouns.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 18 and 19 of <em>The Tale of Despereaux</em> and tell how the castle looks to a rat who has only seen the dungeon.',
    'Grammar:': 'I will find the <em>object pronoun</em> in a sentence: the word that gets the action.',
    'Spelling:': 'I will pick the right spelling for plurals with <em>s</em>, <em>es</em> and <em>ies</em>.'})
quote_strip(p, '&ldquo;Light is the answer.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 19')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers ask how a place looks to <strong>one character</strong>. The king sees his banquet hall every day. Roscuro has only ever seen the dark dungeon.',
    [('Roscuro clue:', 'What does Roscuro notice first when he comes upstairs?'),
     ('Dungeon clue:', 'What kind of people did Roscuro know in the dungeon?')],
    'Write two things Roscuro sees upstairs. Then write why they seem so amazing to him.'),
    sub='A place through one character’s eyes')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('They', 'A sentence starts with a capital letter. They is a subject pronoun. They do the action.') + ' saved ' +
    hl('us', 'Us is an object pronoun. Us gets the action.') + ' two seats in the front ' +
    hl('row.', 'The sentence ends with a period.'),
    'him and me found the keys on monday',
    '<strong>H</strong>e and <strong>I</strong> found the keys on <strong>M</strong>onday<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to the start of Chapter 19. Find the sentence that begins <strong>&ldquo;Imagine, if you will&hellip;&rdquo;</strong> Copy it and the sentence after it.</div></div>\n' +
    journal('Copy both sentences. The author asks you to imagine. Write your own sentence that starts with <em>Imagine</em>, about a place you love.') +
    sayit('Why does the author ask you to imagine living your whole life in a dungeon?'),
    sub='Your best handwriting')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 &ldquo;In a Station of the Metro&rdquo; by Ezra Pound (1916)</div>\n'
        '<p style="font-size:18px;">The apparition of these faces in the crowd;<br>Petals on a wet, black bough.</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the poem out loud two times.') + POEM +
    '<p>This whole poem is two lines long. It has no rhyme, so it’s <strong>free verse</strong>. A metro is a train that runs under a city. An <strong>apparition</strong> is something that appears suddenly, like a ghost. A <strong>bough</strong> is a tree branch. The poet saw faces in a dark, crowded train station, and they made him think of flower petals stuck on a wet, dark branch.</p>\n' +
    sayit('How are pale faces in a dark crowd like petals on a wet, black branch?'),
    sub='Free verse can be very short')

# ── Word Study (Day 2: Opti's reminder, then practice) ──
p.set_body('🌱 Morphology: Prefix mis- means wrong',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word that starts with mis. Then tap what it means.') +
    match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick',
               [('misplace', 'to put something in the wrong spot'), ('misuse', 'to use something the wrong way'), ('mislead', 'to lead someone the wrong way'), ('misunderstand', 'to get the wrong idea')], order='CADB'),
    newtitle='🌱 Morphology: The prefix mis', sub='Match each mis word to its meaning')

VOC = [('longingly', 'In a way that shows you want something very much.'), ('enchanted', 'Filled with delight, as if under a spell.'),
       ('glimmered', 'Shone with a small, flickering light.'), ('tapestries', 'Big cloths with pictures sewn in, hung on walls.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('longingly', '🥺', 'The man lit a match&hellip; Roscuro stared <strong>longingly</strong> into the light.', VOC[0][1]) +
         flip_card('enchanted', '✨', 'Roscuro was <strong>enchanted</strong>. Everything glittered.', VOC[1][1]) +
         flip_card('glimmered', '💫', 'Her gown was covered in sequins that winked and <strong>glimmered</strong> at the rat.', VOC[2][1]) +
         flip_card('tapestries', '🧵', '&hellip;shining suits of armor, and <strong>tapestries</strong> sewn in gold.', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='DCAB'),
    sub='Four words from Chapters 18 and 19')

GROWS = [('gspot1', ['Gregory', 'held', 'him', 'upside', 'down.'], 'him'),
         ('gspot2', ['Roscuro', 'pulled', 'it', 'through', 'the', 'bars.'], 'it'),
         ('gspot3', ['The', 'princess', 'laughed,', 'and', 'the', 'rat', 'watched', 'her.'], 'her.'),
         ('gspot4', ['Roscuro', 'had', 'never', 'seen', 'happy', 'people', 'like', 'them', 'before.'], 'them')]
p.set_body('✏️ Grammar: Subject and object pronouns',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> An <strong>object pronoun</strong> gets the action: <em>me, him, her, it, us, them</em>. Mom hugged <em>her</em>.</p></div>\n' +
    H('Your turn: tap the object pronoun', 'Each sentence is true about the book. Read it. Tap the pronoun that gets the action.') +
    '<div class="spotter-game" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('What is the difference between a subject pronoun and an object pronoun? Write one sentence with <em>she</em> and one with <em>her</em>.', placeholder='A subject pronoun ... An object pronoun ... She ...'),
    newtitle='✏️ Grammar: Subject and object pronouns', sub='Find the object pronoun')

SROWS = [('spell1', ['benchs', 'benches'], 'benches'), ('spell2', ['ponies', 'ponys'], 'ponies'),
         ('spell3', ['knights', 'knightes'], 'knights'), ('spell4', ['dishes', 'dishs'], 'dishes')]
p.set_body('🔠 Spelling: Plurals: -s, -es, and -ies',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: tap the right spelling', 'Say the word out loud. Look at how the word ends. Tap the plural that’s spelled right.') +
    '<div class="spotter-game g3-chips" id="spellGame">\n' + spot_rows(SROWS) + '</div>\n',
    newtitle='🔠 Spelling: Plurals with s, es and ies', sub='Which spelling is right?')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s words. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s words (Chapter 18)</div><div class="task-sentence">&hellip;crept slowly over the damp, <strong>weeping stones</strong> of the cell floor.</div></div>\n'
      + sayit('Where is Roscuro going? What is the floor like?')
      + '<p>Stones cannot weep. Only people cry. But the author calls them <strong>weeping stones</strong>. That tells you two things at once: the stones are wet, and the dungeon is a sad place, full of people who cry.</p>\n'
      + sayit('What other things in a sad place could the author make seem sad?')
      + journal('Give a thing a feeling, like the weeping stones. For example: <em>The tired old porch groaned under my feet.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 18&ndash;19', read_body(
    'Read the Pause and Think question first. Then read Chapters 18 and 19 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Roscuro drags the red cloth back to his nest.</strong> How does he feel when he looks at it? What does he really want? Say it out loud.',
    'Chapters 18 and 19', 'Open your book to Chapter 18. Read Chapters 18 and 19. Chapter 19 ends when Roscuro invites himself to the party.',
    deco='🎉', book='The Tale of Despereaux') + rw,
    sub='The Red Cloth and the Banquet')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What does Roscuro take from the prisoner?',
    'Why is the red cloth a disappointment to Roscuro? What does he really want?', 'The cloth is a disappointment because ... What he really wants is ...',
    'Roscuro had only ever seen sad people in the dungeon. How does the banquet look to him? Use two details from Chapter 19.', 'To Roscuro, the banquet ... He sees ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 10 &middot; DRAFT',
    ww_head('draft the middle, where the problem gets harder', 2, FICTION) +
    H('Your beginning and your plan', 'Here’s what you wrote. Don’t see it? That’s okay. Think about who helps your character and who makes it harder.') + host('carry') +
    H('Clara lets us hear her characters', 'Tap <b>Play</b>. Watch Clara turn a plan line into a scene. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one shows it?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: the problem gets harder', 'Write the middle of your story. Show the helper and the troublemaker. Let one of them talk.') +
    box('journal-writing', 'My middle: it gets harder', 'Next, ...&#10;“...,” said ...', 'dot-writing', 160, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 10 &middot; Draft', sub='The problem gets harder')

p.save()
