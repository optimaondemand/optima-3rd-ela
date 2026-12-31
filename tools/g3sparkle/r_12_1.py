#!/usr/bin/env python3
"""Refresh 1 · Lesson 12.1 (The Tale of Despereaux, Chapters 31-32; Day 1 of week 12). Reads git HEAD, writes
~/g3w01/pristine.

Day 1 of the week: Word Study teaches (Opti's goal → watch → try one together → your turn → So the rule is…).
Show What You Know is morphology. Writer's Workshop: Revise (the setting).

Accuracy and copyright pass (Planning docs/despereaux_ocr.txt; Ch. 31 = lines 3137-3212, Ch. 32 = 3213-3289):
  - Copywork printed a book passage; now a locating phrase ("It was quiet in an ominous way.").
  - Vocabulary used the same four cards all week (armor, foolish, jailer, advanced). Day 1 now has Chapter 31-32 words:
    ominous (Ch. 31), ferocious, admiringly and foolish (Ch. 32).
  - The dungeon's "blood and muck" (Ch. 31) is not repeated; the sounds are enough.
  - Grammar "From the novel" boxes printed book sentences; now Clara's sentence and original sentences.
  - The Writing Connection merges into Writer's Workshop.
  - 7 questions + 2 pause boxes became Chapter Thinking: 1 say-it + 2 graded."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-12-1-despereaux.html'
p = Page(F)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I added setting details my reader can see, hear or smell.',
    'I wrote my Show What You Know about base words and suffixes.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 31 and 32 of <em>The Tale of Despereaux</em> and tell how the author makes the dungeon feel.',
    'Grammar:': 'I will learn how to <em>punctuate dialogue</em>: quotation marks, commas and capitals.',
    'Spelling:': 'I will spell longer words by finding the <em>base word</em> and the <em>suffix</em>, like <em>help + ful</em>.'})
quote_strip(p, '&ldquo;There is more to this world than anyone could imagine.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 31')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers pay attention to <strong>setting</strong>: where and when a story happens. Authors make a setting real with details you can see, hear and smell. This week, Mig carries a tray down into the dungeon.',
    [('Sound clue:', 'What sounds would you hear in the dungeon?'),
     ('Feeling clue:', 'How do those sounds make the dungeon feel?')],
    'Write two details about the dungeon. Then write how they make you feel.'),
    sub='Setting: where and when')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('“Can', 'Quotation marks go before the first word someone says. The first word starts with a capital.') + ' we go to the park?&rdquo; ' +
    hl('asked', 'Asked tells who is talking. The question mark goes inside the quotation marks.') + ' ' +
    hl('Ben.', 'Ben is a name, so it needs a capital. The sentence ends with a period.'),
    'let’s go now said mom',
    '<strong>&ldquo;L</strong>et’s go now<strong>,&rdquo;</strong> said <strong>M</strong>om<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 31. Find the sentence <strong>&ldquo;It was quiet in an ominous way.&rdquo;</strong> Copy it and the sentence after it.</div></div>\n' +
    journal('Copy both sentences. The author says the dungeon is quiet, but then she tells you the small sounds you would hear. Write two sentences about a quiet place you know, and one small sound in it.') +
    sayit('Why can’t Mig hear any of the scary dungeon sounds?'),
    sub='Your best handwriting')

# ── Word Study (Day 1 teaches) ──
fill = fill_game([('mfill1', '<strong>helpful</strong> → base word', 'help'), ('mfill2', '<strong>quickly</strong> → base word', 'quick'),
                  ('mfill3', '<strong>teacher</strong> → base word', 'teach'), ('mfill4', '<strong>darkest</strong> → base word', 'dark')]).replace('id="fillinGame"', 'id="morphFillinGame"')
p.set_body('🌱 Morphology: base + suffix',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti take apart a long word', 'Tap <b>Play</b>. Watch Opti find the base word and the suffix.') + host('demo', 'morph') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'morph') +
    '<div class="dol-answer" id="morphNotice">\n<p>A <strong>base word</strong> is a word all by itself. A <strong>suffix</strong> is a part added to the end that changes the meaning: <strong>ful</strong> (full of), <strong>less</strong> (without), <strong>ly</strong> (in a way), <strong>er</strong> (one who, or more), <strong>est</strong> (the most), <strong>ness</strong> (the state of being). Find the base word first, and a long word gets easy.</p>\n</div>\n' +
    H('Your turn: find the base word', 'Cover the suffix at the end. Type the base word that’s left. Then tap <b>Check My Answers</b>.') + fill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Pick a word with a suffix, like <em>careful</em>. Write its base word and its suffix, and tell what the whole word means.', placeholder='The word ... has the base word ... and the suffix ... It means ...') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'morph'),
    newtitle='🌱 Morphology: Base word + suffix', sub='Find the base word')

VOC = [('ominous', 'Making you feel that something bad will happen.'), ('ferocious', 'Very fierce and wild.'),
       ('admiringly', 'In a way that shows you think someone is great.'), ('foolish', 'Silly; not wise.')]
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti figure out a word', 'Tap <b>Play</b>. Watch Opti use the sentences to figure out <b>ominous</b>.') + host('demo', 'vocab') +
    H('Try one together: hunt for clues', 'Read the sentences. Tap the clue. Then tap what you think <b>ferocious</b> means.') +
    '<div class="vocab-grid">\n' + flip_card('ferocious', '🦁', '&ldquo;Not forgotten. Chewed.&rdquo; &ldquo;Gor,&rdquo; said Mig&hellip; &ldquo;You eats the bones. You are most <strong>ferocious</strong>.&rdquo;', VOC[1][1]) + '</div>\n' +
    H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') +
    '<div class="vocab-grid">\n' +
    flip_card('admiringly', '🤩', 'Gregory ate another piece of chicken, a wing, bones and all. And then another. Mig watched him <strong>admiringly</strong>.', VOC[2][1]) +
    flip_card('foolish', '🤪', '&ldquo;So you aim to be a princess. Well, everyone has a <strong>foolish</strong> dream.&rdquo;', VOC[3][1]) +
    '</div>\n' +
    '<div class="callout callout-info" style="margin-top:16px;"><span class="callout-icon">🎯</span><p><strong>Quick Match:</strong> Tap a word, then tap its meaning.</p></div>\n' +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'vocab'),
    sub='Four words from Chapters 31 and 32')

gsort = sort_game('gramSort', None, 'gramSort-score', "gramSortPick(this,'gramSort')", "gramSortDrop(this,'%s','gramSort')",
                  [('a', 'Punctuated right'), ('b', 'Needs a fix')],
                  [('a', '“It’s dark,” said Mig.'), ('b', '“Beware of them.” said Gregory.'), ('a', 'Gregory said, “Give it here.”'), ('b', '“gor,” said Mig.'),
                   ('a', '“Who said that?” asked Mig.'), ('b', 'Mig said “I will be a princess.”'), ('b', '“Bless you, said Mig.'), ('a', '“Gregory is done,” he said.')], total=8)
p.set_body('✏️ Grammar: Punctuating dialogue',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Clara and Opti fix some talking', 'Tap <b>Play</b>. Watch Clara add the marks that show who is talking.') + host('demo', 'gram') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice">\n<p><strong>The Rule:</strong> Put <strong>quotation marks</strong> around the exact words someone says. Start the first spoken word with a <strong>capital</strong>. If <em>said</em> comes after, end the talking with a <strong>comma</strong> inside the marks: <em>“Let’s go,” said Sam.</em> If <em>said</em> comes first, put a comma after it: <em>Sam said, “Let’s go.”</em> Questions keep their question mark: <em>“Ready?” asked Sam.</em></p>\n</div>\n' +
    H('Your turn: right, or needs a fix?', 'Read each line. Tap it. Then tap <b>Punctuated right</b> or <b>Needs a fix</b>.') + gsort +
    H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') +
    journal('Write one thing Mig says to Gregory, with quotation marks and a comma. Then write one thing Gregory says back.'),
    newtitle='✏️ Grammar: Punctuating dialogue', sub='Show who is talking')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('ful', 'ends in ful'), ('less', 'ends in less'), ('ment', 'ends in ment')],
                  [('ful', 'thankful'), ('ment', 'payment'), ('less', 'endless'), ('ful', 'joyful'), ('less', 'spotless'), ('ment', 'movement'), ('less', 'helpless'), ('ment', 'shipment'), ('ful', 'graceful')], total=9)
p.set_body('🔠 Spelling: Multisyllabic words with familiar suffixes',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti spell a long word', 'Tap <b>Play</b>. Watch Opti split a long word into its parts.') + host('demo', 'spell') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'spell') +
    '<div class="dol-answer" id="spellNotice">\n<p><strong>The Rule:</strong> To spell a long word, find the <strong>base word</strong>, then the <strong>suffix</strong>. Spell each part. The suffix <strong>ful</strong> has only one l: <em>hopeful</em>. <strong>Less</strong> and <strong>ness</strong> end in two s’s. <strong>Ment</strong> is spelled m, e, n, t.</p>\n</div>\n' +
    H('Your turn: sort by suffix', 'Read each word. Find its suffix. Tap the word. Then tap the column where it belongs.') + ssort +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'spell'),
    newtitle='🔠 Spelling: Long words with suffixes', sub='Base word + suffix')

p.drop_activity('🪶 Writing Connection')   # merged into Writer's Workshop

# ── Reading ──
p.set_body('📕 Read: Ch. 31&ndash;32', read_body(
    'Read the Pause and Think question first. Then read Chapters 31 and 32 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Mig reaches the bottom of the dungeon stairs.</strong> What sounds would you hear down there? Why isn’t Mig afraid? Say it out loud.',
    'Chapters 31 and 32', 'Open your book to Chapter 31. Read Chapters 31 and 32. Chapter 32 ends when Roscuro whispers that his revenge is at hand.',
    deco='🕯️', book='The Tale of Despereaux'),
    sub='Down to the Dungeon')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What does Mig bring down to the dungeon, and who is it for?',
    'The author tells you the sounds of the dungeon. Name two. How do they make the dungeon feel?', 'In the dungeon you would hear ... They make it feel ...',
    'Gregory says everyone has a foolish dream. What is Mig’s dream? What is Gregory’s? What do you think Roscuro’s is?', 'Mig’s dream is ... Gregory’s is ... I think Roscuro’s is ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 12 &middot; REVISE',
    ww_head('add setting details your reader can see, hear and smell', 3, FICTION) +
    H('Your revised story', 'Here’s the story you revised last week. Don’t see it? That’s okay. Think about where your story happens.') + host('carry') +
    H('Clara brings her garden to life', 'Tap <b>Play</b>. Watch Clara add details about where her story happens. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one shows the setting?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: add setting details', 'Pick one place in your story. Rewrite one part with details your reader can see, hear or smell.') +
    box('journal-writing', 'My setting details', 'Before: ...&#10;After: ...', 'dot-writing', 150, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 12 &middot; Revise', sub='Bring the setting to life')

p.save()
