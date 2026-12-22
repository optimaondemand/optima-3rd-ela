"""Refresh 1: Word Study gets the Writer's Workshop routine (Bethany, Dec 17 2026).

Each strand (morphology, vocabulary, grammar, spelling) becomes the same 5 steps:
  0. Opti says the goal (his teach button; the What to do line says "Tap Opti and listen")
  1. Watch: an on-page demo (Opti, or Clara and Opti) in a .g3-demo-host[data-demo]
  2. Try one together: tap your guess (.g3-guess-host) or a clue hunt, then the page's own explanation opens
  3. Your turn: the page's own practice
  4. So the rule is...: a one-line rule card the student keeps (.g3-rule-host)
Each step starts with a .chapter-section-title heading and one .g3-ww-say direction, which the sticky
What to do strip shows (refresh3.js stepStrips).

Runs after plain_wk01.py, on ~/g3w01/pristine/lesson-1-1-launch-intro.html. Every replacement asserted.
"""
import io, os, sys

P = os.path.expanduser('~/g3w01/pristine/lesson-1-1-launch-intro.html')
s = io.open(P, encoding='utf-8').read()
if 'data-demo="morph"' in s:
    sys.exit('ws_wk01: already applied (re-run plain_wk01.py first)')


def H(title, say):
    return ('<h3 class="chapter-section-title g3-seed-title">%s</h3>\n<p class="g3-ww-say">%s</p>\n' % (title, say))


def host(kind, key):
    return '<div class="g3-%s-host" data-%s="%s"></div>\n' % (kind, kind, key)


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:90])
    s = s.replace(old, new)


def cut(start, end):
    """Remove from start through end (both included). Both must be unique."""
    global s
    assert s.count(start) == 1, start[:80]
    a = s.index(start)
    b = s.index(end, a) + len(end)
    s = s[:a] + s[b:]
    return a


RULE = lambda key: H('So the rule is…', 'Read it. Then tap <b>Keep this rule</b>.') + host('rule', key)

# ── MORPHOLOGY ──
a = s.index('<p class="g3-do" data-say="wk01-base1">'); b = s.index('</p>', a) + 4
s = s[:b] + '\n' + H('Watch Opti find a base word', 'Tap <b>Play</b>. Watch Opti find the small word hiding inside a big word.') + host('demo', 'morph') + s[b:]
rep('<!-- morph-notice-first -->\n<div class="key-concept NOTICEBOX" style="background:#EAF6EF',
    H('Try one together', 'Read the question. Then tap your answer.') +
    '<!-- morph-notice-first -->\n<div class="key-concept NOTICEBOX" style="background:#EAF6EF')
a = cut('<div class="callout callout-info" style="margin-top:14px;"><span class="callout-icon">&#x1F9D0;</span><p><strong>Think first:</strong></p>\n<ul style="margin:6px 0 0 20px;font-size:15px;color:#3A4A6B;line-height:1.8;">\n<li>What smaller word can you find inside each one?</li>',
        "<button class=\"dol-check-btn\" onclick=\"document.getElementById('morphNotice').classList.toggle('show')\">&#x1F50D; See what was hiding</button>\n")
s = s[:a] + host('guess', 'morph') + s[a:]
rep('<div class="callout callout-info"><span class="callout-icon">🧩</span><p><strong>Practice: Find the Base Word!</strong></p></div>\n',
    H('Your turn: find the base word', 'Type the base word in each box. Then tap <b>Check My Answers</b>.'))
rep('<div class="swyk"><div class="swyk-label">🪶 Show What You Know</div>',
    H('Show what you know', 'Type your answer in the box.') +
    '<div class="swyk"><div class="swyk-label">🪶 Show What You Know</div>')
rep('oninput="autoSave(this,\'dot-swyk\')"></textarea></div>\n',
    'oninput="autoSave(this,\'dot-swyk\')"></textarea></div>\n' + RULE('morph'))

# ── VOCABULARY ──
a = s.index('<p class="g3-do" data-say="vocabflip">'); b = s.index('</p>', a) + 4
s = s[:b] + '\n' + H('Watch Opti figure out a word', 'Tap <b>Play</b>. Watch Opti use clues to figure out <b>enormous</b>.') + host('demo', 'vocab') + s[b:]
a = cut('<div class="g3-model-h">Watch how we figure out <b>enormous</b>:</div>',
        '<p><strong>Your turn!</strong> Read each sentence. Guess what the word means. Then tap the card to check.</p></div>\n')
s = s[:a] + H('Try one together: hunt for clues', 'Read the sentence. Tap the clue. Then tap what you think <b>bulletin</b> means.') + s[a:]
# split the grid: card 1 is the together card, cards 2-4 are the student's turn
g = s.index('<div class="vocab-grid">', s.index('data-demo="vocab"'))
second = s.index('<div class="vocab-decode-item">', s.index('<div class="vocab-decode-item">', g) + 10)
s = s[:second] + '</div>\n' + H('Your turn: be the word detective', 'Do the same for each word: tap the clue, then the meaning. Last, play Quick Match.') + '<div class="vocab-grid">\n' + s[second:]
rep('</div><div class="match-feedback" id="matchFeedback">✨ All matched!</div></div>\n',
    '</div><div class="match-feedback" id="matchFeedback">✨ All matched!</div></div>\n' + RULE('vocab'))

