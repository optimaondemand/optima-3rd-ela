#!/usr/bin/env python3
"""Refresh 1 · Lesson 14.4 (The Tale of Despereaux, Coda). Reads git HEAD, writes ~/g3w01/pristine.

Day 4: Word Study is Opti's reminder, then practice. Show What You Know is vocabulary.

Accuracy and copyright pass (despereaux_ocr.txt; end of Ch. 52 = lines 5375-5404, Coda = 5405-5420):
  - Copywork printed a book passage; now a locating phrase ("Stories are light," Gregory the jailer told Despereaux.).
  - Poetry keeps Emily Dickinson, "There is no frigate like a book" (Poems, Third Series, 1896, public domain), first
    stanza, for the scope's "write a metaphor of your own". The old note said Dickinson "does not say a book is like a
    ship", but her line does use like; the page now says her poem pretends a book is a ship that carries you.
  - Morphology and spelling dice were self-check only; lists emptied. Morphology is a pick-the-word spotter and spelling
    a two-column sort, both with reasons.
  - The grammar "fix every mistake" rows (24 taps) had no reasons; now one tap per row, with reasons.
  - Vocabulary repeated the week's cards; Day 4 has end-of-book words: cupped (Coda), adoring and banquet (Ch. 52), and
    light, the book's own metaphor (Coda).
  - Read like a writer: "…if you thought of me as a mouse telling you a story…" (Coda, 12 words).
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "Reader, I hope you have found some light here." (Coda)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-14-4-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote the sentence I’m proudest of and recorded my story.',
    'I wrote my Show What You Know with two of this week’s words.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read the Coda of <em>The Tale of Despereaux</em> and tell how Despereaux <em>changed</em> from the beginning to the end.',
    'Grammar:': 'I will find the mistake in a list with <em>commas in a series</em>.',
    'Spelling:': 'I will sort long words by <em>open</em> and <em>closed</em> syllables.'})
quote_strip(p, '&ldquo;Reader, I hope you have found some light here.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Coda')

for v in ('diceWords', 'spellDice'):
    m = re.search(r"var %s=\[.*?\]" % v, p.s, re.S)
    if m: p.rep(m.group(0), 'var %s=[]' % v)

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'You finished the whole book! Good readers look back at <strong>how a character changed</strong> from the first page to the last.',
    [('Beginning clue:', 'At the start of the book, what was Despereaux like? What did the other mice think of him?'),
     ('Ending clue:', 'At the end, what has Despereaux done? Who calls him her knight?')],
    'Write one sentence about Despereaux at the beginning and one about him at the end. Then write what changed.'),
    sub='From the first page to the last')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('I', 'I is always a capital, and it starts the sentence.') + ' can hop' +
    hl(',', 'A comma comes after each thing in the list, except the last one.') + ' skip' +
    hl(', and', 'Put a comma before and.') + ' ' +
    hl('jump.', 'The sentence ends with a period.'),
    'ben ana and i built a fort',
    '<strong>B</strong>en<strong>,</strong> <strong>A</strong>na<strong>,</strong> and <strong>I</strong> built a fort<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to the Coda, the very last page. Find the sentence <strong>&ldquo;&lsquo;Stories are light,&rsquo; Gregory the jailer told Despereaux.&rdquo;</strong> Copy it.</div></div>\n' +
    journal('Copy it. Then write about a story that made you feel better on a hard day, like <em>When I was sick, Dad read me a funny book, and I forgot I felt bad.</em>') +
    sayit('Where did Gregory first say these words? What was happening to Despereaux then?'),
    sub='Your best handwriting')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 &ldquo;There is no frigate like a book&rdquo; by Emily Dickinson (1896), first stanza</div>\n'
        '<p style="font-size:18px;">There is no frigate like a book<br>To take us lands away,<br>Nor any coursers like a page<br>Of prancing poetry.</p>\n'
        '<p style="font-size:15px;color:#5A6888;">A <strong>frigate</strong> is a fast sailing ship. A <strong>courser</strong> is a fast horse. <strong>Prancing</strong> means stepping high and proud.</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the poem out loud two times. Picture a ship and a horse.') + POEM +
    '<p>Dickinson’s poem pretends that a book is a ship that sails you far away, and a page is a horse you ride. That’s a big idea to say in four lines! Now it’s your turn to write a <strong>metaphor</strong>: call one thing another thing, with no <em>like</em> or <em>as</em>. For example: <em>A book is a door to another world.</em></p>\n' +
    journal('Finish this metaphor in your own words: <em>A book is a ___ that ___.</em>'),
    sub='Write a metaphor of your own')

# ── Word Study (Day 4: Opti's reminder, then practice) ──
MROWS = [('mspot1', ['overeat', 'eaten'], 'overeat'), ('mspot2', ['tiresome', 'overtired'], 'overtired'),
         ('mspot3', ['overcrowded', 'crowd'], 'overcrowded'), ('mspot4', ['heater', 'overheat'], 'overheat')]
p.set_body('🌱 Morphology: over-',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: pick the word that fits', 'Read the meaning. Tap the word that means the same thing.') +
    '<div class="spotter-game g3-chips" id="morphGame">\n' +
    '<p style="font-size:17px;margin:10px 0 2px;">to eat too much</p>\n' + spot_rows(MROWS[:1]) +
    '<p style="font-size:17px;margin:10px 0 2px;">too tired</p>\n' + spot_rows(MROWS[1:2]) +
    '<p style="font-size:17px;margin:10px 0 2px;">too crowded</p>\n' + spot_rows(MROWS[2:3]) +
    '<p style="font-size:17px;margin:10px 0 2px;">to get too hot</p>\n' + spot_rows(MROWS[3:]) + '</div>\n',
    newtitle='🌱 Morphology: Prefix over', sub='Pick the word that fits')

VOC = [('cupped', 'Held in a hand curved like a cup.'), ('adoring', 'Loving someone very much.'),
       ('banquet', 'A big, fancy meal for many people.'), ('light', 'In this book, something that brings hope and goodness, like a story.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('cupped', '🤲', 'Do you remember when Despereaux was in the dungeon, <strong>cupped</strong> in Gregory the jailer&rsquo;s hand, whispering a story in the old man&rsquo;s ear?', VOC[0][1]) +
         flip_card('adoring', '😍', 'But before you leave, reader, imagine this: Imagine an <strong>adoring</strong> king and a glowing princess&hellip;', VOC[1][1]) +
         flip_card('banquet', '🍽️', '&hellip;all gathered around a table in a <strong>banquet</strong> hall. In the middle of the table, there is a great kettle of soup.', VOC[2][1]) +
         flip_card('light', '🕯️', '&ldquo;Stories are <strong>light</strong>,&rdquo; Gregory the jailer told Despereaux.', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='CADB') +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Use two of this week’s words in sentences about the end of the book. Pick from <em>cupped</em>, <em>adoring</em>, <em>banquet</em> and <em>light</em>.', placeholder='At the end of the book, ...'),
    sub='Four words from the end of the book')

GROWS = [('gspot1', ['I', 'like', 'apples,', 'pears,', 'and,', 'plums.'], 'and,'),
         ('gspot2', ['She', 'ran,', 'jumped', 'and', 'swam.'], 'jumped'),
         ('gspot3', ['The', 'king,', 'the', 'queen', 'and', 'the', 'Pea', 'ate', 'soup.'], 'queen'),
         ('gspot4', ['We', 'saw,', 'bats,', 'rats,', 'and', 'cats.'], 'saw,')]
p.set_body('✏️ Grammar: Commas in a series',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the mistake', 'Each sentence has one comma mistake. A comma is missing, or one is where it doesn’t belong. Tap the word with the mistake.') +
    '<div class="spotter-game" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    journal('Write a sentence that lists three things you’d want at a banquet. Use commas.'),
    newtitle='✏️ Grammar: Commas in a series', sub='Find the mistake')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('o', 'Open first syllable (na · vy)'), ('c', 'Closed first syllable (rock · et)')],
                  [('o', 'navy'), ('c', 'rocket'), ('o', 'minus'), ('c', 'pencil'), ('o', 'humid'), ('c', 'button'), ('o', 'label'), ('c', 'absent')], total=8)
p.set_body('🔠 Spelling: Open Syllables',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: open or closed?', 'Say each word. Listen to the first vowel. Tap the word. Then tap the column where it belongs.') + ssort,
    newtitle='🔠 Spelling: Open syllables', sub='Open or closed?')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s words. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s words (Coda)</div><div class="task-sentence">&ldquo;&hellip;if you thought of me as a mouse telling you a story&hellip;&rdquo;</div></div>\n'
      + sayit('Who else in the book told a story to save himself from the dark?')
      + '<p>At the very end, the author steps out and talks to you. She says she’s like Despereaux, whispering a story to Gregory in the dungeon. That makes the whole book feel like one long story whispered just to you.</p>\n'
      + sayit('How does it feel to have the author talk right to you?')
      + journal('Write a goodbye sentence to a reader, the way an author might, like <em>Reader, thank you for coming on this adventure with me.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Coda', read_body(
    'Read the Pause and Think question first. Then read the Coda in your book. It’s only one page. Stop at the question and say your answer out loud.',
    '<strong>Stop when the author asks you to think of her as a mouse telling you a story.</strong> Which part of the book is she talking about? Say it out loud.',
    'the Coda', 'Open your book to the Coda, right after Chapter 52. A coda is a short ending. Read the whole page slowly. It’s the author’s goodbye.',
    deco='🕯️', book='The Tale of Despereaux') + rw,
    sub='A Last Word to the Reader')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'In the Coda, who does the author say she is like?',
    'Gregory said, “Stories are light.” What do you think that means?', 'I think it means ...',
    'How did Despereaux change from the beginning of the book to the end? Give one example from the beginning and one from the end.', 'At the beginning, Despereaux ... At the end, he ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 14 &middot; PUBLISH',
    ww_head('read your story out loud and celebrate', 4, FICTION) +
    H('Your final copy', 'Here’s the final copy you wrote last time. Don’t see it? That’s okay. Get out your story.') + host('carry') +
    H('Clara reads hers out loud', 'Tap <b>Play</b>. Listen to Clara read the start of her finished story. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: tell Clara what you liked', 'Tap the part of Clara’s story you liked best. Every answer is a good one.') + host('guess', 'ww') +
    H('Your turn: the sentence you’re proudest of', 'Copy the one sentence in your story you’re proudest of. Then tell why. After that, record yourself reading your whole story below.') +
    box('journal-writing', 'The sentence I’m proudest of', 'My sentence: ...&#10;I’m proud of it because ...', 'dot-writing', 120, True) +
    H('Record your story', 'Tap <b>● Record</b>. Read your whole final copy out loud, with your title first. Tap Stop when you finish. Then play it back.') + '<div class="g3-record-host"></div>\n' +
    H('Check your work', 'Tap each line that is true for you.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 14 &middot; Publish', sub='Read it out loud and celebrate')

p.save()
