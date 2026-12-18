#!/usr/bin/env python3
"""Refresh 1 · Lesson 2.1 (Flat Stanley, all of Chapter 1; Day 1 of week 2). Reads git HEAD, writes ~/g3w01/pristine.

Day 1 of the week, so Word Study teaches: Opti's goal → watch (demo) → try one together → your turn → So the rule is…
(same routine as 1.1). The graded Show What You Know is morphology.

Accuracy and copyright pass (Planning docs/flat_stanley_text.txt; Ch. 1 = lines 45-81, Ch. 2 = 84-155):
  - DOL: the model was the book's 23-word "He pointed to Stanley's bed. Across it lay…" (line 53). The fix-it was
    "Arthur got jealous and tried to slide under a door…", a Chapter 2 sentence (line 91) on a Chapter 1 day.
    Both are now original sentences that stay inside Chapter 1.
  - Copywork printed "In his office, Dr. Dan examined Stanley all over." (line 71). It is now a locating phrase.
  - Vocabulary: the model sentence "Stanley called out cheerfully from beneath the enormous board." is not in the
    book (the book has "he called out cheerfully", line 58). Bulletin was a week 1 word, and the four week 2 words
    weren't the same on Days 1 and 2. Days 1-2 now use cheerfully, politeness, measurements and altered, each with
    its real (shortened) book sentence and a What's happening line.
  - Grammar: the Look sentences were book lines ("Stanley was not hurt", line 56). The sort said "Eight words from
    the chapter" but had envelope (Ch. 2), museum (Ch. 3), slid and banged (Ch. 2). Now eight words that are all in
    Chapter 1, and every example is an original sentence.
  - The banner quote "Hey! Come and look! Stanley's flat!" joined two different lines (48 and 61); it is now line 61.
  - Reading: the Pause and Think quoted 16 words of Mrs. Lambchop (line 67); it now paraphrases.
  - Assignment: "How did each family member react" repeated 1.1's question, so it became a Say it out loud about
    the characters. The two graded questions are the Lambchops' values and Dr. Dan's visit (both Ch. 1).
  - The Writing Connection merges into Writer's Workshop (graded boxes: DOL, SWYK, 2 questions, WW = 5)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-2-1-stanley-ch1.html'
p = Page(F)

common(p, [
    'I answered both chapter questions in full sentences.',
    'I made my story map: one line each for the beginning, middle and end.',
    'I wrote my Show What You Know about the prefix re.',
    'I copied my work and pasted it in Canvas.'], GATHER)

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers find three things in every story: the <strong>characters</strong> (who is in it), the <strong>setting</strong> (where and when it happens) and the <strong>problem</strong> (what goes wrong).',
    [('Character clue:', 'As you read, find each person in Chapter 1. Notice one thing each person says or does.'),
     ('Problem clue:', 'As you read, find what goes wrong. Who has the problem?')],
    'Write the names of three characters from Chapter 1.',
    [('Setting clue:', 'Where does each part of the chapter happen? Look for rooms and places.')]),
    sub='Characters, setting and problem')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Stanley', 'A name, so it starts with a capital letter.') + ' was as flat as a ' +
    hl('pancake,', 'Two whole sentences are joined here. A comma goes before the joining word.') + ' ' +
    hl('but', 'But is a joining word. It shows that the second part is a surprise.') + ' he felt ' +
    hl('fine.', 'The sentence is finished, so it ends with a period.'),
    'arthur shouted for his parents and they hurried to the bedroom',
    '<strong>A</strong>rthur shouted for his parents<strong>,</strong> and they hurried to the bedroom<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.', 'copy') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 1. Find the sentence that starts <strong>&ldquo;In his office&hellip;&rdquo;</strong> It tells where Mrs. Lambchop took Stanley.</div></div>\n' +
    journal('Copy the whole sentence. The author starts by telling <em>where</em>, then puts a comma. Put your comma in the same spot.') +
    sayit('Where are Stanley and Mrs. Lambchop in this sentence? How do you know?'),
    sub='Your best handwriting')

# ── Word Study (Day 1 teaches: goal, watch, try one together, your turn, So the rule is…) ──
mn = p.get('id="morphNotice"')
fill = p.get('id="fillinGame"')
p.set_body('🌱 Morphology: Prefix re- means again',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti take apart a word', 'Tap <b>Play</b>. Watch Opti find the part at the front of a word.') + host('demo', 'morph') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'morph') + mn + '\n' +
    H('Your turn: add re', 'Put <b>re</b> on the front of each word. Type the new word. Then tap <b>Check My Answers</b>.') + fill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('In your own words, what does <em>re</em> mean? Write one word that starts with <em>re</em>, and tell what it means.', placeholder='Re means ... For example, ...') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'morph'),
    newtitle='🌱 Morphology: The prefix re', sub='Re at the front means again')

def card(word, emoji, sentence, meaning):
    return ('<div class="vocab-decode-item">\n<div class="decode-sentence" style="margin-bottom:10px;">%s</div>\n'
            '<div class="flip-card" onclick="this.classList.toggle(\'flipped\')"><div class="flip-card-inner"><div class="flip-card-front"><div class="fc-emoji">%s</div><div class="fc-word">%s</div><div class="fc-tap">think first, then tap</div></div>'
            '<div class="flip-card-back"><div class="fc-word-back">%s</div><div class="fc-def">%s</div></div></div></div></div>\n' % (sentence, emoji, word, word, meaning))
VOC = [('cheerfully', 'In a happy, bright way.'), ('politeness', 'Good manners: speaking and acting kindly.'),
       ('measurements', 'How tall, wide or thick something is.'), ('altered', 'Changed so it fits or is different.')]
match = ('<div class="callout callout-info" style="margin-top:16px;"><span class="callout-icon">🎯</span><p><strong>Quick Match:</strong> Tap a word, then tap its meaning.</p></div>\n'
         '<div class="match-game" id="vocabMatch"><div class="match-grid" id="matchGrid">\n' +
         ''.join('<div class="match-item is-word" data-match="%s" onclick="matchClick(this)">%s</div>\n<div class="match-item" data-match="%s" onclick="matchClick(this)">%s</div>\n' % (k, w, k, m)
                 for k, (w, m) in zip('ABCD', [VOC[2], VOC[0], VOC[3], VOC[1]])) +
         '</div><div class="match-feedback" id="matchFeedback">✨ All matched!</div></div>\n')
p.set_body("🔤 Vocabulary: This Week's Words",
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti figure out a word', 'Tap <b>Play</b>. Watch Opti use two tools to figure out <b>cheerfully</b>.') + host('demo', 'vocab') +
    H('Try one together: hunt for clues', 'Read the sentence. Tap the clue. Then tap what you think <b>politeness</b> means.') +
    '<div class="vocab-grid">\n' + card('politeness', '🤝', '&ldquo;Mr. and Mrs. Lambchop were both very much in favor of <strong>politeness</strong> and careful speech.&rdquo;', VOC[1][1]) + '</div>\n' +
    H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') +
    '<div class="vocab-grid">\n' +
    card('measurements', '📏', '&ldquo;&hellip;Dr. Dan told his nurse to take Stanley&rsquo;s <strong>measurements</strong>. &hellip; Stanley was four feet tall, about a foot wide, and half an inch thick.&rdquo;', VOC[2][1]) +
    card('altered', '🧵', '&ldquo;Mrs. Lambchop said she thought Stanley&rsquo;s clothes would have to be <strong>altered</strong> by the tailor now&hellip;&rdquo;', VOC[3][1]) +
    '</div>\n' + match +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'vocab'),
    newtitle='🔤 Vocabulary', sub='Four words from Chapter 1')

NOUNS, VERBS = ['board', 'nurse', 'breakfast', 'tailor'], ['pointed', 'hurried', 'examined', 'wrote']
sort = ('<div class="sort-game" id="gramSort" data-total="8" data-placed="0"><div class="sort-bank">\n' +
        ''.join('<span class="sort-chip" data-group="%s" onclick="gramSortPick(this,\'gramSort\')">%s</span>\n' % (g, w)
                for g, w in [('a', 'board'), ('b', 'pointed'), ('a', 'nurse'), ('b', 'hurried'), ('b', 'examined'), ('a', 'breakfast'), ('b', 'wrote'), ('a', 'tailor')]) +
        '</div><div class="sort-columns">\n'
        '<div class="sort-col"><div class="sort-col-header" style="background:linear-gradient(135deg,#55C8E8,#55C8E8);">Noun: names something</div><div class="sort-col-drop" data-col="a" onclick="gramSortDrop(this,\'a\',\'gramSort\')"></div></div>\n'
        '<div class="sort-col"><div class="sort-col-header" style="background:linear-gradient(135deg,#8B6FC0,#8B6FC0);">Verb: shows what happened</div><div class="sort-col-drop" data-col="b" onclick="gramSortDrop(this,\'b\',\'gramSort\')"></div></div>\n'
        '</div><div class="sort-score" id="gramSort-score"></div></div>\n')
p.set_body('✏️ Grammar: Nouns and verbs',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Clara and Opti find nouns and verbs', 'Tap <b>Play</b>. Watch Opti find the words that name things and the word that shows what happened.') + host('demo', 'gram') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice">\n<p><strong>The Rule:</strong> A <strong>noun</strong> names a person, place or thing, like <em>girl</em>, <em>park</em> or <em>kite</em>. A <strong>verb</strong> shows what happened, like <em>ran</em>, <em>laughed</em> or <em>flew</em>. Most sentences have both.</p>\n</div>\n' +
    H('Your turn: sort the words', 'Eight words from Chapter 1. Tap a word. Then tap <b>Noun</b> or <b>Verb</b>.') + sort +
    H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') +
    journal('Pick one noun and one verb from the sort. Use both in one sentence about Chapter 1.'),
    sub='Words that name, words that show what happened')

ssort = ('<div class="sort-game" id="spellSort"><div class="sort-bank" id="sortBank">\n' +
         ''.join('<span class="sort-chip" data-group="%s" onclick="pickSortChip(this)">%s</span>\n' % (g, w)
                 for g, w in [('CVC', 'flat'), ('CVCe', 'tape'), ('CVC', 'bed'), ('CVCe', 'ride'), ('CVCe', 'bone'), ('CVC', 'cup'), ('CVCe', 'mule'), ('CVC', 'hot')]) +
         '</div><div class="sort-columns">\n'
         '<div class="sort-col"><div class="sort-col-header" style="background:linear-gradient(135deg,#55C8E8,#7FD8F0);">CVC: short vowel</div><div class="sort-col-drop" data-col="CVC" onclick="dropSortChip(this,\'CVC\')"></div></div>\n'
         '<div class="sort-col"><div class="sort-col-header" style="background:linear-gradient(135deg,#55C8E8,#7FD8F0);">CVCe: long vowel</div><div class="sort-col-drop" data-col="CVCe" onclick="dropSortChip(this,\'CVCe\')"></div></div>\n'
         '</div><div class="sort-score" id="sortScore"></div></div>\n')
p.set_body('🔠 Spelling: CVC, CVCe, open/closed syllable review',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti listen to the vowel', 'Tap <b>Play</b>. Say each word with Opti and listen to the vowel.') + host('demo', 'spell') +
    H('Try one together', 'Say both words out loud. Then tap your answer.') + host('guess', 'spell') +
    '<div class="dol-answer" id="spellNotice">\n<p><strong>The patterns:</strong> In a <strong>CVC</strong> word (consonant, vowel, consonant), the last consonant closes the vowel in, so it says its <strong>short</strong> sound. In a <strong>CVCe</strong> word, the silent <em>e</em> at the end makes the vowel say its <strong>name</strong>. An <strong>open</strong> syllable ends with the vowel, so the vowel says its name too.</p>\n</div>\n' +
    H('Your turn: sort the words', 'Say each word. Tap it. Then tap <b>CVC</b> or <b>CVCe</b>.') + ssort +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'spell'),
    newtitle='🔠 Spelling: CVC, CVCe and open syllables', sub='Short vowel or long vowel?')

p.drop_activity('🪶 Writing Connection')   # merged into Writer's Workshop

# Banner quote: "Hey! Come and look! Stanley’s flat!" glued two different lines together (48 and 61). Now line 61 as written.
p.rep('<div class="quote-strip-text">&ldquo;Hey! Come and look! Stanley&rsquo;s flat!&rdquo;', '<div class="quote-strip-text">&ldquo;Gosh!&rdquo; said Arthur. &ldquo;Stanley&rsquo;s flat!&rdquo;')

# ── Reading ──
p.set_body('📕 Read: Chapter 1', read_body(
    'Read the Pause and Think question first. Then read all of Chapter 1 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Mrs. Lambchop says she will take Stanley to see Dr. Dan.</strong> You’ve met the characters and seen where they live. What is the problem? Is it a problem for Stanley, or for his family? Say it out loud.',
    'Chapter 1', 'Open your book to Chapter 1. Read the whole chapter. It ends when the nurse measures Stanley.'),
    sub='The Big Bulletin Board')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say the characters’ names out loud first. Then answer the two questions in full sentences. Use details from the book.',
    'Who are the characters in Chapter 1? Name as many as you can.',
    'What do Mr. and Mrs. Lambchop care about? Use a detail from the book to show it.', 'Mr. and Mrs. Lambchop care about ... I know because ...',
    'What does Dr. Dan say about Stanley? Why do you think the author put this part in the story?', 'Dr. Dan says ... I think the author put it in because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 2 &middot; PLAN',
    ww_head('map your story’s beginning, middle and end', 1) +
    H('Your week 1 work', 'Here’s your moment and what you wrote last week. Don’t see it? That’s okay. Picture your moment now.') + host('carry') +
    H('Clara maps her story', 'Tap <b>Play</b>. Listen to Clara put her story into three boxes. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: beginning, middle or end?', 'Read each part of Clara’s story. Tap <b>Beginning</b>, <b>Middle</b> or <b>End</b>.') + host('guess', 'ww') +
    H('Your turn: map your story', 'Type one line for each box. Start each line with its box name: <b>Beginning</b>, <b>Middle</b>, <b>End</b>.') +
    box('journal-writing', 'My story map', 'Beginning: I ...&#10;Middle: ...&#10;End: ...', 'dot-writing', 130, True) +
    H('Check your work', 'Tap each line that is true for your map.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 2 &middot; Plan', sub='Map your story')

p.save()