# ── GRAMMAR ──
a = s.index('<p class="g3-do" data-say="wk01-gram1">'); b = s.index('</p>', a) + 4
s = s[:b] + '\n' + H('Watch Clara and Opti fix a sentence', 'Tap <b>Play</b>. Watch Clara finish a sentence that is missing a part.') + host('demo', 'gram') + s[b:]
a = cut('<div class="key-concept" style="background:#F0F7FF;border-color:#C8DCEE;margin:0 0 14px;">\n<div class="key-concept-label" style="color:#3D5285;">&#x1F50E; What do you notice?</div>',
        'but why not?</p>\n</div>\n')
s = s[:a] + H('Try one together', 'Read both. Then tap your answer.') + s[a:]
# the two Look boxes repeat the two choices in the guess card, so they come out
for t in ('Stanley felt fine.', 'The enormous bulletin board.'):
    rep('<div class="task-box" style="background:#FFF8E8;border-color:#F5E6C8;"><div class="task-label" style="color:#C7922C;">👀 Look</div>\n<div class="task-sentence">%s</div>\n</div>\n' % t, '')
a = cut('<div class="callout callout-info" style="margin-top:14px;"><span class="callout-icon">&#x1F4AD;</span><p><strong>Think it through.</strong></p>',
        "<button class=\"dol-check-btn\" onclick=\"document.getElementById('gramNotice').classList.toggle('show')\">&#x1F50D; Now check your thinking</button>\n")
s = s[:a] + host('guess', 'gram') + s[a:]
rep('<div class="callout callout-info" style="margin-top:14px;"><span class="callout-icon">🎯</span><p><strong>Your turn.</strong> Four of these are whole sentences. Four are not. Tap each one, then tap its column.</p></div>\n',
    H('Your turn: sort them', 'Four are whole sentences. Four are not. Tap one, then tap its column.'))
# the journal question rides with the rule, so it has a direction that fits it
J = '<div class="callout callout-info g3-journal"><span class="callout-icon">📓</span><p><strong>In your journal:</strong> What was missing from every group in the second column? Write one sentence.</p></div>\n'
rep(J, H('So the rule is…', 'Tap <b>Keep this rule</b>. Then answer the journal question.') + host('rule', 'gram') + J)

# ── SPELLING ──
a = s.index('<p class="g3-do" data-say="wk01-spell1">'); b = s.index('</p>', a) + 4
s = s[:b] + '\n' + H('Watch Opti listen to the vowel', 'Tap <b>Play</b>. Say each word with Opti and listen to the vowel.') + host('demo', 'spell') + s[b:]
rep('<!-- spell-notice-first -->\n<div class="key-concept NOTICEBOX" style="background:#EEF3FA',
    H('Try one together', 'Say the word out loud. Then tap your answer.') +
    '<!-- spell-notice-first -->\n<div class="key-concept NOTICEBOX" style="background:#EEF3FA')
a = cut('<div class="callout callout-info" style="margin-top:14px;"><span class="callout-icon">&#x1F9D0;</span><p><strong>Think first:</strong></p>\n<ul style="margin:6px 0 0 20px;font-size:15px;color:#3A4A6B;line-height:1.8;">\n<li>Does the vowel say its name',
        "<button class=\"dol-check-btn\" onclick=\"document.getElementById('spellNotice').classList.toggle('show')\">&#x1F442; Now name the pattern</button>\n")
s = s[:a] + host('guess', 'spell') + s[a:]
rep('<div class="callout callout-info"><span class="callout-icon">🎮</span><p><strong>Sort the Words!</strong></p></div>\n',
    H('Your turn: sort the words', 'Say each word. Tap it, then tap <b>closed</b> or <b>not closed</b>.'))
rep('</div><div class="sort-score" id="sortScore"></div></div>\n</div></div>\n<div class="tab-next-wrap">',
    '</div><div class="sort-score" id="sortScore"></div></div>\n' + RULE('spell') + '</div></div>\n<div class="tab-next-wrap">')

# the "Say them out loud" box says "below"; the words are in the sort, two steps on
rep('<p>Say every word below out loud before you read anything else.</p>',
    '<p>Say <b>bed</b>. Now say <b>bike</b>. Listen to the vowel in each one.</p>')

# ── say it once ──
# morphology: the "Hunt the base word" box repeats the direction and the guess question; the words box gave away
# the answer (play + ing = playing) before the guess, so it shows just the three words
cut('<div class="key-concept NOTICEBOX" style="background:#EAF6EF', 'Each word below has a smaller word hiding inside it.</p>\n</div>\n')
cut('<div class="key-concept"><div class="key-concept-label">📌 The words</div>', '<p><strong>re + play = replay</strong></p>\n</div>\n')
# spelling: the "Say them out loud" box repeats the direction and the guess question
cut('<div class="key-concept NOTICEBOX" style="background:#EEF3FA', 'Listen to the vowel in each one.</p>\n</div>\n')
# grammar: the guess's "why" already says who + what happened; the reveal keeps only the rule
rep('<p>Subject: <em>Stanley</em> — Predicate: <em>felt fine</em></p>\n<p><em>The enormous bulletin board</em> is not complete. It tells what, but not what happened.</p>\n', '')

io.open(P, 'w', encoding='utf-8').write(s)
print('ws_wk01: Word Study routine added')
