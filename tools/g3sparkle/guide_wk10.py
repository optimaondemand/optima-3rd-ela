"""Week 10 family guide (Semester Refresh 1; The Tale of Despereaux, Chapters 16-23, third week of the made-up story).
Head/CSS and How the Lesson Pages Work from week 22, with the same fluency line as week 1 (recording works right on the
page). Every line comes from the refreshed week 10 lessons and DATA (Lessons 10.1-10.4). Run from the repo root."""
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
WORDS = [('illumination', 'light, or anything that gives light'), ('obsession', 'something you think about all the time'),
         ('enchanted', 'filled with delight, as if under a spell'), ('spectacle', 'an amazing thing to watch'),
         ('revenge', 'hurting someone back because they hurt you'), ('consequence', 'what happens because of something you did')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 10 Family Guide · The Tale of Despereaux · 3rd Grade ELA')
assert 'Week 10 Family Guide' in week
week += """<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src=\"""" + OWL + """\" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 10: <em>The Tale of Despereaux</em></h1>
<div class="sub">Chapters 16–23 · A rat who loves light, and a first draft</div>
<div class="chips">
<span class="chip">4 lessons + fluency</span>
<span class="chip">Chapters 16–23</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url('""" + ART.replace('stanley/', 'desp/') + """desp-banquet.jpg');background-position:center 40%;" role="img" aria-label="A bright painted calendar page of a duke’s feast: a long table of food, guests in blue and gold, and a tapestry of knights on the wall"></div>
</header>

""" + howto + """

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>Book the Second goes back in time, to years before Despereaux was born. Your student meets <strong>Roscuro</strong>, a rat born in the dark dungeon. When the jailer lights a match in his face, Roscuro falls in love with light. He climbs upstairs to a royal banquet, but the Princess Pea spots him and shouts “A rat!” He falls into the queen’s soup, and the queen is so shocked that she dies. The Pea’s angry look breaks Roscuro’s heart, and he plans revenge. In Writer’s Workshop, your student <strong>drafts their whole story</strong>, from the first line to the ending.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>Different characters, different eyes.</strong> The same moment can look very different to Roscuro, the Pea, the queen and the king.</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>Kindness.</strong> One look, one word or one choice can change everything for someone else.</div>
</div>
<p class="quote">“Light is the answer.”<small>Roscuro, Chapter 19</small></p>
<p class="small">A heads-up: in Chapter 21 the queen dies of shock. The book tells it quickly, and the lessons keep it short. It may be worth a quick check-in with your student.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">10.1<span>Day 1</span></td>
<td><span class="ch">Chapters 16–17 · A Rat Named Roscuro</span><br>Compares how Roscuro and old Botticelli see the light. Watches Opti teach the prefix mis, subject and object pronouns, and plurals, then tries each one.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Up to the Light</span><span class="pill p-extra">Kindness Watch</span><span class="pill p-extra">What will happen next?</span></td>
<td>The beginning, starting in the action</td></tr>
<tr><td class="day-n">10.2<span>Day 2</span></td>
<td><span class="ch">Chapters 18–19 · The Red Cloth and the Banquet</span><br>Roscuro takes a prisoner’s red cloth, then climbs upstairs and sees happy people for the first time. Reads “In a Station of the Metro,” a two-line poem by Ezra Pound.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>The middle, where the problem gets harder</td></tr>
<tr><td class="day-n">10.3<span>Day 3</span></td>
<td><span class="ch">Chapters 20–21 · The Chandelier and the Soup</span><br>Tells one moment at the banquet the way the Pea or Roscuro would tell it.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>The worst moment, slowed down</td></tr>
<tr><td class="day-n">10.4<span>Day 4</span></td>
<td><span class="ch">Chapters 22–23 · The Spoon Crown and Consequences</span><br>Compares what the king and Roscuro each do after the queen dies. Writes a two-line poem of their own.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>The ending, then reading the whole story aloud</td></tr>
<tr class="extra-row"><td class="day-n">🎙️<span>Fluency</span></td>
<td colspan="2">The start of Chapter 20, the chandelier in the banquet hall. Your student reads it three times and records it right on the page.</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: pronouns, the prefix mis, plurals, Chapters 16–23, and their own story draft.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">From Chapters 16–23</span></div>
<div class="words">
""" + '\n'.join(w(a, b) for a, b in WORDS) + """
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Prefix mis</div><strong>Mis</strong> means <strong>wrong</strong> or <strong>badly</strong>.<span class="eg">spell → misspell, to spell wrong</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div>Most plurals add <strong>s</strong>. After s, x, ch or sh, add <strong>es</strong>. Consonant + y? Change y to i and add <strong>es</strong>.<span class="eg">cats · buses · puppies</span></div>
<div class="box b-green"><div class="box-label">Grammar</div><strong>Subject pronouns</strong> do the action (I, he, she, we, they). <strong>Object pronouns</strong> get it (me, him, her, us, them).<span class="eg">He caught the ball. Mom called him.</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New This Week</h2></div>
<div class="extras">
<div class="box b-gold"><div class="box-label">🕯️ Up to the Light</div>The short word game each day. Every right answer lights a step up the castle tower, the way Roscuro climbs toward the light.</div>
<div class="box b-plum"><div class="box-label">💛 Kindness Watch</div>Your student decides whether three moments from the chapters were kind.</div>
<div class="box b-green"><div class="box-label">📒 My Writer’s Notebook</div>Each day’s draft comes back the next day, so the whole story is there by Day 4.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Wk 8 · Seed Ideas</span><span>Wk 9 · Develop</span><span class="now">Wk 10 · Draft</span><span>Wks 11–12 · Revise</span><span>Wk 14 · Publish</span></div>
<p>Last week your student planned a story. This week they <strong>write the whole first draft</strong>, one part a day: a beginning that starts in the action, a middle where the problem gets harder (with a character talking), the worst moment slowed down so the reader can see, hear and feel it, and an ending where the character solves the problem. On Day 4 they read the whole story out loud. Next week, they start revising.</p>
<p class="small">Clara, the example writer, drafts her story about Wren, who saves the school garden by telling the bulldozer driver what the tomato plants are saying.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">Why does Roscuro love light so much?</span><span class="listen">Listen for: he was born in the dark, and a match lit in his face showed him light for the first time.</span></li>
<li><span class="q">How did one look from the Pea change Roscuro?</span><span class="listen">Listen for: it broke his heart, and he decided to get revenge.</span></li>
<li><span class="q">Read me the first line of your story. How does your character solve the problem?</span><span class="listen">Listen for: a first sentence where the character is doing something, and an ending where the character does the most important part.</span></li>
<li><span class="q">Is it “Me and Dad went” or “Dad and I went”? How do you know?</span><span class="listen">Listen for: take Dad away and say it. “I went” sounds right.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The fluency recording</li>
<li>The Week 10 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>Light a candle together (with a grown-up) in a dark room, and talk about how Roscuro felt</li>
<li>Retell one moment from your day the way someone else in the family would tell it</li>
<li>Count things around the house and spell the plurals: two dishes, three pennies</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up in Week 11</h2></div>
<p><strong>Chapters 24–30.</strong> Book the Third begins, and we meet Miggery Sow, a girl who wants to be a princess. Your student starts revising their story.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 10 Family Guide · <a href="parent-guide-desp-unit.html">The Tale of Despereaux unit guide</a></p>
</div>
</body>
</html>
"""
io.open('parent-guide-week-10.html', 'w', encoding='utf-8').write(week)
print('ok')
