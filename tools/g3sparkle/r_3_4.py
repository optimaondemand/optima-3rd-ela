#!/usr/bin/env python3
"""Refresh 1 · Lesson 3.4 (Flat Stanley, whole-book discussion and review). Reads git HEAD, writes ~/g3w01/pristine.

Day 4: Word Study is Opti's reminder, then practice. Show What You Know is vocabulary.

Accuracy and copyright pass (flat_stanley_text.txt, whole book):
  - DOL: the model was the book's "GEORGE!" lines (453) and the fix-it put new words in Stanley's mouth that he
    never says to Arthur. Both are now original sentences.
  - Morphology dice were self-check only, with a 6th graded-looking box. Now a spotter: real prefix un, or just the
    letters u-n (uncle, under, until)? Every wrong tap gives a reason.
  - Grammar: "The doctor she examined him" is wrong (Dr. Dan is a man). Now "Mr. Dart he chose the disguise." The old
    Look sentence was a book line (457); dropped. The old grammar Show What You Know becomes a journal line.
  - Spelling Magic E words tap and hop are Mail Stanley answers this week (tape, hope), and cap was a week 1 answer.
    New words: kit, cod, fin, rid, not, spin.
  - Read like a writer keeps the 14-word mentor sentence (line 174) and points at its because.
  - Chapter questions: the old Q1 (put five events in order) becomes the say-it.
  - Writer's Workshop was titled ADD CRAFT; the arc map keeps week 3 on Draft (the ending, then the whole draft)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-3-4-stanley-whole-book.html'
p = Page(F)

common(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote the ending of my story and read my whole draft.',
    'I wrote my Show What You Know about a vocabulary word.',
    'I copied my work and pasted it in Canvas.'], GATHER)

def spot_row(rid, ws, right, fn='spotterPick', sep=' '):
    assert ws.count(right) == 1, (ws, right)
    return ('<div class="spotter-sentence" id="%s">' % rid +
            sep.join('<span class="spotter-word" onclick="%s(this,\'%s\')" data-correct="%s">%s</span>' % (fn, rid, 'true' if w == right else 'false', w) for w in ws) +
            '<div class="spotter-result" id="%s-result"></div></div>\n' % rid)

# ── Warm-Up ──
p.set_body('✏️ Daily Oral Language', dol_body(
    hl('&ldquo;We', 'An opening quotation mark, then a capital letter to start the spoken words.') + ' did ' +
    hl('it!&rdquo;', 'Arthur is excited, so his words end with an exclamation point, INSIDE the closing quotation mark.') + ' shouted ' +
    hl('Arthur.', 'A name starts with a capital letter, and the sentence ends with a period.'),
    'stanley are you okay asked arthur',
    '<strong>&ldquo;S</strong>tanley<strong>,</strong> are you okay<strong>?&rdquo;</strong> asked <strong>A</strong>rthur<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

i, k = p.activity('🪶 Poetry')
p.s = p.s[:i] + p.s[i:k].replace('<div class="activity-body">', '<div class="activity-body">\n' + do('Read the poem out loud two times. The second time, read the last line slowly, like it’s the most important part.'), 1) + p.s[k:]

# ── Word Study (Day 4: Opti's reminder, then practice) ──
MORPH = [('mspot1', ['uncle', 'unclear', 'under'], 'unclear'), ('mspot2', ['until', 'unit', 'unsafe'], 'unsafe'),
         ('mspot3', ['uneven', 'unicorn', 'union'], 'uneven'), ('mspot4', ['uniform', 'unlike', 'unless'], 'unlike')]
mg = ('<div class="spotter-game" id="morphSpot">\n' + ''.join(
    '<p style="font-size:14px;color:#3A4A6B;margin:10px 0 4px;">Tap the word where <strong>un</strong> means <strong>not</strong>.</p>\n' + spot_row(r, ws, a) for r, ws, a in MORPH) + '</div>\n')
p.set_body('🌱 Morphology: Prefix un- means not',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: real prefix, or just letters?', 'Read the three words. Cover the <b>un</b> in each one. Tap the word where a real word is left.') + mg,
    newtitle='🌱 Morphology: The prefix un', sub='Real prefix, or just letters?')

VOC = [('gloomy', 'Sad, with no hope.'), ('brave', 'Able to face something hard or scary.'),
       ('pump', 'A tool that pushes air in.'), ('celebrate', 'Do something fun because something good happened.')]
vm = ('<div class="match-game" id="vocabMatch"><div class="match-grid" id="matchGrid">\n' +
      ''.join('<div class="match-item is-word" data-match="%s" onclick="matchClick(this)">%s</div>\n<div class="match-item" data-match="%s" onclick="matchClick(this)">%s</div>\n'
              % (k, w, k2, m2) for (k, (w, m)), (k2, (w2, m2)) in zip(zip('ABCD', VOC), zip('CADB', [VOC[2], VOC[0], VOC[3], VOC[1]]))) +
      '</div><div class="match-feedback" id="matchFeedback">✨ All matched!</div></div>\n')
p.set_body("🔤 Vocabulary: This Week's Words",
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + vm +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Pick one of this week’s words. Tell what it means in your own words. Then use it in a sentence about Flat Stanley.', placeholder='My word: ... It means ... My sentence: ...'),
    newtitle='🔤 Vocabulary', sub='Words from Chapter 5')

GR = [('gspot1', 'Stanley he slid under the door.', 'he'), ('gspot2', 'Arthur he called to his brother.', 'he'),
      ('gspot3', 'Mr. Dart he chose the disguise.', 'he'), ('gspot4', 'Mrs. Lambchop she made hot chocolate.', 'she')]
gg = '<div class="spotter-game" id="grammarGame">\n' + ''.join(spot_row(r, s_.split(), a, 'gramSpotFix') for r, s_, a in GR) + '</div>\n'
p.set_body('✏️ Grammar: Subject and predicate',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice"><p><strong>Remember:</strong> A sentence names its subject <strong>one time</strong>. <em>My mom she drove us</em> says the subject twice. <em>My mom drove us</em> is right.</p></div>\n' +
    H('Your turn: tap the extra word', 'Each sentence names its subject two times. Tap the extra word.') + gg +
    journal('Write one of the sentences the right way, with one subject. Then write its subject and its predicate.'),
    sub='One subject per sentence')

ME = [('kit', 'kite', 'i'), ('cod', 'code', 'o'), ('fin', 'fine', 'i'), ('rid', 'ride', 'i'), ('not', 'note', 'o'), ('spin', 'spine', 'i')]
me = ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:14px 0;" id="magicEGrid">\n' + ''.join(
    '<div class="magic-e-card" onclick="transformWord(this)" data-before="%s" data-after="%s" data-vowel="short %s → long %s" style="background:#FAFBFF;border:2px solid #C8DCEE;border-radius:10px;padding:14px;text-align:center;cursor:pointer;transition:all 0.3s;">\n'
    '<div style="font-size:28px;font-weight:700;color:#0E1C42;" class="me-word">%s</div>\n<div style="font-size:12px;color:#7A88A8;margin-top:4px;" class="me-hint">say it, then tap to add e</div></div>\n' % (b, a, v, v, b) for b, a, v in ME) + '</div>\n')
sp = body_of(p, '🔠 Spelling')
scr = ''.join(m.group(0) + '\n' for m in re.finditer(r'<script>.*?</script>', sp, re.S))
assert 'transformWord' in scr or 'transformWord' in p.s.replace(sp, '')
p.set_body('🔠 Spelling: Long vowels and silent-e review',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: add the silent e', 'Say each word out loud. Then tap it to add a silent <b>e</b>. Say the new word. Did the vowel change?') + me + scr +
    journal('Pick two of the new words. Write each one in a sentence.'),
    newtitle='🔠 Spelling: Vowel patterns', sub='Add a silent e')

# ── Reading ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers look back at the <strong>whole book</strong> and ask: which events changed the character the most?',
    [('Beginning clue:', 'How did Stanley feel about being flat at the start of the book?'),
     ('End clue:', 'How did he feel by Chapter 5? What events changed that?')],
    'Write the event you think changed Stanley the most, and how.'),
    sub='How events change characters')

rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence</div><div class="task-sentence">&ldquo;Stanley did not mind being carried because he had never much liked to walk.&rdquo;</div></div>\n'
      + sayit('This is from Chapter 3, when Mr. Lambchop rolls Stanley up. Why is Stanley fine with being carried?')
      + '<p>Look at the word <strong>because</strong>. The first part tells what happened. The part after <em>because</em> tells why. The author doesn’t leave you guessing. He tells you the reason right away.</p>\n'
      + sayit('Find another time in the book when something happened because of something else.')
      + journal('Write a sentence about yourself with because in it. For example: <em>I don’t mind rainy days because I love my red boots.</em>'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Whole Book Review', read_body(
    'Read the Pause and Think question first. Then flip back through your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Arthur finds the old bicycle pump in Chapter 5.</strong> Earlier in the book, Arthur was jealous of Stanley. What changed him into the brother who helps? Say it out loud.',
    'Whole Book Review', 'Look back through all five chapters. You don’t need to read the whole book again.') + rw,
    newtitle='📕 Read: Whole Book Review', sub='Chapters 1 to 5')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Put these in order: Stanley catches the thieves, the bulletin board falls, Arthur pumps Stanley up, Stanley flies like a kite.',
    'How did Stanley change from the beginning of the book to the end? What stayed the same about him?', 'At the beginning, Stanley ... At the end, ... He was always ...',
    'What is the most important lesson in Flat Stanley? Use an event from the story to show it.', 'The most important lesson is ... I know because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 3 &middot; ADD CRAFT',
    ww_head('write your ending and read your whole draft', 2) +
    H('Your draft so far', 'Here’s your beginning, middle and heart from this week. Don’t see them? That’s okay. Think about how your story ended.') + host('carry') +
    H('Clara writes her ending', 'Tap <b>Play</b>. Watch Clara finish her story. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: pick the ending that tells a feeling', 'Read all three. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: write your ending', 'Write how your story ended in 2 or 3 sentences. Tell how you felt at the end. Then read your whole draft out loud.') +
    box('journal-writing', 'My ending', 'In the end, ...', 'dot-writing', 130, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 3 &middot; Draft', sub='Write your ending')

# Header quote: keep it short (was 15 words of line 461).
old = 'It had been a long and tiring day. Very soon all the Lambchops were asleep.'
assert p.s.count(old) == 1
p.s = p.s.replace(old, 'It had been a long and tiring day.')

p.save()
