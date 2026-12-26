#!/usr/bin/env python3
"""Refresh 1 · Lesson 16.4 (The Tale of Despereaux, final celebration: publish the comparison). Reads git HEAD, writes
~/g3w01/pristine.

Day 4: Word Study is Opti's reminder, then practice. Show What You Know is vocabulary.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 4 = lines 412-494, Ch. 16 = 1623-1776, Ch. 22 = 2247-2305,
Ch. 40 = 4064-4195, Ch. 49 = 5044-5182, Ch. 52 = 5332-5404):
  - DOL model and fix-it ("we have read about courage darkness light forgiveness…") were summaries; now original
    sentences with talking and a list.
  - Copywork printed 39 words of Chapter 51; now the student picks a favorite sentence from anywhere in the book and
    copies it with its chapter (a locating task, no book text printed).
  - Poetry: Sandburg's "Fog" again, with a sort of "five poems from this unit" that named poems from weeks this refresh
    replaced. Now a rhymed-or-free-verse sort of eight poems students met in weeks 9-16 (Stevenson "The Swing",
    Rossetti "Who Has Seen the Wind?", Hughes "Dreams", Longfellow "The Arrow and the Song"; Sandburg "Fog" and
    "Window", Pound "In a Station of the Metro", Lowell "Wind and Silver"), each with a reason.
  - Vocabulary repeated "scurried" and the week's cards; Day 4 reviews big words about light and hearts from the whole
    book: chiaroscuro, illumination (Ch. 16), mend (Ch. 22), perfidy (Ch. 40).
  - Read like a writer: the Chapter 52 "imagine this" banquet sentence (a list of characters, which ties to the comma
    review). The old RWM printed 23 words of Chapter 52 with 3 boxes.
  - Morphology and spelling dice were self-check only; lists emptied. Morphology is an er-or-est spotter and spelling a
    three-column sort. The grammar rows now have one comma mistake each, with reasons.
  - 7 questions + 2 pause and 3 RWM boxes became 1 say-it + 2 graded.
  - Header quote: "…it sounds like heaven. It smells like honey." (Ch. 4)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-16-4-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I published the final copy of my comparison.',
    'I wrote my Show What You Know with two of this week’s words.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will celebrate finishing <em>The Tale of Despereaux</em> and compare two more characters.',
    'Grammar:': 'I will find and fix a <em>comma</em> mistake in talking or in a list.',
    'Spelling:': 'I will sort words by <em>closed</em>, <em>open</em> and <em>silent e</em> syllables.'})
quote_strip(p, '&ldquo;&hellip;it sounds like heaven. It smells like honey.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 4')

for v in ('diceWords', 'spellDice'):
    m = re.search(r"var %s=\[.*?\]" % v, p.s, re.S)
    if m: p.rep(m.group(0), 'var %s=[]' % v)

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'You finished the whole book, and you compared Despereaux and Roscuro. Good readers can compare <strong>any two characters</strong>. Try it with two more.',
    [('Mig and the Pea:', 'In Chapter 49, Mig and the princess find out they both miss something. What is it?'),
     ('Gregory and Botticelli:', 'Both live in the dungeon. Gregory says stories are light. What does Botticelli think life is about?')],
    'Pick two characters. Write one way they’re alike and one way they’re different.'),
    sub='Compare any two characters')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Sam', 'Sam is a name, and it starts the sentence, so it has a capital.') + ' asked' +
    hl(', &ldquo;', 'A comma comes after asked, before the talking starts.') + 'Can I come ' +
    hl('too?&rdquo;', 'It’s a question, so the question mark goes inside the quotation marks.'),
    'the teacher said read write and draw',
    '<strong>T</strong>he teacher said<strong>, &ldquo;R</strong>ead<strong>,</strong> write<strong>,</strong> and draw<strong>.&rdquo;</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find your favorite sentence in the book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Flip through your whole book. Find <strong>the one sentence you like best</strong>, from any chapter. It can be funny, sad or beautiful. Copy it, and write the chapter number next to it.</div></div>\n' +
    journal('Copy your sentence and its chapter. Then write why you picked it, like <em>I picked it because it made me laugh.</em>') +
    sayit('Read your sentence out loud to someone. Did they guess which character said it, or which part of the book it’s from?'),
    sub='Your favorite sentence')

POEMS = [('r', 'The Swing'), ('f', 'Fog'), ('r', 'Who Has Seen the Wind?'), ('f', 'In a Station of the Metro'),
         ('r', 'Dreams'), ('f', 'Wind and Silver'), ('r', 'The Arrow and the Song'), ('f', 'Window')]
psort = sort_game('poemSort', None, 'poemSort-score', "gramSortPick(this,'poemSort')", "gramSortDrop(this,'%s','poemSort')",
                  [('r', 'Rhymed verse'), ('f', 'Free verse')], POEMS, total=8)
p.set_body('🪶 Poetry',
    do('Sort the poems you’ve met into rhymed verse and free verse. Then answer the question out loud.') +
    '<p>You’ve met a lot of poems in this book unit. Some <strong>rhyme</strong>: the ends of the lines sound alike. Some are <strong>free verse</strong>: no rhymes, no steady beat. Here’s a hint for each one: think about the last words of the lines.</p>\n' +
    '<p style="font-size:16px;color:#5A6888;">The Swing and Who Has Seen the Wind? are about play and wind. Dreams is the broken-winged bird. The Arrow and the Song is the arrow in the oak. Fog comes on little cat feet. In a Station of the Metro is faces like petals. Wind and Silver is the autumn moon over fish ponds. Window is night from a train.</p>\n' +
    psort +
    sayit('Which kind do you like better, rhymed or free verse? Why?'),
    sub='Rhymed or free verse?')

# ── Word Study (Day 4: Opti's reminder, then practice) ──
MROWS = [('mspot1', ['louder', 'loudest'], 'loudest'), ('mspot2', ['stronger', 'strongest'], 'stronger'),
         ('mspot3', ['smallest', 'smaller'], 'smallest'), ('mspot4', ['warmest', 'warmer'], 'warmer')]
p.set_body('🌱 Morphology: -est',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: er or est?', 'Read the meaning. Is it comparing two, or picking the most of all? Tap the word that fits.') +
    '<div class="spotter-game g3-chips" id="morphGame">\n' +
    '<p style="font-size:17px;margin:10px 0 2px;">the most loud of all</p>\n' + spot_rows(MROWS[:1]) +
    '<p style="font-size:17px;margin:10px 0 2px;">more strong than one other</p>\n' + spot_rows(MROWS[1:2]) +
    '<p style="font-size:17px;margin:10px 0 2px;">the most small of all</p>\n' + spot_rows(MROWS[2:3]) +
    '<p style="font-size:17px;margin:10px 0 2px;">more warm than one other</p>\n' + spot_rows(MROWS[3:]) + '</div>\n',
    newtitle='🌱 Morphology: Suffix est', sub='Er or est?')

VOC = [('chiaroscuro', 'Light and dark arranged together.'), ('illumination', 'Light, or lighting something up.'),
       ('mend', 'To fix something that is broken.'), ('perfidy', 'Being a false friend; breaking someone’s trust.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('chiaroscuro', '🌗', 'If you look in your dictionary, you will find that it means the arrangement of light and dark, darkness and light together. (Chapter 16, about the word <strong>chiaroscuro</strong>)', VOC[0][1]) +
         flip_card('illumination', '🕯️', 'From that moment forward, Roscuro showed an abnormal, inordinate interest in <strong>illumination</strong> of all sorts. (Chapter 16)', VOC[1][1]) +
         flip_card('mend', '🧵', 'There are those hearts, reader, that never <strong>mend</strong> again once they are broken. (Chapter 22)', VOC[2][1]) +
         flip_card('perfidy', '🐍', 'Isn&rsquo;t it ridiculous to think that a mouse could ever forgive anyone for such <strong>perfidy</strong>? (Chapter 40)', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words again', 'You met these words earlier in the book. Read each sentence. Say the word out loud. Then tap the card.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC') +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Use two of this week’s words in sentences that compare Despereaux and Roscuro. Pick from <em>chiaroscuro</em>, <em>illumination</em>, <em>mend</em> and <em>perfidy</em>.', placeholder='Despereaux ... but Roscuro ...'),
    sub='Big words about light and hearts')

GROWS = [('gspot1', ['“I', 'am', 'a', 'knight”', 'said', 'Despereaux.'], 'knight”'),
         ('gspot2', ['Roscuro', 'wanted', 'light,', 'soup,', 'and,', 'a', 'crown.'], 'and,'),
         ('gspot3', ['The', 'princess', 'said', '“Let’s', 'eat', 'soup.”'], 'said'),
         ('gspot4', ['Mig', 'liked', 'hats', 'crowns,', 'and', 'cake.'], 'hats')]
p.set_body('✏️ Grammar: Review: dialogue and commas',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the mistake', 'Each sentence has one comma mistake. A comma is missing, or one is where it doesn’t belong. Tap the word with the mistake.') +
    '<div class="spotter-game" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    journal('Write what you might say at a party for finishing the book, with talking and a list, like <em>“We need soup, bread, and candles,” I said.</em>'),
    newtitle='✏️ Grammar: Commas in talking and lists', sub='Find the mistake')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('c', 'Closed (nap)'), ('o', 'Open (ti)'), ('e', 'Silent e (home)')],
                  [('c', 'muffin'), ('o', 'bacon'), ('e', 'lifetime'), ('c', 'contest'), ('o', 'lady'), ('e', 'homesick'), ('c', 'signal'), ('o', 'spider'), ('e', 'safely')], total=9)
p.set_body('🔠 Spelling: Review syllable types: closed, open, silent-e',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: closed, open or silent e?', 'Say each word. Listen to the first syllable. Tap the word. Then tap the column where it belongs.') + ssort,
    newtitle='🔠 Spelling: Three kinds of syllables', sub='Sort by the first syllable')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s words. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s words (Chapter 52)</div><div class="task-sentence">&ldquo;Imagine an adoring king and a glowing princess, a serving girl with a crown on her head and a rat with a spoon on his, all gathered around a table in a banquet hall.&rdquo;</div></div>\n'
      + sayit('Who is the serving girl with a crown? Who is the rat with a spoon?')
      + '<p>The author lists the characters one after another, with commas, like guests arriving at a party. Each one gets just a few words, and every few words is a little picture: a crown, a spoon. Then she sets them all around one table, together.</p>\n'
      + sayit('If you could sit at that table, which character would you sit next to? Why?')
      + journal('Write your own “imagine” sentence: list three people you’d invite to a party, with a little picture for each, like <em>Imagine my grandma with her red hat, my dog with a bow, and my best friend with a cake.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Final Celebration', read_body(
    'Read the Pause and Think question first. Then pick your favorite chapter and read it out loud to someone.',
    '<strong>Before you read, stop and think.</strong> Of all the characters, who changed the most from the beginning of the book to the end? Say it out loud.',
    'Your favorite chapter', 'Pick the chapter you liked best in the whole book. Read it out loud to someone at home, or to yourself. Give each character a voice, the way you did in Reader’s Theater.',
    deco='🎉', book='The Tale of Despereaux') + rw,
    sub='Celebrate the Book')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Who is your favorite character in the whole book? Why?',
    'Mig and the princess both miss their mothers. How else are they alike? How are they different?', 'Mig and the princess both ... But Mig ... and the princess ...',
    'Which part of the book will you remember most? Why?', 'I will remember ... because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 16 &middot; COMPARE',
    ww_head('publish your comparison and celebrate your writing', 3, COMPARE) +
    H('Your writing in this book unit', 'Here’s some of what you wrote since week 10. Look how much you’ve done! Don’t see it? That’s okay. Get out your writing.') + host('carry') +
    H('Clara celebrates', 'Tap <b>Play</b>. Listen to Clara read her final comparison. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: tell Clara what you liked', 'Tap the part of Clara’s paragraph you liked best. Every answer is a good one.') + host('guess', 'ww') +
    H('Your turn: publish your comparison', 'Write your final copy with a title. Use every fix from last time. Then read it out loud to someone.') +
    box('journal-writing', 'My final comparison', 'Title: ...&#10;Despereaux and Roscuro are alike in some ways. Both ...&#10;But they are different. Despereaux ..., but Roscuro ...&#10;So ...', 'dot-writing', 220, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 16 &middot; Compare', sub='Publish and celebrate')

p.save()
