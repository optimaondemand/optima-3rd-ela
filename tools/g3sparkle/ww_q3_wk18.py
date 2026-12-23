#!/usr/bin/env python3
"""Writer's Workshop backport, week 18 pilot (Bethany, Dec 23 2026: "apply those changes to the rest of the year without
changing anything else"). Only the Writer's Workshop body and its DATA keys change: Clara and Opti talk + demo with
Clara's ask, a try-it-together tap with reasons, notebook carry-forward, Studio tools and the check list.
The title, the standards block, Word Study, Reading, the checklist and every other DATA key stay byte-identical.
Run from the repo root: python3 tools/g3sparkle/ww_q3_wk18.py"""
import io, json, re, sys
sys.path.insert(0, 'tools/g3sparkle')
from rlib import do, H, host, box

ARC = (['Claim', 'Reason', 'Example', 'Check'], 'Your opinion about a character, step by step')
GLASSES = ['capital', 'endmark', 'i', 'andthen']

def head(today, step):
    steps, k = ARC
    lis = ''.join('<li%s>%s</li>' % (' class="now"' if i == step else (' class="done"' if i < step else ''), n) for i, n in enumerate(steps))
    return (do('Tap Opti: today’s goal and listen. Then find %s on the path below. That’s your step today.' % steps[step], 'ww') +
            '<p class="g3-ww-today">Today: <strong>%s</strong></p><p class="g3-arc-k">%s</p><ol class="g3-arc">%s</ol>\n' % (today, k, lis))

CLAIM = 'Prince Brat is the most unfair character because he uses his power to hurt others.'
REASON = 'One reason is that he wants Jemmy whipped hard for things the prince did.'
EXAMPLE = 'For example, in Chapter 2, the prince tells the tutor to give ten whacks at least, good and hard.'

