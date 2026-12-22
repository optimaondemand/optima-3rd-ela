#!/usr/bin/env python3
"""Refresh 1 · Lesson 8.4 (The Tale of Despereaux, Chapters 1-7 review; no new chapter). Reads git HEAD, writes
~/g3w01/pristine.

Day 4: Word Study is Opti's reminder, then practice. Show What You Know is vocabulary.

Accuracy and copyright pass (despereaux_ocr.txt, Chapters 1-7 = lines 128-752):
  - The "passage to read aloud with feeling" printed 49 words of Chapter 4 (lines 424-431) as "inspired by"; now a
    locating phrase that points to the student's book.
  - Grammar rows: "Despereaux had two brother" claims he has exactly two brothers (the book never counts them), and
    the other rows were close to book sentences. Now four original sentences, one wrong noun each, with reasons.
  - The morphology and spelling dice were self-check only (no reasons) and their lists used this week's game words.
    The lists are emptied; morphology is now a fill-in and spelling a sort, both with reasons. checkMorphFill isn't
    defined on this page, so it's copied from the 8.3 page at HEAD.
  - Vocabulary repeated Day 1's cards (from Chapters 3 and 7); Day 4 reviews the Chapter 5-7 words with a Quick Match
    and the Show What You Know.
  - Reading Q2 asked how the author "uses light as a symbol" and Q6-Q7 were a second writing task; now two
    questions about how the author introduced Despereaux and what's coming.
  - Read like a writer: Antoinette's naming line is kept as a 10-word quote ("for all the sadness, for the many
    despairs in this place", lines 154-155).
  - Header quote "Stories are light…" is from a later chapter; now Despereaux's own words about the music (Ch. 4)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-8-4-despereaux.html'
p = Page(F)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote my character card: who, what’s unusual, how others react and what they love most.',
    'I wrote my Show What You Know with two of this week’s words.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will look back at Chapters 1 to 7 and explain how the author introduced Despereaux.',
    'Grammar:': 'I will find the noun with the wrong ending and tell how to fix it.',
    'Spelling:': 'I will sort words by whether they <em>dropped</em> or <em>kept</em> the silent e.'})
quote_swap(p, 'It sounds like heaven. It smells like honey.')
p.rep('Chapter 15 (coming later in Book the First)', 'Chapter 4')

# the page's dice games (self-check only) go; their scripts stay in the page, with empty lists
p.rep(re.search(r"var diceWords=\[.*?\];?", p.s).group(0).rstrip(';'), 'var diceWords=[]')
p.rep(re.search(r"var spellDice=\[.*?\];?", p.s).group(0).rstrip(';'), 'var spellDice=[]')

# checkMorphFill (the fill-in below) lives on 8.1/8.3 but not here
h3 = head_file('lesson-8-3-despereaux.html')
i = h3.index('function checkMorphFill(btn){')
depth, j = 0, h3.index('{', i)
for k in range(j, len(h3)):
    if h3[k] == '{': depth += 1
    elif h3[k] == '}':
        depth -= 1
        if depth == 0: break
CMF = h3[i:k + 1]
assert 'function checkMorphFill' not in p.s
e = p.s.rfind('</body>')
p.s = p.s[:e] + '<script>\n' + CMF + '\n</script>\n' + p.s[e:]

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers look back. Today there’s no new chapter. Put together everything the author has told you about Despereaux in Chapters 1 to 7.',
    [('Then clue:', 'What did you know about Despereaux after Chapter 1?'),
     ('Now clue:', 'What do you know about him now, after Chapter 7?')],
    'Write one thing you know about Despereaux now that you didn’t know after Chapter 1.'),
    sub='Look back at how the author introduced Despereaux')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Two', 'A sentence starts with a capital letter.') + ' ' +
    hl('geese', 'More than one goose is geese. Goose changes its middle instead of adding s.') + ' and four ' +
    hl('ducks', 'Duck just adds s.') + ' swam across the ' +
    hl('pond.', 'The sentence ends with a period.'),
    'the childs in tampa fed the geeses at the park',
    '<strong>T</strong>he <strong>children</strong> in <strong>T</strong>ampa fed the <strong>geese</strong> at the park<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Poetry',
    do('Find the passage in your book. Read it out loud two times. The second time, let your voice show how much Despereaux loves the music.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 4. Start at <strong>&ldquo;The sound was music.&rdquo;</strong> Read to <strong>&ldquo;&hellip;It smells like honey.&rdquo;</strong> That’s where Despereaux finds out where the sweet sound comes from.</div></div>\n' +
    sayit('Despereaux says the music smells like honey. Can music really smell? What is he telling you about how he feels?'),
    sub='A passage to read aloud with feeling')

# ── Word Study (Day 4: Opti's reminder, then practice) ──
mfill = fill_game([('fill1', 'without a name', 'nameless'), ('fill2', 'without a care', 'careless'),
                   ('fill3', 'without shoes', 'shoeless'), ('fill4', 'without words', 'wordless')])
p.set_body('🌱 Morphology: -less',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: build the word', 'Read what it means. Type the word that ends in <b>less</b>. Then tap <b>Check My Answers</b>.') + mfill,
    newtitle='🌱 Morphology: The suffix less', sub='Build the less word')

VOC = [('adoringly', 'In a way that shows great love.'), ('council', 'A group of people (or mice!) who meet to make decisions.'),
       ('velvet', 'A very soft, smooth cloth.'), ('honor', 'To show someone great respect.')]
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='CDBA') +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Use two of this week’s words in sentences about Despereaux. Pick from <em>adoringly</em>, <em>council</em>, <em>velvet</em> and <em>honor</em>.', placeholder='Despereaux ...'),
    sub='Words from Chapters 5, 6 and 7')

GROWS = [('gspot1', ['Our', 'cat', 'chased', 'three', 'mouses.'], 'mouses.'), ('gspot2', ['I', 'lost', 'two', 'tooths', 'this', 'year.'], 'tooths'),
         ('gspot3', ['Mom', 'washed', 'the', 'dirty', 'dishs.'], 'dishs.'), ('gspot4', ['The', 'babys', 'napped', 'in', 'the', 'shade.'], 'babys')]
p.set_body('✏️ Grammar: Singular and plural nouns',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the wrong ending', 'Each sentence has one plural noun spelled wrong. Tap it.') +
    '<div class="spotter-game" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    journal('Write the four nouns the right way.'),
    newtitle='✏️ Grammar: One or more than one', sub='Find the wrong ending')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('d', 'Dropped the e'), ('k', 'Kept the e')],
                  [('k', 'bravely'), ('d', 'sliding'), ('d', 'shaped'), ('k', 'amusement'), ('d', 'latest'), ('k', 'safety'), ('k', 'lately'), ('d', 'framed')])
p.set_body('🔠 Spelling: Dropping final e before vowel suffix',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: sort the words', 'Find the base word in each one. Tap the word. Then tap <b>Dropped the e</b> or <b>Kept the e</b>.') + ssort,
    newtitle='🔠 Spelling: Drop the silent e', sub='Dropped or kept?')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s words. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s words (Chapter 1)</div><div class="task-sentence">&ldquo;&hellip;for all the sadness, for the many despairs in this place.&rdquo;</div></div>\n'
      + sayit('Despereaux’s mother says this when she names him. Why does she pick that name?')
      + '<p>She gives her reason two times, in two ways. Saying it twice makes it sound like a sad little song. It also tells you the castle is a sad place, even before you know why.</p>\n'
      + sayit('Why do you think the author starts the story with a sad name?')
      + journal('Name a pet or a toy after a feeling. Give your reason two times, two ways. For example: I will name this kitten Sunny, for all the joy, for the many smiles in our house.'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 1–7 Review', read_body(
    'Read the Pause and Think question first. There’s no new chapter today. Look back through Chapters 1 to 7 to find your answer.',
    '<strong>Look back at Chapter 1, where Despereaux gets his name.</strong> Find the part where his mother names him. Why does she pick that name? Say it out loud.',
    'Chapters 1 to 7: look back', 'There’s no new chapter today. Keep your book open so you can look back at Chapters 1 to 7.',
    deco='🔍', book='The Tale of Despereaux') + rw,
    sub='Book the First So Far')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Tell what has happened in Chapters 1 to 7, in order, in three sentences.',
    'Name two details the author uses to show Despereaux is different. What does each one tell you about him?', 'One detail is ... It tells me ... Another detail is ...',
    'Lester beats the drum to call the Mouse Council. What do you think the Council will decide? Why?', 'I think the Council will ... because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 8 &middot; SEED IDEAS (final)',
    ww_head('put your character card together', 0, FICTION) +
    H('Your character so far', 'Here’s everything you wrote about your character this week. Don’t see it? That’s okay. Think about who your character is.') + host('carry') +
    H('Clara puts her card together', 'Tap <b>Play</b>. Watch Clara add the last piece. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: check Clara’s card', 'Read each line. Tap <b>Yes</b> or <b>Not yet</b>.') + host('guess', 'ww') +
    H('Your turn: your character card', 'Write 4 sentences: who your character is, what makes them unusual, how others treat them, and what they love most.') +
    box('journal-writing', 'My character card', 'My character is ...&#10;What makes them unusual is ...&#10;Other characters ...&#10;More than anything, ...', 'dot-writing', 160, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 8 &middot; Seed Ideas', sub='Your character card')

p.save()
