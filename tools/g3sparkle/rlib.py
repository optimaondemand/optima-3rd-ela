"""Helpers for Semester Refresh lesson transforms (Dec 2026).

Every refresh lesson script (r_W_D.py) reads the lesson from git HEAD, rewrites it to the refresh design
and writes ~/g3w01/pristine/<file>. Content is never invented here: each script carries its own
checked text. Every replacement is asserted, so a page that drifted stops the build."""
import io, os, re, subprocess, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.expanduser('~/g3w01/pristine')


def head_file(f):
    return subprocess.check_output(['git', 'show', 'HEAD:' + f], cwd=REPO).decode('utf-8')


def save(f, s):
    os.makedirs(OUT, exist_ok=True)
    io.open(os.path.join(OUT, f), 'w', encoding='utf-8').write(s)
    n = len(re.findall(r'<textarea class="journal-box"', s))
    bal = s.count('<div') - s.count('</div')
    print('ok', f, 'graded boxes:', n, 'div balance:', bal)
    assert n == 5, 'need exactly 5 graded boxes, found %d' % n
    assert bal == 0, 'div balance %d' % bal


class Page:
    def __init__(self, f):
        self.f = f
        self.s = head_file(f)

    # ── plain edits ──
    def rep(self, old, new, n=1):
        c = self.s.count(old)
        if c != n: sys.exit('%s: expected %d of %r, found %d' % (self.f, n, old[:120], c))
        self.s = self.s.replace(old, new)

    def resub(self, pat, new, n=1, flags=re.S):
        self.s, c = re.subn(pat, new, self.s, count=n, flags=flags)
        if c != n: sys.exit('%s: pattern %r matched %d' % (self.f, pat[:90], c))

    # ── balanced <div> blocks ──
    def end_of(self, i):
        """index just past the </div> that closes the <div ...> starting at i"""
        assert self.s.startswith('<div', i), self.s[i:i + 40]
        depth = 0
        for m in re.finditer(r'<(/?)div\b[^>]*>', self.s[i:]):
            depth += -1 if m.group(1) else 1
            if depth == 0: return i + m.end()
        sys.exit('unbalanced block at %d' % i)

    def block(self, needle, start=0):
        """the whole <div> whose opening tag contains needle (e.g. 'id="morphMatch"')"""
        j = self.s.find(needle, start)
        if j < 0: sys.exit('%s: no %r' % (self.f, needle))
        i = self.s.rfind('<div', 0, j + 1)
        return i, self.end_of(i)

    def get(self, needle, start=0):
        i, k = self.block(needle, start); return self.s[i:k]

    def activity(self, title):
        """(start, end) of the .activity whose title starts with title"""
        j = self.s.find('activity-title">' + title)
        if j < 0: sys.exit('%s: no activity %r' % (self.f, title))
        i = self.s.rfind('<div class="activity ', 0, j)
        return i, self.end_of(i)

    def set_body(self, title, body, newtitle=None, sub=None):
        i, k = self.activity(title)
        a = self.s[i:k]
        b = a.find('<div class="activity-body"'); be = b + (self.end_of(i + b) - (i + b))
        old = a[b:be]
        keep = ''.join(m.group(0) + '\n' for m in re.finditer(r'<script>.*?</script>', old, re.S) if m.group(0) not in body)   # the page's own game code lives in its bodies
        a = a[:a.find('>', b) + 1] + '\n' + body + '\n' + keep + '</div>' + a[be:]
        if newtitle: a = a.replace('activity-title">' + title, 'activity-title">' + newtitle, 1)
        if sub is not None: a = re.sub(r'(<div class="activity-sub">)[^<]*', lambda m: m.group(1) + sub, a, count=1)   # keeps any <script> that lives in the sub line
        self.s = self.s[:i] + a + self.s[k:]

    def drop_activity(self, title):
        i, k = self.activity(title); self.s = self.s[:i] + self.s[k:]

    def save(self): save(self.f, self.s)


# ── markup pieces (same classes the 1.1 pilot uses) ──
def do(text, slug=''):
    return '<p class="g3-do"%s><b>What to do:</b> %s</p>\n' % (' data-say="%s"' % slug if slug else '', text)

def H(title, say):
    return '<h3 class="chapter-section-title g3-seed-title">%s</h3>\n<p class="g3-ww-say">%s</p>\n' % (title, say)

def host(kind, key=None):
    return '<div class="g3-%s-host"%s></div>\n' % (kind, ' data-%s="%s"' % (kind, key) if key else '')