DAYS = {
 1: dict(
  body=head('write a claim: a character, what you think, and why', 0) +
    H('Clara writes her claim', 'Tap <b>Play</b>. Watch Clara turn a rough idea into a claim. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which one is a claim?', 'Read each sentence. Then tap the one that has all three parts.') + host('guess', 'ww') +
    H('Your turn: write your claim', 'Name a character, say what you think of him or her, and give a reason with because.') +
    box('journal-writing', 'My claim', 'In my opinion, ___ is ___ because ...&#10;or: I believe ___ is the most ___ character because ...', 'dot-writing', 120, True) +
    H('Check your work', 'Tap each line that is true for your claim.') + host('wwcheck'),
  teach=dict(todo='Tap Opti: today’s goal and listen. Then find Claim on the path below. That’s your step today.',
    script='[warmly] This week, you share your opinion about a character. Today’s step is the claim. A claim has three parts: a character, what you think of them, and why. For example: The big bad wolf is the meanest character, because he blows down the pigs’ houses. The wolf, meanest, and a reason. Watch Clara build her claim.'),
  demo=dict(title='Clara writes her claim', doc='I think the prince is bad.', moves=[
    dict(who='clara', act='none', say='This week I’m writing my opinion about a character. Here’s my first idea.'),
    dict(who='opti', act='highlight', find='bad', say='Bad is a start. But bad how? A reader needs a stronger word.'),
    dict(who='clara', act='replace', find='I think the prince is bad.', text='Prince Brat is the most unfair character.', say='So I picked a stronger word. Prince Brat is the most unfair character.'),
    dict(who='clara', act='replace', find='character.', text='character because he uses his power to hurt others.', say='Then I added why. Because he uses his power to hurt others.'),
    dict(who='opti', act='highlight', find='because', say='See the word because? That’s where the reason starts. A character, what she thinks, and why. All three parts.')],
    end='Now it’s your turn. Pick a character, say what you think, and tell why.',
    ask=dict(who='clara', q='Who will you write about?', opts=[
      dict(t='Prince Brat', reply='Good. Pick your own word for him. It doesn’t have to be unfair.'),
      dict(t='Jemmy', reply='Nice. Think about what he does every time he gets whacked.'),
      dict(t='The king', reply='Interesting. Think about the rule he keeps in the castle.'),
      dict(t='I’m not sure yet', reply='Think back to the feast in Chapter 1. Who did you have the strongest feeling about?')])),
  guess=dict(id='ww', q='Which sentence is a claim with all three parts?', opts=[
    dict(t='Goldilocks is rude because she walks into the bears’ house.', ok=True, why='Yes! It names Goldilocks, says rude, and gives a reason with because.'),
    dict(t='Goldilocks is rude.', ok=False, why='It names her and says what you think. But why? There’s no because yet.'),
    dict(t='Goldilocks eats some porridge.', ok=False, why='That only tells what she does. What do you think of her?')]),
  studio='My claim', carry=None,
  check=dict(title='My claim', min=30, items=['I named a character.', 'I said what I think of him or her.', 'I gave a reason with because.'],
    next='Next time, you’ll add a reason that backs up your claim.')),
 2: dict(
  body=head('add one reason that backs up your claim', 1) +
    H('Your claim', 'Here’s the claim you wrote last time. Don’t see it? That’s okay. Write a new claim at the top of the box.') + host('carry') +
    H('Clara adds a reason', 'Tap <b>Play</b>. Watch Clara add a reason under her claim. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which reason fits?', 'Read the claim. Then tap the reason that proves it.') + host('guess', 'ww') +
    H('Your turn: add your reason', 'Copy your claim into the box. Then write one reason under it. You can start with One reason is that.') +
    box('journal-writing', 'My claim and reason', 'My claim: ...&#10;One reason is that ...', 'dot-writing', 140, True) +
    H('Check your work', 'Tap each line that is true for your writing.') + host('wwcheck'),
  teach=dict(todo='Tap Opti: today’s goal and listen. Then find Reason on the path below. That’s your step today.',
    script='Last time, you wrote a claim. Today, you add a reason. A reason proves your claim is true. For example, if my claim is that the wolf is mean, one reason is that he tries to eat the pigs. Mean, because he wants to eat them. See how the reason backs up the claim? Watch Clara add hers.'),
  demo=dict(title='Clara adds a reason', doc=CLAIM, moves=[
    dict(who='clara', act='none', say='My claim says the prince is unfair. Now I have to prove it. A reason tells why.'),
    dict(who='clara', act='type', find=CLAIM, text='\n' + REASON, say=REASON),
    dict(who='opti', act='highlight', find='One reason is that', say='One reason is that tells the reader: here comes the why.'),
    dict(who='opti', act='highlight', find='for things the prince did', say='And this part ties back to unfair. Jemmy gets hurt for someone else’s mistakes.')],
    end='Now it’s your turn. Copy your claim, then add one reason under it.',
    ask=dict(who='clara', q='Where will you look for your reason?', opts=[
      dict(t='Chapter 1', reply='The feast is full of clues. What happens after the wigs fly?'),
      dict(t='Chapter 2', reply='Good. Watch the lesson with the tutor closely.'),
      dict(t='Chapters 3 and 4', reply='Smart. Today’s chapters might give you a brand-new reason.'),
      dict(t='I’m not sure yet', reply='Reread your claim. Then ask: what did my character do that made me think that?')])),
  guess=dict(id='ww', q='Claim: Goldilocks is rude. Which reason proves it?', opts=[
    dict(t='She walks into the bears’ house without knocking.', ok=True, why='Yes! Walking in without asking is rude. That proves the claim.'),
    dict(t='She has golden hair.', ok=False, why='That’s true, but is hair rude? A reason has to prove the claim.'),
    dict(t='The bears go for a walk.', ok=False, why='That’s about the bears. Does it show anything about Goldilocks?')]),
  studio='My claim and reason', carry=(['18.1'], 'Your claim'),
  check=dict(title='My claim and reason', min=40, items=['I put my claim at the top.', 'I wrote one reason under it.', 'My reason tells why my claim is true.'],
    next='Next time, you’ll prove your reason with an example from the book.')),
 3: dict(
  body=head('prove your reason with an example from the book', 2) +
    H('Your claim and reason', 'Here’s what you wrote so far. Don’t see it? That’s okay. Think of your claim and one reason.') + host('carry') +
    H('Clara finds an example', 'Tap <b>Play</b>. Watch Clara find a moment in the book that proves her reason. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: which example proves it?', 'Read the reason. Then tap the example that proves it.') + host('guess', 'ww') +
    H('Your turn: add your example', 'Write one example from the book. Start with For example, in Chapter. Copy it into your own document too.') +
    box('journal-writing', 'My example', 'For example, in Chapter ___, ...', 'dot-writing', 120, True) +
    H('Check your work', 'Tap each line that is true for your example.') + host('wwcheck'),
  teach=dict(todo='Tap Opti: today’s goal and listen. Then find Example on the path below. That’s your step today.',
    script='You have a claim and a reason. Today, you prove the reason with an example from the book, and you name the chapter. For example: the wolf huffs and puffs and blows the straw house in. That’s a real moment from the story. When you name where it happens, a reader can go find it. Watch Clara find her example.'),
  demo=dict(title='Clara finds an example', doc=REASON, moves=[
    dict(who='clara', act='none', say='My reason says the prince wants Jemmy whipped hard. Now I need proof from the book.'),
    dict(who='clara', act='type', find=REASON, text='\n' + EXAMPLE, say=EXAMPLE),
    dict(who='opti', act='highlight', find='in Chapter 2', say='You named the chapter. Now any reader can go find it.'),
    dict(who='opti', act='highlight', find='ten whacks at least, good and hard', say='And it matches the reason. The prince asks for the whipping himself.')],
    end='Now it’s your turn. Find one moment in your book. Start with For example, in Chapter.',
    ask=dict(who='clara', q='What will you do first?', opts=[
      dict(t='Flip back through my book', reply='Good plan. Look for a moment that made you feel something about your character.'),
      dict(t='Reread my reason', reply='Smart. Your example has to match it.'),
      dict(t='Pick a chapter', reply='Nice. Then skim it for your character’s name.'),
      dict(t='I’m stuck', reply='Think of the moment you remember best. Which chapter was it in?')])),
  guess=dict(id='ww', q='Reason: Goldilocks takes things that aren’t hers. Which example proves it?', opts=[
    dict(t='She eats all of Baby Bear’s porridge.', ok=True, why='Yes! The porridge isn’t hers, and she takes it. That proves the reason.'),
    dict(t='She runs out of the house.', ok=False, why='That happens at the end. But does running away show taking things?'),
    dict(t='Papa Bear’s porridge is too hot.', ok=False, why='That’s about the porridge. What does Goldilocks do that shows taking?')]),
  studio='My example', carry=(['18.1', '18.2'], 'Your claim and reason'),
  check=dict(title='My example', min=30, items=['I started with For example, in Chapter.', 'My example really happens in that chapter.', 'My example matches my reason.'],
    next='Next time, you’ll check your claim, reason and example.')),
 4: dict(
  body=head('check your claim, reason and example', 3) +
    H('Your writing this week', 'Here’s your claim, reason and example. Don’t see them? That’s okay. Look at the copy in your own document.') + host('carry') +
    H('Clara checks her writing', 'Tap <b>Play</b>. Watch Clara ask her writing three questions and find one thing to add. Then answer Clara’s question.') + '<div class="g3-demo-host"></div>\n' +
    H('Try it together: what’s missing?', 'Read Lee’s writing. Then tap the part he still needs.') + host('guess', 'ww') +
    H('Your turn: check your writing', 'Ask your writing the three questions. Then write one thing you will add or fix, and why.') +
    box('journal-writing', 'My check', 'My claim is clear because ...&#10;One thing I will add or fix is ... because ...', 'dot-writing', 120, True) +
    H('Check your work', 'Tap each line that is true for your check.') + host('wwcheck'),
  teach=dict(todo='Tap Opti: today’s goal and listen. Then find Check on the path below. That’s your step today.',
    script='This week, you wrote a claim, a reason and an example. Today, you check your work with three questions. Is my claim clear? Does my reason tell why? Is my example from the book? If one answer is no, that’s your fix. Watch Clara check hers, and find the one thing she adds.'),
  demo=dict(title='Clara checks her writing', doc=CLAIM + '\n' + REASON + '\n' + EXAMPLE, moves=[
    dict(who='clara', act='none', say='Here’s my claim, my reason and my example. Now I check it, like a real writer.'),
    dict(who='opti', act='highlight', find='Prince Brat is the most unfair character', say='Question one: is the claim clear? Does it name a character and say what you think?'),
    dict(who='clara', act='none', say='Yes. Prince Brat, and unfair.'),
    dict(who='opti', act='highlight', find='One reason is that', say='Question two: does the reason tell why?'),
    dict(who='clara', act='none', say='Yes. Jemmy gets hurt for the prince’s mistakes.'),
    dict(who='opti', act='highlight', find='For example, in Chapter 2', say='Question three: is the example from the book?'),
    dict(who='clara', act='type', find='good and hard.', text='\nThis shows he doesn’t care that Jemmy gets hurt.', say='Yes, Chapter 2. But I never said what it shows. So I’ll add one sentence: This shows he doesn’t care that Jemmy gets hurt.')],
    end='Now it’s your turn. Ask your writing the same three questions. Then write one thing you’ll add or fix.',
    ask=dict(who='clara', q='Which question will be hardest for your writing?', opts=[
      dict(t='Is my claim clear?', reply='Check for a character and a strong word about them.'),
      dict(t='Does my reason tell why?', reply='Read it after the word because. Does it prove your claim?'),
      dict(t='Is my example from the book?', reply='Find the chapter in your book and check that it really happens there.'),
      dict(t='I’m not sure yet', reply='Read your writing out loud. The part where you stop and wonder is your fix.')])),
  guess=dict(id='ww', q='Lee wrote: Goldilocks is the rudest character. For example, she eats Baby Bear’s porridge. What is Lee missing?', opts=[
    dict(t='A reason that tells why', ok=True, why='Yes! Lee says what he thinks and gives an example, but he never says why. One reason is that… is missing.'),
    dict(t='A character', ok=False, why='Goldilocks is right there in his first sentence. Look for the why.'),
    dict(t='An example', ok=False, why='For example, she eats Baby Bear’s porridge. That’s an example. What else is missing?')]),
  studio='My check', carry=(['18.1', '18.2', '18.3'], 'Your writing this week'),
  check=dict(title='My check', min=30, items=['I asked my writing all three questions.', 'I wrote one thing I will add or fix.', 'I told why that change makes my opinion stronger.'],
    next='Next week, you’ll add more reasons to your opinion.')),
}

