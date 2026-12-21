"""Week 4 family guide (Semester Refresh 1; Flat Stanley extension texts). Head/CSS and How the Lesson Pages Work from
week 22, with the same fluency line as week 1 (recording works right on the page). Every line comes from the refreshed
week 4 lessons and DATA (Lessons 4.1-4.4). No week 4 plate yet, so the hero reuses week 1's Office Board. Run from the
repo root."""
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
WORDS = [('airmail', 'mail that travels on an airplane'), ('insurance', 'a promise to pay you back if something gets lost or broken'),
         ('expensive', 'costing a lot of money'), ('postcard', 'a card with a picture that you mail without an envelope')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 4 Family Guide · Flat Stanley · 3rd Grade ELA')
assert 'Week 4 Family Guide' in week
week += """<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src=\"""" + OWL + """\" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 4: Flat Stanley and the Real World</h1>
<div class="sub">Comparing a story with true articles, and making a true story better</div>
<div class="chips">
<span class="chip">4 lessons + fluency</span>
<span class="chip">3 true articles</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url('""" + ART + """stanley-office-board.jpg');background-position:center 40%;" role="img" aria-label="A painting of an old board with letters and an envelope tucked behind ribbons"></div>
</header>

""" + howto + """

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>Your student finished <strong><em>Flat Stanley</em></strong> last week. This week they read short true articles about things from the story: how real mail travels, how maps work and how museums keep art safe. Each day they compare the article with the story: what’s the same, and what could only happen in a book? There’s no new chapter to read, but the book comes in handy for looking back.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>Compare a story with a true text about the same topic.</strong> What’s the same, and what’s different?</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>What can a story help you feel, and what can a true article help you learn?</strong></div>
</div>
<p class="quote">“It is wrong to dislike people for their shapes.”<small>Mrs. Lambchop, in Jeff Brown’s <em>Flat Stanley</em>, Chapter 5</small></p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">4.1<span>Day 1</span></td>
<td><span class="ch">Article: How Does Mail Really Travel?</span><br>Reads how a letter gets from a mailbox to a house, and why a real person could never be mailed like Stanley. Watches Opti teach the prefix pre, proper nouns and vowel teams, then tries each one.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Mail Stanley</span><span class="pill p-extra">Manners Watch</span><span class="pill p-extra">What will happen next?</span></td>
<td>Add a detail where the reader can’t picture it</td></tr>
<tr><td class="day-n">4.2<span>Day 2</span></td>
<td><span class="ch">Article: Maps: How We Find Our Way</span><br>Learns about the compass rose and map key, and finds out a trip across the country can be about 2,500 miles.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span><span class="pill p-extra">What will happen next?</span></td>
<td>Add what someone said, with quotation marks</td></tr>
<tr><td class="day-n">4.3<span>Day 3</span></td>
<td><span class="ch">Article: Museums</span><br>Compares the story’s Famous Museum of Art with real museums, and how each one keeps art safe.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>Swap tired words for strong ones</td></tr>
<tr><td class="day-n">4.4<span>Day 4</span></td>
<td><span class="ch">Fiction or true?</span><br>Looks back at the whole week: what makes a story fiction, and what makes an article informational.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>Read the whole story out loud and fix what sounds wrong</td></tr>
<tr class="extra-row"><td class="day-n">🎙️<span>Fluency</span></td>
<td colspan="2">Your student reads a short paragraph from the mail article out loud three times (for accuracy, then smoothness, then expression) and records the last reading.</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: proper nouns, the prefix pre, vowel teams, a story passage and an article to compare, and one sentence from their story, revised.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">Use them at home!</span></div>
<div class="words">
""" + '\n'.join(w(a, b) for a, b in WORDS) + """
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Prefix pre</div><strong>Pre</strong> at the front of a word means <strong>before</strong>. Cover the pre: if a real word is left, it’s a prefix.<span class="eg">heat → preheat (heat before) · but not pretty</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div><strong>ai</strong> and <strong>ay</strong> say long a. <strong>oa</strong> and <strong>ow</strong> say long o. ai and oa go in the middle; ay and ow go at the end.<span class="eg">rain · play · boat · snow</span></div>
<div class="box b-green"><div class="box-label">Grammar</div>A <strong>proper noun</strong> is the name of one special person, place or thing, so it gets a capital.<span class="eg">my friend Maya lives on Oak Street.</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New This Week</h2></div>
<div class="extras">
<div class="box b-plum"><div class="box-label">📰 True articles</div>Each day has a short article written for this course, printed right on the page in big, easy-to-read type.</div>
<div class="box b-gold"><div class="box-label">💪 Revising tools</div>Your student’s writing box now has Opti’s glasses (they point out missing capitals, end marks, “and then” and repeated words), a Stronger words helper, and a Before and after view.</div>
<div class="box b-sky"><div class="box-label">↔ Before and after</div>On Day 4, your student can see last week’s draft next to their revised story, with every new word in green.</div>
<div class="box b-green"><div class="box-label">📒 My Writer’s Notebook</div>Last week’s draft comes back on the page every day, so your student revises the story they already wrote.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice. The tools only see work typed on this computer.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Wk 1 · Seed Ideas</span><span>Wk 2 · Plan</span><span>Wk 3 · Draft</span><span class="now">Wk 4 · Revise: make it better</span><span>Wk 5 · Publish</span></div>
<p>Last week your student wrote a full draft of their true story. This week they make it better, one tool a day: a <strong>detail</strong> where the reader can’t picture it, a line of <strong>talking</strong> in quotation marks, two <strong>strong words</strong> in place of tired ones, and then they <strong>read the whole story out loud</strong> to catch anything that sounds wrong. Revising isn’t fixing spelling. That comes next week, right before they publish.</p>
<p class="small">Clara, the example writer, revises her story about finding a baby bird on her porch.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">How does a real letter get to our house?</span><span class="listen">Listen for: a mailbox, a post office, machines that sort by ZIP code, then a mail carrier.</span></li>
<li><span class="q">Could a person really be mailed like Stanley?</span><span class="listen">Listen for: no; envelopes hold flat things, and packages have size and weight limits.</span></li>
<li><span class="q">Read me a sentence you made better this week.</span><span class="listen">Listen for: an added detail, someone talking, or a strong word.</span></li>
<li><span class="q">What does preheat mean?</span><span class="listen">Listen for: heat before, because pre means before.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The fluency recording</li>
<li>The Week 4 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>Look at a real envelope together: find the address, the ZIP code and the stamp</li>
<li>Look at a map, and find north, south, east and west</li>
<li>Hunt for names on cereal boxes and signs: each one starts with a capital</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up in Week 5</h2></div>
<p><strong>Publish!</strong> Your student checks capitals, end marks and verbs, writes a final copy with a title and a picture, and reads the finished story aloud.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 4 Family Guide</p>
</div>
</body>
</html>
"""
io.open('parent-guide-week-04.html', 'w', encoding='utf-8').write(week)
print('ok')
