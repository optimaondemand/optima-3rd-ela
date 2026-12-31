"""Week 13 family guide (Semester Refresh 1; The Tale of Despereaux, Chapters 39-45, sixth week of the made-up story).
Head/CSS and How the Lesson Pages Work from week 22, with the same fluency line as week 1 (recording works right on the
page). Every line comes from the refreshed week 13 lessons and DATA (Lessons 13.1-13.4). Run from the repo root."""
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
WORDS = [('despair', 'a feeling of having no hope'), ('forgiveness', 'choosing to stop being angry at someone who hurt you'),
         ('quest', 'a long, hard trip to do something important'), ('dismay', 'a sinking feeling of worry and disappointment'),
         ('emboldened', 'made braver'), ('opportunity', 'a good chance to do something')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 13 Family Guide · The Tale of Despereaux · 3rd Grade ELA')
assert 'Week 13 Family Guide' in week
week += """<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src=\"""" + OWL + """\" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 13: <em>The Tale of Despereaux</em></h1>
<div class="sub">Chapters 39–45 · Despereaux’s quest begins, and a first literary response</div>
<div class="chips">
<span class="chip">4 lessons + fluency</span>
<span class="chip">Chapters 39–45</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url('""" + ART.replace('stanley/', 'desp/') + """desp-soup-girl.jpg');background-position:center 40%;" role="img" aria-label="A painting of a young girl in a red dress eating soup from a white bowl"></div>
</header>

""" + howto + """

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>Despereaux wakes up too late: the princess is gone. On his way to the king, he finds the Mouse Council, and his father asks him for forgiveness. Despereaux forgives him. The king won’t listen to a mouse, so Despereaux decides to save the princess himself. Hovis the threadmaster gives him a spool of red thread and a needle, and at midnight he sneaks into Cook’s kitchen, where Cook is secretly making soup. She shares it with him and opens the dungeon door.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>Theme.</strong> A theme is a lesson the whole story teaches. Your student looks for clues: the choices characters make, and the things the author keeps bringing back.</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>Courage and forgiveness.</strong> Being scared doesn’t stop Despereaux. And he chooses to forgive.</div>
</div>
<p class="quote">“I forgive you, Pa.”<small>Kate DiCamillo, Chapter 40</small></p>
<p class="small">A heads-up: Chapter 39 shares sad news (Gregory, the old jailer, has died) and mentions Despereaux’s lost tail. The lessons tell it briefly and plainly.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">13.1<span>Day 1</span></td>
<td><span class="ch">Chapters 39–40 · Despereaux Forgives</span><br>Looks for theme clues in Despereaux’s choices. Watches Opti teach the prefix non, adjectives, and closed syllables, then tries each one.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">The Red Thread</span><span class="pill p-extra">Courage Watch</span></td>
<td>Pick a theme</td></tr>
<tr><td class="day-n">13.2<span>Day 2</span></td>
<td><span class="ch">Chapters 41–42 · A Needle and a Thread</span><br>Notices the choice Despereaux makes when the king won’t help. Reads “‘Hope’ is the thing with feathers” by Emily Dickinson, a metaphor poem.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Courage Watch</span></td>
<td>Find evidence in the book</td></tr>
<tr><td class="day-n">13.3<span>Day 3</span></td>
<td><span class="ch">Chapters 43–44 · Cook and the Secret Soup</span><br>Finds what gives a tiny, tired mouse the strength to keep going.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Courage Watch</span></td>
<td>Draft the paragraph</td></tr>
<tr><td class="day-n">13.4<span>Day 4</span></td>
<td><span class="ch">Chapter 45 · Cook Opens the Door</span><br>Notices how soup, which has been in the story since Chapter 1, comes back. Reads “From a Railway Carriage” by Robert Louis Stevenson, a simile poem.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Courage Watch</span></td>
<td>Revise and read aloud</td></tr>
<tr class="extra-row"><td class="day-n">🎙️<span>Fluency</span></td>
<td colspan="2">Chapter 44, Cook shouting “Who’s there?” in the midnight kitchen. Your student reads it three times and records it right on the page.</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: adjectives and comparing, the prefix non, closed syllables, Chapters 39–45, and their literary response.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">From Chapters 39–45</span></div>
<div class="words">
""" + '\n'.join(w(a, b) for a, b in WORDS) + """
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Prefix non</div><strong>Non</strong> means <strong>not</strong>.<span class="eg">non + stick = nonstick · food does not stick</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div>A <strong>closed syllable</strong> ends in a consonant, so the vowel is short. Split between two middle consonants.<span class="eg">nap · kin · rab · bit</span></div>
<div class="box b-green"><div class="box-label">Grammar</div>An <strong>adjective</strong> describes a noun. Add er to compare two, est to compare three or more.<span class="eg">small · smaller · smallest</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New This Week</h2></div>
<div class="extras">
<div class="box b-gold"><div class="box-label">🧵 The Red Thread</div>The short word game each day. Every right answer rolls Despereaux’s thread closer to the dungeon door.</div>
<div class="box b-plum"><div class="box-label">💛 Courage Watch</div>Your student decides whether three moments from the chapters took courage.</div>
<div class="box b-green"><div class="box-label">↔ Before and after</div>On Day 4, your student can see their draft next to their revised paragraph.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Wk 8 · Seed Ideas</span><span>Wk 9 · Develop</span><span>Wk 10 · Draft</span><span>Wks 11–12 · Revise</span><span class="now">Wk 13 · Literary Response</span><span>Wk 14 · Publish</span></div>
<p>This week your student takes a break from their made-up story to write about the book. That’s a <strong>literary response</strong>. They pick a theme (a lesson the book teaches, written as a whole sentence), find two pieces of evidence in the book, draft a paragraph (theme, evidence, and a sentence that starts “This shows…”), and then revise it and read it aloud. Next week, they go back to their own story and publish it.</p>
<p class="small">Clara, the example writer, writes: “In The Tale of Despereaux, being brave means doing the right thing, even when you’re scared.”</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">What did Lester ask Despereaux? What did Despereaux say?</span><span class="listen">Listen for: Lester asked to be forgiven, and Despereaux said, “I forgive you, Pa.”</span></li>
<li><span class="q">Why did Despereaux decide to save the princess himself?</span><span class="listen">Listen for: the king wouldn’t listen to a mouse, so there was no one else.</span></li>
<li><span class="q">What’s the theme of your paragraph? How do you know?</span><span class="listen">Listen for: a whole-sentence lesson, and something that happens in the book.</span></li>
<li><span class="q">Which is right: “more taller” or “taller”?</span><span class="listen">Listen for: taller. Use more or er, never both.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The fluency recording</li>
<li>The Week 13 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>After a movie or a bedtime story, ask: what lesson did it teach? What happened that proves it?</li>
<li>Play a comparing game: big, bigger, biggest with things around the house</li>
<li>Look for non words on labels: nonstick, nonfat, nontoxic. What does each one mean?</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up in Week 14</h2></div>
<p>Despereaux goes down into the dungeon. Your student goes back to their made-up story and publishes it.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 13 Family Guide · <a href="parent-guide-desp-unit.html">The Tale of Despereaux unit guide</a></p>
</div>
</body>
</html>
"""
io.open('parent-guide-week-13.html', 'w', encoding='utf-8').write(week)
print('ok')
