"""Week 8 family guide (Semester Refresh 1; The Tale of Despereaux, Chapters 1-7, first week of the made-up story).
Head/CSS and How the Lesson Pages Work from week 22, with the same fluency line as week 1 (recording works right on the
page). Every line comes from the refreshed week 8 lessons and DATA (Lessons 8.1-8.4). Run from the repo root."""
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
WORDS = [('sickly', 'sick a lot of the time'), ('determined', 'not giving up, even when something is hard'),
         ('scurried', 'ran with quick, short steps'), ('nearsighted', 'not able to see things clearly unless they are close'),
         ('council', 'a group that meets to make decisions'), ('honor', 'to show someone great respect')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 8 Family Guide · The Tale of Despereaux · 3rd Grade ELA')
assert 'Week 8 Family Guide' in week
week += """<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src=\"""" + OWL + """\" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 8: <em>The Tale of Despereaux</em></h1>
<div class="sub">Chapters 1–7 · A new book, and a made-up character</div>
<div class="chips">
<span class="chip">4 lessons + fluency</span>
<span class="chip">Chapters 1–7</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url('""" + ART.replace('stanley/', 'desp/') + """desp-castle.jpg');background-position:center 30%;" role="img" aria-label="An old painted calendar page with a white castle with pointed towers, and people picking grapes below it"></div>
</header>

""" + howto + """

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>This week your student starts a new book, <strong><em>The Tale of Despereaux</em></strong> by Kate DiCamillo. Despereaux is the smallest mouse anyone has ever seen, born with his eyes open and with huge ears. Instead of hunting for crumbs, he loves light, music and a story in a library book. By Chapter 7 he has fallen in love with the Princess Pea, and his father has called the Mouse Council. In Writer’s Workshop, your student starts a <strong>made-up story</strong> by creating an unusual character of their own.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>How an author introduces a character.</strong> The first things we learn (looks, name, what others say) are clues about who a character is.</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>Being different.</strong> Despereaux doesn’t act like the other mice, and each character treats him differently because of it.</div>
</div>
<p class="quote">“But, reader, he did live. This is his story.”<small>Kate DiCamillo, Chapter 1</small></p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">8.1<span>Day 1</span></td>
<td><span class="ch">Chapters 1–2 · A Mouse Is Born</span><br>Notices the first details the author gives about Despereaux. Watches Opti teach the ending less, plural nouns and dropping the silent e, then tries each one.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Up to the Music</span><span class="pill p-extra">Kindness Watch</span><span class="pill p-extra">What will happen next?</span></td>
<td>Three character ideas, one starred</td></tr>
<tr><td class="day-n">8.2<span>Day 2</span></td>
<td><span class="ch">Chapters 3–4 · Learning to Be a Mouse</span><br>Despereaux reads instead of eating the book, then follows the music. Reads a poem about a mouse by Christina Rossetti.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>A name and a look</td></tr>
<tr><td class="day-n">8.3<span>Day 3</span></td>
<td><span class="ch">Chapters 5–7 · A Mouse Falls in Love</span><br>Compares how the princess, the king and Despereaux’s brother each treat him.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>How others treat the character</td></tr>
<tr><td class="day-n">8.4<span>Day 4</span></td>
<td><span class="ch">Chapters 1–7 · Looking Back</span><br>No new chapter. Looks back at how the author introduced Despereaux, and predicts what the Mouse Council will decide.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>The character card</td></tr>
<tr class="extra-row"><td class="day-n">🎙️<span>Fluency</span></td>
<td colspan="2">Chapter 1, the day Despereaux is born. Your student reads it three times and records it right on the page.</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: plural nouns, the ending less, dropping the silent e, Chapters 1–7, and their own character.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">From Chapters 1–7</span></div>
<div class="words">
""" + '\n'.join(w(a, b) for a, b in WORDS) + """
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Ending less</div><strong>Less</strong> means <strong>without</strong>. It’s the opposite of ful.<span class="eg">sleep → sleepless, without sleep</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div>Ending starts with a vowel? <strong>Drop the silent e.</strong> Starts with a consonant? Keep it.<span class="eg">hope → hoping · hope → hopeful</span></div>
<div class="box b-green"><div class="box-label">Grammar</div><strong>Plural nouns</strong> name more than one. Most add s; after s, x, ch or sh, add es; a few change.<span class="eg">dog → dogs · bus → buses · man → men</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New This Week</h2></div>
<div class="extras">
<div class="box b-sky"><div class="box-label">📕 A new book</div>Keep <em>The Tale of Despereaux</em> nearby. The lesson pages point to pages in the book instead of printing them.</div>
<div class="box b-gold"><div class="box-label">🏰 Up to the Music</div>A short word game each day. Every right answer lights a step up a castle tower.</div>
<div class="box b-plum"><div class="box-label">💛 Kindness Watch</div>Your student decides whether three moments from the chapters were kind: Yes or Not yet.</div>
<div class="box b-green"><div class="box-label">📒 My Writer’s Notebook</div>Each day’s character work comes back the next day, so the character card builds up to Day 4.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span class="now">Wk 8 · Seed Ideas</span><span>Wk 9 · Develop</span><span>Wk 10 · Draft</span><span>Wks 11–12 · Revise</span><span>Wk 14 · Publish</span></div>
<p>This week starts a <strong>made-up story</strong>. Like Despereaux, the best characters are different from everyone else. Your student lists three character ideas, picks one, gives them a name and a look, shows how two other characters treat them (one kind, one unkind), and puts it all on a <strong>character card</strong>: who they are, what makes them unusual, how others treat them, and what they love most. Next week, the character gets a problem.</p>
<p class="small">Clara, the example writer, creates Wren, a girl who can hear what plants are feeling.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">What makes Despereaux different from the other mice?</span><span class="listen">Listen for: tiny, big ears, eyes open at birth, loves music, light and stories.</span></li>
<li><span class="q">Who is kind to Despereaux, and who isn’t?</span><span class="listen">Listen for: the Princess Pea is kind; his brother Furlough, his father and the king are not.</span></li>
<li><span class="q">Tell me about your character. What do they love most?</span><span class="listen">Listen for: a name, what’s unusual, and one thing they love.</span></li>
<li><span class="q">How do you spell “hoping”? Why does the e go away?</span><span class="listen">Listen for: ing starts with a vowel, so the silent e drops.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The fluency recording</li>
<li>The Week 8 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>Read a chapter aloud together, and let your student pick voices for the mice</li>
<li>Make up a silly character together: a cat afraid of yarn, a turtle afraid of water</li>
<li>Count things around the house, and say the plurals: two boxes, three dishes</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up in Week 9</h2></div>
<p><strong>Chapters 8–15.</strong> The Mouse Council decides what to do about Despereaux, and he is sent somewhere dark. Your student gives their character a problem.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 8 Family Guide · <a href="parent-guide-desp-unit.html">The Tale of Despereaux unit guide</a></p>
</div>
</body>
</html>
"""
io.open('parent-guide-week-08.html', 'w', encoding='utf-8').write(week)
print('ok')
