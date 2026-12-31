#!/usr/bin/env python3
"""Writer's Workshop "Your writing from last time" (Bethany, Dec 25 2026): editing and revising days get last time's
writing put in the box (DATA.wwFill), with directions that say so; add-on days show it right above the box
(g3-sparkle.js buildPageCarry). Edits each lesson's data JSON and the page's inline DATA the same way, plus the
Your turn direction, the placeholder and any checklist line that still talked about copying or before/after.
Run from the repo root: python3 tools/g3sparkle/ww_lasttime.py"""
import io, json, re, glob, html, sys

ANY = 'Type your writing here. Then make your change right in the box.'
T = {
 '4.1': (['3.1', '3.2', '3.3', '3.4'], 'Your draft is already in the box. Pick one part and add one new detail right there: something you saw, heard or felt.', None, {}),
 '4.2': (['4.1'], 'Your story is already in the box. Find a spot where someone talked. Add their exact words in quotation marks right there.', None, {}),
 '4.3': (['4.2'], 'Your story is already in the box. Find two tired words, like went, said or good, and swap them for strong ones right there. The 💪 Stronger words button can help.', None, {}),
 '4.4': (['4.3'], 'Your story is already in the box, with this week’s changes. Read it out loud, or tap 🔊 Hear your writing. Fix anything that sounds wrong. Then tap ↔ Before and after to see how it grew.', None, {}),
 '5.1': (['4.4'], 'Your story is already in the box. Check each sentence: a capital at the start, a capital on every name and on I, and an end mark at the end. Tap 👓 Opti’s glasses for help.', None, {}),
 '5.2': (['5.1'], 'Your story is already in the box. Find every verb. If it slipped into now, change it to the past, like run to ran.', None, {}),
 '5.3': (['5.2'], 'Your story is already in the box. Type your title on the first line. Make sure every fix from this week is there. Don’t add anything new.', None, {}),
 '6.4': (['6.2', '6.3'], 'Your heading, greeting and body are already in the box. Add your closing and signature at the bottom. Skip a line between the parts.', None, {}),
 '7.4': (['7.2', '7.3'], 'Your sections are already in the box. Add a title at the top. Then end with a sentence that makes your reader feel like they’re there.', None, {}),
 '11.1': (['10.1', '10.2', '10.3', '10.4'], 'Your story is already in the box. Pick one part where something just happens. Add why it happens, using because or so.', ANY, {}),
 '11.2': (['11.1'], 'Your story is already in the box. Find two events that sit next to each other. Change them so the first one causes the second.', ANY, {}),
 '11.3': (['11.2'], 'Your story is already in the box. Find two or three places where one thing causes another. Join them with because, so or that’s why.', ANY, {}),
 '11.4': (['11.3'], 'Your story is already in the box, with your revisions. Read it out loud and fix anything that sounds wrong. Does each event have a reason?', None, {}),
 '12.1': (['11.4'], 'Your story is already in the box. Pick one place in your story. Add details your reader can see, hear or smell.', ANY, {}),
 '12.2': (['12.1'], 'Your story is already in the box. Pick one moment. Add setting details that make the reader feel what your character feels.', ANY, {}),
 '12.3': (['12.2'], 'Your story is already in the box. Find two places where a new scene starts. Add a few words that tell when and where.', ANY, {}),
 '12.4': (['12.3'], 'Your story is already in the box, with all your revisions. Read it out loud. Can your reader picture where and when each part happens?', None, {}),
 '13.4': (['13.3'], 'Your paragraph is already in the box. Make your changes right there, and add one exact detail from the book. Then read it out loud.', None, {}),
 '14.1': (['12.4'], 'Your story is already in the box. Fix every capital, end mark and list as you read.', None, {}),
 '14.2': (['14.1'], 'Your story is already in the box. Find two places where your characters talk. Fix the quotation marks, the capital and the comma right there.', ANY, {}),
 '14.3': (['14.2'], 'Your story is already in the box. Type your title on the first line. Make sure every fix is there.', None, {}),
 '15.3': (['15.2'], 'Your draft is already in the box. Read it out loud. Find one part that’s too general, and change it to name the real scene and its chapter.', None, {}),
 '15.4': (['15.3'], 'Your explanation is already in the box. Type a title on the first line. Make sure every fix is there. End with how Despereaux changes.', None, {}),
 '16.3': (['16.2'], 'Your draft is already in the box. Read it out loud. Add a last sentence that starts with So and tells what the comparison shows.', None, {}),
 '16.4': (['16.3'], 'Your paragraph is already in the box. Type a title on the first line, and make sure every fix is there. Then read it out loud to someone.', None, {}),
 '18.2': (['18.1'], 'Your claim is already in the box. Write one reason under it. You can start with One reason is that.', None, {}),
 '19.2': (['18.2', '18.3', '19.1'], 'Your opinion writing is already in the box. Read it out loud. Then add a transition word, like One reason is or For example, right where it fits.', ANY,
          {'I wrote one sentence before and after.': 'I added a transition word right in the box.', 'My new sentence has a transition word.': 'My writing sounds smoother when I read it out loud.'}),
 '19.4': (['19.2', '19.3'], 'Your pieces are already in the box. Put them in order: claim, reason, example, the other side, conclusion. Fix anything that doesn’t fit.', None, {}),
 '20.1': (['19.4'], 'Your paragraph is already in the box. Find one example that needs a chapter. Add the chapter and exactly what happens.', None, {}),
 '20.2': (['20.1'], 'Your paragraph is already in the box. Make your ending stronger: end with a question or an If sentence.', None, {}),
 '20.3': (['20.2'], 'Your paragraph is already in the box. Fix capitals, end marks, and a comma before and, but, or so right there.', ANY,
          {'I wrote one fix, before and after.': 'I fixed at least one mistake right in the box.'}),
 '22.1': (['21.2', '21.3', '21.4'], 'Your comparison is already in the box. Find one fuzzy sentence. Change it to name a chapter and exactly what happens.', ANY, {}),
 '22.2': (['22.1'], 'Your comparison is already in the box. Make your conclusion stronger: add a sentence that starts with This shows that and tells what the story teaches.', None,
          {'I wrote my conclusion again.': 'I made my conclusion stronger.'}),
 '22.3': (['22.2'], 'Your comparison is already in the box. Find a pronoun next to a name. Use the cover trick, and fix it right there.', ANY,
          {'I wrote the sentence the right way.': 'I fixed it right in the box.'}),
 '24.1': (['23.4'], 'Your start is already in the box. Add your second detail and a closing sentence. Use your plan.', None, {}),
 '24.2': (['24.1'], 'Your paragraph is already in the box. Read it out loud. Find one sentence that doesn’t fit your topic, and cut it or fix it right there.', ANY,
          {'I wrote the sentence I cut or fixed.': 'I cut or fixed it right in the box.'}),
 '24.3': (['24.2'], 'Your paragraph is already in the box. Go down the checklist and fix each mistake right there.', ANY,
          {'I wrote one fix, before and after.': 'I fixed at least one mistake right in the box.'}),
 '26.2': (['26.1'], 'Your paragraph is already in the box. Add at least one connecting word, like because, as a result, or even after.', None,
          {'I wrote the new version.': 'I added it right in the box.'}),
 '26.3': (['26.2'], 'Your evidence is already in the box. Add an opening at the top that names the book and the choice, and a closing at the bottom.', None, {}),
 '26.4': (['26.3'], 'Your paragraph is already in the box. Find one weak word, like good, bad, or nice, and swap it for a stronger word.', None,
          {'I wrote my paragraph again with the new word.': 'I read my paragraph out loud with the new word.'}),
 '27.3': (['27.2'], 'Your response is already in the box. Find one fuzzy phrase and change it to precise words, like shows, reveals, or suggests.', None,
          {'I wrote my response again.': 'I read my response out loud with the new words.'}),
 '27.4': (['27.3'], 'Your response is already in the box. Make sure it names both characters, how each reacts, and details from the book. End with what the difference shows.', None, {}),
 '28.2': (['28.1'], 'Your symbol paragraph is already in the box. Find one fuzzy phrase and change it to a precise idea, with a word like represents, suggests, or symbolizes.', None, {}),
 '28.3': (['26.4', '28.2'], 'Your two paragraphs are already in the box. Join them with a phrase like In addition or Lewis also uses.', None, {}),
 '28.4': (['28.3'], 'Your response is already in the box. Read it all, and fix one thing. Then add a closing sentence that says what the symbols do for the reader.', None, {}),
 '29.3': (['29.2'], 'Your draft is already in the box. Add two sentences of proof from Chapter 15. Start with a joining phrase like Even more importantly.', None, {}),
 '29.4': (['29.3'], 'Your draft is already in the box. Put your proof in story order, then add a closing sentence.', None, {}),
 '30.1': (['29.4'], 'Your response is already in the box. Add two sentences with proof from Chapter 16 or 17 that show how the ending completes your theme.', None, {}),
 '30.2': (['30.1'], 'Your response is already in the box. Check capitals, apostrophes, and commas, and fix them right there. Read it out loud once.', None, {}),
 '30.3': (['30.2'], 'Your response is already in the box. Type a title on the first line. Then make one last improvement.', None, {}),
 '30.4': (['30.3'], 'Your response is already in the box. Read it out loud one last time. Make sure it has a title, your theme, proof from three chapters, and a closing.', None, {}),
 '31.3': (['31.2'], 'Your opening is already in the box. Add one part about each text, and a sentence that connects them.', None, {}),
 '31.4': (['31.3'], 'Your comparison is already in the box. Add a closing that says your claim in a new way. Check your capitals and end marks.', None, {}),
}

