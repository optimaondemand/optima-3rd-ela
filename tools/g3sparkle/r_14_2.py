#!/usr/bin/env python3
"""Refresh 1 · Lesson 14.2 (The Tale of Despereaux, Chapters 48-49). Reads git HEAD, writes ~/g3w01/pristine.

Day 2: Word Study is Opti's reminder, then practice. Show What You Know is grammar.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 48 = lines 4945-5043, Ch. 49 = 5044-5182):
  - Copywork printed a book passage; now a locating phrase ("What do you want, Mig?" the princess said softly., Ch. 49).
  - Poetry was Dickinson's "There is no frigate like a book", which uses like; the metaphor day now has Langston
    Hughes, "Dreams" (1923, public domain), whole poem: life is a broken-winged bird. Dickinson moves to Day 4.
  - Vocabulary repeated the week's cards; Day 2 has Chapter 48-49 words: unpleasant, vengeful, contemplate (Ch. 48) and
    sentiment (Ch. 49).
  - Read like a writer uses the scope's mentor sentence, "Everywhere there were tiny white bones glowing in the
    darkness." (Ch. 48, 10 words): three small words carry the fear. The rats' singing about blood and the skeletons
    aren't described beyond that. The 3 RWM boxes become say-it and journal lines.
  - Roscuro's insults to Mig aren't quoted.
  - The grammar "tap every word" rows (26 taps) had no reasons; now one tap per row, with reasons. The spelling spotter
    is now "which split is right?".
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "What do you want, Miggery Sow?!" (Ch. 49)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-14-2-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I edited the talking in my story.',
    'I wrote my Show What You Know about commas in a series.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 48 and 49 of <em>The Tale of Despereaux</em> and tell how Mig <em>changes</em>.',
    'Grammar:': 'I will find where a <em>comma</em> belongs in a list.',
    'Spelling:': 'I will split long words into <em>open syllables</em>.'})
quote_strip(p, '&ldquo;What do you want, Miggery Sow?!&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 49')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice when a character <strong>finally changes</strong>. In Chapter 49, Mig is asked a question nobody has ever asked her, and everything changes.',
    [('Question clue:', 'What does the princess ask Mig? What does Mig answer?'),
     ('Change clue:', 'Roscuro tells Mig to chain up the princess. What does Mig do?')],
    'Write what Mig wanted at the start of the book. Then write what she wants now, and what she does about it.'),
    sub='When a character changes')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Opti', 'Opti is a name, so it starts with a capital.') + ', Clara' +
    hl(', and', 'Put a comma before and, the word that joins the last name.') + ' Wren went ' +
    hl('outside.', 'The sentence ends with a period.'),
    'my favorite colors are red blue and green',
    '<strong>M</strong>y favorite colors are red<strong>,</strong> blue<strong>,</strong> and green<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 49. Find the sentence <strong>&ldquo;&lsquo;What do you want, Mig?&rsquo; the princess said softly.&rdquo;</strong> Copy it.</div></div>\n' +
    journal('Copy it. Then write a question you could ask a friend who seems sad, with quotation marks, like <em>“What’s wrong?” I asked quietly.</em>') +
    sayit('Why does it matter so much that someone finally asks Mig this question?'),
    sub='Your best handwriting')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 &ldquo;Dreams&rdquo; by Langston Hughes (1923)</div>\n'
        '<p style="font-size:18px;">Hold fast to dreams<br>For if dreams die<br>Life is a broken-winged bird<br>That cannot fly.</p>\n'
        '<p style="font-size:18px;">Hold fast to dreams<br>For when dreams go<br>Life is a barren field<br>Frozen with snow.</p>\n'
        '<p style="font-size:15px;color:#5A6888;"><strong>Hold fast</strong> means hold on tight. <strong>Barren</strong> means nothing grows there.</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the poem out loud two times. Picture the bird and the field.') + POEM +
    '<p>The poet says life <strong>is</strong> a broken-winged bird, not <em>like</em> one. That’s a <strong>metaphor</strong>: it calls one thing another thing. A bird that can’t fly is stuck. That’s how life feels without dreams.</p>\n' +
    sayit('Mig has a dream in this book. What is it? What happens to it in Chapter 49?'),
    sub='Metaphor: calling one thing another thing')

# ── Word Study (Day 2: Opti's reminder, then practice) ──
p.set_body('🌱 Morphology: over-',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Cover the over, and find the base word. Then tap what it means.') +
    match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick',
               [('overheat', 'to get too hot'), ('overtired', 'too tired'), ('overspend', 'to spend too much money'), ('overwater', 'to give a plant too much water')], order='CADB'),
    newtitle='🌱 Morphology: Prefix over', sub='Match each word to its meaning')

VOC = [('unpleasant', 'Not nice; not enjoyable.'), ('vengeful', 'Wanting to get back at someone.'),
       ('contemplate', 'To think about something for a long time.'), ('sentiment', 'A feeling or idea that someone says.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('unpleasant', '😖', 'Have you ever had hold of the tail of a rat? At best, it is an <strong>unpleasant</strong> sensation, scaly and cold, similar to holding on to a small, narrow snake.', VOC[0][1]) +
         flip_card('vengeful', '😠', '&hellip;what followed behind him was, perhaps, even worse: rats, a happy, hungry, <strong>vengeful</strong> parade of rats, their noses up in the air, sniffing, sniffing.', VOC[1][1]) +
         flip_card('contemplate', '🤔', 'If what was in front of Despereaux was too horrible to <strong>contemplate</strong>, what followed behind him was, perhaps, even worse&hellip;', VOC[2][1]) +
         flip_card('sentiment', '💬', '&ldquo;No one,&rdquo; said Roscuro, &ldquo;cares what you want.&rdquo; As you know, reader, Miggery Sow had heard this <strong>sentiment</strong> expressed many times in her short life.', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='DCAB'),
    sub='Four words from Chapters 48 and 49')

GROWS = [('gspot1', ['Despereaux', 'had', 'a', 'needle', 'thread', 'and', 'courage.'], 'needle'),
         ('gspot2', ['Cook’s', 'soup', 'had', 'garlic', 'chicken,', 'and', 'watercress.'], 'garlic'),
         ('gspot3', ['The', 'dungeon', 'was', 'dark,', 'cold', 'and', 'smelly.'], 'cold'),
         ('gspot4', ['Mig', 'the', 'Pea,', 'and', 'Roscuro', 'sat', 'and', 'sat.'], 'Mig')]
p.set_body('✏️ Grammar: Commas in a series',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> In a list of three or more, a comma goes after each thing except the last: <em>cats, dogs, and fish</em>.</p></div>\n' +
    H('Your turn: where’s the missing comma?', 'Each list is missing one comma. Tap the word that needs a comma after it.') +
    '<div class="spotter-game" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Where do commas go in a list? Write a sentence that lists three things Mig wanted in her life, with the commas in the right places.', placeholder='Commas go ... Mig wanted ..., ..., and ...'),
    newtitle='✏️ Grammar: Commas in a series', sub='Find the missing comma')

SROWS = [('spell1', ['bab·y', 'ba·by'], 'ba·by'), ('spell2', ['mo·ment', 'mom·ent'], 'mo·ment'),
         ('spell3', ['hot·el', 'ho·tel'], 'ho·tel'), ('spell4', ['to·tal', 'tot·al'], 'to·tal')]
p.set_body('🔠 Spelling: Open Syllables',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: which split is right?', 'Say the word. Listen for the long vowel. Tap the word that’s split right after it.') +
    '<div class="spotter-game g3-chips" id="spellGame">\n' + spot_rows(SROWS) + '</div>\n',
    newtitle='🔠 Spelling: Open syllables', sub='Split after the long vowel')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence (Chapter 48)</div><div class="task-sentence">&ldquo;Everywhere there were tiny white bones glowing in the darkness.&rdquo;</div></div>\n'
      + sayit('How does this sentence make you feel? Which words make you feel that way?')
      + '<p>Three small words carry the fear: <strong>tiny</strong>, <strong>white</strong>, <strong>glowing</strong>. The author doesn’t say <em>it was scary</em>. She lets you see the bones shining in the dark, and you feel scared on your own.</p>\n'
      + sayit('Read it again without tiny, white and glowing. What happens to the feeling?')
      + journal('Write a sentence about a place that uses three small describing words to make the reader feel something, like <em>A soft, warm, purring cat curled on my bed.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 48&ndash;49', read_body(
    'Read the Pause and Think question first. Then read Chapters 48 and 49 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop at the end of Chapter 48, when Botticelli says, “Look ahead of you.”</strong> What does Despereaux see? Say it out loud.',
    'Chapters 48 and 49', 'Open your book to Chapter 48. Read Chapters 48 and 49. Chapter 48 is the scariest part of the dungeon, and it’s short. Chapter 49 goes back in time to what happened with Mig, the Pea and Roscuro.',
    deco='🕯️', book='The Tale of Despereaux') + rw,
    sub='Bones and a Standoff')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'At the end of Chapter 48, what does Despereaux see ahead of him?',
    'Roscuro tells Mig that nobody cares what she wants. What does Mig really want? What does the princess do?', 'Mig really wants ... The princess ...',
    'How has Mig changed by the end of Chapter 49? Use a detail from the book.', 'At first, Mig ... Now she ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 14 &middot; PUBLISH',
    ww_head('edit the talking in your story', 4, FICTION) +
    H('Your edited story', 'Here’s what you edited last time. Don’t see it? That’s okay. Get out your story.') + host('carry') +
    H('Clara fixes the talking', 'Tap <b>Play</b>. Watch Clara punctuate the talking in her story. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which talking is right?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: fix the talking', 'Find two places where your characters talk. Write them with quotation marks, a capital and a comma.') +
    box('journal-writing', 'My talking, fixed', '“...,” said ...&#10;“...,” said ...', 'dot-writing', 150, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 14 &middot; Publish', sub='Edit the talking')

p.save()
