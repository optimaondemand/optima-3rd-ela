#!/usr/bin/env python3
"""Refresh 1 · Lesson 9.4 (The Tale of Despereaux, Chapters 14-15, end of Book the First). Reads git HEAD, writes
~/g3w01/pristine.

Day 4: Word Study is Opti's reminder, then practice. Show What You Know is vocabulary.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 14 = lines 1393-1449, Ch. 15 = 1453-1585):
  - Copywork printed 26 words of Chapter 14 (lines 1435-1438); now a locating phrase.
  - Poetry repeated Day 2's poem. The scope's Day 4 line is "the poet decides where the line ends", so it's now Carl
    Sandburg, "Fog" (Chicago Poems, 1916, public domain), a poem whose line breaks do the work.
  - Gregory's description of what the rats do (lines 1498-1509) is not quoted or retold.
  - The morphology and spelling dice were self-check only; lists emptied. Morphology is now a fill-in and spelling a
    sort, both with reasons. checkMorphFill isn't on this page, so it's copied from 9.3 at HEAD.
  - Vocabulary repeated the week's cards; Day 4 reviews the Chapter 12-13 words with a Quick Match and the Show What
    You Know.
  - Read like a writer: Gregory's "Stories are light…" (Ch. 15, 11 words), the line the old header borrowed for every
    day of the week; it belongs to this day.
  - Header quote: "I will be brave for the Princess Pea." (Ch. 14, shortened from the old header)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-9-4-despereaux.html'
p = Page(F)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote my story plan: beginning, middle and end.',
    'I wrote my Show What You Know with two of this week’s words.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 14 and 15 of <em>The Tale of Despereaux</em> and tell what Gregory and Despereaux each want from their deal.',
    'Grammar:': 'I will find the noun that needs an apostrophe to show who owns something.',
    'Spelling:': 'I will sort words by whether the <em>y changed to i</em> or stayed.'})
quote_strip(p, '&ldquo;I will be brave for the Princess Pea.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 14')

p.rep(re.search(r"var diceWords=\[.*?\];?", p.s).group(0).rstrip(';'), 'var diceWords=[]')
p.rep(re.search(r"var spellDice=\[.*?\];?", p.s).group(0).rstrip(';'), 'var spellDice=[]')
h3 = head_file('lesson-9-3-despereaux.html')
i = h3.index('function checkMorphFill(btn){')
depth, j = 0, h3.index('{', i)
for k in range(j, len(h3)):
    if h3[k] == '{': depth += 1
    elif h3[k] == '}':
        depth -= 1
        if depth == 0: break
assert 'function checkMorphFill' not in p.s
e = p.s.rfind('</body>')
p.s = p.s[:e] + '<script>\n' + h3[i:k + 1] + '\n</script>\n' + p.s[e:]

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers ask what a new character wants. Today you meet Gregory the jailer. He and Despereaux make a deal, and each one wants something from it.',
    [('Gregory clue:', 'What does Gregory want from Despereaux?'),
     ('Despereaux clue:', 'What does Despereaux want now, in the dark?')],
    'Write what Gregory wants and what Despereaux wants. How does their deal give each one what he wants?'),
    sub='What does a new character want?')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Mia’s', 'Mia is a name, so it starts with a capital. The ’s shows the puppy belongs to Mia.') + ' puppy chased the mail ' +
    hl('carrier’s', 'The ’s shows the truck belongs to the mail carrier.') + ' ' +
    hl('truck.', 'The sentence ends with a period.'),
    'the kings castle had a tall tower',
    '<strong>T</strong>he king<strong>’s</strong> castle had a tall tower<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 14. Find the sentence that starts <strong>&ldquo;He said these words because&hellip;&rdquo;</strong></div></div>\n' +
    journal('Copy the whole sentence. The word <em>because</em> tells why. Write your own sentence with <em>because</em> that tells why you do something.') +
    sayit('What words does Despereaux say to the dark? Why do they help him?'),
    sub='Your best handwriting')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 &ldquo;Fog&rdquo; by Carl Sandburg (1916)</div>\n'
        '<p style="font-size:18px;">The fog comes<br>on little cat feet.</p>\n'
        '<p style="font-size:18px;">It sits looking<br>over harbor and city<br>on silent haunches<br>and then moves on.</p>\n'
        '<p style="font-size:15px;color:#5A6888;"><strong>Haunches</strong> are the back legs an animal sits on. A <strong>harbor</strong> is where boats stay close to shore.</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the poem out loud two times. The second time, take a tiny pause at the end of every line.') + POEM +
    '<p>This is free verse too. There’s no rhyme to tell the poet where to stop, so he <strong>decides</strong> where each line ends. The short lines make you read slowly, the way fog moves.</p>\n' +
    sayit('The poet says the fog comes “on little cat feet.” How does a cat walk? What does that tell you about fog?'),
    sub='Free verse: the poet decides where the line ends')

# ── Word Study (Day 4: Opti's reminder, then practice) ──
mfill = fill_game([('fill1', 'to not approve', 'disapprove'), ('fill2', 'to not believe', 'disbelieve'),
                   ('fill3', 'to get off a horse (not mount)', 'dismount'), ('fill4', 'not satisfied', 'dissatisfied')])
p.set_body('🌱 Morphology: dis-',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: build the word', 'Read what it means. Type the word that starts with <b>dis</b>. Then tap <b>Check My Answers</b>.') + mfill,
    newtitle='🌱 Morphology: The prefix dis', sub='Build the dis word')

VOC = [('farewell', 'Goodbye, often for a long time.'), ('unbearable', 'Too hard or sad to stand.'),
       ('perfidy', 'Turning against someone who trusted you.'), ('trembling', 'Shaking because you are scared or cold.')]
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='CADB') +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Use two of this week’s words in sentences about Despereaux. Pick from <em>farewell</em>, <em>unbearable</em>, <em>perfidy</em> and <em>trembling</em>.', placeholder='Despereaux ...'),
    sub='Words from Chapters 12 and 13')

GROWS = [('gspot1', ['Gregorys', 'rope', 'helps', 'him', 'find', 'his', 'way.'], 'Gregorys'),
         ('gspot2', ['The', 'jailers', 'hand', 'was', 'rough', 'and', 'warm.'], 'jailers'),
         ('gspot3', ['My', 'brother', 'fixed', 'Dads', 'old', 'radio.'], 'Dads'),
         ('gspot4', ['The', 'kings', 'crown', 'was', 'made', 'of', 'gold.'], 'kings')]
p.set_body('✏️ Grammar: Possessive nouns',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the missing apostrophe', 'One word in each sentence should show who owns something, but its apostrophe is missing. Tap it.') +
    '<div class="spotter-game" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    journal('Write the four sentences the right way, with the apostrophes.'),
    newtitle='✏️ Grammar: Who owns it?', sub='Find the missing apostrophe')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('i', 'y changed to i'), ('y', 'y stayed')],
                  [('y', 'obeyed'), ('i', 'replied'), ('i', 'angrily'), ('y', 'annoyed'), ('i', 'prettiest'), ('y', 'trying'), ('y', 'buying'), ('i', 'dried')])
p.set_body('🔠 Spelling: y to i before suffix',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: sort the words', 'Find the base word in each one. Tap the word. Then tap <b>y changed to i</b> or <b>y stayed</b>.') + ssort,
    newtitle='🔠 Spelling: Change y to i', sub='Changed or stayed?')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read Gregory’s words. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s words (Chapter 15)</div><div class="task-sentence">&ldquo;Stories are light. Light is precious in a world so dark.&rdquo;</div></div>\n'
      + sayit('Gregory lives in the dark dungeon. Why would he want a mouse to tell him a story?')
      + '<p>A story isn’t really light. But Gregory says it is. He means a story makes a dark place feel brighter, the way a candle does. Look how the second sentence starts with the last word of the first one: <em>light. Light</em>. That links the two ideas together.</p>\n'
      + sayit('Think of a time a story made you feel better. What was it?')
      + journal('Finish this sentence in your own way: <em>Stories are ___.</em> Then write one more sentence that starts with your last word, like Gregory does.'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 14&ndash;15', read_body(
    'Read the Pause and Think question first. Then read Chapters 14 and 15 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop at the end of Chapter 14, when a loud voice speaks in the dark.</strong> Who does Despereaux think it is? What happens to him? Say it out loud.',
    'Chapters 14 and 15', 'Open your book to Chapter 14. Read Chapters 14 and 15. Chapter 15 is the end of Book the First.',
    deco='🕯️', book='The Tale of Despereaux') + rw,
    sub='Gregory and Stories')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What does Despereaux do to try to be brave in the dark?',
    'Who is Gregory? What deal do he and Despereaux make?', 'Gregory is ... They make a deal: ...',
    'You finished Book the First! How is Despereaux different now from the day he was born? Give two examples.', 'When he was born, Despereaux ... Now he ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 9 &middot; DEVELOP',
    ww_head('put your whole story plan together', 1, FICTION) +
    H('Your story so far', 'Here’s everything you planned this week. Don’t see it? That’s okay. Think about your character’s problem and the moment everything goes wrong.') + host('carry') +
    H('Clara finishes her plan', 'Tap <b>Play</b>. Watch Clara decide how her story ends. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: check Clara’s plan', 'Read each line. Tap <b>Yes</b> or <b>Not yet</b>.') + host('guess', 'ww') +
    H('Your turn: your story plan', 'Write one or two sentences for each part: the beginning, the middle and the end.') +
    box('journal-writing', 'My story plan', 'Beginning: ...&#10;Middle: ...&#10;End: ...', 'dot-writing', 170, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 9 &middot; Develop', sub='Your story plan')

p.save()
