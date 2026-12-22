#!/usr/bin/env python3
"""Refresh 1 · Lesson 11.4 (The Tale of Despereaux, Chapter 30). Reads git HEAD, writes ~/g3w01/pristine.

Day 4: Word Study is Opti's reminder, then practice. Show What You Know is vocabulary.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 30 = lines 2994-3136):
  - Copywork printed a book passage; now a locating phrase ("Will there be consequences? You bet.").
  - Poetry repeated Day 2's poem. The scope's Day 4 line is "why a poet chooses rhyme", so it's now Robert Louis
    Stevenson, "Rain" (A Child's Garden of Verses, 1885, public domain), a four-line rhymed poem.
  - The book's remarks about Mig's size and being "slow-witted" aren't repeated; the lesson sticks to the jobs she fails
    and why.
  - Morphology and spelling dice were self-check only; lists emptied. Morphology is a build-the-word fill-in with the y
    to i rule (checkMorphFill isn't on this page, so it's copied from 11.3 at HEAD); spelling is a sort with reasons.
  - Vocabulary repeated the week's four cards; Day 4 has Chapter 30 words: seamstress, reputation, depths and bungle,
    with flip cards, a Quick Match and the Show What You Know.
  - Read like a writer keeps the book's sentence, shortened to "…as if the castle itself were weeping and moaning."
    (Ch. 30, 10 words); the 3 RWM boxes become say-it and journal lines.
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "What kind of a story would this be without Mig?" (Ch. 30)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-11-4-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I read my whole revised story out loud and checked every cause.',
    'I wrote my Show What You Know with two of this week’s words.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapter 30 of <em>The Tale of Despereaux</em> and tell what each of Mig’s mistakes causes.',
    'Grammar:': 'I will find the verb that doesn’t agree with its subject, and fix it.',
    'Spelling:': 'I will sort words: <em>possessive</em> or <em>plural</em>.'})
quote_strip(p, '&ldquo;What kind of a story would this be without Mig?&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 30')

p.rep(re.search(r"var diceWords=\[.*?\];?", p.s, re.S).group(0).rstrip(';'), 'var diceWords=[]')
p.rep(re.search(r"var spellDice=\[.*?\];?", p.s, re.S).group(0).rstrip(';'), 'var spellDice=[]')
h3 = head_file('lesson-11-3-despereaux.html')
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
    'Good readers notice that every mistake can <strong>cause</strong> something. At the castle, Mig tries job after job. Each mistake leads to the next job, and the last one leads somewhere surprising.',
    [('Cause clue:', 'What goes wrong in Cook’s kitchen?'),
     ('Effect clue:', 'Where does Cook send Mig because of it?')],
    'Pick one job Mig tries. Write what she does wrong, and what happens because of it.'),
    sub='Every action has a consequence')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Grandma', 'A sentence starts with a capital letter.') + ' ' +
    hl('bakes', 'Grandma is one, so the verb gets an s: bakes.') + ' bread, and the ' +
    hl('twins eat', 'Twins is more than one, so the verb has no s: eat.') + ' it ' +
    hl('warm.', 'The sentence ends with a period.'),
    'the cook stir the soup and the kids sets the table',
    '<strong>T</strong>he cook <strong>stirs</strong> the soup<strong>,</strong> and the kids <strong>set</strong> the table<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 30. Find the question <strong>&ldquo;Will there be consequences?&rdquo;</strong> Copy it and the short answer after it.</div></div>\n' +
    journal('Copy both. The author asks a question and answers it in two words. Write your own short question and quick answer about something in your story.') +
    sayit('What consequences do you think the author means?'),
    sub='Your best handwriting')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 &ldquo;Rain&rdquo; by Robert Louis Stevenson (1885)</div>\n'
        '<p style="font-size:18px;">The rain is raining all around,<br>It falls on field and tree,<br>It rains on the umbrellas here,<br>And on the ships at sea.</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the poem out loud two times. Tap your foot to the beat.') + POEM +
    '<p><strong>Tree</strong> and <strong>sea</strong> rhyme. The rhyme and the steady beat make the poem sound like rain pattering, over and over, everywhere at once. That’s why a poet might choose rhyme: it makes a poem easy to say, easy to remember, and fun to hear.</p>\n' +
    sayit('Which two words rhyme? Why do you think rhyme fits a poem about rain?'),
    sub='Why a poet chooses rhyme')

# ── Word Study (Day 4: Opti's reminder, then practice) ──
mfill = fill_game([('fill1', 'the state of being happy (y → i)', 'happiness'), ('fill2', 'the state of being lazy (y → i)', 'laziness'),
                   ('fill3', 'the state of being empty (y → i)', 'emptiness'), ('fill4', 'the state of being lonely (y → i)', 'loneliness')])
p.set_body('🌱 Morphology: -ness',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: build the word', 'Read what it means. Change the y to i, then add <b>ness</b>. Type the word. Then tap <b>Check My Answers</b>.') + mfill,
    newtitle='🌱 Morphology: The suffix ness', sub='Build the ness word')

VOC = [('seamstress', 'A woman whose job is to sew clothes.'), ('reputation', 'What people think and say about someone.'),
       ('depths', 'The deepest parts of something.'), ('bungle', 'To do something badly; to mess it up.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('seamstress', '🪡', '&hellip;a <strong>seamstress</strong> (she sewed the cloak of the riding master to her own frock and ruined both)&hellip;', VOC[0][1]) +
         flip_card('reputation', '👩‍🍳', '&hellip;Cook had a <strong>reputation</strong> for dealing effectively with difficult help.', VOC[1][1]) +
         flip_card('depths', '🕳️', '&hellip;a foul odor rose out of its dark <strong>depths</strong>&hellip;', VOC[2][1]) +
         flip_card('bungle', '🙈', '&ldquo;Seems simple, don&rsquo;t it? But I&rsquo;m sure you&rsquo;ll find a way to <strong>bungle</strong> it.&rdquo;', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='CADB') +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Use two of this week’s words in sentences about Mig. Pick from <em>seamstress</em>, <em>reputation</em>, <em>depths</em> and <em>bungle</em>.', placeholder='Mig ...'),
    sub='Words from Chapter 30')

GROWS = [('gspot1', ['Mig', 'try', 'on', 'a', 'duchess’s', 'gown.'], 'try'),
         ('gspot2', ['The', 'walls', 'shines', 'with', 'gold.'], 'shines'),
         ('gspot3', ['Cook', 'send', 'Mig', 'to', 'the', 'dungeon.'], 'send'),
         ('gspot4', ['The', 'stairs', 'leads', 'down', 'into', 'the', 'dark.'], 'leads')]
p.set_body('✏️ Grammar: Subject-verb agreement',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the verb that doesn’t match', 'One verb in each sentence doesn’t agree with its subject. Read it out loud. Tap it.') +
    '<div class="spotter-game" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    journal('Write the four sentences the right way, with verbs that match.'),
    newtitle='✏️ Grammar: Subject-verb agreement', sub='Find the verb that doesn’t match')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('p', 'Shows who owns it (’s)'), ('m', 'Just more than one (s)')],
                  [('m', 'the chores'), ('p', 'Cook’s kitchen'), ('p', 'the jailer’s meal'), ('m', 'two eggshells'), ('p', 'the king’s pork chop'), ('m', 'the walls'), ('m', 'many stairs'), ('p', 'Louise’s orders')])
p.set_body('🔠 Spelling: Possessives vs. plurals',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: sort the phrases', 'Read each phrase. Tap it. Then tap <b>Shows who owns it</b> or <b>Just more than one</b>.') + ssort,
    newtitle='🔠 Spelling: Possessive or plural?', sub='Owner, or more than one?')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s words. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s words (Chapter 30)</div><div class="task-sentence">&hellip;as if the castle itself were weeping and moaning.</div></div>\n'
      + sayit('What sounds do the people in the castle hear on cold winter nights?')
      + '<p>A castle can’t weep or moan. But the author says the howls sound <strong>as if</strong> it could. The words <em>as if</em> let her compare the sound to crying. You can almost hear it. The people say it’s only the wind, but the dungeon is a sad place, and the sound makes you feel it.</p>\n'
      + sayit('What do you think the people of the castle are afraid of?')
      + journal('Write a sentence with <em>as if</em> about a sound in your house. For example: <em>The old fridge hummed as if it were singing to itself.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 30', read_body(
    'Read the Pause and Think question first. Then read Chapter 30 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Cook says there’s only one place left for Mig.</strong> Where is it? What will Mig’s new job be? Say it out loud.',
    'Chapter 30', 'Open your book to Chapter 30. Read the whole chapter. It ends when Mig goes down the dungeon stairs, smiling.',
    deco='🕯️', book='The Tale of Despereaux') + rw,
    sub='Mig’s New Job')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Name two jobs Mig tries at the castle, and what goes wrong in each one.',
    'Why does Cook send Mig to the dungeon? Explain the cause and the effect.', 'Cook sends Mig to the dungeon because ... As a result, ...',
    'Mig goes down the dungeon stairs smiling. What do you predict will happen to her there? Why?', 'I predict ... because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 11 &middot; REVISE',
    ww_head('read your whole story and check every cause', 3, FICTION) +
    H('Your draft and your revisions', 'Here’s everything you wrote and revised. Don’t see it? That’s okay. Think about your whole story.') + host('carry') +
    H('Clara reads her story out loud', 'Tap <b>Play</b>. Watch Clara read her revised story and catch a spot with no reason. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: check Clara’s story', 'Read each line. Tap <b>Yes</b> or <b>Not yet</b>.') + host('guess', 'ww') +
    H('Your turn: your revised story', 'Write your whole story with your revisions in it. Then read it out loud. Does each event have a reason?') +
    box('journal-writing', 'My revised story', 'My whole story, with the causes added ...', 'dot-writing', 200, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 11 &middot; Revise', sub='Read it all and check')

p.save()
