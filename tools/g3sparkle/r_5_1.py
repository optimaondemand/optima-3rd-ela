#!/usr/bin/env python3
"""Refresh 1 · Lesson 5.1 (Flat Stanley: whole-book summary; Day 1 of week 5). Reads git HEAD, writes
~/g3w01/pristine.

Day 1 of the week: Word Study teaches (Opti's goal → watch → try one together → your turn → So the rule is…).
Show What You Know is morphology. Vocabulary is a review: one word from each of weeks 1-4.

Accuracy and copyright pass (Planning docs/flat_stanley_text.txt, whole book):
  - DOL: the model was a book line (115) and the fix-it said the Chief of Police phoned Mr. Lambchop and thanked
    Stanley. In the book, Stanley gets a medal in the Chief's office (line 383). Both are now original sentences.
  - Copywork printed the book's last two sentences (461, 15 words); now a locating phrase.
  - Vocabulary: the week 3 card, "Arthur got jealous and tried to slide under a door, but he just banged his head",
    never happens; it's now an original sentence. The week 1 and week 2 cards were 21 and 25 words of the book; they
    now use short real excerpts with a What's happening line.
  - Pause and Think: the red shirt and blue trousers are real (line 220), so it stays.
  - Sorts listed chips group by group; now mixed, with plain column names ("sounds like t" instead of "ed=/t/").
  - The Writing Connection (describe your ending) merges into Writer's Workshop.
  - Writer's Workshop was a final copy; the arc map puts editing capitals and end marks here."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-5-1-review-summary.html'
p = Page(F)

common(p, [
    'I answered both questions in full sentences.',
    'I fixed the capitals and end marks in my story.',
    'I wrote my Show What You Know about the ending ed.',
    'I copied my work and pasted it in Canvas.'], GATHER)

def card(word, emoji, sentence, meaning):
    return ('<div class="vocab-decode-item">\n<div class="decode-sentence" style="margin-bottom:10px;">%s</div>\n'
            '<div class="flip-card" onclick="this.classList.toggle(\'flipped\')"><div class="flip-card-inner"><div class="flip-card-front"><div class="fc-emoji">%s</div><div class="fc-word">%s</div><div class="fc-tap">think first, then tap</div></div>'
            '<div class="flip-card-back"><div class="fc-word-back">%s</div><div class="fc-def">%s</div></div></div></div></div>\n' % (sentence, emoji, word, word, meaning))

def sort_game(gid, bank_id, score_id, pick, drop, cols, chips, total=None):
    """cols: [(key, header)], chips: [(key, word)] in display order"""
    return ('<div class="sort-game" id="%s"%s><div class="sort-bank"%s>\n' % (gid, ' data-total="%d" data-placed="0"' % total if total else '', ' id="%s"' % bank_id if bank_id else '') +
            ''.join('<span class="sort-chip" data-group="%s" onclick="%s">%s</span>\n' % (k, pick, w) for k, w in chips) +
            '</div><div class="sort-columns">\n' +
            ''.join('<div class="sort-col"><div class="sort-col-header" style="background:linear-gradient(135deg,#55C8E8,#7FD8F0);">%s</div><div class="sort-col-drop" data-col="%s" onclick="%s"></div></div>\n' % (h, k, drop % (k,)) for k, h in cols) +
            '</div><div class="sort-score" id="%s"></div></div>\n' % score_id)

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers <strong>summarize</strong> when they finish a story. A summary tells only the most important events, in order. It leaves out the small details, even the funny ones.',
    [('Big event clue:', 'Find an event that changed the whole story. Without it, the story wouldn’t make sense.'),
     ('Small detail clue:', 'Find a detail you liked that you could leave out. The story still makes sense without it.')],
    'Write the three most important events in Flat Stanley, in order.'),
    sub='Summarize the most important events')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Stanley', 'Stanley is a name, so it gets a capital letter.') + ' got a medal from the ' +
    hl('Chief of Police.', 'Chief of Police is a title for one special person, so its big words get capitals. The sentence ends with a period.'),
    'arthur blew up stanley with a pump',
    '<strong>A</strong>rthur blew up <strong>S</strong>tanley with a pump<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentences in your book. Copy them into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to the very last page of Chapter 5. Find the last two sentences, right before The End. The first one starts <strong>&ldquo;It had been&hellip;&rdquo;</strong></div></div>\n' +
    journal('Copy both sentences. Lambchops is a family name, so check its capital letter.') +
    sayit('Why do you think the author ends the whole book with everyone asleep?'),
    sub='Your best handwriting')

# ── Word Study (Day 1 teaches) ──
mn = p.get('id="morphNotice"')
fill = p.get('id="fillinGame"')
p.set_body('🌱 Morphology: Suffix -ed shows past action',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti take apart a word', 'Tap <b>Play</b>. Watch Opti find the part at the end of a word.') + host('demo', 'morph') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'morph') + mn + '\n' +
    H('Your turn: build the word', 'Put <b>ed</b> on the end of each word. Type the new word. Then tap <b>Check My Answers</b>.') + fill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('In your own words, what does <em>ed</em> at the end of a word tell you? Write one word that ends with <em>ed</em>.', placeholder='Ed tells me ... For example, ...') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'morph'),
    newtitle='🌱 Morphology: The ending ed', sub='Ed means it already happened')

VOC = [('marvel', 'To be amazed or surprised by something.'), ('measurements', 'How tall, wide or thick something is.'),
       ('jealous', 'Wanting what someone else has.'), ('expensive', 'Costing a lot of money.')]
p.set_body("🔤 Vocabulary: Words We've Met Before",
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti remember a word', 'Tap <b>Play</b>. Watch Opti use the story to remember what <b>marvel</b> means.') + host('demo', 'vocab') +
    H('Try one together: hunt for clues', 'Read the sentence. Tap the clue. Then tap what <b>measurements</b> means.') +
    '<div class="vocab-grid">\n' + card('measurements', '📐', '&ldquo;&hellip;told his nurse to take Stanley&rsquo;s <strong>measurements</strong>. Mrs. Lambchop wrote them down.&rdquo;', VOC[1][1]) + '</div>\n' +
    H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') +
    '<div class="vocab-grid">\n' +
    card('jealous', '😒', 'When my sister got a new bike, I felt <strong>jealous</strong>, because I wanted one too.', VOC[2][1]) +
    card('expensive', '💲', '&ldquo;A round-trip train or airplane ticket to California is very <strong>expensive</strong>,&rdquo; he said.', VOC[3][1]) +
    '</div>\n' +
    '<div class="callout callout-info" style="margin-top:16px;"><span class="callout-icon">🎯</span><p><strong>Quick Match:</strong> Tap a word, then tap its meaning.</p></div>\n' +
    match_grid('vocabMatch', 'matchGrid', 'matchClick', VOC) +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'vocab'),
    newtitle='🔤 Vocabulary: Words We’ve Met Before', sub='One word from each week')

gs = sort_game('gramSort', None, 'gramSort-score', "gramSortPick(this,'gramSort')", "gramSortDrop(this,'%s','gramSort')",
               [('a', 'Already happened'), ('b', 'Happening now')],
               [('a', 'kicked'), ('b', 'opens'), ('b', 'kicks'), ('a', 'painted'), ('a', 'opened'), ('b', 'paints'), ('a', 'cleaned'), ('b', 'cleans')], total=8)
p.set_body('✏️ Grammar: Past-tense verbs',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Clara and Opti fix the verbs', 'Tap <b>Play</b>. Watch Opti help Clara tell her story in the past.') + host('demo', 'gram') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice">\n<p><strong>The Rule:</strong> A <strong>past-tense verb</strong> tells about something that already happened. Most past-tense verbs end with <strong>ed</strong>: <em>I jump</em> (now), <em>I jumped</em> (yesterday).</p>\n</div>\n' +
    H('Your turn: sort the verbs', 'Say each verb. Tap it. Then tap <b>Already happened</b> or <b>Happening now</b>.') + gs +
    H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') +
    journal('Write one sentence about something you did yesterday. Then write its past-tense verb.'),
    newtitle='✏️ Grammar: Past-tense verbs', sub='Already happened, or happening now?')

ss = sort_game('spellSort', 'sortBank', 'sortScore', 'pickSortChip(this)', "dropSortChip(this,'%s')",
               [('ed=/t/', 'Sounds like <b>t</b>'), ('ed=/d/', 'Sounds like <b>d</b>'), ('ed=/ĕd/', 'Extra beat: <b>ed</b>')],
               [('ed=/t/', 'walked'), ('ed=/ĕd/', 'wanted'), ('ed=/d/', 'called'), ('ed=/t/', 'jumped'), ('ed=/d/', 'mailed'),
                ('ed=/ĕd/', 'landed'), ('ed=/d/', 'played'), ('ed=/t/', 'helped')])
p.set_body('🔠 Spelling: Three sounds of -ed',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti listen to the ending', 'Tap <b>Play</b>. Say each word with Opti and listen to the very end.') + host('demo', 'spell') +
    H('Try one together', 'Say the word out loud. Then tap your answer.') + host('guess', 'spell') +
    '<div class="dol-answer" id="spellNotice">\n<p><strong>The pattern:</strong> The ending <strong>ed</strong> is always spelled the same, but it makes three sounds. Sometimes it sounds like <strong>t</strong> (jumped). Sometimes it sounds like <strong>d</strong> (called). After a t or a d, it adds a whole extra beat: <strong>ed</strong> (want-ed).</p>\n</div>\n' +
    H('Your turn: sort the words', 'Say each word out loud. Tap it. Then tap the sound the ending makes.') + ss +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'spell'),
    newtitle='🔠 Spelling: Three sounds of ed', sub='t, d or an extra beat?')

p.drop_activity('🪶 Writing Connection')   # merged into Writer's Workshop

# ── Reading ──
p.set_body('📕 Look Back: The Whole Book',
    do('Read the Pause and Think question first. Then flip back through your book. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Flip back to Chapter 3, where Stanley is the kite.</strong> Two things happen: Stanley flies high above the trees, and he’s wearing a red shirt and blue trousers. Which one belongs in a summary? Why can you leave out the other one? Say it out loud.</p></div>\n</div></div>\n'
    '<div class="open-book-wrap"><div class="open-book-cover"></div><div class="open-book-spine"></div><div class="open-book-pages-3"></div><div class="open-book-pages-2"></div><div class="open-book-pages-1"></div>\n'
    '<div class="open-book"><div class="open-book-left"><div class="open-book-left-deco">📬</div></div>\n'
    '<div class="open-book-right"><div class="open-book-title"><em>Flat Stanley</em></div><div style="height:10px;"></div>\n'
    '<div class="open-book-chapter" style="font-size:14px;color:#7A88A8;font-style:normal;font-family:\'Nunito\',sans-serif;font-weight:700;">The whole book</div>\n'
    '<div class="open-book-prompt" style="margin-top:8px;">No new chapter today. Keep your book beside you and flip back through it: Ch. 1 the bulletin board · Ch. 2 being flat · Ch. 3 the kite · Ch. 4 the museum thieves · Ch. 5 Arthur’s good idea.</div></div></div></div>\n',
    newtitle='📕 Look Back: The Whole Book', sub='Find the most important events')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What are the three most important events in Flat Stanley?',
    'Write a summary of Flat Stanley in 3 or 4 sentences. Tell who it’s about, the problem, the big events and the ending.', 'Flat Stanley is about ... First, ... Then ... In the end, ...',
    'Name one small detail you left out of your summary. Why could you leave it out?', 'I left out ... because ...'),
    newtitle='📖 Book Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 5 &middot; PUBLISH',
    ww_head('fix the capitals and end marks', 4) +
    H('Your revised story', 'Here’s the story you revised last week. Don’t see it? That’s okay. Get out your story from last week.') + host('carry') +
    H('Clara edits her story', 'Tap <b>Play</b>. Watch Clara and Opti fix her capitals and end marks. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which line is ready?', 'Read all three. Then tap the one with every capital and end mark right.') + host('guess', 'ww') +
    H('Your turn: edit your story', 'Type your story below. Check each sentence: a capital at the start, a capital on every name and on I, and an end mark at the end. Tap 👓 Opti’s glasses for help.') +
    box('journal-writing', 'My edited story', 'I ...', 'dot-writing', 220, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 5 &middot; Publish', sub='Edit: capitals and end marks')

# Header quote: was 18 words of line 448.
old = 'There stood Stanley Lambchop as he used to be, as if he had never been flat at all.'
assert p.s.count(old) == 1
p.s = p.s.replace(old, '&hellip;as if he had never been flat at all.')

p.save()
