#!/usr/bin/env python3
"""Refresh 1 · Lesson 4.2 (Flat Stanley extension: maps). Reads git HEAD, writes ~/g3w01/pristine.

Day 2: Word Study is Opti's reminder, then practice (no re-teaching). Show What You Know is grammar.

Accuracy and copyright pass:
  - DOL: the model was the book's Ralph Jones line (176-177) and the fix-it was Mr. Jones's wallpaper line (178-179).
    Both are now original sentences, true to the book (the Jeffreys moved to California, line 125).
  - Morphology match listed each word right above its own meaning, which gave every answer away. Now mixed, with
    new words (precut, presoak) so Day 2 isn't a copy of Day 1.
  - Vocabulary "Context Detective" quoted the book with words added ("They put stamps on the envelope…" isn't a book
    sentence) and asked about postcard under the envelope sentence. Day 2 is now Quick Match only.
  - Grammar: "The sandwich was packed by Lambchop" was a strange claim (the book's egg-salad sandwich, line 138, went
    in the envelope). New rows have one-word proper nouns.
  - Spelling rows mixed two different questions; now each row is "tap the right spelling".
  - Article: a cross-country car trip is "more than a day" of driving was misleading (it's about 40 hours, so most
    families take four or five days). The flight is five or six hours. Plainer words, bigger type.
  - Read like a writer keeps the scope's mentor sentence, "He told it to Mr. Dart." (5 words, line 272): a very
    short sentence for a big moment. The old 3 RWM text boxes become say-it and journal lines."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-4-2-extension-maps.html'
p = Page(F)

common(p, [
    'I answered both questions in full sentences.',
    'I added what someone said to my story, with quotation marks.',
    'I wrote my Show What You Know about proper nouns.',
    'I copied my work and pasted it in Canvas.'], GATHER)

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers <strong>compare</strong> a story with a true text. A map is a true text too. It shows you things a story doesn’t.',
    [('Story clue:', 'What does the story tell you about Stanley’s trip that a map can’t?'),
     ('Map clue:', 'What could a map show you about Stanley’s trip that the story doesn’t?')],
    'Write one thing the story tells you, and one thing a map could show you.'),
    sub='Compare a story and a map')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Thomas', 'Thomas is a person’s name, so it starts with a capital letter.') + ' and his family moved to ' +
    hl('California.', 'California is the name of a state, so it gets a capital. The sentence ends with a period.'),
    'stanley lives far from california',
    '<strong>S</strong>tanley lives far from <strong>C</strong>alifornia<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

i, k = p.activity('🪶 Poetry')
p.s = p.s[:i] + p.s[i:k].replace('<div class="activity-body">', '<div class="activity-body">\n' + do('Read the poem out loud two times. The second time, read it like you’re telling a friend about a trip.'), 1) + p.s[k:]

# ── Word Study (Day 2: Opti's reminder, then practice) ──
mm = match_grid('morphMatch', 'morphMatchGrid', 'morphMatchClick', [
    ('preview', 'look at before'), ('pregame', 'before the game'), ('precut', 'cut before'), ('presoak', 'soak in water before')])
p.set_body('🌱 Morphology: Prefix pre- means before',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word that starts with pre. Then tap what it means.') + mm,
    newtitle='🌱 Morphology: The prefix pre', sub='Match each pre word to its meaning')

vm = match_grid('vocabMatch', 'matchGrid', 'matchClick', [
    ('airmail', 'Mail that travels on an airplane.'), ('insurance', 'A promise to pay you back if something gets lost or broken.'),
    ('expensive', 'Costing a lot of money.'), ('postcard', 'A card with a picture that you mail without an envelope.')], order='DCAB')
p.set_body("🔤 Vocabulary: This Week's Words",
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + vm,
    newtitle='🔤 Vocabulary', sub='Four words about mail')

gg = '<div class="spotter-game" id="grammarGame">\n' + ''.join(
    spot_rows([(rid, s_.split(), a)]) for rid, s_, a in [
        ('gspot1', 'Arthur held the kite string.', 'Arthur'), ('gspot2', 'The big envelope went to California.', 'California.'),
        ('gspot3', 'My family drove to Texas.', 'Texas.'), ('gspot4', 'Our dog Rusty sleeps all day.', 'Rusty')]) + '</div>\n'
p.set_body('✏️ Grammar: Proper nouns and capitalization',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice"><p><strong>Remember:</strong> A <strong>proper noun</strong> is the name of one special person, place or thing. It starts with a capital letter.</p></div>\n' +
    H('Your turn: tap the proper noun', 'Read each sentence. Tap the word that is a name.') + gg +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Write a sentence with two proper nouns in it: a person’s name and a place. Then write the two proper nouns.', placeholder='My sentence: ... The proper nouns are ... and ...'),
    newtitle='✏️ Grammar: Proper nouns', sub='Find the names')

sg = '<div class="spotter-game" id="spellGame">\n' + spot_rows(
    [('spell1', ['chayn', 'chain'], 'chain'), ('spell2', ['spray', 'sprai'], 'spray'),
     ('spell3', ['gowt', 'goat'], 'goat'), ('spell4', ['snow', 'snoa'], 'snow')],
    label='Tap the word that is spelled the right way.') + '</div>\n'
p.set_body('🔠 Spelling: Vowel teams ai/ay and oa/ow',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: pick the right spelling', 'Say the word. Is the long sound in the middle or at the end? Then tap the right spelling.') + sg,
    newtitle='🔠 Spelling: Vowel teams', sub='Middle or end?')

# ── Reading ──
art = article('Maps: How We Find Our Way', '🗺️', [
    'In <em>Flat Stanley</em>, Stanley goes all the way to California to visit his friend Thomas Jeffrey. The book never says how far that is. A map can help you find out.',
    'A <strong>map</strong> is a flat drawing of a place, as if you were a bird looking down from the sky. Maps can show countries, states, cities, streets, rivers and oceans.',
    'Most maps have a <strong>compass rose</strong>. It shows the four directions: north, south, east and west. Many maps also have a <strong>key</strong>. The key tells you what each picture or color on the map means. For example, a blue line might be a river.',
    'On a map of the United States, California is on the west side, next to the Pacific Ocean. The book doesn’t say where Stanley lives. But a trip all the way across the country is about 2,500 miles! An airplane flies it in about five or six hours. A car trip takes about 40 hours of driving, so most families take four or five days.',
    'There are different kinds of maps. A road map shows highways and streets. A map of the land shows mountains, rivers and lakes. Many people use maps on a phone, which can even tell you when to turn.',
    'A story helps you feel what a trip was like. A map shows you where it went and how far.'])
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence</div><div class="task-sentence">&ldquo;He told it to Mr. Dart.&rdquo;</div></div>\n'
      + sayit('This is from Chapter 4. Stanley just had his big idea to catch the thieves. Why is this sentence so short?')
      + '<p>This is a big moment, because Stanley’s idea will catch the thieves. But the author uses only six words. A short sentence makes you stop and notice it, like a drumbeat.</p>\n'
      + sayit('Find another big moment in Flat Stanley. Could you tell it in one short sentence?')
      + journal('Write one very short sentence about a big moment in your life. For example: <em>Then the phone rang.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Extension Text',
    do('Read the Pause and Think question first. Then read the article. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Stop after the part about 2,500 miles.</strong> The book never says how far Stanley went. Does knowing it could be 2,500 miles change how you think about his trip in an envelope? Say why.</p></div>\n</div></div>\n' + art + rw,
    newtitle='📕 Read: Maps: How We Find Our Way', sub='A true article about maps')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the article and the story.',
    'What do a compass rose and a map key help you do?',
    'Why did Mr. Lambchop decide to mail Stanley instead of buying a ticket? Use the story.', 'Mr. Lambchop mailed Stanley because ...',
    'What could a map show you about Stanley’s trip that the story doesn’t? Tell two things.', 'A map could show ... It could also show ...'),
    newtitle='📖 Story and Article', sub='Answer in full sentences. Use details from the article and the story.')

p.set_body('Writer&rsquo;s Workshop: Week 4 &middot; EDIT',
    ww_head('add what someone said, with quotation marks', 3) +
    H('Your draft', 'Here’s your draft and the part you revised last time. Don’t see them? That’s okay. Think about who was there in your story.') + host('carry') +
    H('Clara adds what Mom said', 'Tap <b>Play</b>. Watch Clara add talking to her story. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: fix the quotation marks', 'Read all three. Then tap the one that’s right.') + host('guess', 'ww') +
    H('Your turn: add what someone said', 'Pick a spot in your story where someone talked. Type that sentence with their exact words in quotation marks.') +
    box('journal-writing', 'My sentence with talking', '“...,” Mom said.', 'dot-writing', 120, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 4 &middot; Revise', sub='Add what someone said')

p.save()