WW_TITLE = 'Writer&rsquo;s Workshop: Week 18 &middot; Choose a Claim'

def end_of(s, i):
    """index just past the </div> that closes the <div at i"""
    depth, j = 0, i
    for m in re.finditer(r'<div\b|</div>', s[i:]):
        depth += 1 if m.group(0) == '<div' else -1
        if depth == 0: return i + m.end()
    sys.exit('unbalanced')

for d, X in DAYS.items():
    f = 'lesson-18-%d-wb.html' % d
    s = io.open(f, encoding='utf-8').read()
    t = s.index('activity-title">' + WW_TITLE)
    b = s.index('<div class="activity-body">', t)
    e = end_of(s, b)
    s = s[:b] + '<div class="activity-body">\n' + X['body'] + '    </div>' + s[e:]
    jf = 'data/lesson-18-%d.json' % d
    D = json.loads(io.open(jf, encoding='utf-8').read())
    mods = D['teach']['mods']
    k = [i for i, m in enumerate(mods) if m['id'] == 'write']
    assert len(k) == 1
    mods[k[0]] = dict(id='wwgoal', find='Writer.s Workshop', fold=[], label='Opti: today’s goal', **X['teach'])   # new id: the old write clip no longer matches
    D['demo'] = X['demo']
    D['guess'] = (D.get('guess') or []) + [X['guess']]
    D['studio'] = dict(boxes=['journal-writing'], label=X['studio'], glasses=GLASSES, stronger=False)
    D['wwcheck'] = dict(box='journal-writing', **X['check'])
    if X['carry']: D['carryLids'], D['carryTitle'] = X['carry']
    inline = json.dumps(D, ensure_ascii=False, separators=(',', ':'))
    s, n = re.subn(r'(<script type="application/json" id="oao-data">).*?(</script>)', lambda m: m.group(1) + inline + m.group(2), s, count=1, flags=re.S)
    assert n == 1
    graded = len(re.findall(r'<textarea class="journal-box"', s))
    io.open(f, 'w', encoding='utf-8').write(s)
    io.open(jf, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, indent=1) + '\n')
    print(f, 'journal boxes', graded, 'divs', s.count('<div') - s.count('</div>'))
