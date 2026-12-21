#!/usr/bin/env python3
"""Refresh 1 · Lesson 3.2 (Flat Stanley, Chapter 4: The Museum Thieves). Reads git HEAD, writes ~/g3w01/pristine.

Day 2: Word Study is Opti's reminder, then practice (no re-teaching). Show What You Know is grammar.

Accuracy and copyright pass (flat_stanley_text.txt, Ch. 4 = lines 244-384):
  - DOL: the model was the book's "Stanley," Mr. Dart said, "if your mother…" line (line 273). Now an original
    sentence that stays true to the chapter (Stanley wants to wear his cowboy suit, line 286).
  - Grammar: "Arthur found the bicycle pump" is a Chapter 5 event. All four rows are now original sentences true to
    Chapter 4, with one-word subjects to tap.
  - Show What You Know said "draw a line", which a text box can't do. Students now type / between the parts.
  - Morphology meanings were stiff ("not covered — to reveal"); now plain.
  - Vocabulary: the four Chapter 4 words get flip cards (they are new today) and a Quick Match.
  - Read like a writer keeps the scope's mentor sentence, "Stanley understood everything all at once." (6 words)
    and teaches the chapter's clear sequence; the old RWM's 3 text boxes become say-it and journal lines.
  - Chapter questions: the old Q1 (what is the problem) becomes the say-it; Q2 asks for the plan in order."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-3-2-stanley-ch4.html'
p = Page(F)

common(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote the middle of my story: 3 to 5 sentences.',
    'I wrote my Show What You Know about subjects and predicates.',
    'I copied my work and pasted it in Canvas.'], GATHER)

def spot_row(rid, sentence, right, fn='spotterPick'):
    ws = sentence.split()
    assert ws.count(right) == 1, (sentence, right)
    return ('<div class="spotter-sentence" id="%s">' % rid +
            ' '.join('<span class="spotter-word" onclick="%s(this,\'%s\')" data-correct="%s">%s</span>' % (fn, rid, 'true' if w == right else 'false', w) for w in ws) +
            '<div class="spotter-result" id="%s-result"></div></div>\n' % rid)

# ── Warm-Up ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice how an <strong>event</strong> changes how a character <strong>feels</strong>, and what they <strong>do</strong> next.',
    [('Feeling clue:', 'Find a moment when Stanley’s feelings change in Chapter 4. What happened right before?'),
     ('Action clue:', 'Find something Stanley does because of how he feels. What made him do it?')],
    'Write one event from Chapter 4, and how it changed what Stanley felt or did.'),
    sub='How events change characters')

p.set_body('✏️ Daily Oral Language', dol_body(
    hl('&ldquo;I', 'An opening quotation mark, then a capital I. The word I is always a capital.') + ' will wear my cowboy ' +
    hl('suit,&rdquo;', 'The spoken words end with a comma, INSIDE the closing quotation mark.') + ' said ' +
    hl('Stanley.', 'A name starts with a capital letter, and the sentence ends with a period.'),
    'you will wear this dress said mr dart',
    '<strong>&ldquo;Y</strong>ou will wear this dress<strong>,&rdquo;</strong> said <strong>M</strong>r<strong>.</strong> <strong>D</strong>art<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

i, k = p.activity('🪶 Poetry')
p.s = p.s[:i] + p.s[i:k].replace('<div class="activity-body">', '<div class="activity-body">\n' + do('Read the poem out loud two times. The second time, read it slowly, like you’re standing very still in a frame.'), 1) + p.s[k:]

# ── Word Study (Day 2: Opti's reminder, then practice) ──
mm = p.get('id="morphMatch"')
for a, b in [('not covered &mdash; to reveal', 'take the cover off'), ('not aware &mdash; didn&rsquo;t know', 'not knowing about something'),
             ('not folded &mdash; to open up', 'open up something that was folded'), ('not safe &mdash; dangerous', 'not safe')]:
    assert mm.count(a) == 1, a; mm = mm.replace(a, b)
p.set_body('🌱 Morphology: Prefix un- means not',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: match each word to its meaning', 'Tap a word that starts with un. Then tap what it means.') + mm,
    newtitle='🌱 Morphology: The prefix un', sub='Match each un word to its meaning')

VOC = [('museum', 'A building where art or important things are kept for people to see.'), ('sneak', 'To move quietly so no one notices you.'),
       ('frightened', 'Very scared.'), ('disguise', 'Clothes that make you look like someone else.')]
EMO = {'museum': '🖼️', 'sneak': '🕵️', 'frightened': '😨', 'disguise': '🎭'}
cards = ('<div class="vocab-grid">\n' + ''.join(
    '<div class="flip-card" onclick="this.classList.toggle(\'flipped\')"><div class="flip-card-inner"><div class="flip-card-front"><div class="fc-emoji">%s</div><div class="fc-word">%s</div><div class="fc-tap">tap to flip</div></div>'
    '<div class="flip-card-back"><div class="fc-word-back">%s</div><div class="fc-def">%s</div></div></div></div>\n' % (EMO[w], w, w, m) for w, m in VOC) + '</div>\n')
vm = ('<div class="match-game" id="vocabMatch"><div class="match-grid" id="matchGrid">\n' +
      ''.join('<div class="match-item is-word" data-match="%s" onclick="matchClick(this)">%s</div>\n<div class="match-item" data-match="%s" onclick="matchClick(this)">%s</div>\n'
              % (k, w, k2, m2) for (k, (w, m)), (k2, (w2, m2)) in zip(zip('ABCD', VOC), zip('CADB', [VOC[2], VOC[0], VOC[3], VOC[1]]))) +
      '</div><div class="match-feedback" id="matchFeedback">✨ All matched!</div></div>\n')
p.set_body("🔤 Vocabulary: This Week's Words",
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the words', 'Say each word out loud. Then tap the card to see what it means.') + cards +
    H('Your turn: match each word to its meaning', 'Tap a word. Then tap what it means.') + vm,
    newtitle='🔤 Vocabulary', sub='Four words from Chapter 4')

gg = ('<div class="spotter-game" id="grammarGame">\n' +
      spot_row('gspot1', 'Luther stared at the sheep girl.', 'Luther') +
      spot_row('gspot2', 'Thieves came up through a trapdoor.', 'Thieves') +
      spot_row('gspot3', 'Stanley shouted for the police.', 'Stanley') +
      spot_row('gspot4', 'Policemen rushed into the main hall.', 'Policemen') + '</div>\n')
p.set_body('✏️ Grammar: Subject and predicate',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice"><p><strong>Remember:</strong> The <strong>subject</strong> tells who or what. The <strong>predicate</strong> tells what they did.</p></div>\n' +
    H('Your turn: tap the subject', 'Read each sentence. Tap the word that tells who or what.') + gg +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('Write your own sentence about Chapter 4. Then write it again with a / between the subject and the predicate.', placeholder='My sentence: ... With the line: ... / ...'),
    sub='Who or what, and what they did')

def srow(rid, ws, right):
    return ('<p style="font-size:14px;color:#3A4A6B;margin:10px 0 4px;">Tap the word where the vowel says its <strong>name</strong>.</p>\n'
            '<div class="spotter-sentence" id="%s">\n' % rid +
            ''.join('<span class="spotter-word" onclick="spotterPick(this,\'%s\')" data-correct="%s">%s</span>\n' % (rid, 'true' if w == right else 'false', w) for w in ws) +
            '<div class="spotter-result" id="%s-result"></div></div>\n' % rid)
SPELL = [('spell1', ['frog', 'plate', 'step', 'chin'], 'plate'), ('spell2', ['mud', 'crab', 'froze', 'fish'], 'froze'),
         ('spell3', ['tube', 'nest', 'clap', 'dot'], 'tube'), ('spell4', ['grin', 'shop', 'bus', 'trade'], 'trade')]
sg = '<div class="spotter-game" id="spellGame">\n' + ''.join(srow(*r) for r in SPELL) + '</div>\n'
p.set_body('🔠 Spelling: Long vowels and silent-e review',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: be a sound detective', 'Say the four words in a row out loud. Tap the one where the vowel says its name.') + sg,
    newtitle='🔠 Spelling: Vowel patterns', sub='Listen for the vowel that says its name')

# ── Reading ──
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence</div><div class="task-sentence">&ldquo;Stanley understood everything all at once.&rdquo;</div></div>\n'
      + sayit('A trapdoor just opened in the floor. What did Stanley figure out?')
      + '<p>The author tells this chapter in a clear order. <strong>First</strong> Stanley hides in the frame. <strong>Next</strong> the thieves come up through the trapdoor. <strong>Then</strong> he shouts for the police. Each event causes the next one, so you never get lost.</p>\n'
      + sayit('What would happen to the story if Stanley shouted before the thieves came?')
      + journal('Write three things that happen in Chapter 4, in order. Start with First, Next and Then.'))
i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
p.set_body('📕 Read: Chapter 4', read_body(
    'Read the Pause and Think question first. Then read all of Chapter 4 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Mr. Dart takes the white dress and the blond wig out of the closet.</strong> Stanley says he wishes he had never had his idea. What changed how he feels about his own plan? Say it out loud.',
    'Chapter 4', 'Open your book to Chapter 4. Read the whole chapter. It ends when Stanley gets his medal.') + rw,
    sub='The Museum Thieves')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'What is the problem at the Famous Museum?',
    'Tell Stanley’s plan to catch the thieves, in order. Use First, Next and Then.', 'First, Stanley ... Next, ... Then, ...',
    'How does Stanley feel when Max calls him a pretty little thing? What does he do next because of it?', 'Stanley feels ... because ... So he ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 3 &middot; DRAFT',
    ww_head('write the middle of your story in order', 2) +
    H('Your plan and your beginning', 'Here’s your plan and the beginning you wrote last time. Don’t see them? That’s okay. Think about what happened after your beginning.') + host('carry') +
    H('Clara writes her middle', 'Tap <b>Play</b>. Watch Clara get stuck, and see how Opti helps. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: put Clara’s middle in order', 'Tap the sentences in the order they happened.') + host('guess', 'ww') +
    H('Your turn: write your middle', 'Write the middle of your story in 3 to 5 sentences. Use time-order words like <b>First</b>, <b>Next</b> and <b>Then</b>.') +
    box('journal-writing', 'My middle', 'Next, I ...&#10;Then ...', 'dot-writing', 150, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 3 &middot; Draft', sub='Write your middle in order')

p.save()
