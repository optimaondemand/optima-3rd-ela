#!/usr/bin/env python3
"""Refresh 1 · Lesson 15.1 (The Tale of Despereaux, reread Chapters 1 and 16; Day 1 of week 15). Reads git HEAD,
writes ~/g3w01/pristine.

Day 1 of the week: Word Study teaches (Opti's goal → watch → try one together → your turn → So the rule is…).
Show What You Know is morphology. Writer's Workshop: Synthesis, step 1 (plan how Despereaux changes).

Accuracy and copyright pass (Planning docs/despereaux_ocr.txt; Ch. 1 = lines 128-222, Ch. 16 = 1623-1776):
  - DOL model ("When the mouse opened his eyes, his mother said he was a disappointment.") and fix-it retold Ch. 1 and
    taught the opening comma, not this week's adverbs; now original adverb sentences.
  - Copywork printed two Mouse Council sentences (Ch. 12); now a locating phrase from today's chapter: "'His ears are
    too big,' said his sister Merlot." (Ch. 1).
  - Vocabulary used "sacred" and the same cards every day; Day 1 has reread-chapter words: exhausted, proclaimed
    (Ch. 1), released, apologize (Ch. 16).
  - Morphology listed teacher/louder/hunter beside their meanings (gave the answers away); the fill-in asked for the
    suffix only. Now: find the base word (builder, faster, reader, darker).
  - Grammar sort columns were blank "on purpose" with no reasons; now How / When with reasons.
  - Spelling showed the split words above the game; now a three-column sound sort with reasons.
  - Gregory's match and the burnt whiskers are told plainly; "black-souled" and "filthy rat" aren't repeated.
  - The Writing Connection merges into Writer's Workshop.
  - 7 questions + 2 pause boxes became Chapter Thinking: 1 say-it + 2 graded. The quotation-mark and prefix-review
    questions were other weeks' skills.
  - Header quote: "I think," said Roscuro, "that the meaning of life is light." (Ch. 16)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-15-1-despereaux.html'
p = Page(F)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I planned how Despereaux changes: beginning, middle and end.',
    'I wrote my Show What You Know about the suffix er.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will <em>reread</em> Chapters 1 and 16 of <em>The Tale of Despereaux</em> and notice what I missed the first time.',
    'Grammar:': 'I will find <em>adverbs</em>, words that tell how or when something happens.',
    'Spelling:': 'I will read <em>r-controlled</em> syllables, like <em>ar</em> in <em>barn</em>.'})
quote_strip(p, '&ldquo;I think,&rdquo; said Roscuro, &ldquo;that the meaning of life is light.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 16')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers <strong>reread</strong> important parts of a book. You know how this story ends now, so you’ll notice things you missed the first time.',
    [('Light clue:', 'In Chapter 1, what does baby Despereaux smile at? In Chapter 16, what does Roscuro see for the first time?'),
     ('Family clue:', 'In Chapter 1, how does Despereaux’s family treat him? Who treats him differently later in the book?')],
    'Write one thing you noticed this time that you missed the first time. Tell why it matters.'),
    sub='Reread to see more')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Yesterday', 'Yesterday tells when. It starts the sentence, so it has a capital.') +
    hl(',', 'A comma comes after a word like yesterday when it starts the sentence.') + ' the puppy barked ' +
    hl('loudly', 'Loudly is an adverb. It tells how the puppy barked.') + ' at the ' +
    hl('mail carrier.', 'The sentence ends with a period.'),
    'the bird sang happyly in the tree',
    '<strong>T</strong>he bird sang <strong>happily</strong> in the tree<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 1. Find the sentence <strong>&ldquo;&lsquo;His ears are too big,&rsquo; said his sister Merlot.&rdquo;</strong> Copy it.</div></div>\n' +
    journal('Copy it. Then write something kind Merlot could have said instead, with quotation marks, like <em>“He has the best ears for listening,” said Merlot.</em>') +
    sayit('Despereaux’s big ears seem like a problem in Chapter 1. How do those ears help him later in the book?'),
    sub='Your best handwriting')

# ── Word Study (Day 1 teaches) ──
fill = fill_game([('mfill1', '<strong>builder</strong> → base word', 'build'), ('mfill2', '<strong>faster</strong> → base word', 'fast'),
                  ('mfill3', '<strong>reader</strong> → base word', 'read'), ('mfill4', '<strong>darker</strong> → base word', 'dark')]).replace('id="fillinGame"', 'id="morphFillinGame"')
p.set_body('🌱 Morphology: Suffix -er: more OR one who',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti take apart two words', 'Tap <b>Play</b>. Watch Opti find the base word and the suffix.') + host('demo', 'morph') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'morph') +
    '<div class="dol-answer" id="morphNotice">\n<p>The suffix <strong>er</strong> goes at the end of a base word, and it has two jobs. After an action, it means <strong>one who does it</strong>: <strong>sing + er = singer</strong>, one who sings. After a describing word, it means <strong>more</strong>: <strong>cold + er = colder</strong>, more cold.</p>\n</div>\n' +
    H('Your turn: find the base word', 'Cover the er at the end. Type the base word that’s left. Then tap <b>Check My Answers</b>.') + fill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Write one word where er means <em>one who</em>, and one word where er means <em>more</em>. Tell what each word means.', placeholder='... means one who ... ... means more ...') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'morph'),
    newtitle='🌱 Morphology: Suffix er', sub='Find the base word')

VOC = [('exhausted', 'Very, very tired.'), ('proclaimed', 'Said loudly, so everyone would hear.'),
       ('released', 'Let go of.'), ('apologize', 'To say you are sorry.')]
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti figure out a word', 'Tap <b>Play</b>. Watch Opti use the sentence to figure out <b>exhausted</b>.') + host('demo', 'vocab') +
    H('Try one together: hunt for clues', 'Read the sentences. Tap the clue. Then tap what you think <b>proclaimed</b> means.') +
    '<div class="vocab-grid">\n' + flip_card('proclaimed', '📣', '&ldquo;This is the last,&rdquo; <strong>proclaimed</strong> Antoinette from her bed. &ldquo;I will have no more mice babies.&rdquo;', VOC[1][1]) + '</div>\n' +
    H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') +
    '<div class="vocab-grid">\n' +
    flip_card('released', '🐀', 'And then the match went out and Gregory <strong>released</strong> Roscuro&rsquo;s tail. He flung him back into the darkness.', VOC[2][1]) +
    flip_card('apologize', '🙏', '&ldquo;<strong>Apologize</strong> for chewing on Gregory&rsquo;s rope.&rdquo; &ldquo;I will not,&rdquo; said Roscuro.', VOC[3][1]) +
    '</div>\n' +
    '<div class="callout callout-info" style="margin-top:16px;"><span class="callout-icon">🎯</span><p><strong>Quick Match:</strong> Tap a word, then tap its meaning.</p></div>\n' +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='CADB') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'vocab'),
    sub='Four words from Chapters 1 and 16')

gsort = sort_game('gramSort', None, 'gramSort-score', "gramSortPick(this,'gramSort')", "gramSortDrop(this,'%s','gramSort')",
                  [('a', 'Tells how'), ('b', 'Tells when')],
                  [('a', 'quickly'), ('b', 'yesterday'), ('a', 'gently'), ('b', 'today'), ('a', 'carefully'), ('b', 'soon'), ('a', 'loudly'), ('b', 'later')], total=8)
p.set_body('✏️ Grammar: Adverbs',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Clara and Opti add an adverb', 'Tap <b>Play</b>. Watch Clara add one word that tells how.') + host('demo', 'gram') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice">\n<p><strong>The Rule:</strong> An <strong>adverb</strong> tells more about a verb, the action. Some adverbs tell <strong>how</strong>: <em>The cat ate <strong>slowly</strong>.</em> Many of those end in <em>ly</em>. Some tell <strong>when</strong>: <em>We ate <strong>early</strong>.</em></p>\n</div>\n' +
    H('Your turn: how or when?', 'Read each adverb. Tap it. Then tap <b>Tells how</b> or <b>Tells when</b>.') + gsort +
    H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') +
    journal('Write a sentence about baby Despereaux with an adverb that tells how, like <em>He smiled ___ at the light.</em>'),
    newtitle='✏️ Grammar: Adverbs', sub='Words that tell how or when')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('a', 'ar, like car'), ('o', 'or, like corn'), ('e', 'er, ir, ur, like her')],
                  [('a', 'barn'), ('o', 'fork'), ('e', 'fern'), ('a', 'park'), ('o', 'horse'), ('e', 'girl'), ('a', 'cart'), ('o', 'storm'), ('e', 'burn')], total=9)
p.set_body('🔠 Spelling: r-Controlled Syllables',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti listen to an r', 'Tap <b>Play</b>. Watch Opti hear what the r does to the vowel.') + host('demo', 'spell') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'spell') +
    '<div class="dol-answer" id="spellNotice">\n<p><strong>The Rule:</strong> When <strong>r</strong> comes right after a vowel, the r changes the vowel’s sound. It isn’t short, and it isn’t long. That’s an <strong>r-controlled</strong> syllable. <strong>ar</strong> says /ar/ like <em>car</em>. <strong>or</strong> says /or/ like <em>corn</em>. <strong>er</strong>, <strong>ir</strong> and <strong>ur</strong> all say the same sound, like <em>her</em>.</p>\n</div>\n' +
    H('Your turn: which sound?', 'Say each word. Listen to the vowel and the r. Tap the word. Then tap the column where it belongs.') + ssort +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'spell'),
    newtitle='🔠 Spelling: r-controlled syllables', sub='When r changes the vowel')

p.drop_activity('🪶 Writing Connection')

# ── Reading ──
p.set_body('📕 Read: Key Excerpts', read_body(
    'Read the Pause and Think question first. Then reread Chapters 1 and 16 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop at the end of Chapter 1, when the narrator says, “This is his story.”</strong> You know how the story ends now. What do you notice in Chapter 1 that you didn’t notice before? Say it out loud.',
    'Reread: Chapters 1 and 16', 'Open your book to Chapter 1 and read it again. Then turn to Chapter 16 and read it again. Chapter 1 is Despereaux’s beginning, upstairs in the light. Chapter 16 is Roscuro’s beginning, down in the dark dungeon.',
    deco='🔦', book='The Tale of Despereaux'),
    sub='Two Beginnings')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'In Chapter 1, what is baby Despereaux smiling at?',
    'Despereaux and Roscuro both meet light at the very beginning. How are their beginnings the same? How are they different?', 'Both of them ... But Despereaux ... and Roscuro ...',
    'Now that you know the ending, what detail in Chapter 1 means more to you? Why?', 'The detail ... means more now because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 15 &middot; SYNTHESIS',
    ww_head('plan how Despereaux changes from the beginning to the end', 0, SYNTHESIS) +
    H('Your theme paragraph', 'Here’s what you wrote about a theme in week 13. Don’t see it? That’s okay. You’ll start fresh.') + host('carry') +
    H('Clara plans her explanation', 'Tap <b>Play</b>. Watch Clara pick one scene for the beginning, middle and end. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: where does it go?', 'Read Clara’s three scenes. Tap the part of the book each one belongs in.') + host('guess', 'ww') +
    H('Your turn: plan your explanation', 'Write one scene for the beginning, one for the middle and one for the end, with its chapter. Then finish the last line.') +
    box('journal-writing', 'My plan', 'Beginning (Chapter ...): ...&#10;Middle (Chapter ...): ...&#10;End (Chapter ...): ...&#10;Despereaux changes from ... to ...', 'dot-writing', 150, True) +
    H('Check your work', 'Tap each line that is true for your plan.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 15 &middot; How a Character Changes', sub='Plan')

p.save()
