#!/usr/bin/env python3
"""Refresh 1 · Lesson 13.4 (The Tale of Despereaux, Chapter 45). Reads git HEAD, writes ~/g3w01/pristine.

Day 4: Word Study is Opti's reminder, then practice. Show What You Know is vocabulary.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 45 = lines 4638-4743):
  - Copywork printed two book sentences; now a locating phrase ("Soup needs another mouth to taste it…", Ch. 45).
  - Poetry: Stevenson, "From a Railway Carriage" (A Child's Garden of Verses, 1885, public domain), first stanza, kept;
    it's the simile poem the scope asks for.
  - Morphology and spelling dice were self-check only; lists emptied. Morphology is a pick-the-word spotter and spelling
    a two-column syllable sort, both with reasons. checkMorphFill isn't needed (no fill-ins on this page).
  - The grammar "fix every mistake" rows (34 taps) had no reasons; now pick-the-right-one rows, with reasons.
  - Vocabulary repeated the week's cards; Day 4 has Chapter 45 words: wafted, anxiously, opportunity and indicator,
    with flip cards, a Quick Match and the Show What You Know.
  - Read like a writer: the interrupted sentence "The princess, not that you would know or care, is missing…" (Ch. 45,
    12 words). The 3 RWM boxes become say-it and journal lines.
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "There ain't a body, be it mouse or man, that ain't made better by a little soup." (Ch. 45)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-13-4-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I revised my literary response and read it out loud.',
    'I wrote my Show What You Know with two of this week’s words.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapter 45 of <em>The Tale of Despereaux</em> and find clues to the story’s <em>theme</em>.',
    'Grammar:': 'I will pick the right comparing word: <em>er</em>, <em>est</em>, or a special word like <em>best</em>.',
    'Spelling:': 'I will sort long words by where they split.'})
quote_strip(p, '&ldquo;There ain&rsquo;t a body, be it mouse or man, that ain&rsquo;t made better by a little soup.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 45')

for v in ('diceWords', 'spellDice'):
    m = re.search(r"var %s=\[.*?\]" % v, p.s, re.S)
    if m: p.rep(m.group(0), 'var %s=[]' % v)

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice when <strong>something comes back</strong> in a story. Soup has been in this book since Chapter 1. When the author keeps bringing something back, it’s a theme clue.',
    [('Soup clue:', 'Cook says soup is the answer when times are terrible. Why?'),
     ('Change clue:', 'What does Cook do for Despereaux at the end of the chapter?')],
    'Write what soup does for Despereaux in this chapter. Then write what lesson you think soup teaches in this book.'),
    sub='Things that come back')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('The', 'The sentence starts with a capital.') + ' red ball is ' +
    hl('bigger', 'Bigger compares two balls. Big has a short vowel, so double the g before er.') + ' than the blue ' +
    hl('one.', 'The sentence ends with a period.'),
    'that was the funnier movie of all',
    '<strong>T</strong>hat was the <strong>funniest</strong> movie of all<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 45. Find the sentence that begins <strong>&ldquo;Soup needs another mouth to taste it&hellip;&rdquo;</strong> Copy the whole sentence.</div></div>\n' +
    journal('Copy it. Cook says soup is better when you share it. Write a sentence about something that’s better when you share it, like <em>A joke needs another person to laugh at it.</em>') +
    sayit('Why does Cook offer soup to a mouse she used to hate?'),
    sub='Your best handwriting')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 &ldquo;From a Railway Carriage&rdquo; by Robert Louis Stevenson (1885), first stanza</div>\n'
        '<p style="font-size:18px;">Faster than fairies, faster than witches,<br>Bridges and houses, hedges and ditches;<br>And charging along like troops in a battle,<br>All through the meadows the horses and cattle:<br>All of the sights of the hill and the plain<br>Fly as thick as driving rain;<br>And ever again, in the wink of an eye,<br>Painted stations whistle by.</p>\n'
        '<p style="font-size:15px;color:#5A6888;">A <strong>railway carriage</strong> is a train car.</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the poem out loud two times. Read it fast, like a train.') + POEM +
    '<p>The poet says the train charges along <strong>like troops in a battle</strong>. The word <em>like</em> makes that a <strong>simile</strong>: it compares two things using <em>like</em> or <em>as</em>. Remember Dickinson’s poem? She said hope <em>is</em> the thing with feathers, with no <em>like</em>. That was a <strong>metaphor</strong>.</p>\n' +
    sayit('Find one more simile in the poem. What two things does it compare?'),
    sub='A simile says like. A metaphor does not.')

# ── Word Study (Day 4: Opti's reminder, then practice) ──
MROWS = [('mspot1', ['fatty', 'nonfat'], 'nonfat'), ('mspot2', ['nonsense', 'sensible'], 'nonsense'),
         ('mspot3', ['stopping', 'nonstop'], 'nonstop'), ('mspot4', ['nonliving', 'lively'], 'nonliving')]
p.set_body('🌱 Morphology: non-',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: pick the word that fits', 'Read the meaning. Tap the word that means the same thing.') +
    '<div class="spotter-game g3-chips" id="morphGame">\n' +
    '<p style="font-size:17px;margin:10px 0 2px;">with no fat in it</p>\n' + spot_rows(MROWS[:1]) +
    '<p style="font-size:17px;margin:10px 0 2px;">words that don’t make sense</p>\n' + spot_rows(MROWS[1:2]) +
    '<p style="font-size:17px;margin:10px 0 2px;">without stopping</p>\n' + spot_rows(MROWS[2:3]) +
    '<p style="font-size:17px;margin:10px 0 2px;">not alive</p>\n' + spot_rows(MROWS[3:]) + '</div>\n',
    newtitle='🌱 Morphology: Prefix non', sub='Pick the word that fits')

VOC = [('wafted', 'Floated gently through the air.'), ('anxiously', 'In a worried, nervous way.'),
       ('opportunity', 'A good chance to do something.'), ('indicator', 'A sign that shows something.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('wafted', '♨️', 'The smell of soup again <strong>wafted</strong> in Despereaux&rsquo;s direction. He put his nose up in the air.', VOC[0][1]) +
         flip_card('anxiously', '😬', '&ldquo;How is it?&rdquo; asked Cook <strong>anxiously</strong>. &ldquo;Wonderful,&rdquo; said Despereaux.', VOC[1][1]) +
         flip_card('opportunity', '🚪', '&ldquo;There will never be another <strong>opportunity</strong> for a mouse to escape from my kitchen unharmed.&rdquo;', VOC[2][1]) +
         flip_card('indicator', '🪧', '&ldquo;And if that ain&rsquo;t an <strong>indicator</strong> of what strange days these are,&rdquo; she said to herself, &ldquo;then I don&rsquo;t know what is.&rdquo;', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='CADB') +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Use two of this week’s words in sentences about Cook or Despereaux. Pick from <em>wafted</em>, <em>anxiously</em>, <em>opportunity</em> and <em>indicator</em>.', placeholder='Cook ...'),
    sub='Four words from Chapter 45')

GROWS = [('gspot1', ['more smaller', 'smaller'], 'smaller'), ('gspot2', ['bestest', 'best'], 'best'),
         ('gspot3', ['darkest', 'darker'], 'darkest'), ('gspot4', ['kinder', 'kindest'], 'kinder')]
p.set_body('✏️ Grammar: Adjectives and comparing',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: pick the right comparing word', 'Read the sentence. Count how many things are being compared. Tap the word that fits.') +
    '<div class="spotter-game g3-chips" id="grammarGame">\n' +
    '<p style="font-size:17px;margin:10px 0 2px;">Despereaux is ___ than his brothers.</p>\n' + spot_rows(GROWS[:1]) +
    '<p style="font-size:17px;margin:10px 0 2px;">Cook makes the ___ soup in the whole castle.</p>\n' + spot_rows(GROWS[1:2]) +
    '<p style="font-size:17px;margin:10px 0 2px;">The dungeon is the ___ place in the kingdom.</p>\n' + spot_rows(GROWS[2:3]) +
    '<p style="font-size:17px;margin:10px 0 2px;">Hovis is ___ than the Head Mouse.</p>\n' + spot_rows(GROWS[3:]) + '</div>\n' +
    journal('Write three sentences about three animals: one with a plain adjective, one with er, one with est. For example: <em>The cat is fast. The dog is faster. The horse is fastest.</em>'),
    newtitle='✏️ Grammar: Adjectives and comparing', sub='Pick the right one')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('c', 'Split between two consonants (ten · nis)'), ('o', 'Split after the vowel (pa · per)')],
                  [('c', 'tennis'), ('o', 'paper'), ('c', 'plastic'), ('o', 'pilot'), ('c', 'goblin'), ('o', 'open'), ('c', 'velvet'), ('o', 'zero')], total=8)
p.set_body('🔠 Spelling: Closed Syllables',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: where does it split?', 'Say each word and listen to the first vowel. Tap the word. Then tap the column where it belongs.') + ssort,
    newtitle='🔠 Spelling: Closed syllables', sub='Where does it split?')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read Cook’s words out loud. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s words (Chapter 45)</div><div class="task-sentence">&ldquo;The princess, not that you would know or care, is missing&hellip;&rdquo;</div></div>\n'
      + sayit('Who is Cook talking to? Why does she say he wouldn’t know or care?')
      + '<p>Cook interrupts herself, right in the middle: <em>not that you would know or care</em>. The two commas hold her extra thought. It sounds like how people really talk when they’re upset. You can hear that she’s sad and a little grumpy at the same time.</p>\n'
      + sayit('Say the sentence without the middle part. What feeling goes away?')
      + journal('Write something a character says that interrupts itself, with the extra part between two commas. For example: <em>“My homework, not that anyone asked, is finished.”</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 45', read_body(
    'Read the Pause and Think question first. Then read Chapter 45 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Cook laughs and asks if a mouse is going to save the princess.</strong> What does Despereaux tell her? Say it out loud.',
    'Chapter 45', 'Open your book to Chapter 45. Read the whole chapter. It ends when Cook closes the dungeon door behind Despereaux.',
    deco='🍲', book='The Tale of Despereaux') + rw,
    sub='Cook Opens the Door')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What soup does Cook give Despereaux? When did she make this same soup before?',
    'Cook says, “When times are terrible, soup is the answer.” What does she mean?', 'Cook means ...',
    'Cook once told Mig to get rid of the mouse. How has she changed by the end of Chapter 45? Use a detail from the book.', 'Before, Cook ... Now she ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 13 &middot; LITERARY RESPONSE',
    ww_head('revise your response and read it out loud', 3, RESPONSE) +
    H('Your draft', 'Here’s the paragraph you drafted last time. Don’t see it? That’s okay. Think of your theme and your best evidence.') + host('carry') +
    H('Clara revises her paragraph', 'Tap <b>Play</b>. Watch Clara make her evidence stronger. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: check Clara’s paragraph', 'Read each line. Tap <b>Yes</b> or <b>Not yet</b>.') + host('guess', 'ww') +
    H('Your turn: your revised response', 'Write your whole paragraph again with your changes. Add one exact detail from the book. Then read it out loud.') +
    box('journal-writing', 'My revised literary response', 'In The Tale of Despereaux, ...&#10;For example, ...&#10;This shows ...', 'dot-writing', 200, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 13 &middot; Literary Response', sub='Revise and read aloud')

p.save()
