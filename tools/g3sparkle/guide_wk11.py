"""Week 11 family guide (Semester Refresh 1; The Tale of Despereaux, Chapters 24-30, fourth week of the made-up story).
Head/CSS and How the Lesson Pages Work from week 22, with the same fluency line as week 1 (recording works right on the
page). Every line comes from the refreshed week 11 lessons and DATA (Lessons 11.1-11.4). Run from the repo root."""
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
WORDS = [('resemble', 'to look like something else'), ('unconcerned', 'not caring or worrying about something'),
         ('horizon', 'where the land seems to meet the sky'), ('sympathy', 'feeling sorry for someone who is sad or hurt'),
         ('reputation', 'what people think and say about someone'), ('bungle', 'to do something badly; to mess it up')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 11 Family Guide · The Tale of Despereaux · 3rd Grade ELA')
assert 'Week 11 Family Guide' in week
week += """<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src=\"""" + OWL + """\" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 11: <em>The Tale of Despereaux</em></h1>
<div class="sub">Chapters 24–30 · Miggery Sow, and revising for cause and effect</div>
<div class="chips">
<span class="chip">4 lessons + fluency</span>
<span class="chip">Chapters 24–30</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url('""" + ART.replace('stanley/', 'desp/') + """desp-procession.jpg');background-position:center 35%;" role="img" aria-label="A painting of a young king in gold clothes riding a white horse, with a crowd of riders behind him"></div>
</header>

""" + howto + """

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>Book the Third goes back in time again, to tell the story of <strong>Miggery Sow</strong>. Mig has a hard start: her mother dies, her father trades her away, and the man she must call Uncle hits her ears so often that she can barely hear. On her seventh birthday, she sees the royal family ride by, glittering, and she feels hope for the first time. Years later, because soup is against the law, a soldier takes Mig to the castle to be a servant. She fails at job after job, until Cook sends her down to the dungeon. In Writer’s Workshop, your student <strong>revises their story for cause and effect</strong>.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>Cause and effect.</strong> A cause is why something happens. An effect is what happens because of it. Mig’s whole life is a chain of them.</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>Hope.</strong> Mig keeps hoping, even when there’s no reason to.</div>
</div>
<p class="quote">“For the first time in her life, reader, Mig hoped.”<small>Kate DiCamillo, Chapter 26</small></p>
<p class="small">A heads-up: Chapters 24 and 25 are sad. Mig’s mother dies, her father sells her, and Uncle hurts her. The lessons tell it briefly and plainly. It may be worth reading those chapters together.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">11.1<span>Day 1</span></td>
<td><span class="ch">Chapters 24–25 · Miggery Sow</span><br>Explains Mig’s “vicious circle”: what causes what. Watches Opti teach the suffix ness, subject-verb agreement, and possessives versus plurals, then tries each one.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Mig’s Wish</span><span class="pill p-extra">Kindness Watch</span><span class="pill p-extra">What will happen next?</span></td>
<td>Add the cause to one part</td></tr>
<tr><td class="day-n">11.2<span>Day 2</span></td>
<td><span class="ch">Chapters 26–27 · Mig Sees the Royal Family</span><br>Tells what causes Mig to feel hope. Reads “The Swing,” a rhymed poem by Robert Louis Stevenson.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Link two events, so one causes the next</td></tr>
<tr><td class="day-n">11.3<span>Day 3</span></td>
<td><span class="ch">Chapters 28–29 · Mig Goes to the Castle</span><br>Follows the chain from the soup law to Mig arriving at the castle, and meeting the Pea.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Add linking words: so, because, that’s why</td></tr>
<tr><td class="day-n">11.4<span>Day 4</span></td>
<td><span class="ch">Chapter 30 · Mig’s New Job</span><br>Tells what each of Mig’s mistakes causes, and predicts what will happen in the dungeon. Reads “Rain,” another Stevenson poem.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Read the whole revised story aloud</td></tr>
<tr class="extra-row"><td class="day-n">🎙️<span>Fluency</span></td>
<td colspan="2">Chapter 29, Mig at the princess’s door, saying her steps to herself. Your student reads it three times and records it right on the page.</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: subject-verb agreement, the suffix ness, possessives and plurals, Chapters 24–30, and their revised story.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">From Chapters 24–30</span></div>
<div class="words">
""" + '\n'.join(w(a, b) for a, b in WORDS) + """
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Suffix ness</div><strong>Ness</strong> means <strong>the state of being</strong>.<span class="eg">dark → darkness · happy → happiness</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div>A <strong>possessive</strong> shows who owns something (’s). A <strong>plural</strong> just means more than one (no apostrophe).<span class="eg">the cat’s bowl · two cats</span></div>
<div class="box b-green"><div class="box-label">Grammar</div>The verb <strong>agrees</strong> with its subject. One: add s. More than one: no s.<span class="eg">Mig hopes · the girls hope</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New This Week</h2></div>
<div class="extras">
<div class="box b-gold"><div class="box-label">👑 Mig’s Wish</div>The short word game each day. Every right answer lights a step up the castle tower.</div>
<div class="box b-plum"><div class="box-label">💛 Kindness Watch</div>Your student decides whether three moments from the chapters were kind.</div>
<div class="box b-green"><div class="box-label">↔ Before and after</div>On Day 4, your student can see last week’s draft next to the revised story.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Wk 8 · Seed Ideas</span><span>Wk 9 · Develop</span><span>Wk 10 · Draft</span><span class="now">Wks 11–12 · Revise</span><span>Wk 14 · Publish</span></div>
<p>Last week your student drafted a whole story. This week they <strong>revise it</strong>, so the reader always knows why things happen. They add a cause to one part, link two events so one leads to the next, add linking words like <em>so</em> and <em>because</em>, and then read the whole story out loud to find any gaps. Next week, they revise again, this time to bring the setting to life.</p>
<p class="small">Clara, the example writer, revises her story about Wren and the school garden: “Mason thought talking to plants was weird, so he tore down the posters.”</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">What is Mig’s “vicious circle”?</span><span class="listen">Listen for: she can’t hear, so she makes mistakes, so she gets hit on the ears, so she hears even less.</span></li>
<li><span class="q">What made Mig feel hope?</span><span class="listen">Listen for: seeing the royal family ride by, glittering, on her birthday.</span></li>
<li><span class="q">Read me a sentence from your story with “so” or “because.” What’s the cause?</span><span class="listen">Listen for: a cause and an effect joined together.</span></li>
<li><span class="q">Is it “the dog barks” or “the dog bark”? How do you know?</span><span class="listen">Listen for: one dog, so the verb gets an s.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The fluency recording</li>
<li>The Week 11 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>Play a domino game: knock one over and talk about how one thing causes the next</li>
<li>Tell a “because” chain together: I was late because… because… because…</li>
<li>Spot apostrophes on signs and labels. Does each one show who owns something?</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up in Week 12</h2></div>
<p><strong>Chapters 31–38.</strong> Mig brings the jailer his lunch in the dungeon, and Roscuro’s plan begins. Your student revises again, this time to bring their story’s setting to life.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 11 Family Guide · <a href="parent-guide-desp-unit.html">The Tale of Despereaux unit guide</a></p>
</div>
</body>
</html>
"""
io.open('parent-guide-week-11.html', 'w', encoding='utf-8').write(week)
print('ok')