def journal(text):
    return '<div class="callout callout-info g3-journal"><span class="callout-icon">📓</span><p><strong>In your journal:</strong> %s</p></div>\n' % text

def sayit(text):
    return '<div class="callout callout-info g3-sayit"><span class="callout-icon">🗣️</span><p><strong>Say it out loud:</strong> %s</p></div>\n' % text

def box(bid, label, placeholder, dot=None, rows=None, wrap=False):
    dot = dot or 'dot-' + bid.replace('journal-', '')
    if wrap: return '<div class="g3-wbox">\n' + box(bid, label, placeholder, dot, rows) + '</div>\n'   # label + box stay on one step
    return ('<div class="journal-label">📓 %s <span class="saved-dot" id="%s"></span></div>\n'
            '<textarea class="journal-box" id="%s" data-label="%s" placeholder="%s" oninput="autoSave(this,\'%s\');gatherAnswers();"%s></textarea>\n'
            % (label, dot, bid, label.replace('"', '&quot;'), placeholder, dot, ' style="min-height:%dpx;"' % rows if rows else ''))

def swyk(prompt, bid='journal-swyk', placeholder='I know that...'):
    return ('<div class="swyk"><div class="swyk-label">🪶 Show What You Know</div>\n<div class="swyk-prompt">%s</div>\n' % prompt +
            box(bid, 'Your answer', placeholder, 'dot-swyk').replace('data-label="Your answer"', 'data-label="SWYK: %s"' % prompt.replace('"', '&quot;')) + '</div>\n')

def question(n, q):
    return '<div class="g3-q"><span class="g3-q-n">%d</span> %s</div>\n' % (n, q)


# ── shared page fixes for every refreshed Semester 1 lesson ──
def common(p, checklist, gather):
    """CPALMS label, tap-to-learn DOL support, the 5-box Copy my work list and the turn-in checklist."""
    from plain_wk01 import DOL_CSS, DOL_JS
    p.rep('<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>')
    if 'function dolHighlight' not in p.s:
        p.s = p.s.replace('</style>', DOL_CSS + '\n</style>', 1)
        p.rep('function expandIntro(){', DOL_JS + '\nfunction expandIntro(){')
    p.resub(r'\{title:"🌅 WARM-UP"[^\n]*\n(?:\{title:[^\n]*\n)*?\{title:[^\n]*\}(?=\n\];|\];)', gather)
    items = re.findall(r'<div class="turn-in-item" onclick="toggleCheck\(this\)">.*?</div></div>', p.s)
    assert len(items) == len(checklist), (len(items), len(checklist))
    for old, new in zip(items, checklist):
        p.rep(old, re.sub(r'(turn-in-item-text">).*?(</div>)', lambda m: m.group(1) + new + m.group(2), old))

GATHER = ('{title:"🌅 WARM-UP",ids:["journal-dol"]},\n{title:"🔤 WORD STUDY",ids:["journal-swyk"]},\n'
          '{title:"📖 CHAPTER THINKING",ids:["journal-q2","journal-q3"]},\n{title:"✍️ WRITER\'S WORKSHOP",ids:["journal-writing"]}')

def dol_body(model_html, fix_raw, fixed_html, do_text='Tap the highlighted parts of the correct sentence to see why they are right. Then choose Sentence A or Sentence B, and type it the right way in the box.'):
    return (do(do_text, 'dol') +
      '<div class="task-box">\n<div class="dol-model-label">&#9989; The correct sentence</div>\n'
      '<div class="dol-sentence-wrap" id="dolModel" style="border-left:4px solid #34B76F;">' + model_html + '</div>\n'
      '<div id="dolExplain" style="min-height:24px;margin-top:6px;font-size:15px;color:#1B7A4E;font-weight:700;"></div>\n'
      '<div class="dol-fix-label">🔧 Now fix this one</div>\n'
      '<div class="dol-sentence-wrap" style="border-left:4px solid #B8860B;">' + fix_raw + '</div>\n'
      '<div class="dol-hint">Use the correct sentence to help you.</div>\n'
      '<div class="journal-label">📓 Write the corrected sentence <span class="saved-dot" id="dot-dol"></span></div>\n'
      '<textarea class="journal-box" id="journal-dol" data-label="DOL: Corrected sentence" placeholder="Write the corrected sentence here..." oninput="autoSave(this,\'dot-dol\')" style="min-height:70px;"></textarea>\n'
      '<button class="dol-check-btn" onclick="document.getElementById(\'dolAns\').classList.toggle(\'show\')">🔍 Check My Work</button>\n'
      '<div class="dol-answer" id="dolAns">\n<p style="margin-bottom:8px;"><strong>Corrected:</strong></p>\n<p>' + fixed_html + '</p>\n</div></div>')

