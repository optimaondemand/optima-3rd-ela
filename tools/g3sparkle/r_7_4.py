#!/usr/bin/env python3
"""Refresh 1 · Lesson 7.4 (Nonfiction: What Is a Travel Guide?; publish the travel guide). Reads git HEAD, writes
~/g3w01/pristine.

Day 4: Word Study is Opti's reminder, then practice. Show What You Know is vocabulary.

Accuracy pass: article facts kept (three parts, headings, vivid details), plain words.
  - Morphology and spelling dice were self-check only; grammar rows (gramSpotFix) had no reasons. Now a morphology
    match, a spelling sort and find-the-mistake rows, each with a reason for every wrong tap.
  - Question 3 ("Compare your travel guide…") was the Writer's Workshop job; the questions now ask about the article.
  - Reading had 4 extra graded boxes; the vocabulary section had a 6th box."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-7-4-nonfiction-travel-publish.html'
p = Page(F)
TRAVEL = (['Plan Your Guide', 'Draft Section 1', 'Draft Sections 2 and 3', 'Publish'], 'Your travel guide, step by step')

common6(p, [
    'I answered both questions in full sentences.',
    'I put my whole travel guide together, with a title and three headings.',
    'I wrote my Show What You Know about this week’s words.',
    'I copied my work and pasted it in Canvas.'], {
    'Reading:': 'I will explain the three parts of a travel guide and how headings help a reader.',
    'Grammar:': 'I will explain where commas go in dates and places.',
    'Spelling:': 'I will sort words by whether the last letter doubled.'})

# ── Warm-Up ──
p.set_body('✏️ Daily Oral Language', dol_body(
    'The new museum opens in ' + hl('Tulsa,', 'Tulsa is a city. A comma goes between a city and its state.') + ' ' +
    hl('Oklahoma,', 'Oklahoma is the state. In the middle of a sentence, a comma goes after the state too.') + ' on ' +
    hl('August 1.', 'August is a month, so it gets a capital. There’s no year here, so no comma is needed after the day.'),
    'our class trip to raleigh north carolina is on october 9 2027',
    '<strong>O</strong>ur class trip to <strong>R</strong>aleigh<strong>,</strong> <strong>N</strong>orth <strong>C</strong>arolina<strong>,</strong> is on <strong>O</strong>ctober 9<strong>,</strong> 2027<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

i, k = p.activity('🪶 Poetry')
p.s = p.s[:i] + p.s[i:k].replace('<div class="activity-body">', '<div class="activity-body">\n' + do('Read the poem out loud two times. The second time, read it like you’re inviting a friend to come along.'), 1) + p.s[k:]

# ── Word Study (Day 4: Opti's reminder, then practice) ──
p.set_body('🌱 Morphology: -ful',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its base word', 'Tap a word that ends with ful. Then tap the base word hiding inside it.') +
    match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick', [('graceful', 'grace'), ('skillful', 'skill'), ('truthful', 'truth'), ('forgetful', 'forget')], order='DACB'),
    newtitle='🌱 Morphology: The ending ful', sub='Find the base word before ful')

VOC = [('vivid', 'Clear and bright, so you can picture it.'), ('organize', 'To put things in order so they’re easy to find.'),
       ('located', 'Where something is.'), ('explore', 'To look around a new place to learn about it.')]
p.set_body('🔤 Vocabulary: This Week&rsquo;s Words',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means. You’ll see these words in today’s article.') +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='CDBA') +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Pick two words from this week: heading, caption, glossary, diagram, telegraph, invention, scroll, instant, region, climate, canyon, desert, vivid, organize, located or explore. Use each one in a sentence.',
         placeholder='The ... in my book ... My ...'),
    newtitle='🔤 Vocabulary', sub='Four travel guide words')

GR = [('gram1', ['We', 'went', 'to', 'Boise,', 'Idaho,', 'on', 'June', '6', '2026.'], '6', 'One comma is missing. Tap the word it should go after.'),
      ('gram2', ['My', 'uncle', 'lives', 'in', 'Lincoln', 'Nebraska.'], 'Lincoln', 'One comma is missing. Tap the word it should go after.'),
      ('gram3', ['The', 'fair', 'starts', 'on', 'September', '3', '2027.'], '3', 'One comma is missing. Tap the word it should go after.')]
p.set_body('✏️ Grammar: Commas in dates and places',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> A comma goes after the city, before the state. In a date, a comma goes after the day, before the year.</p></div>\n' +
    H('Your turn: find the missing comma', 'Each sentence is missing one comma. Tap the word the comma should go after.') +
    '<div class="spotter-game" id="grammarGame">\n' + ''.join(spot_rows([(r, ws, a)], label=lab) for r, ws, a, lab in GR) + '</div>\n' +
    journal('Write the city and state for the place in your travel guide, with the comma.'),
    newtitle='✏️ Grammar: Commas in dates and places', sub='Find the missing comma')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
    [('double', 'Double the last letter'), ('just', 'Just add the ending')],
    [('just', 'camped'), ('double', 'nodded'), ('just', 'fixing'), ('double', 'grinning'), ('double', 'spotted'), ('just', 'sorted'),
     ('just', 'reading'), ('double', 'slimmer')])
p.set_body('🔠 Spelling: Doubling final consonants in short-vowel words',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: sort the words', 'Find each word’s base word. Tap the word. Then tap what happened to the base word.') + ssort,
    newtitle='🔠 Spelling: Double the last letter', sub='Short vowel + one consonant? Double it')

p.s, n = re.subn(r'var (diceWords|spellDice)=\[.*?\];', r'var \1=[];', p.s, count=2, flags=re.S)   # the old dice games are gone; their word lists empty out (the same script still holds morphMatchClick)
print('removed dice scripts:', n)

# The old page called morphMatchClick but never defined it (its match game threw an error). Borrow 7.2's.
mm = re.search(r'function morphMatchClick\(item\)\{.*?\n', head_file('lesson-7-2-nonfiction-communication.html')).group(0)
assert 'function morphMatchClick' not in p.s
j = p.s.rfind('</body>')   # the last one: downloadJournal's string holds an earlier </body>
p.s = p.s[:j] + '<script>\n' + mm + '</script>\n' + p.s[j:]

# ── Reading ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Some articles explain what makes a good one of something. Good readers find the <strong>central idea</strong>, then list the <strong>parts</strong> the author names.',
    [('Central idea clue:', 'Ask: what is the whole article about?'),
     ('Parts clue:', 'Find the words First, Second and Third. What part does each one name?')],
    'Write the three parts of a good travel guide.'),
    sub='Find the parts')

art = article('What Is a Travel Guide?', '🧳', [
    'A travel guide is a special kind of informational writing. It helps people decide where to go and what to do when they get there.',
    'A good travel guide has three parts. <strong>First</strong>, it tells about the place: where it is located, what the weather is like and what it’s known for. '
    '<strong>Second</strong>, it tells what to do and see: the best activities and the most interesting spots. <strong>Third</strong>, it gives helpful tips, like how to get there, when to visit or what to bring.',
    'Travel guides use <strong>headings</strong> to organize the information, so readers can find what they need fast. They also use <strong>vivid details</strong> to paint a picture of the place.',
    'When a travel guide is well written, you can almost feel like you are already there.'])
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the question out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📰 The author’s sentence</div><div class="task-sentence">When a travel guide is well written, you can almost feel like you are already there.</div></div>\n'
      + '<p>The author could have said travel guides are interesting. Instead, the author tells <strong>what it feels like</strong> to read a good one. That makes you want to read one. A good last sentence can do that for your guide too.</p>\n'
      + sayit('What does a good travel guide make you feel?')
      + journal('Write a last sentence for your travel guide. Don’t say your place is nice. Tell what a visitor will feel, hear or smell. For example: <em>At Lakeside Park, you can almost hear the ducks quacking.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📰 Read: What Is a Travel Guide?',
    do('Read the Pause and Think question first. Then read the article. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Stop after the three parts.</strong> Name all three parts of a good travel guide. Does your guide have all three? Say it out loud.</p></div>\n</div></div>\n' + art + rw,
    sub='A true article about travel guides')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the article.',
    'What does a travel guide help people do?',
    'What three parts does a good travel guide have?', 'First, a travel guide ... Second, ... Third, ...',
    'How do headings help a reader use a travel guide?', 'Headings help a reader ...'),
    newtitle='📖 Article Thinking', sub='Answer in full sentences. Use details from the article.')

p.set_body('Writer&rsquo;s Workshop: Week 7 &middot; Travel Guide',
    ww_head('put your travel guide together and publish it', 3, TRAVEL) +
    H('Your guide so far', 'Here are the sections you wrote. Don’t see them? That’s okay. Get out your travel guide.') + host('carry') +
    H('Clara puts it together', 'Tap <b>Play</b>. Watch Clara add a title, check her headings and end with a sentence that pulls the reader in. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: pick the best title', 'Read all three. Then tap the best title for a travel guide.') + host('guess', 'ww') +
    H('Your turn: publish your guide', 'Type your whole travel guide: a title, then each section under its heading. End with a sentence that makes your reader feel like they’re there.') +
    box('journal-writing', 'My travel guide', 'A Visitor’s Guide to ...&#10;&#10;About the Place&#10;...&#10;&#10;Things to Do&#10;...&#10;&#10;Helpful Tips&#10;...', 'dot-writing', 300, True) +
    H('Check your work', 'Tap each line that is true for your travel guide.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 7 &middot; Travel Guide', sub='Publish')

p.save()
