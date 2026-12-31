"""Week 12 family guide (Semester Refresh 1; The Tale of Despereaux, Chapters 31-38, fifth week of the made-up story).
Head/CSS and How the Lesson Pages Work from week 22, with the same fluency line as week 1 (recording works right on the
page). Every line comes from the refreshed week 12 lessons and DATA (Lessons 12.1-12.4). Run from the repo root."""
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
WORDS = [('ominous', 'making you feel that something bad will happen'), ('foolish', 'silly; not wise'),
         ('aspirations', 'big hopes and dreams for what you want to be'), ('covert', 'secret and hidden'),
         ('defiant', 'standing up to someone; refusing to give in'), ('empathy', 'understanding how someone else feels')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 12 Family Guide · The Tale of Despereaux · 3rd Grade ELA')
assert 'Week 12 Family Guide' in week
week += """<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src=\"""" + OWL + """\" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 12: <em>The Tale of Despereaux</em></h1>
<div class="sub">Chapters 31–38 · The princess is taken, and revising the setting</div>
<div class="chips">
<span class="chip">4 lessons + fluency</span>
<span class="chip">Chapters 31–38</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url('""" + ART.replace('stanley/', 'desp/') + """desp-candle-girl.jpg');background-position:center 30%;" role="img" aria-label="A painting of a young girl holding a candle in the dark"></div>
</header>

""" + howto + """

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>Mig carries the jailer’s lunch down into the dungeon. A rat named <strong>Roscuro</strong> follows her, and he makes her a promise: she can be a princess. Despereaux, hidden in a napkin, ends up in the kitchen, where he escapes but loses his tail. Then, late at night, Mig climbs the stairs to the princess’s room, and the Pea is taken down to the dungeon.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>Setting.</strong> Where and when a story happens, and how it makes you feel. This week moves from the dark dungeon to the bright kitchen to a dark, sleeping castle.</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>Empathy.</strong> Even while she’s being taken, the Pea thinks, Poor Mig.</div>
</div>
<p class="quote">“There is more to this world than anyone could imagine.”<small>Kate DiCamillo, Chapter 31</small></p>
<p class="small">A heads-up: Chapters 34 and 36–38 are tense. Despereaux loses his tail, and Mig takes the princess down to the dungeon with a kitchen knife. The lessons tell it briefly and plainly. It may be worth reading those chapters together.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">12.1<span>Day 1</span></td>
<td><span class="ch">Chapters 31–32 · Lunch in the Dungeon</span><br>Names the sounds of the dungeon, and why Mig doesn’t hear them. Watches Opti teach base words and suffixes, punctuating dialogue, and spelling long words with suffixes, then tries each one.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">The Candle’s Light</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Add details the reader can see, hear and smell</td></tr>
<tr><td class="day-n">12.2<span>Day 2</span></td>
<td><span class="ch">Chapters 33–34 · The Napkin Moves</span><br>Compares the dark dungeon stairs with the bright kitchen. Reads “Who Has Seen the Wind?” by Christina Rossetti.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Use the setting to show a feeling</td></tr>
<tr><td class="day-n">12.3<span>Day 3</span></td>
<td><span class="ch">Chapters 35–36 · The Plan Begins</span><br>Notices when things happen, and why Roscuro’s plan happens late at night.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Tell when and where each scene happens</td></tr>
<tr><td class="day-n">12.4<span>Day 4</span></td>
<td><span class="ch">Chapters 37–38 · The Princess Is Taken</span><br>Tells how the dark, sleeping castle makes the Pea’s journey feel, and maps the dark and light parts of her heart. Reads “The Wind” by Robert Louis Stevenson.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Read the whole revised story aloud</td></tr>
<tr class="extra-row"><td class="day-n">🎙️<span>Fluency</span></td>
<td colspan="2">Chapter 38, the Pea walking down the stairs in the dark castle by one candle’s light. Your student reads it three times and records it right on the page.</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: punctuating dialogue, base words and suffixes, spelling long words, Chapters 31–38, and their revised story.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">From Chapters 31–38</span></div>
<div class="words">
""" + '\n'.join(w(a, b) for a, b in WORDS) + """
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Base + suffix</div>A <strong>suffix</strong> goes on the end of a <strong>base word</strong> and changes its meaning.<span class="eg">thought + ful = thoughtful · full of thought</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div>Spell the base word, then the suffix. <strong>Ful</strong> has one l. <strong>Less</strong> and <strong>ness</strong> end in two s’s.<span class="eg">punish + ment = punishment</span></div>
<div class="box b-green"><div class="box-label">Grammar</div><strong>Quotation marks</strong> go around the exact words. Commas and end marks go inside.<span class="eg">“Let’s go,” said Sam.</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New This Week</h2></div>
<div class="extras">
<div class="box b-gold"><div class="box-label">🕯️ The Candle’s Light</div>The short word game each day. Every right answer lights another step up the dark stairs.</div>
<div class="box b-plum"><div class="box-label">💛 Kindness Watch</div>Your student decides whether three moments from the chapters were kind.</div>
<div class="box b-green"><div class="box-label">↔ Before and after</div>On Day 4, your student can see last week’s revised story next to this week’s.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Wk 8 · Seed Ideas</span><span>Wk 9 · Develop</span><span>Wk 10 · Draft</span><span class="now">Wks 11–12 · Revise</span><span>Wk 14 · Publish</span></div>
<p>Last week your student revised their story for cause and effect. This week they <strong>revise the setting</strong>, so the reader can picture where and when everything happens. They add details the reader can see, hear and smell, make the setting match a feeling, tell when and where each scene starts, and then read the whole story out loud to find any gaps.</p>
<p class="small">Clara, the example writer, brings her school garden to life: “Wren went to the garden behind the school, where tomato vines climbed the fence and the dirt smelled like rain.”</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">What would you hear in the dungeon? Why wasn’t Mig scared?</span><span class="listen">Listen for: water oozing, someone moaning, rats’ nails clicking. Mig couldn’t hear any of it.</span></li>
<li><span class="q">What did Roscuro promise Mig? What does he really plan?</span><span class="listen">Listen for: that she could be a princess; really, to keep the Pea in the dark dungeon forever.</span></li>
<li><span class="q">Read me a sentence from your story that helps me picture the place.</span><span class="listen">Listen for: something to see, hear or smell.</span></li>
<li><span class="q">Where do the quotation marks go when someone talks?</span><span class="listen">Listen for: around the exact words, with the comma inside.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The fluency recording</li>
<li>The Week 12 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>Close your eyes in a room at home. Name three things you hear, then three things you smell.</li>
<li>Write a short back-and-forth together, with quotation marks, about what’s for dinner</li>
<li>Hunt for long words with ful, less or ment on boxes and signs. Find the base word.</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up in Week 13</h2></div>
<p><strong>Chapters 39–45.</strong> Despereaux makes a brave choice, and Cook opens the door. Your student starts something new: writing about a book they read.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 12 Family Guide · <a href="parent-guide-desp-unit.html">The Tale of Despereaux unit guide</a></p>
</div>
</body>
</html>
"""
io.open('parent-guide-week-12.html', 'w', encoding='utf-8').write(week)
print('ok')
