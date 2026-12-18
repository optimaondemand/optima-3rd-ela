#!/usr/bin/env python3
"""Refresh 1 · Lesson 2.3 (Flat Stanley, Chapter 2: Being Flat). Reads git HEAD, writes ~/g3w01/pristine.

Day 3: Word Study is Opti's reminder, then practice. Show What You Know is spelling. Vocabulary meets the four
Chapter 2 words (grating, envelope, valuable, limber) with their meanings first, because the old page put them in a
fill-in without ever teaching them.

Accuracy and copyright pass (flat_stanley_text.txt, Ch. 2 = lines 84-155):
  - DOL: the model was the book's "I have an idea," Stanley said. He took the laces… (lines 100-101) and the fix-it
    was "Lower me," he said, "and I will look for the ring." (line 104). Both are now original sentences.
  - Copywork printed a book sentence word for word; it is now a locating phrase.
  - Vocabulary: "Stanley slid his arm under the grating to reach the lost ring." never happens (Mrs. Lambchop lowers
    him on a long lace, lines 101-106). "The ring was very valuable to the Lambchop family" reads as a book claim
    (the book only says "her favorite ring"). All four are now original sentences with no book claim.
  - Grammar: the Look sentence "Stanley was not hurt." is a book line (56). The rule now uses original examples.
  - Spelling ladder: gape is a hard word for 3rd grade and cape was a week 1 word game answer. New ladder:
    bit → bite → kite → kit → kid → lid.
  - The old Read like a Reader / Writer / Mimic had 3 text boxes; now say-it and journal lines around the
    8-word mentor sentence "Being flat could also be helpful, Stanley found." (line 96)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *

F = 'lesson-2-3-stanley-ch2.html'
p = Page(F)

common(p, [
    'I answered both chapter questions in full sentences.',
    'I wrote the heart of my story and how I felt.',
    'I wrote my Show What You Know about CVC and CVCe words.',
    'I copied my work and pasted it in Canvas.'], GATHER)

# ── Warm-Up ──
p.set_body('✏️ Daily Oral Language', dol_body(
    hl('&ldquo;I', 'An opening quotation mark, then a capital letter to start the spoken words. I is always a capital.') + ' can reach ' +
    hl('it,&rdquo;', 'A comma ends the spoken words, INSIDE the closing quotation mark, because the sentence keeps going.') + ' ' +
    hl('Stanley', 'A name, so it starts with a capital letter.') + ' told his ' +
    hl('mother.', 'The whole sentence is finished, so it ends with a period.'),
    'i found the ring shouted stanley',
    '<strong>&ldquo;I</strong> found the ring<strong>!&rdquo;</strong> shouted <strong>S</strong>tanley<strong>.</strong>'),
    sub='Study the model. Then fix a sentence.')

p.set_body('🪶 Copywork',
    do('Find the sentence in your book. Copy it into your journal in your best handwriting.') +
    '<div class="task-box"><div class="task-label">📖 Find it in your book</div>'
    '<div class="task-sentence">Open your book to Chapter 2. Find where Mrs. Lambchop’s ring falls. A few lines later, Stanley says he has an idea. Find that sentence.</div></div>\n' +
    journal('Copy the whole sentence. Look closely at where the comma and the quotation marks go, and put yours in the same spots.') +
    sayit('What is Stanley’s idea? Say it in your own words.'),
    sub='Your best handwriting')

# ── Word Study (Day 3: Opti's reminder, then practice) ──
fg = p.get('id="fillinGame"')
for a, b in [('<em>reread</em>', '<em>repack</em>'), ('data-answer="read"', 'data-answer="pack"'), ('<em>retell</em>', '<em>restart</em>'), ('data-answer="tell"', 'data-answer="start"'),
             ('<em>replay</em>', '<em>reload</em>'), ('data-answer="play"', 'data-answer="load"'), ('<em>rebuild</em>', '<em>resend</em>'), ('data-answer="build"', 'data-answer="send"')]:
    assert fg.count(a) == 1, a; fg = fg.replace(a, b)
p.set_body('🌱 Morphology: Prefix re- means again',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: find the base word', 'Cover the <b>re</b>. Type the base word in each box. Then tap <b>Check My Answers</b>.') + fg,
    newtitle='🌱 Morphology: The prefix re', sub='Type the base word')

voc = p.get('id="vocabClozeGame"')
for old, new in [
    ('Stanley slid his arm under the <input class="fillin-input" id="vcloze1" data-answer="grating" maxlength="12" placeholder="______"> to reach the lost ring.',
     'Our ball rolled between the metal bars of the <input class="fillin-input" id="vcloze1" data-answer="grating" maxlength="12" placeholder="______"> over the drain.'),
    ('Mr. Lambchop brought home a large brown <input class="fillin-input" id="vcloze2" data-answer="envelope" maxlength="12" placeholder="______"> so they could mail Stanley to California.',
     'I put my letter in an <input class="fillin-input" id="vcloze2" data-answer="envelope" maxlength="12" placeholder="______"> and wrote the address on the front.'),
    ('The ring was very <input class="fillin-input" id="vcloze3" data-answer="valuable" maxlength="10" placeholder="______"> to the Lambchop family.',
     'Grandma’s old ring is <input class="fillin-input" id="vcloze3" data-answer="valuable" maxlength="10" placeholder="______">, so she keeps it in a safe place.'),
    ('Being flat made Stanley just <input class="fillin-input" id="vcloze4" data-answer="limber" maxlength="10" placeholder="______"> enough to fit through small spaces.',
     'Cats are so <input class="fillin-input" id="vcloze4" data-answer="limber" maxlength="10" placeholder="______"> that they can curl up in a tiny box.')]:
    assert voc.count(old) == 1, old[:50]; voc = voc.replace(old, new)
voc = voc.replace(' style="font-family:Lora,Georgia,serif;font-style:italic;"', '')
p.set_body('🔤 Vocabulary: Words in Context',
    do('Tap Opti: today’s goal and listen.') +
    H('Meet the new words', 'Read each word and what it means. You’ll find all four in Chapter 2 today.') +
    '<div class="callout callout-info"><span class="callout-icon">📚</span><p><strong>grating</strong>: metal bars that cover a hole<br><strong>envelope</strong>: a paper cover for mailing letters<br>'
    '<strong>valuable</strong>: worth a lot, or very important<br><strong>limber</strong>: able to bend and move easily</p></div>\n' +
    H('Your turn: finish each sentence', 'Read each sentence. Type the word that fits. Then tap <b>Check My Work</b>.') + voc,
    newtitle='🔤 Vocabulary', sub='Four new words from Chapter 2')

gf = p.get('id="gramFill"')
p.set_body('✏️ Grammar: Nouns and verbs',
    do('Tap Opti: today’s goal and listen.') +
    H('Try one together', 'Read the sentence. Then tap your answer.') + host('guess', 'gram') +
    '<div class="dol-answer" id="gramNotice"><p><strong>Remember:</strong> A <strong>noun</strong> names a person, place or thing. A <strong>verb</strong> shows what happened. Here’s a test: can you put <em>the</em> in front of it? <em>The lamp</em> works, so lamp is a noun.</p></div>\n' +
    H('Your turn: noun or verb?', 'Type <b>noun</b> or <b>verb</b> in each box. Then tap <b>Check My Answers</b>.') + gf +
    journal('Write one sentence about Chapter 2. Then write one noun and one verb from your sentence.'),
    sub='Words that name, words that show what happened')

ladder_old = p.get('id="ladderGame"')
def rung(word, how):
    return ('<div style="text-align:center;color:#7A88A8;font-size:18px;line-height:1;">&darr;</div>\n'
            '<div class="ladder-rung" onclick="ladderTap(this)" data-word="%s" style="background:#FAFBFF;border:2px solid #C8DCEE;border-radius:10px;padding:12px;text-align:center;cursor:pointer;margin-bottom:8px;transition:all 0.3s;">\n'
            '<div class="lr-word" style="font-size:22px;font-weight:700;color:#0E1C42;">?</div>\n<div style="font-size:15px;color:#3A4A6B;margin-top:4px;">%s</div></div>\n' % (word, how))
score = re.search(r'<div[^>]*id="ladderScore"[^>]*>.*?</div>', ladder_old, re.S)
ladder = ('<div id="ladderGame" style="margin:14px 0;">\n<div style="background:#E3F8ED;border:2px solid #34B76F;border-radius:10px;padding:12px;text-align:center;font-size:24px;font-weight:700;color:#0E1C42;margin-bottom:8px;">bit</div>\n' +
          rung('bite', 'add a silent <em>e</em>') + rung('kite', 'change the <em>b</em> to <em>k</em>') + rung('kit', 'take the silent <em>e</em> away') +
          rung('kid', 'change the <em>t</em> to <em>d</em>') + rung('lid', 'change the <em>k</em> to <em>l</em>') + (score.group(0) if score else '') + '\n</div>\n')
sp = body_of(p, '🔠 Spelling')
scr = ''.join(m.group(0) + '\n' for m in re.finditer(r'<script>.*?</script>', sp, re.S))
p.set_body('🔠 Spelling: CVC, CVCe, open/closed syllable review',
    do('Tap Opti: today’s goal and listen.') +
    H('Your turn: climb the word ladder', 'Read the change. Say the new word in your head. Then tap the rung to check.') + ladder + scr +
    H('Show what you know', 'Type your answer in the box.') +
    swyk('How is a CVC word different from a CVCe word? Write one example of each.', placeholder='A CVC word ... A CVCe word ... For example, ...'),
    newtitle='🔠 Spelling: CVC, CVCe and open syllables', sub='Climb the word ladder')

# ── Reading ──
p.set_body('📚 What Good Readers Do', lens_body(
    'Good readers notice when the setting or the problem changes. A new chapter can bring a new place and a new problem.',
    [('Setting clue:', 'Where does Stanley go in Chapter 2? Find one new place.'),
     ('Problem clue:', 'What goes wrong in Chapter 2? Who has the problem this time?')],
    'Write the new problem in Chapter 2, and who has it.'),
    sub='New places, new problems')

i, k = p.block('class="rwm-box')
p.s = p.s[:i] + p.s[k:]
rw = ('<h3 class="chapter-section-title g3-seed-title">Read like a writer</h3>\n<p class="g3-ww-say">Read the author’s sentence. Answer the two questions out loud. Then write your own.</p>\n'
      '<div class="task-box"><div class="task-label">📖 The author’s sentence</div><div class="task-sentence">&ldquo;Being flat could also be helpful, Stanley found.&rdquo;</div></div>\n'
      + sayit('What is Stanley finding out about being flat?')
      + '<p>Try it the other way: <em>Stanley found that being flat could also be helpful.</em> The author put <strong>Stanley found</strong> at the end instead. So you hear the surprise first: being flat can help!</p>\n'
      + sayit('Why do you think the author saved <em>Stanley found</em> for the end?')
      + journal('Write your own sentence like the author’s. Something about you could also be something surprising. For example: <em>Rainy days could also be fun, Maya found.</em>'))
p.set_body('📕 Read: Chapter 2', read_body(
    'Read the Pause and Think question first. Then read all of Chapter 2 in your book. Stop at the question and say your answer out loud.',
    '<strong>Stop when Mrs. Lambchop’s ring falls through the grating and she begins to cry.</strong> There’s a new problem! Who has the problem this time? How is it different from the problem in Chapter 1? Say it out loud.',
    'Chapter 2', 'Open your book to Chapter 2. Read the whole chapter. It ends after Stanley comes home from California.') + rw,
    sub='Being Flat')

# ── Assignment ──
p.set_body('Reading Comprehension', chq_body(
    'Say your answer to the first question out loud. Then answer the two questions in full sentences. Use details from the book.',
    'Name two things Stanley can do now that he is flat.',
    'How does Stanley help his mother get her ring back? Tell the events in order.', 'First, ... Next, ... Then, ... Finally, ...',
    'At the end of Chapter 2, Stanley gets mailed to California. Do you think that was a good idea? Why or why not?', 'I think it was ... because ...'),
    newtitle='📖 Chapter Thinking', sub='Answer in full sentences. Use details from the book.')

p.set_body('Writer&rsquo;s Workshop: Week 2 &middot; DRAFT',
    ww_head('find the heart of your story', 1) +
    H('Your plan so far', 'Here’s your map and your events in order. Don’t see them? That’s okay. Think about your events now.') + host('carry') +
    H('Clara finds her heart', 'Tap <b>Play</b>. Watch Clara pick the most important part of her story. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: find Clara’s heart', 'Read all three parts. Then tap your answer.') + host('guess', 'ww') +
    H('Your turn: find your heart', 'Type the most important part of your story. Then type how you felt at that moment.') +
    box('journal-writing', 'The heart of my story', 'The heart of my story is when ...&#10;I felt ... because ...', 'dot-writing', 120, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
    newtitle='Writer&rsquo;s Workshop: Week 2 &middot; Plan', sub='Find the heart of your story')

p.save()
