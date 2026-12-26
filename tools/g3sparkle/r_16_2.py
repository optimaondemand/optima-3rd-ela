#!/usr/bin/env python3
"""Refresh 1 · Lesson 16.2 (The Tale of Despereaux, compare week: reread Chapters 22 and 40, different paths). Reads git
HEAD, writes ~/g3w01/pristine.

Day 2: Word Study is Opti's reminder, then practice. Show What You Know is grammar.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 22 = lines 2247-2305, Ch. 40 = 4064-4195):
  - DOL model and fix-it were summaries ("Despereaux grew braver with every chapter…") that taught the contrast comma;
    now original sentences with talking and a list.
  - Copywork printed the "abnormal, inordinate interest in illumination" sentence (Ch. 16, Day 1's chapter); now a
    locating phrase from Ch. 22: "Such was the fate of Chiaroscuro. His heart was broken."
  - Poetry: Sandburg's "Fog" was 9.4's poem, and the page's "four poems you have met" named Lowell's "moon" and Pound's
    "faces" as two kinds without the refreshed weeks' list. Now Carl Sandburg, "Window" (Chicago Poems, 1916, public
    domain), a free-verse poem about dark and light. Day 4 sorts the poems met in weeks 8-16.
  - Vocabulary repeated "scurried" and the week's cards; Day 2 has reread words: encountered, lopsided (Ch. 22),
    clasped, ignored (Ch. 40).
  - Read like a writer: "…they heal themselves in a crooked and lopsided way, as if sewn together by a careless
    craftsman." (Ch. 22). The 3 RWM boxes become say-it and journal lines.
  - The grammar spotter and spelling games had no reasons; now one tap per row, with reasons.
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "If you want me… I will be in the dungeon, in the darkness." (Ch. 22)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-16-2-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I drafted my paragraph comparing Despereaux and Roscuro.',
    'I wrote my Show What You Know about commas in talking and lists.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will reread Chapters 22 and 40 of <em>The Tale of Despereaux</em> and compare the <em>choices</em> Roscuro and Despereaux make.',
    'Grammar:': 'I will find where a <em>comma</em> is missing in talking or in a list.',
    'Spelling:': 'I will name the first syllable as <em>closed</em>, <em>open</em> or <em>silent e</em>.'})
quote_strip(p, '&ldquo;If you want me&hellip; I will be in the dungeon, in the darkness.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 22')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Two characters can face the same problem and make <strong>different choices</strong>. Good readers compare those choices. Both Despereaux and Roscuro are hurt badly. Watch what each one does next.',
    [('Roscuro clue:', 'In Chapter 22, Roscuro’s heart is broken. What does he decide he wants?'),
     ('Despereaux clue:', 'In Chapter 40, Despereaux’s father asks him to forgive him. What does Despereaux choose?')],
    'Write what Roscuro chooses and what Despereaux chooses. Then write how their choices are different.'),
    sub='Different choices')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Grandma', 'Grandma is used as a name, and it starts the sentence, so it has a capital.') + ' asked' +
    hl(', &ldquo;', 'A comma comes after asked, before the talking starts.') + 'Do you want soup' +
    hl(',', 'A comma comes after each thing in the list, except the last one.') + ' bread' +
    hl(', or', 'Put a comma before or, the word that joins the last thing.') + ' ' +
    hl('salad?&rdquo;', 'It’s a question, so the question mark goes inside the quotation marks.'),
    'mom said bring your hat gloves and boots',
    '<strong>M</strong>om said<strong>, &ldquo;B</strong>ring your hat<strong>,</strong> gloves<strong>,</strong> and boots<strong>.&rdquo;</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 22. Find the sentences <strong>&ldquo;Such was the fate of Chiaroscuro. His heart was broken.&rdquo;</strong> Copy them.</div></div>\n' +
    journal('Copy them. Then write about a time a friend felt sad, and one kind thing someone did to help, like <em>Ana felt left out, so Mia asked her to play.</em>') +
    sayit('In Chapter 40, Despereaux feels as if his heart will break in two. What does each one do with a hurting heart?'),
    sub='Your best handwriting')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 &ldquo;Window&rdquo; by Carl Sandburg (1916)</div>\n'
        '<p style="font-size:18px;">Night from a railroad car window<br>Is a great, dark, soft thing<br>Broken across with slashes of light.</p>\n'
        '<p style="font-size:15px;color:#5A6888;"><strong>Slashes</strong> are long, quick lines.</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the poem out loud two times. Picture looking out a train window at night.') + POEM +
    '<p>Some poems <strong>rhyme</strong>: the line endings sound alike, like <em>air</em> and <em>where</em> in Longfellow’s arrow poem. Other poems are <strong>free verse</strong>: they don’t rhyme or keep a steady beat. Look at the last words of Sandburg’s lines: <em>window</em>, <em>thing</em>, <em>light</em>. Do they rhyme?</p>\n' +
    sayit('Is “Window” rhymed or free verse? How do you know? Then: the night is dark with slashes of light. Which character does that remind you of?'),
    sub='Free verse or rhymed verse?')

# ── Word Study (Day 2: Opti's reminder, then practice) ──
p.set_body('🌱 Morphology: -est',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Cover the est, and find the base word. Then tap what it means.') +
    match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick',
               [('oldest', 'the most old'), ('tallest', 'the most tall'), ('coldest', 'the most cold'), ('quickest', 'the most quick')], order='CADB'),
    newtitle='🌱 Morphology: Suffix est', sub='Match each word to its meaning')

VOC = [('encountered', 'Came upon; met by surprise.'), ('lopsided', 'Crooked, with one side higher or bigger than the other.'),
       ('clasped', 'Held tightly together.'), ('ignored', 'Paid no attention to.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('encountered', '🥄', '&hellip;Roscuro <strong>encountered</strong> the queen&rsquo;s royal soupspoon lying on the floor.', VOC[0][1]) +
         flip_card('lopsided', '💔', '&hellip;they heal themselves in a crooked and <strong>lopsided</strong> way, as if sewn together by a careless craftsman.', VOC[1][1]) +
         flip_card('clasped', '🙏', '&ldquo;Will you forgive me?&rdquo; He <strong>clasped</strong> his front paws together and looked at his son.', VOC[2][1]) +
         flip_card('ignored', '🙉', 'Lester <strong>ignored</strong> the Head Mouse. &ldquo;Son,&rdquo; he said, &ldquo;please.&rdquo;', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='BDAC'),
    sub='Four words from Chapters 22 and 40')

GROWS = [('gspot1', ['Gregory', 'said', '“Stories', 'are', 'light.”'], 'said'),
         ('gspot2', ['The', 'king', 'had', 'a', 'guitar', 'a', 'crown,', 'and', 'a', 'castle.'], 'guitar'),
         ('gspot3', ['“I', 'want', 'a', 'crown”', 'said', 'Mig.'], 'crown”'),
         ('gspot4', ['The', 'Pea', 'saw', 'mice', 'rats,', 'and', 'a', 'knight.'], 'mice')]
p.set_body('✏️ Grammar: Review: dialogue and commas',
    do('Tap Opti: today’s goal and listen.') +
    '<div class="dol-answer show" id="gramNotice"><p><strong>Remember:</strong> A comma separates talking from <em>said</em>: <em>Mom said, “Sit.”</em> and <em>“Sit,” said Mom.</em> In a list, a comma goes after each thing except the last: <em>cats, dogs, and fish</em>.</p></div>\n' +
    H('Your turn: where’s the missing comma?', 'Each sentence is missing one comma. Tap the word that needs a comma right after it.') +
    '<div class="spotter-game" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Commas have two jobs. Tell both jobs. Then write one sentence with talking and a list, like something the princess might say.', placeholder='One job is ... The other job is ... “...,” said the princess.'),
    newtitle='✏️ Grammar: Commas in talking and lists', sub='Find the missing comma')

SROWS = [('spell1', ['closed', 'open', 'silent e'], 'closed'), ('spell2', ['closed', 'open', 'silent e'], 'open'),
         ('spell3', ['closed', 'open', 'silent e'], 'silent e'), ('spell4', ['closed', 'open', 'silent e'], 'open')]
LBL = ['<strong>can</strong> in <strong>can · dy</strong>', '<strong>ro</strong> in <strong>ro · bot</strong>',
       '<strong>hope</strong> in <strong>hope · ful</strong>', '<strong>ze</strong> in <strong>ze · ro</strong>']
p.set_body('🔠 Spelling: Review syllable types: closed, open, silent-e',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: name the syllable', 'Say the word. Look at the bold syllable. Tap closed, open or silent e.') +
    '<div class="spotter-game g3-chips" id="spellGame">\n' +
    ''.join('<p style="font-size:17px;margin:10px 0 2px;">%s</p>\n' % LBL[i] + spot_rows(SROWS[i:i + 1]) for i in range(4)) + '</div>\n',
    newtitle='🔠 Spelling: Three kinds of syllables', sub='Name the syllable')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s words. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s words (Chapter 22)</div><div class="task-sentence">&ldquo;&hellip;they heal themselves in a crooked and lopsided way, as if sewn together by a careless craftsman.&rdquo;</div></div>\n'
      + sayit('What picture do you see? What would something look like if it were sewn together carelessly?')
      + '<p>A heart can’t really be sewn. The author <strong>compares</strong> Roscuro’s heart to something stitched by someone who didn’t care: crooked, lumpy, not quite right. That picture tells you more than <em>he was still upset</em> ever could.</p>\n'
      + sayit('In Chapter 40, Despereaux’s heart almost breaks in two. What does he do to save it?')
      + journal('Write a sentence that compares a feeling to something you can see, using <em>as if</em>, like <em>My stomach flipped, as if a fish were swimming inside.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Comparison', read_body(
    'Read the Pause and Think question first. Then reread Chapters 22 and 40 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop at the end of Chapter 22, when Roscuro leaves for the dungeon.</strong> His heart was broken. What two things does he say he will have? Say it out loud.',
    'Reread: Chapters 22 and 40', 'Open your book to Chapter 22 and read it again. It’s short. Then turn to Chapter 40 and read it again: Despereaux comes home to the Mouse Council and his father.',
    deco='💔', book='The Tale of Despereaux') + rw,
    sub='Different Paths')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'In Chapter 22, what does Roscuro put on his head?',
    'Both Roscuro and Despereaux are hurt. What does each one choose to do next? Use a detail from Chapter 22 and one from Chapter 40.', 'Roscuro chooses ... Despereaux chooses ...',
    'The author says Despereaux forgave his father to save his own heart. How is that different from what Roscuro does with his broken heart?', 'Despereaux ... but Roscuro ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 16 &middot; COMPARE',
    ww_head('draft a paragraph: how they are alike, then how they are different', 1, COMPARE) +
    H('Your lists', 'Here are the lists you made last time. Don’t see them? That’s okay. Think of one way they’re alike and one way they’re different.') + host('carry') +
    H('Clara drafts her paragraph', 'Tap <b>Play</b>. Watch Clara turn her lists into sentences with both and but. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which word fits?', 'Read Clara’s sentence. Then tap the word that fits the blank.') + host('guess', 'ww') +
    H('Your turn: draft your paragraph', 'Start with how they’re alike, using both. Then tell how they’re different, using but. Put in a chapter for each detail.') +
    box('journal-writing', 'My comparison draft', 'Despereaux and Roscuro are alike in some ways. Both ... (Chapter ...)&#10;But they are different. Despereaux ..., but Roscuro ... (Chapter ...)', 'dot-writing', 200, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 16 &middot; Compare', sub='Draft')

p.save()
