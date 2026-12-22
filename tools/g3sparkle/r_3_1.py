#!/usr/bin/env python3
"""Refresh 1 · Lesson 3.1 (Flat Stanley, Chapter 3: Stanley the Kite; Day 1 of week 3). Reads git HEAD, writes
~/g3w01/pristine.

Day 1 of the week: Word Study teaches (Opti's goal → watch → try one together → your turn → So the rule is…).
Show What You Know is morphology.

Accuracy and copyright pass (Planning docs/flat_stanley_text.txt; Ch. 3 = lines 156-243):
  - DOL: the model was the book's "You can fly me, Arthur," line with a made-up second half ("Come on — let's go to
    the park."; the book says only "Come on.", line 211). Now an original sentence.
  - Copywork printed 23 words of the book (lines 209-210); now a locating phrase.
  - Vocabulary: "Stanley borrowed a large spool of string." and "He turned to meet the breeze." are misquotes
    (lines 209-213). The cross sentence was 21 words of the book. Jealous used a Chapter 2 sentence (line 91) when
    Chapter 3 has its own (line 200). Cards now use shortened real sentences, each with a What's happening line.
  - Grammar sort: "Stanley folded himself up" never happens (Mr. Lambchop rolls him up, line 171) and "Arthur slept
    through it" is false. The four new sentences are true to Chapter 3.
  - Spelling sort: kite was a week 2 ladder word and cross is this lesson's vocabulary word (angry), so both were
    swapped (shine, drum).
  - The Writing Connection (a time you felt jealous) merges into Writer's Workshop."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-3-1-stanley-ch3.html'
p = Page(F)

common(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote the beginning of my story: 2 or 3 sentences.',
    'I wrote my Show What You Know about the prefix un.',
    'I copied my work and pasted it in Canvas.'], GATHER)

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice how an <strong>event</strong> (something that happens) changes how a character <strong>feels</strong> or <strong>acts</strong>.',
    [('Event clue:', 'As you read, find something that happens to Stanley or Arthur.'),
     ('Feeling clue:', 'Right after it happens, how does that character feel? What do they do?')],
    'Write one event from Chapter 3, and how it changed how a character felt.'),
    sub='How events change characters')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('&ldquo;Hold', 'An opening quotation mark, then a capital letter to start the spoken words.') + ' the string ' +
    hl('tight,', 'Stanley is talking TO Arthur. A comma comes before the name of the person you’re talking to.') + ' ' +
    hl('Arthur,&rdquo;', 'The spoken words end with a comma, INSIDE the closing quotation mark.') + ' said ' +
    hl('Stanley.', 'A name starts with a capital letter, and the sentence ends with a period.'),
    'please wait for me stanley called arthur',
    '<strong>&ldquo;P</strong>lease wait for me<strong>,</strong> <strong>S</strong>tanley<strong>,&rdquo;</strong> called <strong>A</strong>rthur<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 3. Find where Stanley tells Arthur he can fly him like a kite. It starts <strong>&ldquo;You can fly me&hellip;&rdquo;</strong></div></div>\n' +
    journal('Copy the whole sentence. Stanley is talking to Arthur, so look for the comma right before Arthur’s name. Put yours in the same spot.') +
    sayit('Why do you think Stanley offers to be Arthur’s kite?'),
    sub='Your best handwriting')

# ── Word Study (Day 1 teaches) ──
mn = p.get('id="morphNotice"')
fill = p.get('id="fillinGame"')
p.set_body('🌱 Morphology: Prefix un- means not',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti take apart a word', 'Tap <b>Play</b>. Watch Opti find the part at the front of a word.') + host('demo', 'morph') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'morph') + mn + '\n' +
    H('Your turn: add un', 'Put <b>un</b> on the front of each word. Type the new word. Then tap <b>Check My Answers</b>.') + fill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('In your own words, what does <em>un</em> mean? Write one word that starts with <em>un</em>, and tell what it means.', placeholder='Un means ... For example, ...') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'morph'),
    newtitle='🌱 Morphology: The prefix un', sub='Un at the front means not')

def card(word, emoji, sentence, meaning):
    return ('<div class="vocab-decode-item">\n<div class="decode-sentence" style="margin-bottom:10px;">%s</div>\n'
            '<div class="flip-card" onclick="this.classList.toggle(\'flipped\')"><div class="flip-card-inner"><div class="flip-card-front"><div class="fc-emoji">%s</div><div class="fc-word">%s</div><div class="fc-tap">think first, then tap</div></div>'
            '<div class="flip-card-back"><div class="fc-word-back">%s</div><div class="fc-def">%s</div></div></div></div></div>\n' % (sentence, emoji, word, word, meaning))
VOC = [('jealous', 'Wanting what someone else has.'), ('spool', 'A round holder that string or thread winds around.'),
       ('breeze', 'A gentle wind.'), ('cross', 'Angry or annoyed.')]
match = ('<div class="callout callout-info" style="margin-top:16px;"><span class="callout-icon">🎯</span><p><strong>Quick Match:</strong> Tap a word, then tap its meaning.</p></div>\n'
         '<div class="match-game" id="vocabMatch"><div class="match-grid" id="matchGrid">\n' +
         ''.join('<div class="match-item is-word" data-match="%s" onclick="matchClick(this)">%s</div>\n<div class="match-item" data-match="%s" onclick="matchClick(this)">%s</div>\n' % (k, w, k2, m2)
                 for (k, (w, m)), (k2, (w2, m2)) in zip(zip('ABCD', VOC), zip('CADB', [VOC[2], VOC[0], VOC[3], VOC[1]]))) +
         '</div><div class="match-feedback" id="matchFeedback">✨ All matched!</div></div>\n')
p.set_body("🔤 Vocabulary: This Week's Words",
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti figure out a word', 'Tap <b>Play</b>. Watch Opti use the story to figure out <b>jealous</b>.') + host('demo', 'vocab') +
    H('Try one together: hunt for clues', 'Read the sentence. Tap the clue. Then tap what you think <b>spool</b> means.') +
    '<div class="vocab-grid">\n' + card('spool', '🧵', '&ldquo;He went to a boy whose kite was broken and borrowed a large <strong>spool</strong> of string.&rdquo;', VOC[1][1]) + '</div>\n' +
    H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') +
    '<div class="vocab-grid">\n' +
    card('breeze', '🌬️', '&ldquo;The day was sunny, but windy too&hellip;&rdquo; &hellip; &ldquo;&hellip;and then he turned to meet the <strong>breeze</strong>.&rdquo;', VOC[2][1]) +
    card('cross', '😤', '&ldquo;Stanley would not speak to his brother that evening&hellip; he was still <strong>cross</strong>.&rdquo;', VOC[3][1]) +
    '</div>\n' + match +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'vocab'),
    newtitle='🔤 Vocabulary', sub='Four words from Chapter 3')

S, P = ['Arthur', 'The wind', 'Stanley', 'Three boys'], ['held the spool.', 'tangled the string in a tree.', 'flew high above the trees.', 'invited Arthur for a hot dog.']
sort = ('<div class="sort-game" id="gramSort" data-total="8" data-placed="0"><div class="sort-bank">\n' +
        ''.join('<span class="sort-chip" data-group="%s" onclick="gramSortPick(this,\'gramSort\')">%s</span>\n' % (g, w)
                for g, w in [('a', S[0]), ('b', P[2]), ('a', S[1]), ('b', P[0]), ('b', P[3]), ('a', S[2]), ('b', P[1]), ('a', S[3])]) +
        '</div><div class="sort-columns">\n'
        '<div class="sort-col"><div class="sort-col-header" style="background:linear-gradient(135deg,#55C8E8,#55C8E8);">Subject: who or what</div><div class="sort-col-drop" data-col="a" onclick="gramSortDrop(this,\'a\',\'gramSort\')"></div></div>\n'
        '<div class="sort-col"><div class="sort-col-header" style="background:linear-gradient(135deg,#8B6FC0,#8B6FC0);">Predicate: what they did</div><div class="sort-col-drop" data-col="b" onclick="gramSortDrop(this,\'b\',\'gramSort\')"></div></div>\n'
        '</div><div class="sort-score" id="gramSort-score"></div></div>\n')
p.set_body('✏️ Grammar: Subject and predicate',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Clara and Opti split a sentence', 'Tap <b>Play</b>. Watch Opti split Clara’s sentence into its two parts.') + host('demo', 'gram') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice">\n<p><strong>The Rule:</strong> Every sentence has two parts. The <strong>subject</strong> tells who or what the sentence is about, like <em>My cat</em>. The <strong>predicate</strong> tells what the subject did, like <em>slept in the sun</em>.</p>\n</div>\n' +
    H('Your turn: sort the halves', 'Four true sentences from Chapter 3 were cut in half. Tap a half. Then tap <b>Subject</b> or <b>Predicate</b>.') + sort +
    H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') +
    journal('Put a subject and a predicate from the sort together to make a new sentence that is true about Chapter 3.'),
    sub='Who or what, and what they did')

ssort = ('<div class="sort-game" id="spellSort"><div class="sort-bank" id="sortBank">\n' +
         ''.join('<span class="sort-chip" data-group="%s" onclick="pickSortChip(this)">%s</span>\n' % (g, w)
                 for g, w in [('e', 'broke'), ('c', 'slid'), ('e', 'slide'), ('c', 'trip'), ('c', 'stuck'), ('e', 'stone'), ('c', 'drum'), ('e', 'shine')]) +
         '</div><div class="sort-columns">\n'
         '<div class="sort-col"><div class="sort-col-header" style="background:linear-gradient(135deg,#55C8E8,#7FD8F0);">Silent e: long vowel</div><div class="sort-col-drop" data-col="e" onclick="dropSortChip(this,\'e\')"></div></div>\n'
         '<div class="sort-col"><div class="sort-col-header" style="background:linear-gradient(135deg,#55C8E8,#7FD8F0);">Closed: short vowel</div><div class="sort-col-drop" data-col="c" onclick="dropSortChip(this,\'c\')"></div></div>\n'
         '</div><div class="sort-score" id="sortScore"></div></div>\n')
p.set_body('🔠 Spelling: Long vowels and silent-e review',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti listen to the vowel', 'Tap <b>Play</b>. Say each word with Opti and listen to the vowel.') + host('demo', 'spell') +
    H('Try one together', 'Say both words out loud. Then tap your answer.') + host('guess', 'spell') +
    '<div class="dol-answer" id="spellNotice">\n<p><strong>The pattern:</strong> When a word ends in a <strong>silent e</strong>, the vowel before it says its <strong>name</strong>. With no silent e, a consonant closes the vowel in, so it stays <strong>short</strong>.</p>\n</div>\n' +
    H('Your turn: sort the words', 'Say each word. Tap it. Then tap <b>Silent e</b> or <b>Closed</b>.') + ssort +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'spell'),
    newtitle='🔠 Spelling: Vowel patterns', sub='Silent e or closed?')

p.drop_activity('🪶 Writing Connection')   # merged into Writer's Workshop

# ── Reading ──
p.set_body('📕 Read: Chapter 3', read_body(
    'Read the Pause and Think question first. Then read all of Chapter 3 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Stanley goes up, up, up into the sky, being a kite.</strong> How does Stanley feel right now? How do you think Arthur feels, holding the spool? Say it out loud.',
    'Chapter 3', 'Open your book to Chapter 3. Read the whole chapter. It ends with Mr. and Mrs. Lambchop talking about the boys.'),
    sub='Stanley the Kite')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'How does Stanley become a kite? Tell the steps in order.',
    'What goes wrong at the park? Whose fault is it, and why?', 'At the park, ... It is ...’s fault because ...',
    'How does the kite day change how Stanley and Arthur feel about each other?', 'After the kite day, Stanley ... Arthur ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 3 &middot; DRAFT',
    ww_head('start your story right in the moment', 2) +
    H('Your plan', 'Here’s your story map and your plan. Don’t see them? That’s okay. Think about how your story starts.') + host('carry') +
    H('Clara writes her beginning', 'Tap <b>Play</b>. Watch Clara fix her first sentence. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which start pulls you in?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: write your beginning', 'Write the beginning of your story in 2 or 3 sentences. Start right in the moment, with something you did or saw.') +
    box('journal-writing', 'My beginning', 'I ...', 'dot-writing', 130, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 3 &middot; Draft', sub='Start in the moment')

p.save()
