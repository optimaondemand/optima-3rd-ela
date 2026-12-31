#!/usr/bin/env python3
"""Refresh 1 · Lesson 15.3 (The Tale of Despereaux, Reader's Theater: perform one scene). Reads git HEAD, writes
~/g3w01/pristine.

Day 3: Word Study is Opti's reminder, then practice. Show What You Know is spelling.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 11 = lines 1072-1182, Ch. 40 = 4064-4195, Ch. 51 = 5209-5331):
  - DOL fix-it put a made-up line in Despereaux's mouth ("I am a mouse who loves a human princess…"); model and fix-it
    are now original sentences with an adverb and quotation marks.
  - Copywork printed Cook's beatific-smile passage (35 words, Ch. 45); now a locating phrase from Ch. 51:
    "Despereaux lowered his needle. He turned and looked at the Pea."
  - "Choose a scene from the novel" gave no help choosing. Now three scenes with their start and end lines: Ch. 11
    (Despereaux tells the Mouse Council no), Ch. 40 (he forgives his father), Ch. 51 (the princess offers Roscuro soup,
    starting after the threats). Recording happens on the page ("record" key theater-wk15, "mic": 1).
  - Vocabulary repeated "sacred" and the week's cards; Day 3 reviews character words from the scenes and the book:
    renounce (Ch. 11), revenge (Ch. 22), empathy (Ch. 38), duty (Ch. 51). Sentences checked against the OCR text.
  - Read like a writer: "'No,' said Despereaux. And this time, he did not whisper the word." (Ch. 11): the words around
    the talking tell you how to say it. The 3 RWM boxes become say-it and journal lines.
  - The adverb fill-in, cloze and spelling ladder had no reasons; now build-the-word (morphology), pick-the-sentence
    (grammar) and type-the-first-syllable (spelling), each with reasons.
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "I love her. I love the princess." (Ch. 11)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-15-3-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I revised my explanation of how Despereaux changes.',
    'I wrote my Show What You Know about r-controlled syllables.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read one scene of <em>The Tale of Despereaux</em> out loud with <em>expression</em>, the way the characters feel.',
    'Grammar:': 'I will use <em>adverbs</em> the right way in a sentence.',
    'Spelling:': 'I will find the first syllable in words with <em>r-controlled</em> syllables.'})
quote_strip(p, '&ldquo;I love her. I love the princess.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 11')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers make a story <strong>come alive</strong> when they read it out loud. They figure out how each character feels, then let their voice show it.',
    [('Feeling clue:', 'How does the character feel in this part? Which words in the book tell you?'),
     ('Voice clue:', 'Should your voice be loud or soft here? Fast or slow?')],
    'Write the strongest feeling in your scene. Then write how your voice will show it.'),
    sub='Read it the way it feels')

p.set_body('✏️ Daily Oral Language', dol_body(
    '&ldquo;' + hl('I', 'The talking starts with a capital.') + ' can do it' +
    hl(',&rdquo;', 'A comma goes after the talking, inside the quotation marks.') + ' Maya said ' +
    hl('bravely.', 'Bravely is an adverb. It tells how Maya said it. A period ends the sentence.'),
    'i will try again said ben quietly',
    '<strong>&ldquo;I</strong> will try again<strong>,&rdquo;</strong> said <strong>B</strong>en quietly<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 51. Find the sentences <strong>&ldquo;Despereaux lowered his needle. He turned and looked at the Pea.&rdquo;</strong> Copy them.</div></div>\n' +
    journal('Copy them. Then write two short sentences that show someone choosing to stop, like <em>Leo put down the ball. He looked at his little brother.</em>') +
    sayit('Why does Despereaux lower his needle? What does the princess say?'),
    sub='Your best handwriting')

# ── Word Study (Day 3: Opti's reminder, then practice) ──
mfill = fill_game([('mfill1', 'sweep + er → one who sweeps', 'sweeper'), ('mfill2', 'warm + er → more warm', 'warmer'),
                   ('mfill3', 'climb + er → one who climbs', 'climber'), ('mfill4', 'short + er → more short', 'shorter')]).replace('id="fillinGame"', 'id="morphFillinGame"')
p.set_body('🌱 Morphology: -er',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: build the word', 'Put the base word and er together. Type the whole word. Then tap <b>Check My Answers</b>.') + mfill,
    newtitle='🌱 Morphology: Suffix er', sub='Build the word')

VOC = [('renounce', 'To say you give something up and take it back.'), ('revenge', 'Hurting someone because they hurt you.'),
       ('empathy', 'Understanding how someone else feels.'), ('duty', 'Something you must do because it’s right or it’s your job.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('renounce', '🙅', '&ldquo;I am not sorry. I will not <strong>renounce</strong> my actions. I love her. I love the princess.&rdquo; (Chapter 11)', VOC[0][1]) +
         flip_card('revenge', '😠', '&ldquo;I will have something beautiful. And I will have <strong>revenge</strong>. Both things. Somehow.&rdquo; (Chapter 22)', VOC[1][1]) +
         flip_card('empathy', '💞', '&ldquo;What must it be like to want something that desperately?&rdquo; That, reader, is <strong>empathy</strong>. (Chapter 38)', VOC[2][1]) +
         flip_card('duty', '🛡️', 'The mouse knew that as a knight, it was his <strong>duty</strong> to protect the princess. (Chapter 51)', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words again', 'You met these words earlier in the book. Read each sentence. Say the word out loud. Then tap the card.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC'),
    sub='Four big words from the book')

GROWS = [('gspot1', ['The baby slept peaceful.', 'The baby slept peacefully.'], 'The baby slept peacefully.'),
         ('gspot2', ['Pat spoke softly to the baby.', 'Pat spoke soft to the baby.'], 'Pat spoke softly to the baby.'),
         ('gspot3', ['The kids played happyly.', 'The kids played happily.'], 'The kids played happily.'),
         ('gspot4', ['The bus came late.', 'The bus came lately.'], 'The bus came late.')]
p.set_body('✏️ Grammar: Adverbs',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> Many adverbs that tell how end in <em>ly</em>: <em>quiet → quietly</em>. If the word ends in y, change the y to i first: <em>easy → easily</em>.</p></div>\n' +
    H('Your turn: which one is right?', 'Read both sentences out loud. Tap the one that’s written the right way.') +
    '<div class="spotter-game g3-chips" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    journal('Write a sentence about how a character talks in your scene, with an adverb, like <em>The Head Mouse spoke ___.</em>'),
    newtitle='✏️ Grammar: Adverbs', sub='Pick the right one')

sfill = fill_game([('sfill1', '<strong>harvest</strong> → first syllable', 'har'), ('sfill2', '<strong>border</strong> → first syllable', 'bor'),
                   ('sfill3', '<strong>circus</strong> → first syllable', 'cir'), ('sfill4', '<strong>purple</strong> → first syllable', 'pur')]).replace('id="fillinGame"', 'id="spellFillGame"')
p.set_body('🔠 Spelling: r-Controlled Syllables',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the first syllable', 'Say the word. Find the vowel and the r. Split right after the r, and type the first syllable. Then tap <b>Check My Answers</b>.') + sfill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('What does an r do to the vowel in front of it? Write two words with r-controlled syllables, and split each one.', placeholder='When r comes after a vowel ... For example: ... · ...'),
    newtitle='🔠 Spelling: r-controlled syllables', sub='Find the first syllable')

# ── Reading ──
SCENES = ('<div class="task-box"><div class="task-label">🎭 Pick one scene</div>\n'
          '<p style="font-size:17px;"><strong>Scene 1, Chapter 11:</strong> Despereaux tells the Mouse Council no. Read from &ldquo;&lsquo;But first,&rsquo; said the Most Very Honored Head Mouse&rdquo; to &ldquo;I love the princess.&rdquo;</p>\n'
          '<p style="font-size:17px;"><strong>Scene 2, Chapter 40:</strong> Despereaux forgives his father. Read from &ldquo;&lsquo;Despereaux,&rsquo; said Lester. &lsquo;Son. You have come back!&rsquo;&rdquo; to &ldquo;&lsquo;I forgive you, Pa.&rsquo;&rdquo;</p>\n'
          '<p style="font-size:17px;"><strong>Scene 3, Chapter 51:</strong> The princess offers Roscuro soup. Read from &ldquo;And then the princess took a deep breath&rdquo; to &ldquo;&lsquo;Truly. I promise.&rsquo;&rdquo;</p></div>\n')
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentences. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentences (Chapter 11)</div><div class="task-sentence">&ldquo;&lsquo;No,&rsquo; said Despereaux. And this time, he did not whisper the word.&rdquo;</div></div>\n'
      + sayit('Read the sentences out loud. How loud did you say “No”? Why?')
      + '<p>Just before this, Despereaux could only whisper. The words around the talking tell you <strong>how to say it</strong>: this time, he doesn’t whisper. A good reader reads those words like stage directions, and changes their voice.</p>\n'
      + sayit('Find one line in your scene where the words around the talking tell you how to say it.')
      + journal('Write a line of talking, then tell the reader how to say it, like <em>“I’m home,” said Max. And this time, he didn’t slam the door.</em>'))
rec = (H('Record your scene', 'Practice your scene three times. Then tap <b>● Record</b> and read it out loud. Tap Stop when you finish. Then play it back and listen.') +
       '<div class="g3-record-host"></div>\n')
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body("📕 Read: Reader's Theater", read_body(
    'Read the Pause and Think question first. Pick one scene below. Read it in your book three times, then record it.',
    '<strong>Before you record, stop and think.</strong> Which character in your scene has the strongest feeling? How will your voice show it? Say it out loud.',
    'Reader’s Theater: one scene', 'Pick Scene 1, 2 or 3 below. Find it in your book. Read it once to yourself, then twice out loud. Give each character a different voice, and read the narrator’s words in your own voice.',
    deco='🎭', book='The Tale of Despereaux') + SCENES + rec + rw,
    newtitle='📕 Read: Reader’s Theater', sub='Perform a Scene')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Which scene did you pick? Who is in it?',
    'Which character in your scene has the strongest feeling? Which words in the book show that feeling?', 'The character with the strongest feeling is ... The words ... show it.',
    'How did you change your voice to show that feeling? Why?', 'I made my voice ... because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 15 &middot; SYNTHESIS',
    ww_head('revise: make every part name a real scene', 2, SYNTHESIS) +
    H('Your draft', 'Here’s the draft you wrote last time. Don’t see it? That’s okay. Get out your draft.') + host('carry') +
    H('Clara revises her explanation', 'Tap <b>Play</b>. Watch Clara read her draft out loud and fix a part that’s too general. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one is clearer?', 'Read both. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: revise your explanation', 'Read your draft out loud. Find one part that’s too general, and name the real scene and its chapter. Then write your whole explanation again with the fix.') +
    box('journal-writing', 'My revised explanation', 'At the beginning, Despereaux ... (Chapter ...)&#10;In the middle, ... (Chapter ...)&#10;At the end, ... (Chapter ...)&#10;So Despereaux changes from ... to ...', 'dot-writing', 220, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 15 &middot; How a Character Changes', sub='Revise')

p.save()
