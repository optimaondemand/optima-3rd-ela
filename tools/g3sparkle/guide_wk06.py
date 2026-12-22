"""Week 6 family guide (Semester Refresh 1; first nonfiction week, friendly letters). Head/CSS and How the Lesson Pages Work from
week 22, with the same fluency line as week 1 (recording works right on the page). Every line comes from the refreshed
week 6 lessons and DATA (Lessons 6.1-6.4). No week 6 plate yet, so the hero reuses week 1's Office Board (letters and an envelope). Run from the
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
WORDS = [('scale', 'the part of a map that shows how far apart real places are'), ('compass rose', 'the part of a map that shows north, south, east and west'),
         ('ZIP code', 'a five-number code that tells which town and neighborhood mail is going to'), ('deliver', 'to bring something to the place where it’s going'),
         ('souvenir', 'something you keep to remember a place you visited'), ('popular', 'liked by lots of people'),
         ('greeting', 'the part of a letter that says hello, like Dear Grandma,'), ('closing', 'the part of a letter that says goodbye, like Your friend,')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 6 Family Guide · Letters and Maps · 3rd Grade ELA')
assert 'Week 6 Family Guide' in week
week += """<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src=\"""" + OWL + """\" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 6: Letters and Maps</h1>
<div class="sub">Four true articles, and a real friendly letter</div>
<div class="chips">
<span class="chip">4 lessons</span>
<span class="chip">First nonfiction week</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url('""" + ART + """stanley-office-board.jpg');background-position:center 40%;" role="img" aria-label="A painting of an old board with letters and an envelope tucked behind ribbons"></div>
</header>

""" + howto + """

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>Your student finished <em>Flat Stanley</em> and published a true story. This week is different: four short <strong>true articles</strong>, written for this course, about maps, how a letter travels, postcards and the parts of a letter. Each day your student finds the article’s <strong>central idea</strong> and the details that support it. In Writer’s Workshop, they write a real <strong>friendly letter</strong>, one part at a time.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>Central idea and details.</strong> What is the whole article about? Which facts prove it?</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>Writing reaches real people.</strong> A letter has five parts, and each part has a job.</div>
</div>
<p class="quote">“When all five parts are in the right place, your letter is ready to send!”<small>The Five Parts of a Friendly Letter (Lesson 6.4)</small></p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">6.1<span>Day 1</span></td>
<td><span class="ch">What Is a Map?</span><br>Finds the central idea and learns the four parts of a map. Watches Opti teach the ending ing, common and proper nouns, and adding ed and ing, then tries each one.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Send the Letter</span><span class="pill p-extra">Manners Watch</span><span class="pill p-extra">What will happen next?</span></td>
<td>Learn the five parts; plan the letter</td></tr>
<tr><td class="day-n">6.2<span>Day 2</span></td>
<td><span class="ch">How Does a Letter Travel?</span><br>Follows a letter’s trip in order, with first, next and then.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>Heading and greeting</td></tr>
<tr><td class="day-n">6.3<span>Day 3</span></td>
<td><span class="ch">A Short History of Postcards</span><br>Notices time order, from the first postcards in 1869 to today.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>The body: news, a feeling and a question</td></tr>
<tr><td class="day-n">6.4<span>Day 4</span></td>
<td><span class="ch">The Five Parts of a Friendly Letter</span><br>Sees how an article is organized part by part.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>Closing, signature and a check of the whole letter</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: proper nouns, the ending ing, adding ed and ing, the central idea of a short passage, and a greeting and closing for a letter.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">Two from each article</span></div>
<div class="words">
""" + '\n'.join(w(a, b) for a, b in WORDS) + """
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Ending ing</div><strong>Ing</strong> at the end of an action word tells that the action is <strong>going on</strong>.<span class="eg">I am send<b>ing</b> a letter.</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div>Before adding ed or ing: drop a silent e, double one last consonant after a short vowel, or just add it.<span class="eg">hope → hoping · dig → digging · walk → walked</span></div>
<div class="box b-green"><div class="box-label">Grammar</div>A <strong>proper noun</strong> names one special person, place, day or month, and gets a capital. A common noun doesn’t.<span class="eg">city → Orlando · month → July</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New This Week</h2></div>
<div class="extras">
<div class="box b-sky"><div class="box-label">📰 True articles</div>The articles are printed right on the lesson page. There’s no book to find this week.</div>
<div class="box b-gold"><div class="box-label">💌 A real letter</div>On Day 4 your student has a whole friendly letter. If you can, help them copy it onto paper and mail it. Getting a reply is the best part!</div>
<div class="box b-plum"><div class="box-label">🏠 About the address</div>The heading asks for an address. Your student can use your home address or make one up for practice.</div>
<div class="box b-green"><div class="box-label">📒 My Writer’s Notebook</div>Each day’s part of the letter comes back the next day, so the letter builds up to Day 4.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Day 1 · Learn the parts</span><span>Day 2 · Heading and greeting</span><span>Day 3 · Body</span><span class="now">Day 4 · Closing and check</span></div>
<p>A friendly letter has five parts: the <strong>heading</strong> (address and date), the <strong>greeting</strong> (Dear Grandma,), the <strong>body</strong>, the <strong>closing</strong> (Your friend,) and the <strong>signature</strong>. Your student plans on Day 1, then writes one part each day. A good body shares news, tells a feeling and asks a question, so the reader wants to write back.</p>
<p class="small">Clara, the example writer, writes to Stanley from <em>Flat Stanley</em> about his trip to California by airmail.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">What happens to a letter after you drop it in a mailbox?</span><span class="listen">Listen for: steps in order, with first, next and then.</span></li>
<li><span class="q">Who are you writing your letter to? What will you ask them?</span><span class="listen">Listen for: a real person and a real question.</span></li>
<li><span class="q">What are the five parts of a friendly letter?</span><span class="listen">Listen for: heading, greeting, body, closing, signature.</span></li>
<li><span class="q">How do you spell hope + ing? What about hop + ing?</span><span class="listen">Listen for: hoping drops the e; hopping doubles the p.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The Week 6 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>Mail the finished letter together, and watch for a reply</li>
<li>Look at a real map: find the compass rose, the key and the scale</li>
<li>Find names on cereal boxes and signs. Does each one start with a capital?</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up in Week 7</h2></div>
<p><strong>Text features and travel guides.</strong> Your student reads true articles with headings and other text features, and starts writing a travel guide about a place they know.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 6 Family Guide</p>
</div>
</body>
</html>
"""
io.open('parent-guide-week-06.html', 'w', encoding='utf-8').write(week)
print('ok')
