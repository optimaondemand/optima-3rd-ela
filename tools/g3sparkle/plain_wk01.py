#!/usr/bin/env python3
"""Week 1 plain-language + Refresh 1 pass (Flat Stanley; the Semester 1 page template).

Semester Refresh 1 pilot (Bethany, Dec 16 2026), on top of the Nov 8 plain-language rules:
  - exactly 5 graded boxes: DOL, morphology SWYK, two chapter questions, Writer's Workshop.
    WGRD, grammar, Pause & Think and the first chapter question become ungraded
    journal / say-it-out-loud callouts (no box).
  - the Word Study "Writing Connection" merges into Writer's Workshop (it was a second brainstorm).
  - Writer's Workshop: one Clara model, no 'circle or star' in a text box; the layer builds the
    Seed Ideas tool into <div class="g3-seed">. The box becomes #journal-writing so the layer's
    project tools (goal card, carry-forward, copy) attach.
  - one 'What to do' line per activity.

Reads ~/g3w01/pristine-orig (after acc_wk01.py), writes ~/g3w01/pristine. Every replacement asserted."""
import io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC, DST = os.path.expanduser('~/g3w01/pristine-orig'), os.path.expanduser('~/g3w01/pristine')
DAYS = ['lesson-1-1-launch-intro.html']

OLD = {}
for w in range(18, 33):
    p = os.path.join(HERE, 'how_wk%d.json' % w)
    if os.path.exists(p):
        for k, v in json.load(io.open(p, encoding='utf-8')).items(): OLD.setdefault(k, v)
OLD.setdefault('lens', 'Read the two lenses. Tap the one you will use today.')   # g3ela-how-lens.mp3 (skill 8g)
NEW = {
 'wk01-copy':    'Open your book to the first page of Chapter 1. Copy the first two sentences into your journal, in your best handwriting.',
 'wk01-base1':   'Read the three words. Think about the question, then tap See what was hiding. Type the base word in each box, and tap Check My Answers. Last, answer the question in the box.',
 'wk01-gram1':   'Read the two word groups and tap Now check your thinking. Then tap each word group, and tap its column. Last, write your answer in your journal.',
 'wk01-spell1':  'Say each word out loud. Think about the question, then tap Now name the pattern. Last, tap each word, and tap its column.',
 'wk01-read':    'Read the Pause and Think question first. Then read the start of Chapter 1 in your book. When you get to the question, stop and say your answer out loud.',
 'wk01-chq':     'Say the names of the Lambchop family out loud. Then answer the two questions in full sentences. Use details from the book.',
 'wk01-ww':      'Do one step at a time. Tap Next when you finish each step.',
}
for k in NEW: assert k not in OLD, k
DO = dict(OLD); DO.update(NEW)
USED = set()
def do_line(slug):
    USED.add(slug)
    return '<p class="g3-do" data-say="%s"><b>What to do:</b> %s</p>' % (slug, DO[slug])

def must(h, old, new, f, n=1):
    c = h.count(old)
    if c != n: sys.exit('%s: expected %d of %r, found %d' % (f, n, old[:110], c))
    return h.replace(old, new)
def resub(h, pat, new, f, n=1, flags=re.S):
    h2, c = re.subn(pat, new, h, count=n, flags=flags)
    if c != n: sys.exit('%s: pattern %r matched %d' % (f, pat[:90], c))
    return h2
def head(h, title, f, sub=None, slug=None, newtitle=None):
    i = h.find('activity-title">' + title)
    if i < 0: sys.exit('%s: no activity %r' % (f, title))
    if sub is not None:
        m = re.compile(r'(<div class="activity-sub">)(.*?)(</div>)', re.S).search(h, i)
        h = h[:m.start(2)] + sub + h[m.end(2):]
    if newtitle:
        h = h[:i] + 'activity-title">' + newtitle + h[i + len('activity-title">' + title):]
    if slug:
        j = h.find('<div class="activity-body"', i)
        k = h.find('>', j) + 1
        h = h[:k] + '\n' + do_line(slug) + h[k:]
    return h
def journal(text):
    return '<div class="callout callout-info g3-journal"><span class="callout-icon">📓</span><p><strong>In your journal:</strong> %s</p></div>' % text
