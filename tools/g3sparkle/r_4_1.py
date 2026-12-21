#!/usr/bin/env python3
"""Refresh 1 · Lesson 4.1 (Flat Stanley extension: real mail; Day 1 of week 4). Reads git HEAD, writes
~/g3w01/pristine.

Day 1 of the week: Word Study teaches (Opti's goal → watch → try one together → your turn → So the rule is…).
Show What You Know is morphology. Week 4 has no new chapter: each day pairs a part of Flat Stanley with a short
informational article written for this course.

Accuracy and copyright pass (Planning docs/flat_stanley_text.txt; the mailing part of Ch. 2 = lines 125-155):
  - DOL: the model was the book's "Thomas Jeffrey had lettered it…" line (150) and the fix-it copied line 136.
    Both are now original sentences, true to Chapter 2.
  - Copywork printed 33 words of the book (lines 136-137); now a locating phrase.
  - Vocabulary: two "book" sentences were misquotes, and envelope was a week 2 word. The set is now airmail,
    insurance, expensive, postcard. Insurance and expensive use short real excerpts with a What's happening line;
    airmail and postcard use original sentences (the book has no postcard).
  - Article: "318 million pieces of mail every day" was a 2023 figure and the volume keeps falling; it now says
    hundreds of millions (facts.usps.com). "Truck, train, or even airplane" → truck or airplane. Mules: only Supai,
    Arizona (USPS). Rewritten in plain words, bigger type.
  - Chapter questions: "What did the Jeffreys do to keep Stanley safe" isn't in the article or today's reading,
    and "How is a letter different from a chapter" doesn't match the skill. Now about the article and comparing.
  - The Writing Connection (a postcard from Stanley) merges into Writer's Workshop."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-4-1-extension-letters.html'
p = Page(F)

common(p, [
    'I answered both questions in full sentences.',
    'I added a detail to one part of my story.',
    'I wrote my Show What You Know about the prefix pre.',
    'I copied my work and pasted it in Canvas.'], GATHER)

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers <strong>compare</strong> a story with a true article about the same topic. They look for what is the <strong>same</strong> and what is <strong>different</strong>.',
    [('Same clue:', 'Find one thing about mail that is true in the story and in the article.'),
     ('Different clue:', 'Find one thing that happens in the story that could never happen in real life.')],
    'Write one thing that is the same and one thing that is different about mail in the story and the article.'),
    sub='Compare a story and a true article')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Stanley', 'A person’s name is a proper noun, so it starts with a capital letter.') + ' got a letter from ' +
    hl('Thomas', 'Thomas is a name, so it gets a capital letter.') + ' in ' +
    hl('California.', 'California is the name of a state, so it gets a capital. The sentence ends with a period.'),
    'the jeffreys sent stanley home by airmail',
    '<strong>T</strong>he <strong>J</strong>effreys sent <strong>S</strong>tanley home by airmail<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 2. Find where the Lambchops get Stanley ready to mail. The sentence starts <strong>&ldquo;They had to put a great many stamps&hellip;&rdquo;</strong></div></div>\n' +
    journal('Copy the whole sentence. It’s long, so look for the comma that splits it into two parts. California is a name, so check its capital letter.') +
    sayit('Why was mailing Stanley cheaper than buying him a ticket?'),
    sub='Your best handwriting')

# ── Word Study (Day 1 teaches) ──
mn = p.get('id="morphNotice"')
fill = p.get('id="fillinGame"')
p.set_body('🌱 Morphology: Prefix pre- means before',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti take apart a word', 'Tap <b>Play</b>. Watch Opti find the part at the front of a word.') + host('demo', 'morph') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'morph') + mn + '\n' +
    H('Your turn: build the word', 'Put <b>pre</b> on the front of each word. Type the new word. Then tap <b>Check My Answers</b>.') + fill +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('In your own words, what does <em>pre</em> mean? Write one word that starts with <em>pre</em>, and tell what it means.', placeholder='Pre means ... For example, ...') +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'morph'),
    newtitle='🌱 Morphology: The prefix pre', sub='Pre at the front means before')

def card(word, emoji, sentence, meaning):
    return ('<div class="vocab-decode-item">\n<div class="decode-sentence" style="margin-bottom:10px;">%s</div>\n'
            '<div class="flip-card" onclick="this.classList.toggle(\'flipped\')"><div class="flip-card-inner"><div class="flip-card-front"><div class="fc-emoji">%s</div><div class="fc-word">%s</div><div class="fc-tap">think first, then tap</div></div>'
            '<div class="flip-card-back"><div class="fc-word-back">%s</div><div class="fc-def">%s</div></div></div></div></div>\n' % (sentence, emoji, word, word, meaning))
VOC = [('insurance', 'A promise to pay you back if something gets lost or broken.'), ('expensive', 'Costing a lot of money.'),
       ('airmail', 'Mail that travels on an airplane.'), ('postcard', 'A card with a picture on one side that you mail without an envelope.')]
match = ('<div class="callout callout-info" style="margin-top:16px;"><span class="callout-icon">🎯</span><p><strong>Quick Match:</strong> Tap a word, then tap its meaning.</p></div>\n'
         '<div class="match-game" id="vocabMatch"><div class="match-grid" id="matchGrid">\n' +
         ''.join('<div class="match-item is-word" data-match="%s" onclick="matchClick(this)">%s</div>\n<div class="match-item" data-match="%s" onclick="matchClick(this)">%s</div>\n' % (k, w, k2, m2)
                 for (k, (w, m)), (k2, (w2, m2)) in zip(zip('ABCD', VOC), zip('CADB', [VOC[2], VOC[0], VOC[3], VOC[1]]))) +
         '</div><div class="match-feedback" id="matchFeedback">✨ All matched!</div></div>\n')
p.set_body("🔤 Vocabulary: This Week's Words",
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti figure out a word', 'Tap <b>Play</b>. Watch Opti use the story and a smaller word to figure out <b>insurance</b>.') + host('demo', 'vocab') +
    H('Try one together: hunt for clues', 'Read the sentence. Tap the clue. Then tap what you think <b>expensive</b> means.') +
    '<div class="vocab-grid">\n' + card('expensive', '💲', '&ldquo;A round-trip train or airplane ticket to California is very <strong>expensive</strong>,&rdquo; he said.', VOC[1][1]) + '</div>\n' +
    H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') +
    '<div class="vocab-grid">\n' +
    card('airmail', '✈️', 'Grandma’s letter came from Italy by <strong>airmail</strong>, so it flew over the ocean on an airplane.', VOC[2][1]) +
    card('postcard', '🏞️', 'Dad sent us a <strong>postcard</strong> from the beach with a picture of the ocean on the front.', VOC[3][1]) +
    '</div>\n' + match +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'vocab'),
    newtitle='🔤 Vocabulary', sub='Four words about mail')

gsort = mix_bank(p.get('id="gramSort"'), [0, 4, 5, 1, 2, 6, 7, 3])
gsort = re.sub(r'\s*<div class="swyk">.*$', '', gsort, flags=re.S) if '<div class="swyk">' in gsort else gsort
p.set_body('✏️ Grammar: Proper nouns and capitalization',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Clara and Opti find the names', 'Tap <b>Play</b>. Watch Opti help Clara fix the capitals in her sentence.') + host('demo', 'gram') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice">\n<p><strong>The Rule:</strong> A <strong>proper noun</strong> is the name of one special person, place or thing, like <em>Maya</em> or <em>Texas</em>. It starts with a capital letter. A <strong>common noun</strong>, like <em>girl</em> or <em>state</em>, does not.</p>\n</div>\n' +
    H('Your turn: sort the nouns', 'Tap a word. Then tap <b>Capital letter</b> or <b>No capital</b>.') + gsort + '\n' +
    H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') +
    journal('Write a sentence with one proper noun and one common noun in it. For example, a sentence about your town and your street.'),
    newtitle='✏️ Grammar: Proper nouns', sub='Names get capital letters')

ss = mix_bank(p.get('id="spellSort"'), [3, 9, 0, 6, 10, 4, 1, 7, 11, 2, 8, 5])
p.set_body('🔠 Spelling: Vowel teams ai/ay and oa/ow',
    do('Tap Opti: today’s goal and listen.') +
    H('Watch Opti find the vowel team', 'Tap <b>Play</b>. Say each word with Opti and look at the two vowels.') + host('demo', 'spell') +
    H('Try one together', 'Read the question. Then tap your answer.') + host('guess', 'spell') +
    '<div class="dol-answer" id="spellNotice">\n<p><strong>The pattern:</strong> In a <strong>vowel team</strong>, two letters make one long sound. <strong>ai</strong> and <strong>ay</strong> say long a. <strong>oa</strong> and <strong>ow</strong> say long o. Use <strong>ai</strong> and <strong>oa</strong> in the middle of a word, and <strong>ay</strong> and <strong>ow</strong> at the end.</p>\n</div>\n' +
    H('Your turn: sort the words', 'Say each word. Tap it. Then tap the vowel team it uses.') + ss +
    H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', 'spell'),
    newtitle='🔠 Spelling: Vowel teams', sub='ai, ay, oa and ow')

p.drop_activity('🪶 Writing Connection')   # merged into Writer's Workshop

# ── Reading ──
art = article('How Does Mail Really Travel?', '📬', [
    'In <em>Flat Stanley</em>, Mr. and Mrs. Lambchop mail Stanley to California in a big envelope. It works because Stanley is flat. But how does a real letter get from one place to another?',
    '<strong>First</strong>, you drop your letter in a mailbox. A mail carrier picks it up and takes it to a post office. There, big machines sort the mail by ZIP code. A ZIP code is a number that tells which town and neighborhood the letter is going to.',
    '<strong>Next</strong>, the letter travels. A letter going far away might ride in a truck or fly on an airplane. Mail that flies on an airplane is called <strong>airmail</strong>.',
    '<strong>Then</strong> a mail carrier brings the letter to the right house. Most carriers walk or drive trucks. At the bottom of the Grand Canyon, in a tiny village called Supai, mules still carry the mail!',
    'The United States Postal Service handles hundreds of millions of pieces of mail every day: letters, postcards, magazines and packages.',
    'Of course, real people can’t travel by mail. Envelopes hold flat things, like letters, cards and photos. Packages can hold bigger things, but there are limits on how big and heavy they can be. That’s why Stanley’s trip could only happen in a story.'])
p.set_body('📕 Read: Extension Text',
    do('Read the Pause and Think question first. Then read the article. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Stop after the part about the mules.</strong> Tell the three steps a real letter takes, from the mailbox to a house. Then tell how Stanley’s trip was different. Say it out loud.</p></div>\n</div></div>\n' + art,
    newtitle='📕 Read: How Does Mail Really Travel?', sub='A true article about mail')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the article and the story.',
    'What happens to a letter after you drop it in a mailbox?',
    'Find one fact in the article that shows a real person couldn’t be mailed like Stanley.', 'The article says ... That means ...',
    'How is the article different from Flat Stanley? Tell two differences.', 'The article ..., but Flat Stanley ... Also, ...'),
    newtitle='📖 Story and Article', sub='Answer in full sentences. Use details from the article and the story.')

p.set_body('Writer&rsquo;s Workshop: Week 4 &middot; REVISE',
    ww_head('add a detail where your reader can’t picture it', 3) +
    H('Your draft', 'Here’s the draft you wrote last week. Don’t see it? That’s okay. Think about your story from beginning to end.') + host('carry') +
    H('Clara adds a detail', 'Tap <b>Play</b>. Watch Clara find a spot her reader can’t picture. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: where does Clara’s detail fit?', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: add a detail', 'Pick one part of your draft. Type it below with one new detail added: something you saw, heard or felt.') +
    box('journal-writing', 'My revised part', 'I ...', 'dot-writing', 140, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 4 &middot; Revise', sub='Add a detail')

# Header quote: was 15 words of line 150.
old = '&ldquo;Thomas Jeffrey had lettered it &ldquo;Valuable&rdquo; and &ldquo;Fragile&rdquo; and &ldquo;This End Up&rdquo; on both sides.&rdquo;'
assert p.s.count(old) == 1
p.s = p.s.replace(old, '&ldquo;Stanley had a fine time in California.&rdquo;')

p.save()
