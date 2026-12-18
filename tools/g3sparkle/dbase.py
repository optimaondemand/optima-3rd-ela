"""Week-level DATA shared by the refreshed lessons of a week: copied from that week's Day 1 DATA so the
glossary, journal notes and helper stay the same all week."""
import io, json, os
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def day1(week):
    return json.load(io.open(os.path.join(REPO, 'data', 'lesson-%d-1.json' % week), encoding='utf-8'))

def write(name, D):
    p = os.path.join(REPO, 'data', name)
    io.open(p, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, indent=1))
    n = sum(len(m.get('script', '')) for m in D.get('teach', {}).get('mods', [])) + len(D.get('transcripts', {}).get('welcome', ''))
    for d in [D.get('demo')] + D.get('demos', []):
        if d: n += sum(len(m.get('say', '')) for m in d['moves']) + len(d.get('end', '')) + (len(d['ask']['q']) + sum(len(o['reply']) for o in d['ask']['opts']) if d.get('ask') else 0)
    print('wrote', p, '· scripts:', n, 'characters')

def mod(id, find, script, todo, label=None, fold=None):
    m = {"id": id, "find": find, "fold": fold or [], "todo": todo, "script": script}
    if label: m["label"] = label
    return m

def mail(items):
    for k, it in enumerate(items): it["s"] = "morph" if k < 4 else "spell"
    return items

# Reasons for wrong taps on the vocabulary Quick Match (same four words all of week 1)
VOCAB_MISS_W1 = {
 "bulletin": "Bulletin goes with board. Which meaning is about a board where people leave messages?",
 "examined": "Think about what Dr. Dan did to Stanley in his office. Which meaning fits that?",
 "enormous": "The board was big enough to lie across a whole bed. Which meaning is about size?",
 "marvel": "Dr. Dan couldn’t explain a flat boy, and he was amazed. Which meaning is about that feeling?"}

# Week 2: Days 1-2 use four Chapter 1 words; Days 3-4 use four Chapter 2 words.
VOCAB_MISS_W2A = {
 "cheerfully": "Stanley wasn’t hurt, and he sounded happy under the board. Which meaning is about a happy way?",
 "politeness": "The Lambchops like careful speech. Which meaning is about good manners?",
 "measurements": "The nurse found out Stanley was four feet tall. Which meaning is about size?",
 "altered": "A tailor works on clothes so they fit. Which meaning is about changing something?"}
VOCAB_MISS_W2B = {
 "grating": "Mrs. Lambchop’s ring slipped between metal bars over a hole. Which meaning is about bars?",
 "envelope": "Stanley was mailed in one. Which meaning is about mailing?",
 "valuable": "Thomas wrote it on Stanley’s envelope so people would be careful. Which meaning is about being worth a lot?",
 "limber": "Stanley’s envelope was folded, and he straightened right up. Which meaning is about bending easily?"}


def check_mail(D, week, day, pages):
    """Word-game rules (skill: 8 items, none repeated in the week, none an answer on the page). Every bold target
    word and every right answer must be new this week, must not show up on any of the week's pages, and must not
    be an example in any script or demo. pages: the week's pristine files."""
    import re, html as H, glob
    def words(t): return set(re.findall(r"[a-z]+", H.unescape(re.sub(r'<[^>]+>', ' ', t)).lower()))
    def targets(D):
        out = set()
        for it in D["wordgame"]["items"]:
            out |= set(w for w in re.findall(r'<b>([^<]+)</b>', it["q"]) for w in [w.lower()] if len(w) > 2)
            r = it["opts"][it["a"]].strip().lower()
            if re.fullmatch(r"[a-z]+", r): out.add(r)   # a one-word right answer is a target too
        return out
    mine = targets(D)
    assert len(D["wordgame"]["items"]) == 8, 'need 8 word-game items'
    for k in range(1, 5):
        if k == day: continue
        f = os.path.join(REPO, 'data', 'lesson-%d-%d.json' % (week, k))
        if os.path.exists(f):
            other = targets(json.load(io.open(f, encoding='utf-8')))
            assert not (mine & other), 'word game repeats day %d: %s' % (k, sorted(mine & other))
    def answers(pg):
        """the words a student taps, types or sorts in the page's own games"""
        out = set()
        for pat in (r'data-answer="([^"]+)"', r'<span class="sort-chip"[^>]*>([^<]+)<', r'class="match-item is-word"[^>]*>([^<]+)<',
                    r'class="spotter-word"[^>]*>([^<]+)<', r'class="ladder-word"[^>]*>([^<]+)<', r'class="fillin-item">[^<]*<em>([^<]+)</em>',
                    r'class="spell-word[^"]*"[^>]*>([^<]+)<'):
            for m in re.findall(pat, pg): out |= set(re.findall(r"[a-z]+", H.unescape(m).lower()))
        m = re.search(r'var\s+(?:DICE|SPELL_DICE|diceWords)\w*\s*=\s*\[(.*?)\]', pg, re.S)
        if m: out |= set(re.findall(r"[a-z]+", m.group(1).lower()))
        return out
    seen = set()
    for f in pages: seen |= answers(io.open(f, encoding='utf-8').read())
    ex = json.dumps([D.get("demo", {}).get("doc"), [d.get("doc") for d in D.get("demos", [])],
                     [[o.get("t") for o in g.get("opts", [])] + [i if isinstance(i, str) else i.get("t") for i in g.get("items", [])] for g in D.get("guess", [])]], ensure_ascii=False)
    seen |= set(w for w in words(ex) if len(w) > 2)   # little words (so, we) turn up in any example sentence
    hit = sorted(w for w in mine if w in seen)
    assert not hit, 'word-game answers that are game answers on a week %d page or examples in a demo or guess: %s' % (week, hit)
    print('word game ok:', ', '.join(sorted(mine)))
