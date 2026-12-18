#!/usr/bin/env python3
"""Week 1 accuracy + copyright fixes (Semester Refresh 1 pilot, Bethany Dec 16 2026).

Flat Stanley is under copyright, so (project rules):
  - DOL model and fix-it sentences are original, not lines from the novel
  - copywork points to the student's own book with a locating phrase
  - grammar 'Look' examples are original
Also: the standards bar says CPALMS (the team's name), and quotes that stop
mid-sentence get an ellipsis so they never read as a whole sentence.

Reads the repo file, writes ~/g3w01/pristine-orig/<file>. Every replacement asserted."""
import io, os, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DST = os.path.expanduser('~/g3w01/pristine-orig')
DAYS = ['lesson-1-1-launch-intro.html']

def must(h, old, new, f, n=1):
    c = h.count(old)
    if c != n: sys.exit('%s: expected %d of %r, found %d' % (f, n, old[:110], c))
    return h.replace(old, new)

def day1(h, f):
    h = must(h, '<div class="standards-group-label">Florida B.E.S.T.</div>', '<div class="standards-group-label">CPALMS</div>', f)
    # epigraph: the sentence keeps going in the book
    h = must(h, '&ldquo;Across it lay the enormous bulletin board that Mr. Lambchop had given the boys a Christmas ago.&rdquo;',
                '&ldquo;Across it lay the enormous bulletin board that Mr. Lambchop had given the boys a Christmas ago&hellip;&rdquo;', f)
    # DOL: original model + fix-it, same skills (quotation marks, comma inside, Mrs., names)
    h = must(h, '<div class="task-sentence" style="border-left-color:#34B76F;">"I will go wake the boys," Mrs. Lambchop said to her husband, George Lambchop.</div>',
                '<div class="task-sentence" style="border-left-color:#34B76F;">&ldquo;We need a bigger mailbox,&rdquo; Mrs. Lambchop told her son, Arthur Lambchop.</div>', f)
    h = must(h, 'Notice: The dialogue starts with a capital <em>I</em> and is wrapped in quotation marks.',
                'Notice: The spoken words start with a capital <em>W</em> and are wrapped in quotation marks.', f)
    h = must(h, 'proper names (<em>Lambchop</em>, <em>George</em>) are capitalized.',
                'names (<em>Lambchop</em>, <em>Arthur</em>) are capitalized.', f)
    h = must(h, '<div class="task-sentence" style="border-left-color:#c7627e;">arthur called from the bedroom he shared with his brother stanley come here and look</div>',
                '<div class="task-sentence" style="border-left-color:#c7627e;">stanley said to his mother mrs lambchop i feel fine</div>', f)
    h = must(h, '<p><strong>Arthur</strong> called from the bedroom he shared with his brother<strong>.</strong> <strong>&ldquo;Stanley,</strong> come here and look<strong>!&rdquo;</strong></p>',
                '<p><strong>S</strong>tanley said to his mother, <strong>M</strong>rs<strong>.</strong> <strong>L</strong>ambchop, <strong>&ldquo;I</strong> feel fine<strong>.&rdquo;</strong></p>', f)
    # copywork: a locating phrase, not the novel's words
    h = must(h, '<div class="copywork-label">📜 From the novel</div>\n<div class="copywork-text">Breakfast was ready. &ldquo;I will go wake the boys,&rdquo; Mrs. Lambchop said to her husband, George Lambchop.</div>',
                '<div class="copywork-label">📜 From your book</div>\n<div class="copywork-text">Open to the first page of Chapter 1. Copy the first <strong>two sentences</strong> of the chapter. They start with <em>&ldquo;Breakfast was ready.&rdquo;</em></div>', f)
    h = must(h, 'Notice how the author starts with a short, complete sentence. Then dialogue begins with a quotation mark.',
                'The first sentence is short and complete. The second one has someone talking, so it uses quotation marks.', f)
    # vocabulary model: the book's sentence keeps going
    h = must(h, '&ldquo;Across it lay the <em>enormous</em> bulletin board that Mr. Lambchop had given the boys.&rdquo;',
                '&ldquo;Across it lay the <em>enormous</em> bulletin board that Mr. Lambchop had given the boys&hellip;&rdquo;', f)
    h = must(h, '&ldquo;Across it lay the enormous <strong>bulletin</strong> board that Mr. Lambchop had given the boys.&rdquo;',
                '&ldquo;Across it lay the enormous <strong>bulletin</strong> board that Mr. Lambchop had given the boys&hellip;&rdquo;', f)
    h = must(h, '&ldquo;Across it lay the <strong>enormous</strong> bulletin board.&rdquo;',
                '&ldquo;Across it lay the <strong>enormous</strong> bulletin board&hellip;&rdquo;', f)
    # grammar: original example
    h = must(h, '<div class="task-sentence">Stanley was not hurt.</div>', '<div class="task-sentence">Stanley felt fine.</div>', f)
    h = must(h, '<p>Subject: <em>Stanley</em> — Predicate: <em>was not hurt</em></p>', '<p>Subject: <em>Stanley</em> — Predicate: <em>felt fine</em></p>', f)
    return h

if __name__ == '__main__':
    os.makedirs(DST, exist_ok=True)
    for f in DAYS:
        h = io.open(os.path.join(REPO, f), encoding='utf-8').read()
        o = h.count('<div') - h.count('</div')
        h = day1(h, f)
        assert h.count('<div') - h.count('</div') == o
        io.open(os.path.join(DST, f), 'w', encoding='utf-8').write(h)
        print('ok', f)
