"""Week 9 family guide (Semester Refresh 1; The Tale of Despereaux, Chapters 8-15, second week of the made-up story).
Head/CSS and How the Lesson Pages Work from week 22, with the same fluency line as week 1 (recording works right on the
page). Every line comes from the refreshed week 9 lessons and DATA (Lessons 9.1-9.4). Run from the repo root."""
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
WORDS = [('endangers', 'puts someone in danger'), ('renounce', 'to say you give something up, or that you were wrong'),
         ('defiance', 'standing up against someone instead of obeying'), ('farewell', 'goodbye, often for a long time'),
         ('perfidy', 'turning against someone who trusted you'), ('trembling', 'shaking because you are scared or cold')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 9 Family Guide · The Tale of Despereaux · 3rd Grade ELA')
assert 'Week 9 Family Guide' in week
week += """<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src=\"""" + OWL + """\" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 9: <em>The Tale of Despereaux</em></h1>
<div class="sub">Chapters 8–15 · Sent to the dark, and a story problem</div>
<div class="chips">
<span class="chip">4 lessons + fluency</span>
<span class="chip">Chapters 8–15</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url('""" + ART.replace('stanley/', 'desp/') + """desp-candle.jpg');background-position:center 35%;" role="img" aria-label="A painting of a boy holding a candle in the dark while an old man works with wood, lit only by the flame"></div>
</header>

""" + howto + """

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>This week the Mouse Council decides what to do about Despereaux. They give him one chance: say he is sorry for loving the Princess Pea. He won’t. So the mice tie a red thread around his neck and send him down to the dark dungeon, where the rats live. By the end of Book the First, he is alone in the dark, telling himself a story to stay brave, until a voice answers. In Writer’s Workshop, your student gives their own character <strong>a problem</strong> and plans the whole story.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>How characters respond.</strong> Each character answers Despereaux’s trouble in a different way, and what they say and do shows who they are.</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>Courage.</strong> Being brave doesn’t mean not being scared. Despereaux is shaking, and he tells the truth anyway.</div>
</div>
<p class="quote">“Be brave for the princess.”<small>The threadmaster, Chapter 11</small></p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">9.1<span>Day 1</span></td>
<td><span class="ch">Chapters 8–9 · The Mouse Council</span><br>Watches how Despereaux’s father and brother act when the Council meets. Watches Opti teach the prefix dis, possessive nouns and changing y to i, then tries each one.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Stories Are Light</span><span class="pill p-extra">Courage Watch</span><span class="pill p-extra">What will happen next?</span></td>
<td>What the character wants, and what’s in the way</td></tr>
<tr><td class="day-n">9.2<span>Day 2</span></td>
<td><span class="ch">Chapters 10–11 · The Trial</span><br>Despereaux won’t say he is sorry, and the threadmaster ties on the red thread. Reads “Wind and Silver,” a poem by Amy Lowell.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Courage Watch</span></td>
<td>A helper and a troublemaker</td></tr>
<tr><td class="day-n">9.3<span>Day 3</span></td>
<td><span class="ch">Chapters 12–13 · Goodbye</span><br>Despereaux says goodbye to his family and is taken to the dungeon stairs. Compares what each character says and does.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Courage Watch</span></td>
<td>The worst moment</td></tr>
<tr><td class="day-n">9.4<span>Day 4</span></td>
<td><span class="ch">Chapters 14–15 · Darkness and Light</span><br>Alone in the dark, Despereaux finds his courage, and he meets Gregory the jailer. Reads “Fog,” a poem by Carl Sandburg.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Courage Watch</span></td>
<td>The story plan: beginning, middle and end</td></tr>
<tr class="extra-row"><td class="day-n">🎙️<span>Fluency</span></td>
<td colspan="2">Chapter 14, Despereaux at the bottom of the dungeon stairs. Your student reads it three times and records it right on the page.</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: possessive nouns, the prefix dis, changing y to i, Chapters 8–15, and their own character’s problem.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">From Chapters 8–15</span></div>
<div class="words">
""" + '\n'.join(w(a, b) for a, b in WORDS) + """
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Prefix dis</div><strong>Dis</strong> means <strong>not</strong> or <strong>the opposite of</strong>.<span class="eg">honest → dishonest, not honest</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div>Consonant before the y? <strong>Change y to i</strong> before ed, er, est or ly. But before ing, the y stays.<span class="eg">cry → cried · cry → crying</span></div>
<div class="box b-green"><div class="box-label">Grammar</div>A <strong>possessive noun</strong> shows who owns something. Add an apostrophe and s.<span class="eg">the cat’s toy · Mom’s hat</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New This Week</h2></div>
<div class="extras">
<div class="box b-gold"><div class="box-label">🕯️ Stories Are Light</div>The short word game each day. Every right answer lights a step up the castle tower.</div>
<div class="box b-plum"><div class="box-label">🛡️ Courage Watch</div>Your student decides whether three moments from the chapters were brave.</div>
<div class="box b-green"><div class="box-label">📒 My Writer’s Notebook</div>Each day’s story work comes back the next day, so the story plan builds up to Day 4.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Wk 8 · Seed Ideas</span><span class="now">Wk 9 · Develop</span><span>Wk 10 · Draft</span><span>Wks 11–12 · Revise</span><span>Wk 14 · Publish</span></div>
<p>Last week your student made up an unusual character. This week that character gets <strong>a problem</strong>. Your student decides what the character wants and what stands in the way, adds a helper and a troublemaker, picks the worst moment, when everything goes wrong, and then plans the whole story: beginning, middle and end. Next week, they draft it.</p>
<p class="small">Clara, the example writer, plans her story about Wren, who wants to save the school garden before it becomes a parking lot.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">Why was Despereaux sent to the dungeon?</span><span class="listen">Listen for: he let a human touch him, and he wouldn’t say he was sorry for loving the princess.</span></li>
<li><span class="q">Who was brave this week, and who wasn’t?</span><span class="listen">Listen for: Despereaux and the threadmaster were brave; his father stayed quiet and his brother followed the rules.</span></li>
<li><span class="q">What does your character want? What’s in the way?</span><span class="listen">Listen for: one clear want, and a person, rule or thing that blocks it.</span></li>
<li><span class="q">How do you spell “cried”? Why does the y change?</span><span class="listen">Listen for: there’s a consonant before the y, so it changes to i before ed.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The fluency recording</li>
<li>The Week 9 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>Turn off the lights and read Chapter 14 by flashlight together</li>
<li>Talk about a time someone in your family was scared and brave at the same time</li>
<li>Point out who owns things around the house, and say it: Dad’s keys, the dog’s bowl</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up in Week 10</h2></div>
<p><strong>Chapters 16–23.</strong> Book the Second begins, and we meet a rat named Chiaroscuro. Your student drafts their whole story.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 9 Family Guide · <a href="parent-guide-desp-unit.html">The Tale of Despereaux unit guide</a></p>
</div>
</body>
</html>
"""
io.open('parent-guide-week-09.html', 'w', encoding='utf-8').write(week)
print('ok')