def hl(word, why):
    return '<span class="dol-highlight-word" onclick="dolHighlight(this,\'%s\')">%s</span>' % (why.replace("'", "\\'"), word)

def lens_body(intro, lenses, journal_text, extra=None):
    """lenses: [(label, tip)] – the layer turns the first two into tap cards"""
    lis = ''.join('<li><strong>%s</strong> %s</li>\n' % l for l in lenses + (extra or []))
    return (do('Read the two lenses. Tap the one you will use today.', 'lens') + '<p>%s</p>\n' % intro +
      '<div class="key-concept" style="background:#F0F7FF;border-color:#C8DCEE;margin:10px 0;">\n<div class="key-concept-label" style="color:#3D5285;">&#x1F50D; How to Do It</div>\n'
      '<ol style="margin:6px 0 6px 20px;font-size:14px;color:#3A4A6B;line-height:1.8;">\n' + lis + '</ol>\n</div>\n' + journal(journal_text))

def read_body(do_text, pause_html, chapter_label, prompt, deco='📬'):
    return (do(do_text, 'read') +
      '<div class="pause-columns"><div class="pause-col">\n<div class="socratic-box" style="margin-bottom:0;"><div class="socratic-label">⏸️ Pause &amp; Think</div>\n'
      '<p class="socratic-q">' + pause_html + '</p></div>\n</div></div>\n'
      '<div class="open-book-wrap"><div class="open-book-cover"></div><div class="open-book-spine"></div><div class="open-book-pages-3"></div><div class="open-book-pages-2"></div><div class="open-book-pages-1"></div>\n'
      '<div class="open-book"><div class="open-book-left"><div class="open-book-left-deco">' + deco + '</div></div>\n'
      '<div class="open-book-right"><div class="open-book-title"><em>Flat Stanley</em></div><div style="height:10px;"></div>\n'
      '<div class="open-book-chapter" style="font-size:14px;color:#7A88A8;font-style:normal;font-family:\'Nunito\',sans-serif;font-weight:700;">' + chapter_label + '</div>\n'
      '<div class="open-book-prompt" style="margin-top:8px;">' + prompt + '</div></div></div></div>\n')

def chq_body(do_text, say_text, q1, ph1, q2, ph2):
    return (do(do_text, 'chq') + sayit(say_text) +
      '<div class="q-block"><div class="q-text"><span class="q-num">1</span>%s</div></div>\n' % q1 +
      '<textarea class="journal-box" id="journal-q2" data-label="Q1: %s" placeholder="%s" oninput="autoSave(this,\'dot-q2\');gatherAnswers();" style="min-height:60px;"></textarea>\n' % (re.sub('<[^>]+>', '', q1).replace('"', '&quot;'), ph1) +
      '<div class="q-block"><div class="q-text"><span class="q-num">2</span>%s</div></div>\n' % q2 +
      '<textarea class="journal-box" id="journal-q3" data-label="Q2: %s" placeholder="%s" oninput="autoSave(this,\'dot-q3\');gatherAnswers();" style="min-height:60px;"></textarea>\n' % (re.sub('<[^>]+>', '', q2).replace('"', '&quot;'), ph2))

def ww_head(today, step=0):
    arc = ''.join('<li%s>%s</li>' % (' class="now"' if i == step else (' class="done"' if i < step else ''), n) for i, n in enumerate(['Seed Ideas', 'Plan', 'Draft', 'Revise', 'Publish']))
    return (do('Tap Opti: today’s goal and listen. Then find %s on the path below. That’s your step today.' % ['Seed Ideas', 'Plan', 'Draft', 'Revise', 'Publish'][step], 'ww') +
            '<p class="g3-ww-today">Today: <strong>%s</strong></p><p class="g3-arc-k">Your true story, step by step</p><ol class="g3-arc">%s</ol>\n' % (today, arc))


def around(p, inner, cls):
    """the <div class="cls..."> that encloses the text inner"""
    j = p.s.find(inner)
    if j < 0: sys.exit('%s: no %r' % (p.f, inner))
    i = p.s.rfind('<div class="%s' % cls, 0, j)
    return p.s[i:p.end_of(i)]


def body_of(p, title):
    """inner html of an activity's body"""
    i, k = p.activity(title)
    b = p.s.find('<div class="activity-body"', i)
    e = p.end_of(b)
    return p.s[p.s.find('>', b) + 1:e - 6]
