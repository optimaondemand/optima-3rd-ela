#!/usr/bin/env python3
"""Refresh 1 · Lesson 12.3 (The Tale of Despereaux, Chapters 35-36). Reads git HEAD, writes ~/g3w01/pristine.

Day 3: Word Study is Opti's reminder, then practice. Show What You Know is spelling.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 35 = lines 3569-3628, Ch. 36 = 3629-3729):
  - Copywork printed a book passage; now a locating phrase (the "Late at night…" sentence, Ch. 36).
  - Vocabulary repeated the week's four cards. Day 3 has its own Chapter 35-36 words: pondering, gratitude, exhaustion
    (Ch. 35) and covert (Ch. 36).
  - Read like a writer keeps the book's sentence "He wept with exhaustion and despair and hope." (Ch. 35, 8 words); the
    3 RWM text boxes become say-it and journal lines.
  - Chapter 36's plan is told without the knife detail: "Mig and Roscuro plan to take the Pea to the dungeon." The
    knife is named once, in the reading summary, because the next chapters depend on it.
  - The vocabulary cloze, grammar fill and spelling ladder had no reasons; now a build-the-word fill-in, a
    find-the-mistake spotter and a spelling fill-in, each with reasons.
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "Reader, the mouse wept." (Ch. 35)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-12-3-despereaux.html'
p = Page(F)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I added when and where to the start of a scene.',
    'I wrote my Show What You Know about long words with suffixes.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 35 and 36 of <em>The Tale of Despereaux</em> and tell where and when each part happens.',
    'Grammar:': 'I will find the mistake in a line of <em>dialogue</em> and fix it.',
    'Spelling:': 'I will spell long words by adding a <em>suffix</em> to a base word.'})
quote_strip(p, '&ldquo;Reader, the mouse wept.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 35')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice <strong>when</strong> a story happens, too. Night or day? Morning or late at night? In these chapters, the time of day makes everything feel different.',
    [('Where clue:', 'Where does Despereaux sleep?'),
     ('When clue:', 'When does Mig climb the stairs to the princess’s room?')],
    'Write where Despereaux is, and when Mig climbs the stairs. Why does the time of night matter to Roscuro’s plan?'),
    sub='Where and when')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('“Wait', 'Quotation marks go before the first spoken word. It starts with a capital.') + ' for me,&rdquo; called ' +
    hl('Nora.', 'Nora is a name, so it needs a capital. The comma after me goes inside the quotation marks.') + ' ',
    'help me yelled sam',
    '<strong>&ldquo;H</strong>elp me<strong>!&rdquo;</strong> yelled <strong>S</strong>am<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 36. Find the sentence that begins <strong>&ldquo;Late at night, when the castle was dark&hellip;&rdquo;</strong> Copy the whole sentence.</div></div>\n' +
    journal('Copy it. The sentence starts by telling <em>when</em> and <em>where</em>. Write your own sentence that starts the same way, like <em>Early in the morning, when the kitchen was quiet, I crept down for a snack.</em>') +
    sayit('Why does Mig climb the stairs late at night, and not during the day?'),
    sub='Your best handwriting')

# ── Word Study (Day 3: Opti's reminder, then practice) ──
mfill = fill_game([('mfill1', 'one who builds', 'builder'), ('mfill2', 'in a brave way', 'bravely'),
                   ('mfill3', 'without sleep', 'sleepless'), ('mfill4', 'the most cold', 'coldest')]).replace('id="fillinGame"', 'id="morphFillinGame"')
p.set_body('🌱 Morphology: base + suffix',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: build the word', 'Read what it means. Find the base word, then add the suffix. Type the word. Then tap <b>Check My Answers</b>.') + mfill,
    newtitle='🌱 Morphology: Base word + suffix', sub='Build the word')

VOC = [('pondering', 'Thinking hard about something.'), ('gratitude', 'The feeling of being thankful.'),
       ('exhaustion', 'Being very, very tired.'), ('covert', 'Secret and hidden.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('pondering', '🤔', 'Despereaux was <strong>pondering</strong> the reverse of that question.', VOC[0][1]) +
         flip_card('gratitude', '🙏', 'So Despereaux wept with joy and with pain and with <strong>gratitude</strong>.', VOC[1][1]) +
         flip_card('exhaustion', '😴', 'He wept with <strong>exhaustion</strong> and despair and hope&hellip; And then he lay down on the sack of flour and slept.', VOC[2][1]) +
         flip_card('covert', '🤫', '&ldquo;We are, after all, on a <strong>covert</strong> mission. Do you know how to whisper, my dear?&rdquo;', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC'),
    sub='Four words from Chapters 35 and 36')

GROWS = [('gspot1', ['“Shhh,”', 'said', 'roscuro.'], 'roscuro.'),
         ('gspot2', ['“I', 'do!', 'shouted', 'Mig.'], 'do!'),
         ('gspot3', ['Mig', 'whispered,', '“all', 'right.”'], '“all'),
         ('gspot4', ['“We', 'are', 'on', 'a', 'covert', 'mission”', 'said', 'Roscuro.'], 'mission”')]
p.set_body('✏️ Grammar: Punctuating dialogue',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> Quotation marks go around the exact words, at the start <em>and</em> the end. The first spoken word gets a capital. A comma goes inside the closing marks when <em>said</em> comes after. Names always get a capital.</p></div>\n' +
    H('Your turn: find the mistake', 'Each line has one mistake. Read it. Tap the part that needs fixing.') +
    '<div class="spotter-game" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    journal('Write the four lines the right way.'),
    newtitle='✏️ Grammar: Punctuating dialogue', sub='Find the mistake')

sfill = fill_game([('sfill1', 'rest + less', 'restless'), ('sfill2', 'cheer + ful', 'cheerful'),
                   ('sfill3', 'agree + ment', 'agreement'), ('sfill4', 'treat + ment', 'treatment')]).replace('id="fillinGame"', 'id="spellFillGame"')
p.set_body('🔠 Spelling: Multisyllabic words with familiar suffixes',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: put the parts together', 'Spell the base word. Then add the suffix. Type the whole word. Then tap <b>Check My Answers</b>.') + sfill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('How do you spell a long word with a suffix? Use one word from above to show the steps. Then tell how many l’s are in the suffix ful.', placeholder='First I ... Then I ... For example, ... The suffix ful has ...'),
    newtitle='🔠 Spelling: Long words with suffixes', sub='Put the parts together')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence (Chapter 35)</div><div class="task-sentence">&ldquo;He wept with exhaustion and despair and hope.&rdquo;</div></div>\n'
      + sayit('Why is Despereaux crying? Is he sad, happy, or both?')
      + '<p>The author lists three feelings, joined by <strong>and</strong> and <strong>and</strong>. They don’t all match: <em>despair</em> means no hope, but then she says <em>hope</em>. That’s how a big moment feels. You can feel lots of things at once.</p>\n'
      + sayit('Think of a time you felt two different things at the same time. What were they?')
      + journal('Write a sentence about a character who feels three things at once, joined by <em>and</em>. For example: <em>She laughed with relief and surprise and joy.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 35&ndash;36', read_body(
    'Read the Pause and Think question first. Then read Chapters 35 and 36 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when the knight in Despereaux’s dream takes the armor off his head.</strong> What is inside the armor? How does Despereaux feel? Say it out loud.',
    'Chapters 35 and 36', 'Open your book to Chapter 35. Read Chapters 35 and 36. In Chapter 36, Mig climbs the stairs at night with Roscuro in one pocket and a kitchen knife in the other. Chapter 36 ends when you learn Roscuro’s real plan.',
    deco='🌙', book='The Tale of Despereaux') + rw,
    sub='The Plan Begins')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Where does Despereaux fall asleep, and what does he dream about?',
    'Mig thinks the plan will make her a princess. What is Roscuro’s real plan?', 'Mig thinks ... But Roscuro really plans to ...',
    'Mig and Roscuro go up the stairs late at night, when the castle is dark. Why do you think the plan happens at night?', 'I think it happens at night because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 12 &middot; REVISE',
    ww_head('tell when and where each scene happens', 3, FICTION) +
    H('Your setting revisions', 'Here’s what you revised this week. Don’t see it? That’s okay. Think about when each part of your story happens.') + host('carry') +
    H('Clara tells when and where', 'Tap <b>Play</b>. Watch Clara start a scene by telling when and where it happens. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one tells when and where?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: when and where', 'Find two places where a new scene starts in your story. Add a few words that tell when and where.') +
    box('journal-writing', 'My scenes with when and where', 'The next morning, in ..., ...&#10;That afternoon, at ..., ...', 'dot-writing', 150, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 12 &middot; Revise', sub='When and where')

p.save()
