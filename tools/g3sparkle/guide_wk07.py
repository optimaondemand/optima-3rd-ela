"""Week 7 family guide (Semester Refresh 1; second Letters and Maps week, travel guides). Head/CSS and How the Lesson Pages Work from
week 22, with the same fluency line as week 1 (recording works right on the page). Every line comes from the refreshed
week 7 lessons and DATA (Lessons 7.1-7.4). No week 6 plate yet, so the hero reuses week 1's Office Board (letters and an envelope). Run from the
repo root."""
import io, re
s = io.open('parent-guide-week-22.html', encoding='utf-8').read()
H0 = s[:s.index('<body>')]
howto = s[s.index('<section class="howto">'):s.index('</section>', s.index('<section class="howto">')) + 10]
howto, n = re.subn(r'<li><span>🎙️</span><strong>Fluency is a separate page</strong>.*?</li>',
                   r'<li><span>🎙️</span><strong>No fluency page this week.</strong> This week’s reading is all on the lesson pages.</li>', howto)
assert n == 1
assert howto.count('On Word Study, Opti teaches in a short video.') == 1
howto = howto.replace(' On Word Study, Opti teaches in a short video.', ' On Word Study and in Writer’s Workshop, Opti shows how first, right on the page.')
OWL = 'https://raw.githubusercontent.com/optimaondemand/optima-assets/eeb0b335630058906d52f478028361d352253a93/images/Optima%20Final%20Circle%20-%20Owl%20Only.png'
ART = 'https://optimaondemand.github.io/optima-3rd-ela/assets/art/stanley/'
def w(a, b): return '<div class="word"><b>%s</b><span>%s</span></div>' % (a, b)
WORDS = [('heading', 'a title for one part of an article'), ('caption', 'a sentence under a picture that tells what you are looking at'),
         ('telegraph', 'a machine that sent messages as signals along wires'), ('instant', 'right away, with no waiting'),
         ('region', 'a big part of a country, with places that are alike'), ('climate', 'the kind of weather a place usually has'),
         ('vivid', 'clear and bright, so you can picture it'), ('explore', 'to look around a new place to learn about it')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 7 Family Guide · Letters and Maps · 3rd Grade ELA')
assert 'Week 7 Family Guide' in week
week += """<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src=\"""" + OWL + """\" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 7: Letters and Maps</h1>
<div class="sub">Text features, places to visit, and a travel guide</div>
<div class="chips">
<span class="chip">4 lessons</span>
<span class="chip">Nonfiction, week 2 of 2</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url('""" + ART.replace('stanley/', 'nonfic/') + """nonfic-canyon.jpg');background-position:center 45%;" role="img" aria-label="A painting of a deep canyon with tall red rock walls and stormy clouds"></div>
</header>

""" + howto + """

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>This is the second and last week of <strong>Letters and Maps</strong>. Your student reads four short true articles, written for this course: text features, how people have sent messages over time, the regions of the United States, and what makes a good travel guide. Each day they use headings and other <strong>text features</strong> to find information on purpose. In Writer’s Workshop, they write a <strong>travel guide</strong> about a place they know well.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>Text features.</strong> Headings, captions, glossaries and diagrams help a reader find facts fast.</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>You’re the expert.</strong> A place you know well is worth sharing with someone who has never been there.</div>
</div>
<p class="quote">“When a travel guide is well written, you can almost feel like you are already there.”<small>What Is a Travel Guide? (Lesson 7.4)</small></p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">7.1<span>Day 1</span></td>
<td><span class="ch">Text Features Help Readers</span><br>Learns headings, captions, glossaries and diagrams. Watches Opti teach the ending ful, commas in dates and places, and doubling the last letter, then tries each one.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Send the Letter</span><span class="pill p-extra">Manners Watch</span><span class="pill p-extra">What will happen next?</span></td>
<td>Pick a place and plan the guide</td></tr>
<tr><td class="day-n">7.2<span>Day 2</span></td>
<td><span class="ch">How People Communicate Across Distance</span><br>From signal fires to email: finds the sentence that sums it all up.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>About the Place</td></tr>
<tr><td class="day-n">7.3<span>Day 3</span></td>
<td><span class="ch">Interesting Places in the United States</span><br>Uses the bold region names to find facts fast.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>Things to Do and Helpful Tips</td></tr>
<tr><td class="day-n">7.4<span>Day 4</span></td>
<td><span class="ch">What Is a Travel Guide?</span><br>Names the three parts of a good travel guide.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>Publish: a title, three headings and a strong ending</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: commas in dates and places, the ending ful, doubling the last letter, text features, and a helpful tip from their travel guide.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">Two from each article</span></div>
<div class="words">
""" + '\n'.join(w(a, b) for a, b in WORDS) + """
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Ending ful</div><strong>Ful</strong> means <strong>full of</strong>. It has just one l.<span class="eg">help → helpful, full of help</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div>One short vowel and one last consonant? <strong>Double it</strong> before the ending. Otherwise, just add it.<span class="eg">hum → humming · jump → jumping</span></div>
<div class="box b-green"><div class="box-label">Grammar</div>A comma goes <strong>between the day and the year</strong>, and <strong>between a city and its state</strong>.<span class="eg">June 5, 2026 · Orlando, Florida</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New This Week</h2></div>
<div class="extras">
<div class="box b-sky"><div class="box-label">📰 True articles</div>The articles are printed right on the lesson page. There’s no book to find this week, and no fluency page.</div>
<div class="box b-gold"><div class="box-label">🧳 A travel guide</div>Your student writes about one place they know well: a park, a library, a museum or a town they visited.</div>
<div class="box b-plum"><div class="box-label">🖼️ Real old pictures</div>Each lesson opens with a real painting or old picture, with a short note about it.</div>
<div class="box b-green"><div class="box-label">📒 My Writer’s Notebook</div>Each day’s section comes back the next day, so the guide builds up to Day 4.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Day 1 · Plan</span><span>Day 2 · About the Place</span><span>Day 3 · Things to Do and Tips</span><span class="now">Day 4 · Publish</span></div>
<p>A travel guide has three sections, each with its own heading: <strong>About the Place</strong> (where it is and what it’s like), <strong>Things to Do</strong> and <strong>Helpful Tips</strong>. Your student writes one or two sections a day, then adds a title and a last sentence that makes a reader feel like they’re there. Good tips give a reason: “Bring a jacket, because the museum is cold inside.”</p>
<p class="small">Clara, the example writer, writes a guide to Lakeside Park.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">What place did you pick for your travel guide? Why?</span><span class="listen">Listen for: one place they know well, and a reason.</span></li>
<li><span class="q">What’s one helpful tip for a visitor?</span><span class="listen">Listen for: what to do, and why.</span></li>
<li><span class="q">What’s the difference between a heading and a caption?</span><span class="listen">Listen for: a heading names a part; a caption tells about a picture.</span></li>
<li><span class="q">Where do the commas go in today’s date?</span><span class="listen">Listen for: between the day and the year.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The Week 7 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>Visit the place in your student’s travel guide, and let them be the guide</li>
<li>Flip through a nonfiction book together. Find a heading, a caption and the glossary</li>
<li>Find a date on a letter or a receipt. Where’s the comma?</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up in Week 8</h2></div>
<p><strong>A new book: <em>The Tale of Despereaux</em>.</strong> Your student meets a very small mouse with very big ears and a brave heart.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 7 Family Guide</p>
</div>
</body>
</html>
"""
io.open('parent-guide-week-07.html', 'w', encoding='utf-8').write(week)
print('ok')
