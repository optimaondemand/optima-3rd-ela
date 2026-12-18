#!/usr/bin/env python3
"""Refresh 1 · Lesson 2.4 (Flat Stanley, Chapters 1-2 review). Reads git HEAD, writes ~/g3w01/pristine.

Day 4: Word Study is Opti's reminder, then practice. Show What You Know is vocabulary: the four "Your sentence" boxes
become one graded box (two words, one sentence each).

Accuracy and copyright pass (flat_stanley_text.txt, Ch. 1 = lines 45-81, Ch. 2 = 84-155):
  - DOL: the model was two book sentences, "Stanley had a fine time in California. When the visit was over, the
    Jeffreys returned him…" (lines 148-149), and the fix-it reworded line 134. Both are now original sentences.
  - Vocabulary: the worked example for grating was a full sentence for one of the four words students have to
    write, so it gave an answer away. It's gone; Opti's example uses a word that isn't on the page.
  - Grammar: museum is a Chapter 3 place, so it became sidewalk (Chapter 2). The reveal text changes to match.
  - Spelling dice: flat, cup and bone were already 2.1 sort answers. New dice words, with one open syllable (me).
  - The old Read like a Reader / Writer / Mimic had 3 text boxes; now say-it and journal lines around the scope's
    mentor sentence, "Arthur got jealous and tried to slide under a door, but he just banged his head." (line 91)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-2-4-stanley-ch2-response.html'
p = Page(F)

common(p, [
    'I answered both chapter questions in full sentences.',
    'I checked my plan and wrote one fix.',
    'I wrote my own sentences with two of our words.',
    'I copied my work and pasted it in Canvas.'], GATHER)

# ── Warm-Up ──
p.set_body('✏️ Daily Oral Language', dol_body(
    hl('Stanley', 'The name of a person, so it starts with a capital letter.') + ' went all the way to ' +
    hl('California', 'The name of a place, so it starts with a capital letter.') + ' in an ' +
    hl('envelope.', 'Envelope is a noun, but not a name, so it stays lowercase. The sentence ends with a period.'),
    'thomas jeffrey lives in california',
    '<strong>T</strong>homas <strong>J</strong>effrey lives in <strong>C</strong>alifornia<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

i, k = p.activity('🪶 Poetry')
p.s = p.s[:i] + p.s[i:k].replace('<div class="activity-body">', '<div class="activity-body">\n' + do('Read the poem out loud two times. The second time, read it with expression, like you’re telling a friend.'), 1) + p.s[k:]

# ── Word Study (Day 4: review; Show What You Know is vocabulary) ──
mm = p.get('id="morphMatch"')
for a, b in [('rebuild', 'remake'), ('>build<', '>make<'), ('reread', 'reset'), ('>read<', '>set<'), ('refill', 'retie'), ('>fill<', '>tie<'), ('retell', 'relearn'), ('>tell<', '>learn<')]:
    assert mm.count(a) == 1, a; mm = mm.replace(a, b)
p.set_body('🌱 Morphology: Prefix re- means again',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its base word', 'Tap a word that starts with re. Then tap the base word hiding inside it.') + mm,
    newtitle='🌱 Morphology: The prefix re', sub='Match words to their base words')

p.set_body("🔤 Vocabulary: This Week's Words",
    do('Tap Opti: today’s goal and listen.') +
    '<div class="callout callout-info"><span class="callout-icon">📚</span><p><strong>Our Chapter 2 words:</strong> <strong>grating</strong> (metal bars that cover a hole) &middot; <strong>envelope</strong> (a paper cover for mailing letters) &middot; <strong>valuable</strong> (worth a lot, or very important) &middot; <strong>limber</strong> (able to bend and move easily)</p></div>\n' +
    H('Show what you know', 'Pick two of our words. Write your own sentence for each one.') +
    swyk('Pick two of our words. Write your own sentence for each one. Make each sentence show what the word means.', placeholder='1. ...&#10;2. ...'),
    newtitle='🔤 Vocabulary', sub='Write your own sentences')

g = p.get('id="grammarGame"')
assert g.count('>museum<') == 1
g = g.replace('>museum<', '>sidewalk<')
gb = body_of(p, '✏️ Grammar')
rev = re.search(r'<button class="dol-check-btn"[^>]*>[^<]*See the four fixes</button>\s*<div class="dol-answer" id="(\w+)">.*?</div>', gb, re.S)
assert rev, 'no four-fixes reveal'
reveal = ('<button class="dol-check-btn" onclick="document.getElementById(\'%s\').classList.toggle(\'show\')">🔍 See the four fixes</button>\n'
          '<div class="dol-answer" id="%s"><p><em>fell</em> and <em>slid</em> are verbs, not nouns. <em>doctor</em> and <em>sidewalk</em> are nouns, not verbs. '
          'Here’s a quick test: can you put <em>the</em> in front of it? <em>The sidewalk</em> works. <em>The fell</em> doesn’t.</p></div>\n' % (rev.group(1), rev.group(1)))
p.set_body('✏️ Grammar: Nouns and verbs',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the wrong label', 'Someone labeled these words and got one label wrong in each row. Tap the wrong label.') + g + reveal +
    journal('Write the four words with the right labels. For example: <em>board: noun</em>.'),
    sub='Fix the wrong labels')

sp = body_of(p, '🔠 Spelling')
dice = sp[sp.find('<div style="text-align:center;margin:14px 0;">'):]
old = re.search(r'var spellDice=\[.*?\];', dice, re.S).group(0)
new = ('var spellDice=[{w:"trim",s:"CVC &middot; closed &middot; short <em>i</em>"},{w:"smile",s:"CVCe &middot; silent e &middot; long <em>i</em>"},'
       '{w:"step",s:"CVC &middot; closed &middot; short <em>e</em>"},{w:"globe",s:"CVCe &middot; silent e &middot; long <em>o</em>"},'
       '{w:"me",s:"open &middot; ends with the vowel &middot; long <em>e</em>"},{w:"plum",s:"CVC &middot; closed &middot; short <em>u</em>"}];')
dice = dice.replace(old, new).replace('Is it CVC or CVCe? Is the vowel short or long?', 'Is it CVC, CVCe or open? Is the vowel short or long?')
p.set_body('🔠 Spelling: CVC, CVCe, open/closed syllable review',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: roll the dice', 'Tap <b>Roll the dice</b>. Say the word out loud. Decide if it’s CVC, CVCe or open, and if the vowel is short or long. Then tap to check.') + dice,
    newtitle='🔠 Spelling: CVC, CVCe and open syllables', sub='Roll, say and decide')

# ── Reading ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers look back at the characters, the setting and the problem, and notice what changed.',
    [('Problem or help?', 'In Chapter 1, being flat was a problem. In Chapter 2, did being flat help anyone?'),
     ('Setting clue:', 'Name every place Stanley goes in Chapters 1 and 2.')],
    'Write one way being flat is a problem for Stanley, and one way it helps.'),
    sub='Look back at both chapters')

i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence</div><div class="task-sentence">&ldquo;Arthur got jealous and tried to slide under a door, but he just banged his head.&rdquo;</div></div>\n'
      + sayit('What does Arthur do when he sees Stanley slide under a door?')
      + '<p>The author doesn’t stop at <em>Arthur got jealous</em>. He shows what Arthur <strong>did</strong>: he tried it, and he banged his head. You can picture it, and it’s funny.</p>\n'
      + sayit('What do Arthur’s actions show that the word <em>jealous</em> alone doesn’t?')
      + journal('Write a sentence about someone who wanted what another person had. Tell what they <em>did</em>. For example: <em>My sister got jealous and tried on my skates, but they were way too big.</em>'))
p.set_body('📕 Read: Chapters 1–2 Review', read_body(
    'Read the Pause and Think question first. Then skim Chapters 1 and 2 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Stanley is mailed from the box on the corner.</strong> The setting is about to change from the Lambchops’ home to California. Which characters stay behind? Say it out loud.',
    'Chapters 1–2 review', 'Open your book. Skim Chapters 1 and 2. Look for the characters, the settings and the problems.') + rw,
    sub='Look back at both chapters')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Retell Chapters 1 and 2 out loud first. Then answer the two questions in full sentences. Use details from the book.',
    'Retell Chapters 1 and 2 in order. Use <em>First</em>, <em>Next</em>, <em>Then</em> and <em>Finally</em>.',
    'How does the Lambchop family help Stanley? Give one example from Chapter 1 and one from Chapter 2.', 'In Chapter 1, ... In Chapter 2, ...',
    'Do you think Stanley is happy being flat? Use a detail from the book to explain.', 'I think Stanley is ... because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 2 &middot; DRAFT',
    ww_head('check your plan before you write', 1) +
    H('Your whole plan', 'Here’s everything you planned this week. Don’t see it? That’s okay. Think about your story now.') + host('carry') +
    H('Clara checks her plan', 'Tap <b>Play</b>. Listen to Clara read her plan out loud and fix one thing. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: check Clara’s plan', 'Read each one. Tap <b>Yes</b> or <b>Not yet</b>.') + host('guess', 'ww') +
    H('Your turn: fix one thing', 'Read your plan out loud. Find one thing to fix. Type your fix, and tell why you made it.') +
    box('journal-writing', 'One fix to my plan', 'My fix: ...&#10;I made it because ...', 'dot-writing', 110, True) +
    H('Check your plan', 'Tap each line that is true for your plan.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 2 &middot; Plan', sub='Check your plan')

p.save()
