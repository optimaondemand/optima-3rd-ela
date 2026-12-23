"""Week 14 family guide (Semester Refresh 1; The Tale of Despereaux, Chapters 46-52 and Coda, seventh week of the made-up story).
Head/CSS and How the Lesson Pages Work from week 22, with the same fluency line as week 1 (recording works right on the
page). Every line comes from the refreshed week 14 lessons and DATA (Lessons 14.1-14.4). Run from the repo root."""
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
WORDS = [('accustomed', 'used to something, so it doesn’t seem strange anymore'), ('dire', 'very bad and dangerous'),
         ('unpleasant', 'not nice; not enjoyable'), ('fragile', 'easy to break or hurt'),
         ('atone', 'to make up for something wrong you did'), ('banquet', 'a big, fancy meal for many people')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 14 Family Guide · The Tale of Despereaux · 3rd Grade ELA')
assert 'Week 14 Family Guide' in week
week += """<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src=\"""" + OWL + """\" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 14: <em>The Tale of Despereaux</em></h1>
<div class="sub">Chapters 46–52 and Coda · The end of the book, and publishing your story</div>
<div class="chips">
<span class="chip">4 lessons + fluency</span>
<span class="chip">Chapters 46–52 + Coda</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url('""" + ART.replace('stanley/', 'desp/') + """desp-storyteller.jpg');background-position:center 40%;" role="img" aria-label="A painting of two boys sitting on a sea wall, listening to a sailor tell a story"></div>
</header>

""" + howto + """

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>Your student finishes <em>The Tale of Despereaux</em>! Despereaux goes down into the dungeon, loses his thread, and follows a tricky rat named Botticelli to the princess. Meanwhile, the princess asks Mig what she wants, and Mig, crying, says she wants her mother. When Despereaux arrives, he holds his needle to Roscuro’s heart, but he chooses not to hurt him, and the princess offers the rat soup. In the end, everyone goes upstairs, and the author says goodbye to the reader in a short Coda.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>Character change.</strong> How is a character different at the end than at the beginning? Despereaux, Mig, the princess and even Roscuro change.</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>Stories are light.</strong> Telling a story helps Despereaux in the dark, and the author hopes her story brings light to the reader.</div>
</div>
<p class="quote">“Reader, I hope you have found some light here.”<small>Kate DiCamillo, Coda</small></p>
<p class="small">A heads-up: Chapter 48 is the scariest part of the book (the dungeon has old bones, and the rats are hungry), and in Chapters 50–51 Mig swings a kitchen knife and cuts off Roscuro’s tail. The lessons tell it briefly and plainly. It may be worth reading Chapter 48 together.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">14.1<span>Day 1</span></td>
<td><span class="ch">Chapters 46–47 · Into the Dungeon</span><br>Compares Despereaux now with the tiny mouse from the start of the book. Watches Opti teach the prefix over, commas in a series, and open syllables, then tries each one.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Into the Dark</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Edit capitals, end marks and lists</td></tr>
<tr><td class="day-n">14.2<span>Day 2</span></td>
<td><span class="ch">Chapters 48–49 · Bones and a Standoff</span><br>Tells how Mig changes when someone finally asks what she wants. Reads “Dreams” by Langston Hughes, a metaphor poem.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Fix the talking</td></tr>
<tr><td class="day-n">14.3<span>Day 3</span></td>
<td><span class="ch">Chapters 50–52 · Rescue and Forgiveness</span><br>Notices the choices Despereaux, the princess and Roscuro make at the end of the story.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Final copy, with a title</td></tr>
<tr><td class="day-n">14.4<span>Day 4</span></td>
<td><span class="ch">Coda · A Last Word to the Reader</span><br>Looks back at how Despereaux changed from the first page to the last. Reads Emily Dickinson’s “There is no frigate like a book” and writes a metaphor of their own.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Publish: proudest sentence and a recording</td></tr>
<tr class="extra-row"><td class="day-n">🎙️<span>Fluency</span></td>
<td colspan="2">The start of Chapter 50, when Despereaux finds the princess and she calls his name. Your student reads it three times and records it right on the page.</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: commas in a series, the prefix over, open syllables, Chapters 46–52 and the Coda, and their published story.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">From Chapters 46–52 and the Coda</span></div>
<div class="words">
""" + '\n'.join(w(a, b) for a, b in WORDS) + """
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Prefix over</div><strong>Over</strong> can mean <strong>too much</strong>.<span class="eg">over + fill = overfill · fill too much</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div>An <strong>open syllable</strong> ends with a vowel, so the vowel says its name.<span class="eg">si · lent · ba · by</span></div>
<div class="box b-green"><div class="box-label">Grammar</div><strong>Commas in a series:</strong> a comma after each thing in a list, and one before and.<span class="eg">a hat, a scarf, and gloves</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New This Week</h2></div>
<div class="extras">
<div class="box b-gold"><div class="box-label">🕯️ Into the Dark</div>The short word game each day. Every right answer lights a candle on Despereaux’s way through the dungeon.</div>
<div class="box b-plum"><div class="box-label">💛 Kindness Watch</div>Your student decides whether three moments from the chapters were kind.</div>
<div class="box b-green"><div class="box-label">🎙️ Record your story</div>On Day 4, your student records the whole published story right on the page. Recordings stay on your computer.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Wk 8 · Seed Ideas</span><span>Wk 9 · Develop</span><span>Wk 10 · Draft</span><span>Wks 11–12 · Revise</span><span>Wk 13 · Literary Response</span><span class="now">Wk 14 · Publish</span></div>
<p>This week your student <strong>publishes</strong> the made-up story they’ve been working on since week 8. They edit capitals, end marks and commas, fix the punctuation in their characters’ talking, write a final copy with a title that makes readers curious, and then record themselves reading the whole story. On Day 3, Before and after shows the first draft next to the final copy, so your student can see how far the story has come.</p>
<p class="small">Clara, the example writer, titles hers “The Girl Who Heard the Tomatoes.” Ask your student to read you theirs!</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">How is Despereaux different at the end of the book than at the beginning?</span><span class="listen">Listen for: an example from the beginning and one from the end.</span></li>
<li><span class="q">What did Mig really want?</span><span class="listen">Listen for: her mother. The princess asked her, and held her hand.</span></li>
<li><span class="q">Why didn’t Despereaux hurt Roscuro?</span><span class="listen">Listen for: hurting the rat wouldn’t make the darkness go away, and the princess asked him not to.</span></li>
<li><span class="q">Will you read me your story?</span><span class="listen">Listen for: their title first. Tell them your favorite part.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The fluency recording</li>
<li>The Week 14 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>Celebrate the finished book and the published story. Maybe a bowl of soup!</li>
<li>Play a list game: name three things in a room, with a comma pause between each one</li>
<li>Look for over words: overflow, overtired, overcooked. What’s too much in each?</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up in Week 15</h2></div>
<p>Your student rereads key scenes from <em>The Tale of Despereaux</em>, performs part of the story, and writes about how Despereaux changed.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 14 Family Guide · <a href="parent-guide-desp-unit.html">The Tale of Despereaux unit guide</a></p>
</div>
</body>
</html>
"""
io.open('parent-guide-week-14.html', 'w', encoding='utf-8').write(week)
print('ok')
