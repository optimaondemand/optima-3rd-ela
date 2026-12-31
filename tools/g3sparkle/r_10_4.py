#!/usr/bin/env python3
"""Refresh 1 · Lesson 10.4 (The Tale of Despereaux, Chapters 22-23, end of Book the Second). Reads git HEAD, writes
~/g3w01/pristine.

Day 4: Word Study is Opti's reminder, then practice. Show What You Know is vocabulary.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 22 = lines 2247-2305, Ch. 23 = 2306-2447):
  - Copywork printed 26 words of Chapter 23; now a locating phrase.
  - DOL: the model "The Princess Pea was sad, angry, and lonely because she missed her mother" isn't in the book, and the
    fix-it retold Chapter 21 ("disgust and anger and sorrow"; the book has "disgust and anger"). Now original pronoun
    sentences.
  - Reading summary said "King Phillip orders his men to hunt down the rat" in Chapter 22; the king shouts "Find that
    rat!" in 22, and orders every rat killed in 23. The king's men who "died there in the dark" (Ch. 23) aren't retold.
  - Poetry: Pound again (the scope's "write your own two-line free verse"); the writing is a journal line, not graded.
  - Morphology match and spelling dice: the dice were self-check only (list emptied). Morphology is now a build-the-word
    fill-in (checkMorphFill isn't on this page, so it's copied from 10.3 at HEAD) and spelling a three-column sort.
  - Vocabulary repeated the week's four cards; Day 4 has Chapter 22-23 words: revenge, crooked (Ch. 22), consequence
    and outlaw (Ch. 23), with flip cards, a Quick Match and the Show What You Know.
  - Read like a writer: "There are those hearts, reader, that never mend again once they are broken." (Ch. 22, 14 words)
    kept; the 3 RWM boxes become say-it and journal lines.
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "I will have something beautiful." (Ch. 22)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-10-4-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote the ending of my story and read the whole story out loud.',
    'I wrote my Show What You Know with two of this week’s words.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 22 and 23 of <em>The Tale of Despereaux</em> and tell how the king and Roscuro each react to the queen’s death.',
    'Grammar:': 'I will find the pronoun that is used the wrong way, and fix it.',
    'Spelling:': 'I will sort plurals by whether they add <em>s</em>, <em>es</em> or <em>ies</em>.'})
quote_strip(p, '&ldquo;I will have something beautiful.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 22')

p.rep(re.search(r"var spellDice=\[.*?\];?", p.s, re.S).group(0).rstrip(';'), 'var spellDice=[]')
h3 = head_file('lesson-10-3-despereaux.html')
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
    'Good readers notice that a sad event can make two characters do very different things. The queen has died. Watch what the king does, and what Roscuro does.',
    [('King clue:', 'What does the king do because he misses the queen?'),
     ('Roscuro clue:', 'What does Roscuro want now, back in the dungeon?')],
    'Write what the king does after the queen dies. Then write what Roscuro does. Why are they so different?'),
    sub='Same event, different hearts')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Dad', 'A sentence starts with a capital letter.') + ' called ' +
    hl('us,', 'Us is an object pronoun. Us gets the action. A comma comes before and when it joins two sentences.') + ' and ' +
    hl('we', 'We is a subject pronoun. We do the action.') + ' ran to ' +
    hl('him.', 'Him is an object pronoun. The sentence ends with a period.'),
    'her and grandma baked cookies for we',
    '<strong>S</strong>he and <strong>G</strong>randma baked cookies for <strong>us</strong><strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 23. Find the question that begins <strong>&ldquo;You can see, can&rsquo;t you&hellip;&rdquo;</strong> Copy it and the sentence after it.</div></div>\n' +
    journal('Copy both sentences. The author talks right to you, the reader. Write two sentences that talk to your reader, like <em>Can you guess what happened next? You can, I bet.</em>') +
    sayit('The author says every action has a consequence. What is one thing Roscuro did, and what happened because of it?'),
    sub='Your best handwriting')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 &ldquo;In a Station of the Metro&rdquo; by Ezra Pound (1916)</div>\n'
        '<p style="font-size:18px;">The apparition of these faces in the crowd;<br>Petals on a wet, black bough.</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the poem out loud. Then write your own two-line poem.') + POEM +
    '<p>Pound puts two pictures side by side: faces, then petals. He doesn’t say <em>like</em>, and he doesn’t explain. He trusts you to see how they match.</p>\n' +
    journal('Write your own two-line free verse. Line 1: something you saw today. Line 2: something in nature it reminds you of. No rhyme needed. For example: <em>My sister’s pink sneakers by the door, / two seashells left on the sand.</em>'),
    sub='Write your own two-line free verse')

# ── Word Study (Day 4: Opti's reminder, then practice) ──
mfill = fill_game([('fill1', 'to dial the wrong number', 'misdial'), ('fill2', 'to call someone the wrong name', 'misname'),
                   ('fill3', 'to remember something wrong', 'misremember'), ('fill4', 'bad luck (mis + fortune)', 'misfortune')])
p.set_body('🌱 Morphology: Prefix mis- means wrong',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: build the word', 'Read what it means. Type the word that starts with <b>mis</b>. Then tap <b>Check My Answers</b>.') + mfill,
    newtitle='🌱 Morphology: The prefix mis', sub='Build the mis word')

VOC = [('revenge', 'Hurting someone back because they hurt you.'), ('crooked', 'Bent, not straight.'),
       ('consequence', 'What happens because of something you did.'), ('outlaw', 'Someone who is against the law.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('revenge', '😠', '&ldquo;I will have something beautiful. And I will have <strong>revenge</strong>.&rdquo;', VOC[0][1]) +
         flip_card('crooked', '💔', '&hellip;they heal themselves in a <strong>crooked</strong> and lopsided way&hellip;', VOC[1][1]) +
         flip_card('consequence', '➡️', 'Every action, reader, no matter how small, has a <strong>consequence</strong>.', VOC[2][1]) +
         flip_card('outlaw', '📜', 'He declared them <strong>outlaws</strong>.', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='CADB') +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Use two of this week’s words in sentences about Roscuro. Pick from <em>revenge</em>, <em>crooked</em>, <em>consequence</em> and <em>outlaw</em>.', placeholder='Roscuro ...'),
    sub='Words from Chapters 22 and 23')

GROWS = [('gspot1', ['Him', 'put', 'the', 'spoon', 'on', 'his', 'head.'], 'Him'),
         ('gspot2', ['The', 'king’s', 'men', 'looked', 'for', 'he', 'in', 'the', 'dungeon.'], 'he'),
         ('gspot3', ['Botticelli', 'swung', 'the', 'locket', 'and', 'talked', 'to', 'he.'], 'he.'),
         ('gspot4', ['Them', 'piled', 'the', 'spoons', 'in', 'the', 'dungeon.'], 'Them')]
p.set_body('✏️ Grammar: Subject and object pronouns',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the wrong pronoun', 'One pronoun in each sentence is used the wrong way. Read it out loud. Tap it.') +
    '<div class="spotter-game" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    journal('Write the four sentences the right way, with the right pronouns.'),
    newtitle='✏️ Grammar: Subject and object pronouns', sub='Find the wrong pronoun')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('s', 'just add s'), ('es', 'add es'), ('ies', 'y to i, add es')],
                  [('ies', 'berries'), ('s', 'kettles'), ('es', 'branches'), ('s', 'spoons'), ('ies', 'armies'), ('es', 'kisses'), ('s', 'soldiers'), ('es', 'bushes'), ('ies', 'families')], total=9)
p.set_body('🔠 Spelling: Plurals: -s, -es, and -ies',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: sort the plurals', 'Say each word out loud. Tap the word. Then tap the column that tells how it was made.') + ssort,
    newtitle='🔠 Spelling: Plurals with s, es and ies', sub='Just s, es, or ies?')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence (Chapter 22)</div><div class="task-sentence">&ldquo;There are those hearts, reader, that never mend again once they are broken.&rdquo;</div></div>\n'
      + sayit('Whose heart is the author talking about? What broke it?')
      + '<p>Right in the middle of the sentence, the author stops to say <strong>reader</strong>, between two commas. She turns to talk to you, the way a storyteller leans in close. And she doesn’t name Roscuro. She lets you figure it out.</p>\n'
      + sayit('Why do you think the author stops to talk to you right here?')
      + journal('Write a sentence about a character from your story with <em>reader</em> in the middle, between two commas. For example: <em>Wren, reader, was not about to give up.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 22&ndash;23', read_body(
    'Read the Pause and Think question first. Then read Chapters 22 and 23 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Roscuro puts the queen’s spoon on his head.</strong> What two things does he say he will have? Say it out loud.',
    'Chapters 22 and 23', 'Open your book to Chapter 22. Read Chapters 22 and 23. Chapter 23 is the end of Book the Second.',
    deco='👑', book='The Tale of Despereaux') + rw,
    sub='The Spoon Crown and Consequences')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What does Roscuro put on his head, and what does he make for himself in the dungeon?',
    'The author says Roscuro’s heart was put together again, but put together wrong. What do you think that means?', 'I think it means ... because ...',
    'The king makes soup against the law. Why does he do it? Use a detail from Chapter 23.', 'The king makes soup against the law because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 10 &middot; DRAFT',
    ww_head('draft your ending, then read your whole story out loud', 2, FICTION) +
    H('Your story so far', 'Here’s everything you drafted this week. Don’t see it? That’s okay. Think about how your character solves the problem.') + host('carry') +
    H('Clara drafts her ending', 'Tap <b>Play</b>. Watch Clara show Wren solving the problem herself. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: who solves the problem?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: your ending', 'Write the ending of your story. Show your character solving the problem. Then read your whole story out loud, from the beginning.') +
    box('journal-writing', 'My ending', 'At last, ...&#10;In the end, ...', 'dot-writing', 160, True) +
    sayit('Read your whole story out loud: your beginning, your middle, your worst moment and your ending. Does it make sense from start to finish?') +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 10 &middot; Draft', sub='Your ending')

p.save()
