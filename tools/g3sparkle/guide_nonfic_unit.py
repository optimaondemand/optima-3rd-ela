"""Letters and Maps unit guide (weeks 6-7), asked for by Bethany Dec 21 2026. Head/CSS and How the Lesson Pages Work from
parent-guide-week-23.html, the same as the medieval unit guide (also two nonfiction weeks with no fluency page). Week 6 lines
come from the refreshed lessons; week 7 lines come from the refreshed week 7 lessons (Dec 21).
Run from the repo root."""
import io
s = io.open('parent-guide-week-23.html', encoding='utf-8').read()
H0 = s[:s.index('<body>')]
howto = s[s.index('<section class="howto">'):s.index('</section>', s.index('<section class="howto">')) + 10]
assert howto.count(' On Word Study, Opti teaches in a short video.') == 1
howto = howto.replace(' On Word Study, Opti teaches in a short video.', ' On Word Study and in Writer’s Workshop, Opti shows how first, right on the page.')
OWL = 'https://raw.githubusercontent.com/optimaondemand/optima-assets/eeb0b335630058906d52f478028361d352253a93/images/Optima%20Final%20Circle%20-%20Owl%20Only.png'
ART = 'https://optimaondemand.github.io/optima-3rd-ela/assets/art/nonfic/'
page = H0.replace('Week 23 Family Guide · Medieval Nonfiction · 3rd Grade ELA', 'Letters and Maps Unit Guide · 3rd Grade ELA · Optima Academy Online')
assert 'Letters and Maps Unit Guide' in page
EXTRA_CSS = ('.grid2{display:grid;grid-template-columns:1fr 1fr;gap:14px;}\n.dont li::before{content:"✗";color:#C0545C;}\n'
             'a{color:#1F6FA8;font-weight:700;}\n@media (max-width:720px){.grid2{grid-template-columns:1fr;}}\n')
assert page.count('</style>') == 1
page = page.replace('</style>', EXTRA_CSS + '</style>')
HERO = ('<div class="hero-art" style="background-image:url(\'' + ART + 'nonfic-geographer.jpg\');background-position:center 35%;" role="img" '
        'aria-label="A painting of a man at a window, leaning over a table covered with maps, with a globe on the cupboard behind him"></div>')
