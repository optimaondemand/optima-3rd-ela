"""Week 15 family guide (Semester Refresh 1; The Tale of Despereaux, reread week: key scenes, Reader's Theater and the
performance task). Head/CSS and How the Lesson Pages Work from week 22, with the same fluency line as week 1 (recording
works right on the page). Every line comes from the refreshed week 15 lessons and DATA (Lessons 15.1-15.4). Run from
the repo root."""
import io, re
s = io.open('parent-guide-week-22.html', encoding='utf-8').read()
H0 = s[:s.index('<body>')]
howto = s[s.index('<section class="howto">'):s.index('</section>', s.index('<section class="howto">')) + 10]
howto, n = re.subn(r'(<li><span>🎙️</span><strong>Fluency is a separate page</strong>).*?</li>',
                   r'\1 in the Canvas module. Your student can record their reading and listen to it right on the page. Keep the book nearby.</li>', howto)
assert n == 1
assert howto.count('On Word Study, Opti teaches in a short video.') == 1
howto = howto.replace(' On Word Study, Opti teaches in a short video.', ' On Word Study and in Writer’s Workshop, Opti shows how first, right on the page.')
OWL = 'https://raw.githubusercontent.com/optimaondemand/optima-assets/eeb0b335630058906d52f478028361d352253a93/images/Optima%20Final%20Circle%20-%20Owl%20Only.png'
ART = 'https://optimaondemand.github.io/optima-3rd-ela/assets/art/stanley/'
def w(a, b): return '<div class="word"><b>%s</b><span>%s</span></div>' % (a, b)
WORDS = [('exhausted', 'very, very tired'), ('released', 'let go of'),
         ('insult', 'something said to hurt someone’s feelings'), ('empathy', 'understanding how someone else feels'),
         ('forgiveness', 'choosing to stop being angry at someone who hurt you'), ('knight', 'a brave fighter who protects a king, a queen or a princess')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 15 Family Guide · The Tale of Despereaux · 3rd Grade ELA')
assert 'Week 15 Family Guide' in week
week += """<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src=\"""" + OWL + """\" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 15: <em>The Tale of Despereaux</em></h1>
<div class="sub">Rereading key scenes · How Despereaux changes</div>
<div class="chips">
<span class="chip">4 lessons + fluency</span>
<span class="chip">Reread: Chapters 1, 11, 16, 20, 40, 51</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url('""" + ART.replace('stanley/', 'desp/') + """desp-saint-george.jpg');background-position:center 45%;" role="img" aria-label="An old painting of a knight on a white horse fighting a green dragon, while a princess stands beside its cave"></div>
</header>

""" + howto + """

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>There’s no new reading this week. Your student goes back to the best scenes of <em>The Tale of Despereaux</em> now that they know how it ends: the day Despereaux is born, the day Roscuro first sees light, the rat falling into the queen’s soup, and the princess offering that same rat a bowl of soup at the end. On Day 3, your student performs one scene out loud and records it. All week, they write an explanation of how Despereaux changes from the beginning of the book to the end.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>Rereading.</strong> A book is different the second time, because you know the ending. Small details mean more.</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>Characters change.</strong> Despereaux starts as a mouse his family gives up on, and ends as a knight the princess trusts.</div>
</div>
<p class="quote">“I forgive you, Pa.”<small>Despereaux, Chapter 40</small></p>
<p class="small">A heads-up: Chapter 51, one of the reread scenes, is the moment Despereaux holds his needle to the rat and then lowers it. The lessons tell it plainly, and the Reader’s Theater scene starts after the threats.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">15.1<span>Day 1</span></td>
<td><span class="ch">Reread Chapters 1 and 16 · Two Beginnings</span><br>Compares how Despereaux and Roscuro each meet light at the start of their lives. Watches Opti teach the suffix er, adverbs and r-controlled syllables, then tries each one.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Back to the Beginning</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Plan: a scene for the beginning, middle and end</td></tr>
<tr><td class="day-n">15.2<span>Day 2</span></td>
<td><span class="ch">Reread Chapters 20 and 51 · Two Turning Points</span><br>Explains what Roscuro’s fall into the soup caused, and how the soup is different at the end. Reads the start of “The Arrow and the Song” by Longfellow.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Draft</td></tr>
<tr><td class="day-n">15.3<span>Day 3</span></td>
<td><span class="ch">Reader’s Theater · Perform a Scene</span><br>Picks one of three scenes (Chapter 11, 40 or 51), reads it three times with a voice for each character, and records it on the page.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Revise: name a real scene</td></tr>
<tr><td class="day-n">15.4<span>Day 4</span></td>
<td><span class="ch">Look Back Across the Book</span><br>Rereads the three scenes in their plan and explains the moment that changed Despereaux most. Reads the whole Longfellow poem, where a song stands for kind words.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Final copy, with a title</td></tr>
<tr class="extra-row"><td class="day-n">🎙️<span>Fluency</span></td>
<td colspan="2">The end of Chapter 1, when Despereaux’s family gives up on him and the narrator says, “But, reader, he did live.” Your student reads it three times and records it right on the page.</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: adverbs, the suffix er, r-controlled syllables, the reread scenes, and how Despereaux changes.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">From the reread scenes</span></div>
<div class="words">
""" + '\n'.join(w(a, b) for a, b in WORDS) + """
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Suffix er</div>After an action, <strong>er</strong> means <strong>one who</strong>. After a describing word, it means <strong>more</strong>.<span class="eg">singer · colder</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div>When <strong>r</strong> comes right after a vowel, it changes the sound: ar, or, and er, ir, ur.<span class="eg">har · bor · car · corn · her</span></div>
<div class="box b-green"><div class="box-label">Grammar</div>An <strong>adverb</strong> tells how or when an action happens. Many end in ly.<span class="eg">whispered calmly · left early</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New This Week</h2></div>
<div class="extras">
<div class="box b-gold"><div class="box-label">🕯️ Back to the Beginning</div>The short word game each day. Every right answer lights a candle in the castle.</div>
<div class="box b-plum"><div class="box-label">🎭 Reader’s Theater</div>On Day 3, your student performs one scene out loud and records it right on the page. Recordings stay on your computer.</div>
<div class="box b-green"><div class="box-label">💛 Kindness Watch</div>Your student decides whether three moments from the reread scenes were kind.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Wks 8–12 · Made-up story</span><span>Wk 13 · Literary Response</span><span>Wk 14 · Publish</span><span class="now">Wk 15 · How a Character Changes</span><span>Wk 16 · Compare</span></div>
<p>This week your student explains <strong>how Despereaux changes</strong> from the beginning of the book to the end. They plan one scene for the beginning, the middle and the end, with the chapter for each. Then they draft, revise any part that’s too general so it names a real scene, and write a final copy with a title. Their last sentence says how he changes, from what to what.</p>
<p class="small">Clara, the example writer, titles hers “The Mouse Who Became a Knight.” Ask your student to read you theirs!</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">What did you notice the second time that you missed the first time?</span><span class="listen">Listen for: a small detail, like baby Despereaux smiling at the light.</span></li>
<li><span class="q">What happened because Roscuro fell into the queen’s soup?</span><span class="listen">Listen for: the queen died, and the king made soup against the law.</span></li>
<li><span class="q">Will you perform your scene for me?</span><span class="listen">Listen for: a different voice for each character.</span></li>
<li><span class="q">How does Despereaux change?</span><span class="listen">Listen for: from what, to what, with a real scene as proof.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The fluency recording</li>
<li>The Week 15 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>Be the audience for your student’s Reader’s Theater scene</li>
<li>Play “how did they do it?”: walk across the room in a funny way, and have your student name the adverb (slowly, loudly, sleepily)</li>
<li>Look for er words: a baker, a helper, a taller tree. Which mean one who, and which mean more?</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up in Week 16</h2></div>
<p>Your student compares Despereaux and Roscuro, two characters who both loved the light, and celebrates the end of the book.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 15 Family Guide · <a href="parent-guide-desp-unit.html">The Tale of Despereaux unit guide</a></p>
</div>
</body>
</html>
"""
io.open('parent-guide-week-15.html', 'w', encoding='utf-8').write(week)
print('ok')