def inline_dump(D, old):
    return ('\n' + json.dumps(D, ensure_ascii=False, indent=1) + '\n') if old.startswith('\n') else json.dumps(D, ensure_ascii=False, separators=(',', ':'))

done = []
for lid, (fill, say, ph, items) in T.items():
    w, d = lid.split('.')
    pg = [f for f in glob.glob('lesson-%s-%s-*.html' % (w, d)) if 'preview' not in f]
    assert len(pg) == 1, (lid, pg); pg = pg[0]
    s = io.open(pg, encoding='utf-8').read()
    m = re.search(r'(<script type="application/json" id="oao-data">)(.*?)(</script>)', s, re.S)
    D = json.loads(m.group(2))
    D['wwFill'] = fill
    if items:
        it = D['wwcheck']['items']
        for a, b in items.items():
            assert a in it, (lid, a); it[it.index(a)] = b
    s = s[:m.start(2)] + inline_dump(D, m.group(2)) + s[m.end(2):]
    t = s.index('activity-title">Writer')
    mt = re.compile(r'(<h3 class="chapter-section-title g3-seed-title">[^<]*Your turn[^<]*</h3>\s*<p class="g3-ww-say">)(.*?)(</p>)', re.S | re.I).search(s, t)
    assert mt, lid
    s = s[:mt.start(2)] + html.escape(say, quote=False) + s[mt.end(2):]
    if ph:
        box = D['wwcheck'].get('box', 'journal-writing')
        mp = re.compile(r'(<textarea[^>]*id="' + box + r'"[^>]*placeholder=")([^"]*)(")').search(s, t)
        assert mp, lid
        s = s[:mp.start(2)] + html.escape(ph) + s[mp.end(2):]
    io.open(pg, 'w', encoding='utf-8', newline='').write(s)
    jf = 'data/lesson-%s-%s.json' % (w, d)
    raw = io.open(jf, encoding='utf-8').read()
    J = json.loads(raw); J['wwFill'] = fill
    if items: J['wwcheck']['items'] = D['wwcheck']['items']
    io.open(jf, 'w', encoding='utf-8', newline='').write(json.dumps(J, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
    done.append(lid)
print(len(done), 'lessons:', ' '.join(done))