page += '''<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src="''' + OWL + '''" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Unit Guide: Letters and Maps</h1>
<div class="sub">True articles about maps, mail and places · A friendly letter and a travel guide · Weeks 6–7</div>
<div class="chips">
<span class="chip">2 weeks</span>
<span class="chip">8 short articles</span>
<span class="chip">Writing for a real reader</span>
<span class="chip">Guide: Opti the owl</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
''' + HERO + '''
</header>

''' + howto + '''

<section class="card">
<div class="card-head"><span class="ico">🗺️</span><h2>About the Unit</h2></div>
<p>Your student just finished <em>Flat Stanley</em>, who traveled all the way to California inside an envelope. For the next two weeks, your student reads <strong>true articles</strong> about the real things behind that trip: maps, how mail travels, postcards and letters, then text features, how people have shared news over time, and the regions of the United States.</p>
<p>Each lesson has <strong>one short article right on the page</strong>, so there is no book to have nearby. The articles practice the reading skills nonfiction needs: finding the <strong>central idea</strong> and its details, and using <strong>text features</strong>, like headings and maps, on purpose. There’s no fluency page in these two weeks.</p>
<p class="quote">“When all five parts are in the right place, your letter is ready to send!”<small>The Five Parts of a Friendly Letter, Week 6 Day 4</small></p>
</section>

<section class="card">
<div class="card-head"><span class="ico">🗓️</span><h2>How a Week Works</h2></div>
<div class="grid2">
<div class="box b-sky"><div class="box-label">Days 1–4</div>Read one short article, practice the week’s word study (a word part, a spelling pattern, a grammar skill and new vocabulary), answer two questions and take one step in the week’s writing.</div>
<div class="box b-gold"><div class="box-label">Send the Letter</div>A short word game each day. Every right answer adds a stamp to the envelope.</div>
<div class="box b-green"><div class="box-label">Manners Watch</div>After reading, your student decides if three moments show good manners, like writing back or saying thank you: Yes or Not yet.</div>
<div class="box b-plum"><div class="box-label">Check-In</div>A short Canvas quiz at the end of each week on that week’s skills and articles.</div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>The Unit, Week by Week</h2></div>
<table class="days">
<thead><tr><th>Week</th><th>Articles</th><th>Writing</th></tr></thead>
<tbody>
<tr><td class="day-n">6</td><td><span class="ch">Maps, mail, postcards, letters</span><br>What Is a Map? · How Does a Letter Travel? · A Short History of Postcards · The Five Parts of a Friendly Letter. Reading skill: <strong>central idea and details</strong>. Word part: the ending ing. Spelling: adding ed and ing. Grammar: common and proper nouns.</td><td>A friendly letter: learn the parts, heading and greeting, body, closing and check</td></tr>
<tr><td class="day-n">7</td><td><span class="ch">Text features, communication, regions, travel guides</span><br>Text Features Help Readers · How People Communicate Across Distance · Interesting Places in the United States · What Is a Travel Guide? Reading skill: <strong>text features</strong>. Word part: ful. Spelling: doubling the last letter in short-vowel words. Grammar: commas in dates and places.</td><td>A travel guide: plan, About the Place, Things to Do and Helpful Tips, publish</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Wk 6 · A friendly letter</span><span>Wk 7 · A travel guide</span></div>
<p>These two weeks are about <strong>writing for a real reader</strong>. In week 6, your student writes a friendly letter to someone they know, one part a day: heading, greeting, body (news, a feeling and a question), closing and signature. In week 7, they write a short travel guide about a place they know, with a section about the place, things to do and helpful tips. An example writer named Clara shows each step first.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✅</span><h2>How Learning Is Checked</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas: the article questions, a word study answer, and the day’s writing step</li>
<li>A Canvas check-in quiz at the end of each week</li>
<li>The finished friendly letter (week 6) and travel guide (week 7)</li>
</ul>
</section>

<section class="card">
<div class="card-head"><span class="ico">💛</span><h2>Good to Know Ahead of Time</h2></div>
<div class="grid2">
<div class="box b-plum"><div class="box-label">Addresses</div>A letter’s heading has an address. Your student can use your home address or make one up for practice. Nothing gets mailed unless you choose to mail it.</div>
<div class="box b-gold"><div class="box-label">Mail it for real</div>If you can, help your student copy the finished letter onto paper and mail it. A reply in the mailbox makes the whole week real.</div>
<div class="box b-sky"><div class="box-label">Real old pictures</div>The lessons show real paintings and old postcards, like a geographer at his maps and a mail coach racing down the road.</div>
<div class="box b-green"><div class="box-label">A place they know</div>For the travel guide, a park, a library or a favorite spot in town works best. Small is good.</div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">🤝</span><h2>How to Help (Without Doing It for Them)</h2></div>
<div class="grid2">
<div>
<h3 style="font-size:19px;margin-bottom:6px;">Try this</h3>
<ul class="check">
<li>Ask “What was the most important point of today’s article?” and then “What fact proves it?”</li>
<li>Look at a real map together. Find the compass rose, the key and the scale.</li>
<li>Point them to Opti’s tips and the hint buttons before you step in.</li>
<li>Be the reader for the letter and the travel guide, and write back!</li>
</ul>
</div>
<div>
<h3 style="font-size:19px;margin-bottom:6px;">Try to avoid</h3>
<ul class="check dont">
<li>Typing or wording answers for them. Teachers need to see your student’s own thinking.</li>
<li>Writing the letter for them. Capitals and commas get checked step by step in the lessons.</li>
<li>Choosing who the letter is for. Someone they care about makes the writing easier.</li>
</ul>
</div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>Where the Unit Fits</h2></div>
<p>Before: <em>Flat Stanley</em> (weeks 1–5). After: <a href="parent-guide-desp-unit.html"><em>The Tale of Despereaux</em></a> (weeks 8–17). Each week also has its own family guide: <a href="parent-guide-week-06.html">Week 6</a> and <a href="parent-guide-week-07.html">Week 7</a>.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Letters and Maps Unit Guide</p>
</div>
</body>
</html>
'''
io.open('parent-guide-nonfic-unit.html', 'w', encoding='utf-8').write(page)
print('ok')