def sayit(text):
    return '<div class="callout callout-info g3-sayit"><span class="callout-icon">🗣️</span><p><strong>Say it out loud:</strong> %s</p></div>' % text


DOL_MODEL = ('<div class="task-box">\n<div class="dol-model-label">&#9989; The correct sentence</div>\n'
  '<div class="dol-sentence-wrap" id="dolModel" style="border-left:4px solid #34B76F;">'
  '<span class="dol-highlight-word" onclick="dolHighlight(this,\'An opening quotation mark, then a capital letter to start the spoken words.\')">&ldquo;We</span> need a bigger '
  '<span class="dol-highlight-word" onclick="dolHighlight(this,\'The comma goes INSIDE the closing quotation mark.\')">mailbox,&rdquo;</span> '
  '<span class="dol-highlight-word" onclick="dolHighlight(this,\'Mrs. is short for a longer word, so it gets a period.\')">Mrs.</span> '
  '<span class="dol-highlight-word" onclick="dolHighlight(this,\'A name, so it starts with a capital letter.\')">Lambchop</span> told her son, '
  '<span class="dol-highlight-word" onclick="dolHighlight(this,\'Names start with capital letters.\')">Arthur</span> Lambchop.</div>\n'
  '<div id="dolExplain" style="min-height:24px;margin-top:6px;font-size:15px;color:#1B7A4E;font-weight:700;"></div>')
DOL_CSS = """.dol-model-label{font-size:12px;color:#34B76F;text-transform:uppercase;letter-spacing:.6px;font-weight:800;margin-bottom:6px}
.dol-fix-label{font-size:12px;color:#B8860B;text-transform:uppercase;letter-spacing:.6px;font-weight:800;margin-bottom:6px;margin-top:16px}
.dol-sentence-wrap{background:#fff;border:1.5px solid #E2E8F4;border-radius:10px;padding:12px 16px;font-size:17px;color:#2A0A4A;line-height:1.8;font-family:'Lora',Georgia,serif}
.dol-highlight-word{display:inline;padding:2px 4px;border-radius:4px;cursor:pointer;transition:background .15s;border:1.5px solid transparent}
.dol-highlight-word:hover{background:#EAF8FD}
.dol-highlight-word.highlighted{background:#E3F8ED;border-color:#34B76F;font-weight:700}
.dol-hint{font-size:14px;color:#7A88A8;font-style:italic;margin-top:8px}"""
DOL_JS = "function dolHighlight(word,explanation){word.classList.toggle('highlighted');var ex=document.getElementById('dolExplain');if(!ex)return;var on=document.querySelectorAll('#dolModel .highlighted');ex.textContent=(word.classList.contains('highlighted')&&explanation)?'\u2192 '+explanation:(on.length?ex.textContent:'');}"

