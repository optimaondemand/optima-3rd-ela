#!/usr/bin/env python3
"""Refresh 1 · Lesson 12.4 (The Tale of Despereaux, Chapters 37-38). Reads git HEAD, writes ~/g3w01/pristine.

Day 4: Word Study is Opti's reminder, then practice. Show What You Know is vocabulary.

Accuracy and copyright pass (despereaux_ocr.txt; Ch. 37 = lines 3730-3915, Ch. 38 = 3916-3985):
  - Copywork printed a book passage; now a locating phrase ("Do you know what it means to be empathetic?", Ch. 38).
  - Poetry repeated Day 2's poem. The scope's Day 4 line is "showing something you cannot see", so it's now Robert
    Louis Stevenson, "The Wind" (A Child's Garden of Verses, 1885, public domain), first stanza.
  - Roscuro's threats ("you will bleed") aren't quoted; the lessons say Mig holds a knife and the Pea is taken to the
    dungeon.
  - Morphology and spelling dice were self-check only; lists emptied. Morphology is a pick-the-word spotter and spelling
    a syllable sort, both with reasons.
  - Vocabulary repeated the week's cards; Day 4 has Chapter 37-38 words: annoyed, defiant (Ch. 37), sorrow and
    empathy (Ch. 38), with flip cards, a Quick Match and the Show What You Know.
  - Read like a writer keeps the book's sentence "She concentrated on containing the rage that was leaping up inside of
    her." (Ch. 37, 13 words); the 3 RWM boxes become say-it and journal lines. ("Recognised" on the old page is now
    American spelling.)
  - 7 questions + 2 pause boxes became 1 say-it + 2 graded.
  - Header quote: "I have not forgotten you." (Ch. 37)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-12-4-despereaux.html'
p = Page(F)
chip_rows(p)

common8(p, [
    'I answered both chapter questions in full sentences.',
    'I read my whole story out loud and checked the setting.',
    'I wrote my Show What You Know with two of this week’s words.',
    'I fixed the Daily Oral Language sentence.',
    'I copied my work and pasted it in Canvas.'])
objectives8(p, {
    'Reading:': 'I will read Chapters 37 and 38 of <em>The Tale of Despereaux</em> and tell how the setting makes the Pea’s journey feel.',
    'Grammar:': 'I will pick the line of <em>dialogue</em> that is punctuated right.',
    'Spelling:': 'I will clap the <em>syllables</em> in long words with suffixes.'})
quote_strip(p, '&ldquo;I have not forgotten you.&rdquo;', '&mdash; Kate DiCamillo, <em>The Tale of Despereaux</em>, Chapter 37')

p.rep(re.search(r"var diceWords=\[.*?\];?", p.s, re.S).group(0).rstrip(';'), 'var diceWords=[]')
p.rep(re.search(r"var spellDice=\[.*?\];?", p.s, re.S).group(0).rstrip(';'), 'var spellDice=[]')

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice how a <strong>setting can make you feel</strong> something. In these chapters, the whole castle is dark and asleep, and only one candle is lit.',
    [('Dark clue:', 'Who is asleep in the castle while the Pea is taken?'),
     ('Light clue:', 'What is the only light, and what does it shine on?')],
    'Write two details about the dark, sleeping castle. Then write how they make you feel.'),
    sub='A setting that makes you feel')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('“Are', 'Quotation marks go before the first spoken word. It starts with a capital.') + ' you ' +
    hl('ready?”', 'The question mark goes inside the closing quotation marks.') + ' asked ' +
    hl('Coach.', 'Coach is used as a name here, so it needs a capital. The sentence ends with a period.'),
    'i found it shouted ana',
    '<strong>&ldquo;I</strong> found it<strong>!&rdquo;</strong> shouted <strong>A</strong>na<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 38. Find the question <strong>&ldquo;Do you know what it means to be empathetic?&rdquo;</strong> Copy it and the four words after it.</div></div>\n' +
    journal('Copy them. Then explain empathy in your own words, and give an example from your own life.') +
    sayit('Even while she’s being taken to the dungeon, what does the Pea think about Mig?'),
    sub='Your best handwriting')

POEM = ('<div class="task-box" style="font-size:18px;line-height:1.9;">'
        '<div class="task-label">🪶 &ldquo;The Wind&rdquo; by Robert Louis Stevenson (1885), first stanza</div>\n'
        '<p style="font-size:18px;">I saw you toss the kites on high<br>And blow the birds about the sky;<br>And all around I heard you pass,<br>Like ladies&rsquo; skirts across the grass&mdash;<br>O wind, a-blowing all day long,<br>O wind, that sings so loud a song!</p></div>\n')
p.set_body('🪶 Poetry',
    do('Read the poem out loud two times. Listen for the rhyming pairs.') + POEM +
    '<p>You can’t see the wind. So the poet shows you what it <strong>does</strong>: it tosses kites, blows birds and swishes the grass. And he rhymes the lines in pairs: <strong>high</strong> and <strong>sky</strong>, <strong>pass</strong> and <strong>grass</strong>, <strong>long</strong> and <strong>song</strong>.</p>\n' +
    sayit('Name three things the wind does in this poem. How do they help you “see” the wind?'),
    sub='Showing something you cannot see')

# ── Word Study (Day 4: Opti's reminder, then practice) ──
MROWS = [('mspot1', ['louder', 'loudly'], 'loudly'), ('mspot2', ['singer', 'singing'], 'singer'),
         ('mspot3', ['taller', 'tallest'], 'tallest'), ('mspot4', ['painful', 'painless'], 'painless')]
p.set_body('🌱 Morphology: base + suffix',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: pick the word that fits', 'Read the meaning. Both words have the same base word. Tap the one with the right suffix.') +
    '<div class="spotter-game g3-chips" id="morphGame">\n' +
    '<p style="font-size:17px;margin:10px 0 2px;">in a loud way</p>\n' + spot_rows(MROWS[:1]) +
    '<p style="font-size:17px;margin:10px 0 2px;">one who sings</p>\n' + spot_rows(MROWS[1:2]) +
    '<p style="font-size:17px;margin:10px 0 2px;">the most tall</p>\n' + spot_rows(MROWS[2:3]) +
    '<p style="font-size:17px;margin:10px 0 2px;">without pain</p>\n' + spot_rows(MROWS[3:]) + '</div>\n',
    newtitle='🌱 Morphology: Base word + suffix', sub='Pick the right suffix')

VOC = [('annoyed', 'A little angry or bothered.'), ('defiant', 'Standing up to someone; refusing to give in.'),
       ('sorrow', 'Deep sadness.'), ('empathy', 'Understanding how someone else feels.')]
cards = ('<div class="vocab-grid">\n' +
         flip_card('annoyed', '😤', '&ldquo;Whatever for?&rdquo; said the princess in an <strong>annoyed</strong> tone.', VOC[0][1]) +
         flip_card('defiant', '😠', 'The Pea raised her head slowly. Her eyes were <strong>defiant</strong>. She stared at the rat.', VOC[1][1]) +
         flip_card('sorrow', '😢', '&hellip;a tremendous <strong>sorrow</strong>, a deep sadness that her mother was dead&hellip;', VOC[2][1]) +
         flip_card('empathy', '💞', '&hellip;&ldquo;Poor, poor Mig. What must it be like to want something that desperately?&rdquo; That, reader, is <strong>empathy</strong>.', VOC[3][1]) +
         '</div>\n')
p.set_body('🔤 Vocabulary',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Read each sentence. Say the word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC, order='CADB') +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Use two of this week’s words in sentences about the Pea. Pick from <em>annoyed</em>, <em>defiant</em>, <em>sorrow</em> and <em>empathy</em>.', placeholder='The Pea ...'),
    sub='Words from Chapters 37 and 38')

GROWS = [('gspot1', ['“Mig?” she said.', '“Mig” she said?'], '“Mig?” she said.'),
         ('gspot2', ['“I don’t know you” she said.', '“I don’t know you,” she said.'], '“I don’t know you,” she said.'),
         ('gspot3', ['The Pea whispered, “I have not forgotten.”', 'The Pea whispered “i have not forgotten.”'], 'The Pea whispered, “I have not forgotten.”'),
         ('gspot4', ['“Put on your crown,” said mig.', '“Put on your crown,” said Mig.'], '“Put on your crown,” said Mig.')]
p.set_body('✏️ Grammar: Punctuating dialogue',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: which one is right?', 'Each line is about the Pea and Mig. Read both. Tap the one that’s punctuated right.') +
    '<div class="spotter-game g3-chips" id="grammarGame">\n' + spot_rows(GROWS) + '</div>\n' +
    journal('Write a short talk between the Pea and Mig: two lines, punctuated the right way.'),
    newtitle='✏️ Grammar: Punctuating dialogue', sub='Pick the right one')

ssort = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
                  [('2', '2 syllables'), ('3', '3 syllables')],
                  [('3', 'wonderful'), ('2', 'playful'), ('2', 'harmless'), ('3', 'excitement'), ('2', 'statement'), ('3', 'powerful'), ('2', 'fitness'), ('3', 'beautiful')])
p.set_body('🔠 Spelling: Multisyllabic words with familiar suffixes',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: clap and sort', 'Say each word out loud and clap the beats. Tap the word. Then tap <b>2 syllables</b> or <b>3 syllables</b>.') + ssort,
    newtitle='🔠 Spelling: Long words with suffixes', sub='Clap the syllables')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence (Chapter 37)</div><div class="task-sentence">&ldquo;She concentrated on containing the rage that was leaping up inside of her.&rdquo;</div></div>\n'
      + sayit('The Pea has just recognized the rat. Who is he, and why is she so angry?')
      + '<p>The author says the Pea’s anger is <strong>leaping up</strong> inside her, like a flame or an animal. You can feel how hard it is to hold it in. The Pea doesn’t yell. She works hard to stay calm on the outside.</p>\n'
      + sayit('What does the Pea do with her body to keep the anger in?')
      + journal('Write a sentence where a feeling moves inside a character, like the Pea’s rage leaping up. For example: <em>Worry crawled around in Sam’s stomach.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Ch. 37&ndash;38', read_body(
    'Read the Pause and Think question first. Then read Chapters 37 and 38 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Roscuro asks the Pea, “Do you know me, Princess?”</strong> Does she know him? What is he wearing on his head? Say it out loud.',
    'Chapters 37 and 38', 'Open your book to Chapter 37. Read Chapters 37 and 38. Chapter 38 ends as the Pea is led down into the dark of the dungeon.',
    deco='🕯️', book='The Tale of Despereaux') + rw,
    sub='The Princess Is Taken')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What is the Pea dreaming about when Mig wakes her up?',
    'As they go down the stairs, everyone in the castle is asleep. How does the dark, sleeping castle make this part of the story feel?', 'The sleeping castle makes it feel ... because ...',
    'The author says the Pea’s heart has dark parts and light parts. Name one of each.', 'One dark part is ... One light part is ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 12 &middot; REVISE',
    ww_head('read your whole story and check the setting', 3, FICTION) +
    H('Your setting revisions', 'Here’s everything you revised this week. Don’t see it? That’s okay. Think about where and when your story happens.') + host('carry') +
    H('Clara reads her story out loud', 'Tap <b>Play</b>. Watch Clara read her story and find a spot with no setting. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: check Clara’s story', 'Read each line. Tap <b>Yes</b> or <b>Not yet</b>.') + host('guess', 'ww') +
    H('Your turn: your revised story', 'Write your whole story with all your revisions in it. Then read it out loud. Can your reader picture where and when each part happens?') +
    box('journal-writing', 'My revised story', 'My whole story, with the setting added ...', 'dot-writing', 200, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 12 &middot; Revise', sub='Read it all and check')

p.save()
