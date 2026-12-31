"""Week 16 family guide (Semester Refresh 1; The Tale of Despereaux, compare week: Despereaux and Roscuro, final
celebration). Head/CSS and How the Lesson Pages Work from week 22, with the same fluency line as week 1 (recording
works right on the page). Every line comes from the refreshed week 16 lessons and DATA (Lessons 16.1-16.4). Run from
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
WORDS = [('glimmer', 'a tiny, faint bit of light'), ('longed', 'wanted something very, very much'),
         ('lopsided', 'crooked, with one side higher or bigger than the other'), ('belonged', 'fit in and felt at home'),
         ('chiaroscuro', 'light and dark arranged together'), ('mend', 'to fix something that is broken')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 16 Family Guide · The Tale of Despereaux · 3rd Grade ELA')
assert 'Week 16 Family Guide' in week
week += """<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src=\"""" + OWL + """\" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 16: <em>The Tale of Despereaux</em></h1>
<div class="sub">Comparing Despereaux and Roscuro · Celebrating the end of the book</div>
<div class="chips">
<span class="chip">4 lessons + fluency</span>
<span class="chip">Reread: Chapters 4, 16, 22, 40, 52</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url('""" + ART.replace('stanley/', 'desp/') + """desp-woman-reading.jpg');background-position:center 35%;" role="img" aria-label="An old painting of an elderly woman in a fur-trimmed hood reading a large book, lit by a soft light against a dark background"></div>
</header>

""" + howto + """

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>This is the last week with <em>The Tale of Despereaux</em>, and there’s no new reading. Your student puts two characters side by side: Despereaux, the mouse who loves music and the princess, and Roscuro, the rat who loves light. Both are hurt badly. Despereaux forgives his father, but Roscuro’s broken heart “mends crooked,” and he wants revenge. Your student compares their choices and their endings, writes a comparison paragraph, and celebrates finishing the book.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>Comparing characters.</strong> How are two characters alike, and how are they different? What does the difference show?</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>Choices matter.</strong> Two characters can be hurt the same way and choose very different things.</div>
</div>
<p class="quote">“There are those hearts, reader, that never mend again once they are broken.”<small>Kate DiCamillo, Chapter 22</small></p>
<p class="small">A heads-up: the reread of Chapter 16 stops early, before Botticelli’s lesson on being cruel to prisoners. Chapter 22 is short and sad: Roscuro’s heart breaks and he wants revenge.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">16.1<span>Day 1</span></td>
<td><span class="ch">Reread Chapter 4 and the start of Chapter 16 · What They Share</span><br>Finds what the mouse and the rat both love. Watches Opti teach the suffix est, commas in talking and lists, and three kinds of syllables, then tries each one.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Light and Dark</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Alike and different lists</td></tr>
<tr><td class="day-n">16.2<span>Day 2</span></td>
<td><span class="ch">Reread Chapters 22 and 40 · Different Paths</span><br>Compares what each character does with a hurting heart. Reads “Window” by Carl Sandburg and decides: rhymed or free verse?<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Draft the paragraph</td></tr>
<tr><td class="day-n">16.3<span>Day 3</span></td>
<td><span class="ch">Reread Chapter 52 · Two Endings</span><br>Compares how each character’s story ends: Despereaux and the princess become friends, and Roscuro never quite belongs anywhere.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Revise: a strong last sentence</td></tr>
<tr><td class="day-n">16.4<span>Day 4</span></td>
<td><span class="ch">Celebrate the Book</span><br>Reads a favorite chapter out loud, copies a favorite sentence, compares two more characters, and sorts the poems from this unit into rhymed and free verse.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Kindness Watch</span></td>
<td>Publish and celebrate</td></tr>
<tr class="extra-row"><td class="day-n">🎙️<span>Fluency</span></td>
<td colspan="2">Chapter 4, when the Pea and the king argue about whether Despereaux is a mouse or a bug. Your student reads it three times and records it right on the page.</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: commas in talking and lists, the suffix est, three kinds of syllables, and comparing Despereaux and Roscuro.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">From the reread scenes</span></div>
<div class="words">
""" + '\n'.join(w(a, b) for a, b in WORDS) + """
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Suffix est</div><strong>Est</strong> means <strong>the most</strong>. It compares three or more things.<span class="eg">dark · darker · darkest</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div>Three kinds of syllables: <strong>closed</strong> (nap), <strong>open</strong> (ti), <strong>silent e</strong> (home).<span class="eg">cup · cake</span></div>
<div class="box b-green"><div class="box-label">Grammar</div>Commas have two jobs: between the talking and <em>said</em>, and in a list.<span class="eg">“Bring seeds, a shovel, and a hose,” said Joe.</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New This Week</h2></div>
<div class="extras">
<div class="box b-gold"><div class="box-label">🕯️ Light and Dark</div>The short word game each day. Every right answer lights a candle in the castle.</div>
<div class="box b-plum"><div class="box-label">🎉 Celebration Day</div>On Day 4, your student reads a favorite chapter aloud and sees their writing from this book unit side by side.</div>
<div class="box b-green"><div class="box-label">💛 Kindness Watch</div>Your student decides whether three moments from the reread scenes were kind.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Wks 8–12 · Made-up story</span><span>Wk 13 · Literary Response</span><span>Wk 14 · Publish</span><span>Wk 15 · How a Character Changes</span><span class="now">Wk 16 · Compare</span></div>
<p>This week your student writes a <strong>comparison paragraph</strong> about Despereaux and Roscuro. They list how the two are alike and different, draft a paragraph using <em>both</em> and <em>but</em>, revise it to end with a sentence that starts with <em>So</em> and tells what the comparison shows, and publish it with a title.</p>
<p class="small">Clara, the example writer, ends hers: “So the book shows that what you do with a hurting heart matters.” Ask your student to read you theirs!</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">What do Despereaux and Roscuro both love?</span><span class="listen">Listen for: light. Despereaux also loves music and the princess.</span></li>
<li><span class="q">When each one was hurt, what did he choose?</span><span class="listen">Listen for: Despereaux forgave his father; Roscuro wanted revenge.</span></li>
<li><span class="q">How does each story end?</span><span class="listen">Listen for: Despereaux becomes the princess’s friend; Roscuro never really belongs anywhere.</span></li>
<li><span class="q">What’s your favorite sentence in the whole book?</span><span class="listen">Listen for: the sentence they copied on Day 4, and its chapter.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The fluency recording</li>
<li>The Week 16 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>Celebrate the end of the book. A bowl of soup is the perfect choice!</li>
<li>Play “biggest, bigger, big”: line up three things and use er and est to compare them</li>
<li>Compare two family members or pets: one way you’re alike and one way you’re different</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up</h2></div>
<p>Week 17 is a break from daily lessons, with a spotlight project. Then a brand-new book begins.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 16 Family Guide · <a href="parent-guide-desp-unit.html">The Tale of Despereaux unit guide</a></p>
</div>
</body>
</html>
"""
io.open('parent-guide-week-16.html', 'w', encoding='utf-8').write(week)
print('ok')
