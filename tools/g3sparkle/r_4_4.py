#!/usr/bin/env python3
"""Refresh 1 · Lesson 4.4 (Flat Stanley extension: story vs. real world, the whole week). Reads git HEAD, writes
~/g3w01/pristine.

Day 4: Word Study is Opti's reminder, then practice. Show What You Know is vocabulary.

Accuracy and copyright pass:
  - DOL: the model was the book's "Shame on them" lines (405) and the fix-it put new words in Mrs. Lambchop's mouth.
    Both are now original sentences (a book title is a proper noun too).
  - Morphology dice were self-check only, with an extra text box. Now a "real prefix or just letters?" spotter
    (pretty, press, prize, prey…), with a reason for every wrong tap.
  - Vocabulary had four graded-looking sentence boxes; now Quick Match plus one Show What You Know.
  - Grammar: "new York City" made the tap ambiguous (one word to tap, three to fix). Now one-word names.
  - Spelling "transformer" was tap-to-reveal only, and stray, float and train were answers elsewhere this week.
    Now "find the misspelled word", with a reason for every wrong tap.
  - Read like a writer misquoted Mrs. Lambchop (it dropped "for that matter"); it now uses her first sentence
    exactly (9 words, line 405-406).
  - Writer's Workshop was titled PUBLISH! and had a 6th box (reflection). The arc map puts "hear it and fix it"
    here; publishing is week 5."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-4-4-extension-compare.html'
p = Page(F)

common(p, [
    'I answered both questions in full sentences.',
    'I read my whole story out loud and fixed what sounded wrong.',
    'I wrote my Show What You Know about a vocabulary word.',
    'I copied my work and pasted it in Canvas.'], GATHER)

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers know the difference between <strong>fiction</strong> (a made-up story) and <strong>informational text</strong> (true facts). This week you read both about the same topics.',
    [('Feel clue:', 'What did Flat Stanley help you feel or imagine?'),
     ('Learn clue:', 'What did this week’s articles help you learn that’s true?')],
    'Write one thing the story helped you imagine, and one true fact you learned from an article.'),
    sub='Fiction and true texts')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Stanley', 'Stanley is a name, so it gets a capital letter.') + ' and ' +
    hl('Arthur', 'Arthur is a name, so it gets a capital letter.') + ' live in a big ' +
    hl('city.', 'City could be any city, so it stays small. The sentence ends with a period.'),
    'flat stanley was written by jeff brown',
    '<strong><em>F</em></strong><em>lat <strong>S</strong>tanley</em> was written by <strong>J</strong>eff <strong>B</strong>rown<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

i, k = p.activity('🪶 Poetry')
p.s = p.s[:i] + p.s[i:k].replace('<div class="activity-body">', '<div class="activity-body">\n' + do('Read the poem out loud two times. The second time, read the last line slowly, like it’s the most important part.'), 1) + p.s[k:]

# ── Word Study (Day 4: Opti's reminder, then practice) ──
MORPH = [('mspot1', ['pretty', 'preheat', 'press'], 'preheat'), ('mspot2', ['prize', 'prepay', 'pretzel'], 'prepay'),
         ('mspot3', ['prey', 'precious', 'preschool'], 'preschool'), ('mspot4', ['preview', 'prefer', 'present'], 'preview')]
mg = '<div class="spotter-game" id="morphSpot">\n' + ''.join(spot_rows([r], label='Tap the word where <strong>pre</strong> means <strong>before</strong>.') for r in MORPH) + '</div>\n'
p.set_body('🌱 Morphology: Prefix pre- means before',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: real prefix, or just letters?', 'Read the three words. Cover the <b>pre</b> in each one. Tap the word where a real word is left, and pre means before.') + mg,
    newtitle='🌱 Morphology: The prefix pre', sub='Real prefix, or just letters?')

vm = match_grid('vocabMatch', 'matchGrid', 'matchClick', [
    ('airmail', 'Mail that travels on an airplane.'), ('insurance', 'A promise to pay you back if something gets lost or broken.'),
    ('expensive', 'Costing a lot of money.'), ('postcard', 'A card with a picture that you mail without an envelope.')], order='BDAC')
p.set_body("🔤 Vocabulary: This Week's Words",
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + vm +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Pick one of this week’s mail words. Tell what it means in your own words. Then use it in a sentence.', placeholder='My word: ... It means ... My sentence: ...'),
    newtitle='🔤 Vocabulary', sub='Four words about mail')

GR = [('gspot1', 'The letter came from california last week.', 'california'), ('gspot2', 'We followed the river to texas.', 'texas.'),
      ('gspot3', 'My brother arthur wrote the address.', 'arthur'), ('gspot4', 'We drove to miami for the game.', 'miami')]
gg = '<div class="spotter-game" id="grammarGame">\n' + ''.join(spot_rows([(r, s_.split(), a)], fn='gramSpotFix') for r, s_, a in GR) + '</div>\n'
p.set_body('✏️ Grammar: Proper nouns and capitalization',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice"><p><strong>Remember:</strong> Every name gets a capital letter: people, places, pets, months and book titles.</p></div>\n' +
    H('Your turn: find the name that needs a capital', 'One word in each sentence is a name, but it starts with a small letter. Tap it.') + gg +
    journal('Write the four names the right way, with capital letters.'),
    newtitle='✏️ Grammar: Proper nouns', sub='Find the name that needs a capital')

SP = [('spell1', ['bait', 'throa', 'tray'], 'throa'), ('spell2', ['groan', 'stai', 'paid'], 'stai'),
      ('spell3', ['main', 'bowt', 'grow'], 'bowt'), ('spell4', ['playn', 'foam', 'sway'], 'playn')]
sg = '<div class="spotter-game" id="spellGame">\n' + ''.join(spot_rows([r], label='Tap the word that is spelled <strong>wrong</strong>.') for r in SP) + '</div>\n'
p.set_body('🔠 Spelling: Vowel teams ai/ay and oa/ow',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the misspelled word', 'Read the three words. One uses the wrong vowel team. Tap it.') + sg +
    journal('Write the four misspelled words the right way.'),
    newtitle='🔠 Spelling: Vowel teams', sub='Find the misspelled word')

# ── Reading ──
art = article('Fiction or True? What’s the Difference?', '📚', [
    'This week you read <em>Flat Stanley</em> again, and you read true articles about mail, maps and museums. One is fiction, and the others are informational text. What’s the difference?',
    '<strong>Fiction</strong> is a story that comes from the author’s imagination. It has <strong>characters</strong>, like Stanley, Arthur and Mr. Dart. It has a <strong>setting</strong>, like the Lambchops’ home or the Famous Museum. And it has a <strong>plot</strong>: a problem, and how it gets solved. Fiction can have things that could never really happen, like a boy getting mailed in an envelope!',
    '<strong>Informational text</strong> gives true facts about a topic. It doesn’t have made-up characters or a plot. It might have a title, headings, facts and pictures that help you learn. This week’s articles taught you true facts about how mail travels, how maps work and how museums keep art safe.',
    'Here’s the interesting part: a story and an article can be about the same topic. <em>Flat Stanley</em> has mail, a long trip and a museum. The articles told you the real facts about those same things.',
    'Good readers ask: What’s the same? What’s different? What did the story help me <em>feel</em>, and what did the article help me <em>learn</em>?'])
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence</div><div class="task-sentence">&ldquo;It is wrong to dislike people for their shapes.&rdquo;</div></div>\n'
      + sayit('This is from Chapter 5. Mrs. Lambchop says it after kids make fun of Stanley. What does she mean?')
      + '<p>The author could have just told you the lesson. Instead, he lets Mrs. Lambchop say it to Stanley. When a character says it, it sounds like a real mom talking to her son, and you remember it better.</p>\n'
      + sayit('Is there a lesson someone in your family always tells you?')
      + journal('Write a lesson in a character’s own words. For example: <em>“Always say thank you,” Grandpa told me.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Whole Book + Extensions',
    do('Read the Pause and Think question first. Then read the article. Stop at the question and say your answer out loud.', 'read') +
    '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
    '<p class="socratic-q"><strong>Stop after the part about informational text.</strong> Name one thing you learned only from the story, and one thing you learned only from an article this week. Say it out loud.</p></div>\n</div></div>\n' + art + rw,
    newtitle='📕 Read: Fiction or True?', sub='The story and this week’s articles')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the story and the articles.',
    'What does Mrs. Lambchop say about people who look different?',
    'Pick one article from this week. Tell one way it’s the same as Flat Stanley, and one way it’s different.', 'The article about ... is the same as Flat Stanley because ... It’s different because ...',
    'What is one lesson from Flat Stanley that you can use in real life? Tell why.', 'One lesson is ... I can use it when ...'),
    newtitle='📖 Story and Articles', sub='Answer in full sentences. Use details from the story and the articles.')

p.set_body('Writer&rsquo;s Workshop: Week 4 &middot; PUBLISH!',
    ww_head('read your whole story out loud and fix what sounds wrong', 3) +
    H('Your draft and your changes', 'Here’s your draft and everything you revised this week. Don’t see them? That’s okay. Get out your story from last week.') + host('carry') +
    H('Clara reads hers out loud', 'Tap <b>Play</b>. Listen to Clara catch a mistake by hearing it. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one sounds wrong?', 'Read all three out loud. Then tap the one that sounds wrong.') + host('guess', 'ww') +
    H('Your turn: your revised story', 'Type your whole story, with this week’s changes in it. Read it out loud, or tap 🔊 Hear your writing. Fix anything that sounds wrong. Then tap ↔ Before and after to see how it grew.') +
    box('journal-writing', 'My revised story', 'I ...', 'dot-writing', 220, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 4 &middot; Revise', sub='Hear it and fix it')

# Header quote: was a misquote (it dropped "for that matter").
old = 'It is wrong to dislike people for their shapes. Or their religion, or the color of their skin.'
assert p.s.count(old) == 1
p.s = p.s.replace(old, 'It is wrong to dislike people for their shapes.')

p.save()
