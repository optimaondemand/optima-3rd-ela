#!/usr/bin/env python3
"""Refresh 1 · Lesson 10.1 (The Tale of Despereaux, Chapters 16-17; Day 1 of week 10, Book the Second begins). Reads
git HEAD, writes ~/g3w01/pristine.

Day 1 of the week: Word Study teaches (Opti's goal → watch → try one together → your turn → So the rule is…).
Show What You Know is morphology. Writer's Workshop: Draft (the beginning of the made-up story).

Accuracy and copyright pass (Planning docs/despereaux_ocr.txt; Ch. 16 = lines 1623-1776, Ch. 17 = 1777-1907):
  - Copywork printed 33 words of Chapter 16; now a locating phrase.
  - DOL: the fix-it "he lit a match held it close and burned the rat's whiskers" is close to the book; now original
    pronoun sentences (the week's grammar).
  - Grammar "From the novel" boxes printed two Chapter 23 sentences (a Day 4 chapter); now Clara's sentence and original
    sentences.
  - Vocabulary used the same four cards all week (revenge, ridiculous, banquet, soul), from Chapter 23 or not in the
    week at all. Day 1 now has Chapter 16-17 words: suspended (Ch. 16), illumination (Ch. 16), obsession (Ch. 17) and
    despicable (Ch. 17).
  - Botticelli's torture lesson (Ch. 16) is not quoted or retold; Roscuro "wants to make a prisoner suffer" at most.
  - The Writing Connection merges into Writer's Workshop.
  - 7 questions + 2 pause boxes became Chapter Thinking: 1 say-it + 2 graded."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-10-1-despereaux.html'
p = Page(F)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote the beginning of my story.',
    'I wrote my Show What You Know about the prefix mis.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 16 and 17 of <em>The Tale of Despereaux</em> and tell how Roscuro and Botticelli see the light differently.',
    'Grammar:': 'I will sort <em>subject pronouns</em>, like <em>he</em>, from <em>object pronouns</em>, like <em>him</em>.',
    'Spelling:': 'I will learn when a plural adds <em>s</em>, <em>es</em> or <em>ies</em>.'})
quote_strip(p, '&ldquo;Light,&rdquo; he said aloud.', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 16')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice that two characters can see the <strong>same thing</strong> in different ways. This week the story goes back in time, and you meet a rat named Roscuro.',
    [('Roscuro clue:', 'How does Roscuro feel about the light from the match?'),
     ('Botticelli clue:', 'How does old Botticelli feel about light?')],
    'Write how Roscuro sees the light. Then write how Botticelli sees it.'),
    sub='Same thing, different eyes')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('She', 'A sentence starts with a capital letter. She is a subject pronoun. She does the action.') + ' handed ' +
    hl('him', 'Him is an object pronoun. Him gets the action.') + ' a ' +
    hl('flashlight.', 'The sentence ends with a period.'),
    'me and sam fed the ducks',
    '<strong>S</strong>am and <strong>I</strong> fed the ducks<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to the start of Chapter 16. Find the question that begins <strong>&ldquo;Reader, do you know&hellip;&rdquo;</strong> Copy it and the sentence after it.</div></div>\n' +
    journal('Copy both sentences. The author asks you a question, and then she answers it. Write your own question and answer, like <em>Do you know what a burrow is? It is a hole an animal digs for a home.</em>') +
    sayit('What does the word chiaroscuro mean? Why is it a good name for a rat who loves light?'),
    sub='Your best handwriting')

# ── Word Study (Day 1 teaches) ──
fill = fill_game([('fill1', '<strong>mistreat</strong> → base word', 'treat'), ('fill2', '<strong>mislabel</strong> → base word', 'label'),
                  ('fill3', '<strong>misprint</strong> → base word', 'print'), ('fill4', '<strong>misjudge</strong> → base word', 'judge')])
p.set_body('🌱 Morphology: Prefix mis- means wrong',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti take apart a word', 'Tap <b>Play</b>. Watch Opti find the part at the front of a word.') + host('demo', 'morph') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'morph') +
    '<div class="dol-answer" id="morphNotice">\n<p><strong>The prefix mis</strong> goes at the front of a word. It means <strong>wrong</strong> or <strong>badly</strong>. To misspell is to spell wrong. The base word keeps its spelling.</p>\n</div>\n' +
    H('Your turn: find the base word', 'Cover the <b>mis</b> at the front. Type the base word that’s left. Then tap <b>Check My Answers</b>.') + fill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('In your own words, what does <em>mis</em> mean? Write one word that starts with <em>mis</em>, and tell what it means.', placeholder='Mis means ... For example, ...') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'morph'),
    newtitle='🌱 Morphology: The prefix mis', sub='Mis at the front means wrong')

VOC = [('suspended', 'Hanging in the air.'), ('illumination', 'Light, or anything that gives light.'),
       ('obsession', 'Something you think about all the time.'), ('despicable', 'Very bad or mean; not worth liking.')]
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti figure out a word', 'Tap <b>Play</b>. Watch Opti use the sentence to figure out <b>suspended</b>.') + host('demo', 'vocab') +
    H('Try one together: hunt for clues', 'Read the sentences. Tap the clue. Then tap what you think <b>illumination</b> means.') +
    '<div class="vocab-grid">\n' + flip_card('illumination', '🕯️', '&hellip;an abnormal, inordinate interest in <strong>illumination</strong> of all sorts. He was always&hellip; on the lookout for light&hellip;', VOC[1][1]) + '</div>\n' +
    H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') +
    '<div class="vocab-grid">\n' +
    flip_card('obsession', '🔦', '&ldquo;Who cares about the light? Your <strong>obsession</strong> with it is tiresome.&rdquo;', VOC[2][1]) +
    flip_card('despicable', '🐀', '&ldquo;They are <strong>despicable</strong>, laughable, the opposite of everything we strive to be.&rdquo;', VOC[3][1]) +
    '</div>\n' +
    '<div class="callout callout-info" style="margin-top:16px;"><span class="callout-icon">🎯</span><p><strong>Quick Match:</strong> Tap a word, then tap its meaning.</p></div>\n' +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'vocab'),
    sub='Four words from Chapters 16 and 17')

gsort = sort_game('gramSort', None, 'gramSort-score', "gramSortPick(this,'gramSort')", "gramSortDrop(this,'%s','gramSort')",
                  [('a', 'Subject: does the action'), ('b', 'Object: gets the action')],
                  [('a', 'he'), ('b', 'them'), ('b', 'her'), ('a', 'we'), ('a', 'they'), ('b', 'him'), ('a', 'she'), ('b', 'us')], total=8)
p.set_body('✏️ Grammar: Subject and object pronouns',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Clara and Opti fix two pronouns', 'Tap <b>Play</b>. Watch Clara pick the right pronouns.') + host('demo', 'gram') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice">\n<p><strong>The Rule:</strong> A <strong>pronoun</strong> takes the place of a name. A <strong>subject pronoun</strong> does the action: <em>I, he, she, we, they</em>. An <strong>object pronoun</strong> gets the action: <em>me, him, her, us, them</em>. <em>He</em> caught the ball. Mom called <em>him</em>.</p>\n</div>\n' +
    H('Your turn: subject or object?', 'Tap a pronoun. Then tap <b>Subject</b> or <b>Object</b>.') + gsort +
    H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') +
    journal('Write one sentence about Roscuro with <em>he</em>, and one with <em>him</em>.'),
    newtitle='✏️ Grammar: Subject and object pronouns', sub='Who does it, and who gets it?')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('s', 'just add s'), ('es', 'add es'), ('ies', 'y to i, add es')],
                  [('es', 'matches'), ('s', 'rats'), ('ies', 'stories'), ('s', 'cells'), ('es', 'wishes'), ('ies', 'ladies'), ('s', 'crowns'), ('ies', 'cities'), ('es', 'boxes')], total=9)
p.set_body('🔠 Spelling: Plurals: -s, -es, and -ies',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti make two plurals', 'Tap <b>Play</b>. Watch Opti listen to the end of each word.') + host('demo', 'spell') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'spell') +
    '<div class="dol-answer" id="spellNotice">\n<p><strong>The Rule:</strong> Most words just add <strong>s</strong>: <em>cat, cats</em>. Words that end in <strong>s, x, ch or sh</strong> add <strong>es</strong>, so you can hear the extra beat: <em>bus, buses</em>. Words that end in a <strong>consonant + y</strong> change the y to i and add <strong>es</strong>: <em>puppy, puppies</em>.</p>\n</div>\n' +
    H('Your turn: sort the plurals', 'Say each word out loud. Tap the word. Then tap the column that tells how it was made.') + ssort +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'spell'),
    newtitle='🔠 Spelling: Plurals with s, es and ies', sub='Just s, es, or ies?')

p.drop_activity('🪶 Writing Connection')   # merged into Writer's Workshop

# ── Reading ──
p.set_body('📕 Read: Ch. 16&ndash;17', read_body(
    'Read the Pause and Think question first. Then read Chapters 16 and 17 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Gregory lights the match.</strong> What happens to Roscuro’s whiskers? What word does Roscuro say afterward? Say it out loud.',
    'Chapters 16 and 17', 'Open your book to Chapter 16. Book the Second starts here, years before Despereaux was born. Read Chapters 16 and 17. Chapter 17 ends when Roscuro tells himself it was the cloth he wanted, not the light.',
    deco='🔥', book='The Tale of Despereaux'),
    sub='A Rat Named Roscuro')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'How did Roscuro get his name, and what does chiaroscuro mean?',
    'Roscuro and Botticelli both see the light when the dungeon door opens. How does each one feel about it?', 'Roscuro feels ... But Botticelli ...',
    'At the end of Chapter 17, Roscuro tells himself he wants the red cloth, not the light. Do you believe him? Why or why not?', 'I think ... because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 10 &middot; DRAFT',
    ww_head('draft the beginning of your story', 2, FICTION) +
    H('Your story plan', 'Here’s your story plan and character card. Don’t see them? That’s okay. Think about how your story starts.') + host('carry') +
    H('Clara starts in the action', 'Tap <b>Play</b>. Watch Clara turn the first line of her plan into a beginning. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which beginning pulls you in?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: your beginning', 'Write the beginning of your story. Show your character doing something. Then show the first sign of the problem.') +
    box('journal-writing', 'My beginning', 'My character ...&#10;Then ...', 'dot-writing', 160, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 10 &middot; Draft', sub='Start in the action')

p.save()