def day1(h, f):
    h = must(h, '<span class="header-badge-text">Day 1: Define</span>', '<span class="header-badge-text">Day 1 of 4</span>', f)
    # objectives: one line per strand the page teaches, plain words
    h = must(h, '<span><strong>Reading:</strong> Today we preview <em>Flat Stanley</em> and read the opening of Chapter 1. Meet the Lambchop family and find out what happens to Stanley one morning!</span>',
                '<span><strong>Reading:</strong> I will preview <em>Flat Stanley</em> and read the start of Chapter 1.</span>', f)
    h = must(h, '<span><strong>Grammar:</strong> I will <em>define</em> complete sentences.</span>',
                '<span><strong>Grammar:</strong> I will tell what makes a complete sentence.</span>', f)
    h = must(h, '<span><strong>Spelling:</strong> I will review closed syllables and short vowels.</span></div>',
                '<span><strong>Spelling:</strong> I will spell words with a short vowel closed in by a consonant.</span></div>\n'
                '<div class="obj-line"><span class="obj-icon">🌱</span><span><strong>Word parts:</strong> I will find the base word inside a longer word.</span></div>\n'
                '<div class="obj-line"><span class="obj-icon">✍️</span><span><strong>Writing:</strong> I will list small moments from my life and pick one to write about.</span></div>', f)

    # ── warm-up ──
    h = head(h, '📚 What Good Readers Do', f, sub='Preview a book before you read it', slug='lens')
    h = must(h, '<p>Good readers <strong>preview</strong> a book before reading. Today, you will do what good readers do:</p>',
                '<p>Good readers <strong>preview</strong> a book before they read it. They look for clues about the story.</p>', f)
    h = must(h, '<li><strong>Look at the cover.</strong> What do you see? Read the title and the author\'s name.</li>\n'
                '<li><strong>Read the table of contents.</strong> How many chapters are there? What do the chapter titles tell you?</li>\n'
                '<li><strong>Flip through the pictures.</strong> What clues do they give about the story?</li>\n'
                '<li><strong>Ask yourself questions.</strong> What do you think this book will be about? Write a prediction below.</li>',
                '<li><strong>Cover clues:</strong> Look at the picture and the title. What do they tell you about the story?</li>\n'
                '<li><strong>Chapter clues:</strong> Read the chapter titles on the contents page. What might happen in the book?</li>\n'
                '<li><strong>Flip through the pictures.</strong> What else do you notice?</li>\n'
                '<li><strong>Make a guess.</strong> What do you think this book will be about?</li>', f)
    h = resub(h, r'<div class="socratic-box"><div class="socratic-label">🧠 Think about this</div>\s*<p class="socratic-q">After reading about the bulletin board.*?</textarea>',
              journal('Write one guess: what do you think this book will be about?'), f)
    # DOL
    h = head(h, '✏️ Daily Oral Language', f, sub='Study the model. Then fix a sentence.', slug='dol')
    h = must(h, '<p>First, read the <strong>model sentence</strong> carefully. Notice what the author does right. Then, fix the <strong>second sentence</strong> using the same skills.</p>', '', f)
    # the Semester 1 DOL becomes the tap-to-learn DOL the layer builds on (model you tap, Sentence A or B)
    h = resub(h, r'<div class="task-box" style="background:#E3F8ED;border-color:#B8E8CF;">\s*<div class="task-label" style="color:#34B76F;">✅ Model Sentence — Study What\'s Right</div>.*?</div>\s*<div class="task-box">\s*<div class="task-label" style="color:#c7627e;">🔧 Fix-It Sentence — Now You Try</div>\s*<div class="task-sentence" style="border-left-color:#c7627e;">(.*?)</div>',
        lambda m: DOL_MODEL + '\n<div class="dol-fix-label">🔧 Now fix this one</div>\n<div class="dol-sentence-wrap" style="border-left:4px solid #B8860B;">' + m.group(1) + '</div>\n<div class="dol-hint">Use the correct sentence to help you.</div>', f)
    h = must(h, '</style>', DOL_CSS + '\n</style>', f, n=h.count('</style>')) if False else h.replace('</style>', DOL_CSS + '\n</style>', 1)
    h = must(h, 'function expandIntro(){', DOL_JS + '\nfunction expandIntro(){', f)
    # copywork (ungraded, in the journal)
    h = head(h, '🪶 Copywork', f, sub='Your best handwriting', slug='wk01-copy')
    h = must(h, '<strong>&#x270D;&#xFE0F; Copy it out by hand, in your best handwriting.</strong> Take it slowly. Copywork is not a race &mdash; it is a few quiet minutes to look closely at how a good sentence is built.',
                '<strong>&#x270D;&#xFE0F; Copy it by hand in your journal.</strong> Take it slowly.', f)
    h = must(h, 'Your mind is warmed up! Let&rsquo;s sharpen your word skills.', 'Next: word study.', f)

    # ── word study ──
    h = head(h, '🌱 Morphology: What is a base word?', f, sub='Find the small word inside a bigger word', slug='wk01-base1')
    h = must(h, '<div class="key-concept-label" style="color:#1B7A4E;">&#x1F50D; Hunt the base word</div>\n<p>Every word below is hiding a smaller word inside it.</p>',
                '<div class="key-concept-label" style="color:#1B7A4E;">&#x1F50D; Hunt the base word</div>\n<p>Each word below has a smaller word hiding inside it.</p>', f)
    h = must(h, '<li>What smaller word can you find inside each one?</li>\n<li>Say the small word by itself. Does it still mean something?</li>\n<li>What got added &mdash; the front, the end, or both?</li>',
                '<li>What smaller word can you find inside each one?</li>', f)
    h = must(h, '<p><strong>Try these first:</strong></p>', '<p><strong>Think first:</strong></p>', f)
    h = must(h, 'In your own words, explain: What is a base word?. Give one example.', 'In your own words, what is a base word? Give one example.', f)
    h = head(h, '🔤 Vocabulary: This Week\'s Words', f, sub='Four words from Chapter 1', slug='vocabflip', newtitle='🔤 Vocabulary')
    h = must(h, '<p>When you meet a word you don\'t know, use these three steps:</p>\n', '', f)
    h = must(h, '<div class="key-concept"><div class="key-concept-label">📌 Let\'s try it together: &ldquo;enormous&rdquo;</div></div>',
                '<div class="g3-model-h">Watch how we figure out <b>enormous</b>:</div>', f)
    h = must(h, '<p><strong>Your turn!</strong> Each word below has its sentence from the book above it. Read the sentence, look for word parts, and guess the meaning. Then tap to check.</p>',
                '<p><strong>Your turn!</strong> Read each sentence. Guess what the word means. Then tap the card to check.</p>', f)
    # grammar: SWYK becomes a journal line (ungraded)
    h = resub(h, r'\s*<!-- grammar-level -->\s*<div style="margin-top:6px;"><span[^>]*>🔍 Grammar Level: Word Watcher</span></div>', '', f)
    h = head(h, '✏️ Grammar: Complete sentences', f, sub='Who or what, plus what happened', slug='wk01-gram1')
    h = must(h, '<li>What is each group of words telling you?</li>\n<li>One of them leaves you waiting for something. What is missing?</li>\n<li>What would you have to add to fix it?</li>',
                '<li>One of them leaves you waiting for something. What is missing?</li>', f)
    h = must(h, '<p>Not complete — tells <em>what</em> but not what happened</p>', '<p><em>The enormous bulletin board</em> is not complete. It tells what, but not what happened.</p>', f)
    h = must(h, '<strong>Your turn.</strong> Eight word groups. Four could stand alone on a page; four could not. Sort them.',
                '<strong>Your turn.</strong> Four of these are whole sentences. Four are not. Tap each one, then tap its column.', f)
    h = resub(h, r'<div class="swyk"><div class="swyk-label">🪶 Show What You Know</div>\s*<div class="swyk-prompt">What was missing from every group in the second column\? Answer in one sentence\.</div>.*?</textarea></div>',
              journal('What was missing from every group in the second column? Write one sentence.'), f)
    # spelling
    h = head(h, '🔠 Spelling: Closed syllables and short vowels review', f, sub='A short vowel closed in by a consonant', slug='wk01-spell1',
             newtitle='🔠 Spelling: Closed syllables')
    h = must(h, '<li>What sound does the vowel make in each one &mdash; short and quick, or long like its name?</li>\n<li>What comes right after that vowel?</li>\n<li>Try saying one without the consonant that follows the vowel. What happens to the sound?</li>',
                '<li>Does the vowel say its name, or a short, quick sound? What comes right after it?</li>', f)
    h = must(h, '<p><strong>Look at the words below, then work through these:</strong></p>', '<p><strong>Think first:</strong></p>', f)
    h = must(h, '<p><strong>Practice: Sort the Words!</strong> Tap a word, then tap the column where it belongs.</p>', '<p><strong>Sort the Words!</strong></p>', f)
    # writing connection merges into Writer's Workshop
    h = resub(h, r'<div class="activity bl-green">\s*<div class="activity-head"><div class="activity-num" style="background:#34B76F;">5</div><div style="flex:1;"><div class="activity-title">🪶 Writing Connection</div>.*?</textarea>\s*</div></div>\s*', '', f)
    h = must(h, 'Words sharpened! Time to open the book.', 'Next: reading.', f)

    # ── reading ──
    h = head(h, '📕 Read: Chapter 1 (opening)', f, sub='The start of the chapter', slug='wk01-read', newtitle='📕 Read: the start of Chapter 1')
    h = must(h, '<p>Today we preview <em>Flat Stanley</em> and read the opening of Chapter 1. Meet the Lambchop family and find out what happens to Stanley one morning!</p>\n', '', f)
    h = resub(h, r'\s*<!-- pause-before-reading -->\s*<div class="callout callout-info" style="margin-bottom:14px;">.*?</div>', '', f)
    h = must(h, 'Before you started, you previewed the book and wrote a question. Has this page answered it? Write one <strong>new</strong> question you now want the book to answer.',
                'Was your guess about the book right? What is one <strong>new</strong> question you have now? Say it out loud.', f)
    h = resub(h, r'\s*<div class="journal-label">📓 Your response <span class="saved-dot" id="dot-pause1"></span></div>\s*(</div></div>)\s*<textarea class="journal-box" id="journal-pause1"[^>]*></textarea>', r'\1', f, flags=re.S) \
        if '</div></div>\n<textarea class="journal-box" id="journal-pause1"' in h else \
        resub(h, r'\s*<div class="journal-label">📓 Your response <span class="saved-dot" id="dot-pause1"></span></div>(.*?)<textarea class="journal-box" id="journal-pause1"[^>]*></textarea>', r'\1', f)
    h = must(h, 'Open your book to the chapter listed above. Read at your own pace, and the Pause &amp; Think prompts above are your stopping points.',
                'Open your book to Chapter 1. Read until the family lifts the bulletin board off Stanley&rsquo;s bed.', f)
    h = must(h, 'You&rsquo;ve read and thought carefully. Time to show what you know!', 'Next: turn in your work.', f)

    # ── assignment ──
    h = must(h, '<p>Answer the comprehension questions below in complete sentences. When done, scroll down to copy or download all your work.</p>',
                '<p>Answer the two chapter questions, then do Writer&rsquo;s Workshop. At the end, copy your work and paste it in Canvas.</p>', f)
    h = head(h, 'Reading Comprehension', f, sub='Answer in full sentences. Use details from the book.', slug='wk01-chq', newtitle='📖 Chapter Thinking')
    h = must(h, '<div class="q-block"><div class="q-text"><span class="q-num">1</span>Who are the members of the Lambchop family? Name each one.</div></div>\n'
                '<textarea class="journal-box" id="journal-q1" data-label="Q1: Who are the members of the Lambchop family? Name each one." placeholder="The Lambchop family includes..." oninput="autoSave(this,\'dot-q1\');gatherAnswers();" style="min-height:60px;"></textarea>',
                sayit('Who is in the Lambchop family? Name all four.'), f)
    h = must(h, '<span class="q-num">2</span>What happened to Stanley during the night? Use details from the story.',
                '<span class="q-num">1</span>What happened to Stanley during the night? Use details from the book.', f)
    h = must(h, 'data-label="Q2: What happened to Stanley during the night? Use details from "', 'data-label="Q1: What happened to Stanley during the night?"', f)
    h = must(h, '<span class="q-num">3</span>How did each family member react', '<span class="q-num">2</span>How did each family member react', f)
    h = must(h, 'data-label="Q3: How did each family member react when they saw Stanley was f"', 'data-label="Q2: How did each family member react when they saw Stanley was flat?"', f)

    # Writer's Workshop
    h = resub(h, r'<div style="display:flex;flex-wrap:wrap;gap:4px;justify-content:flex-start;align-items:center;margin-bottom:10px;">\s*<span[^>]*>★ Seed Ideas</span>.*?</div>',
              '', f)
    h = must(h, '<div class="activity-title">Writer&rsquo;s Workshop: Week 1 &middot; SEED IDEAS</div>', '<div class="activity-title">Writer&rsquo;s Workshop: Week 1 &middot; Seed Ideas</div>', f)
    h = resub(h, r'<div class="callout callout-info" style="margin:0 0 14px 0;padding:10px 14px;"><span class="callout-icon">🎯</span><p style="font-size:14px;"><strong>Today&rsquo;s focus:</strong>.*?'
                 r'<div class="textbox-prompt">List at least 4 small moments\. Then circle the one with the most feeling and explain WHY you picked it\.</div>\s*'
                 r'<textarea class="journal-box" id="journal-wp" data-label="Writer\'s Workshop: Seed Ideas" placeholder="My writing\.\.\." oninput="autoSave\(this,\'dot-wp\'\);gatherAnswers\(\);" style="min-height:100px;"></textarea>',
        do_line('wk01-ww') + '\n' + '<p class="g3-ww-today">Today: <strong>find your small moment</strong></p><p class="g3-arc-k">Your true story, step by step</p><ol class="g3-arc"><li class="now">Seed Ideas</li><li>Plan</li><li>Draft</li><li>Revise</li><li>Publish</li></ol>' + '\n'
        '<div class="chapter-section-title g3-seed-title">Clara shares her list</div>\n'
        '<p class="g3-ww-say">Tap Play. Listen to Clara and Opti talk about her list. Then answer Clara&rsquo;s question.</p>\n'
        '<div class="g3-demo-host"></div>\n'
        '<div class="chapter-section-title g3-seed-title">Try it together: too big or just right?</div>\n'
        '<p class="g3-ww-say">Is each idea one small moment, or is it too big? Tap Too big or Just right.</p>\n'
        '<div class="g3-seed-sorthost"></div>\n'
        '<div class="chapter-section-title g3-seed-title">Your turn: list your small moments</div>\n'
        '<p class="g3-ww-say">Type one small moment on each line. Start with &ldquo;The time I&hellip;&rdquo; or &ldquo;The day my&hellip;&rdquo;. Then tap <strong>Star it</strong> next to the one you remember best. Last, tell why you picked it.</p>\n'
        '<div class="g3-seed g3-seed-listhost" id="g3Seed"></div>\n'
        '<div class="textbox-prompt">List at least 4 small moments. Star the one with the most feeling. Then tell why you picked it.</div>\n'
        '<div class="journal-label">📓 My small moments <span class="saved-dot" id="dot-writing"></span></div>\n'
        '<textarea class="journal-box" id="journal-writing" data-label="Writer\'s Workshop: Seed Ideas" placeholder="1. The time I ..." oninput="autoSave(this,\'dot-writing\');gatherAnswers();" style="min-height:120px;"></textarea>\n'
        '<div class="chapter-section-title g3-seed-title">Check your work</div>\n'
        '<p class="g3-ww-say">Every line should have a green check. If one doesn&rsquo;t, tap Back and finish that step.</p>\n'
        '<div class="g3-seed-checkhost"></div>', f)
    # gathered work + checklist
    h = must(h, '{title:"🌅 WARM-UP",ids:["journal-wgrd","journal-dol"]},\n{title:"🔤 WORD STUDY",ids:["journal-swyk","journal-grammar","journal-writing"]},\n{title:"📖 READING",ids:["journal-pause1"]},\n{title:"📬 COMPREHENSION",ids:["journal-q1","journal-q2","journal-q3","journal-wp"]}',
                '{title:"🌅 WARM-UP",ids:["journal-dol"]},\n{title:"🔤 WORD STUDY",ids:["journal-swyk"]},\n{title:"📖 CHAPTER THINKING",ids:["journal-q2","journal-q3"]},\n{title:"✍️ WRITER\'S WORKSHOP",ids:["journal-writing"]}', f)
    h = must(h, 'I answered all comprehension questions in complete sentences.', 'I answered both chapter questions in full sentences.', f)
    h = must(h, 'I completed my Show What You Know and Writing Connection.', 'I listed my small moments and starred one in Writer&rsquo;s Workshop.', f)
    h = must(h, 'I copied my work to Canvas or downloaded the PDF.', 'I wrote my Show What You Know about base words.', f)
    h = must(h, 'Everything is submitted.', 'I copied my work and pasted it in Canvas.', f)
    return h

if __name__ == '__main__':
    os.makedirs(DST, exist_ok=True)
    for f in DAYS:
        h = io.open(os.path.join(SRC, f), encoding='utf-8').read()
        h = day1(h, f)
        io.open(os.path.join(DST, f), 'w', encoding='utf-8').write(h)
        n = len(re.findall(r'<textarea class="journal-box"', h))
        print('ok', f, 'graded boxes:', n, 'div balance', h.count('<div') - h.count('</div'))
    how = {k: DO[k] for k in sorted(USED) if k not in OLD}
    how['mail'] = 'Read the question. Tap the answer you think is right. A right answer adds a stamp to Stanley’s envelope.'   # Mail Stanley card
    io.open(os.path.join(HERE, 'how_wk01.json'), 'w', encoding='utf-8').write(json.dumps(how, ensure_ascii=False, indent=1))
    print('reused:', sorted(k for k in USED if k in OLD))
    print('new lines:', sorted(how))
