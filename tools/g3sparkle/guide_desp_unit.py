"""The Tale of Despereaux unit guide (weeks 8-17; a new book gets a unit guide, skill rule). Head/CSS and How the Lesson Pages Work from
parent-guide-week-23.html, the same as the medieval unit guide (also two nonfiction weeks with no fluency page). Week 8 lines
come from the refreshed lessons; weeks 9-16 come from the v4 scope (2026-11-10). The writing plan for weeks 9-14 is the
proposed fictional-narrative arc (refresh notes), not yet approved.
Run from the repo root."""
import io
s = io.open('parent-guide-week-23.html', encoding='utf-8').read()
H0 = s[:s.index('<body>')]
howto = s[s.index('<section class="howto">'):s.index('</section>', s.index('<section class="howto">')) + 10]
assert howto.count(' On Word Study, Opti teaches in a short video.') == 1
howto = howto.replace(' On Word Study, Opti teaches in a short video.', ' On Word Study and in Writer’s Workshop, Opti shows how first, right on the page.')
OWL = 'https://raw.githubusercontent.com/optimaondemand/optima-assets/eeb0b335630058906d52f478028361d352253a93/images/Optima%20Final%20Circle%20-%20Owl%20Only.png'
ART = 'https://optimaondemand.github.io/optima-3rd-ela/assets/art/desp/'
page = H0.replace('Week 23 Family Guide · Medieval Nonfiction · 3rd Grade ELA', 'The Tale of Despereaux Unit Guide · 3rd Grade ELA · Optima Academy Online')
assert 'Despereaux Unit Guide' in page
EXTRA_CSS = ('.grid2{display:grid;grid-template-columns:1fr 1fr;gap:14px;}\n.dont li::before{content:"✗";color:#C0545C;}\n'
             'a{color:#1F6FA8;font-weight:700;}\n@media (max-width:720px){.grid2{grid-template-columns:1fr;}}\n')
assert page.count('</style>') == 1
page = page.replace('</style>', EXTRA_CSS + '</style>')
HERO = ('<div class="hero-art" style="background-image:url(\'' + ART + 'desp-castle.jpg\');background-position:center 30%;" role="img" '
        'aria-label="An old painted calendar page with a white castle with pointed towers, and people picking grapes below it"></div>')
page += '''<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src="''' + OWL + '''" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Unit Guide: <em>The Tale of Despereaux</em></h1>
<div class="sub">by Kate DiCamillo · A made-up story of your student’s own · Weeks 8–17</div>
<div class="chips">
<span class="chip">9 weeks of reading</span>
<span class="chip">4 books in one</span>
<span class="chip">A fluency page each week</span>
<span class="chip">Guide: Opti the owl</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
''' + HERO + '''
</header>

''' + howto + '''

<section class="card">
<div class="card-head"><span class="ico">🏰</span><h2>About the Book</h2></div>
<p><em>The Tale of Despereaux</em> won the Newbery Medal. It’s about a very small mouse with very big ears who loves music, light and stories, and who falls in love with a human princess. The book is told in four parts, called books, and each one follows a different character: Despereaux the mouse, Roscuro the rat, a girl named Miggery Sow, and then all of them together.</p>
<p>The narrator often talks straight to the reader (“Reader, …”). Your student needs <strong>their own copy of the book</strong>. The lesson pages point to the pages to read instead of printing them, because the book is under copyright.</p>
<p class="quote">“But, reader, he did live. This is his story.”<small>Kate DiCamillo, Chapter 1</small></p>
</section>

<section class="card">
<div class="card-head"><span class="ico">🗓️</span><h2>How a Week Works</h2></div>
<div class="grid2">
<div class="box b-sky"><div class="box-label">Days 1–4</div>Read a few chapters (or look back on review days), practice the week’s word study (a word part, a spelling pattern, a grammar skill and new vocabulary), answer two questions and take one step in the week’s writing.</div>
<div class="box b-gold"><div class="box-label">Word game</div>A short word game each day. In week 8, every right answer lights a step up a castle tower.</div>
<div class="box b-green"><div class="box-label">Watch</div>After reading, your student decides about three moments from the chapters. In week 8, it’s Kindness Watch: was it kind? Yes or Not yet.</div>
<div class="box b-plum"><div class="box-label">Fluency and Check-In</div>A fluency page from the week’s chapters, recorded right on the page, and a short Canvas quiz at the end of each week.</div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>The Unit, Week by Week</h2></div>
<table class="days">
<thead><tr><th>Week</th><th>Chapters</th><th>Writing</th></tr></thead>
<tbody>
<tr><td class="day-n">8</td><td><span class="ch">Chapters 1–7</span><br>A tiny mouse with huge ears is born in a castle, loves music and stories, and falls in love with the Princess Pea. Reading skill: <strong>how an author introduces a character</strong>. Word part: less. Spelling: dropping the silent e. Grammar: plural nouns.</td><td>Seed ideas: an unusual character</td></tr>
<tr><td class="day-n">9</td><td><span class="ch">Chapters 8–15</span><br>The Mouse Council decides Despereaux’s fate, and he goes down into the dungeon. Reading skill: <strong>what a character wants</strong>. Word part: dis. Spelling: y to i. Grammar: possessive nouns.</td><td>Develop: the character’s problem</td></tr>
<tr><td class="day-n">10</td><td><span class="ch">Chapters 16–23</span><br>Book the Second: Roscuro, a rat who loves light. Reading skill: <strong>characters’ points of view</strong>. Word part: mis. Spelling: plurals with s, es and ies. Grammar: subject and object pronouns.</td><td>Draft the story</td></tr>
<tr><td class="day-n">11</td><td><span class="ch">Chapters 24–30</span><br>Book the Third: Miggery Sow and her big wish. Reading skill: <strong>cause and effect</strong>. Word part: ness. Spelling: possessives and plurals. Grammar: subject-verb agreement.</td><td>Revise for cause and effect</td></tr>
<tr><td class="day-n">12</td><td><span class="ch">Chapters 31–38</span><br>A plan in the dungeon, and the princess is taken. Reading skill: <strong>setting</strong>. Spelling: longer words with suffixes. Grammar: punctuating dialogue.</td><td>Revise the setting</td></tr>
<tr><td class="day-n">13</td><td><span class="ch">Chapters 39–45</span><br>Book the Fourth: Despereaux forgives, and gets a needle and a spool of thread. Reading skill: <strong>theme</strong>. Word part: non. Grammar: adjectives that compare.</td><td>Responding to the book</td></tr>
<tr><td class="day-n">14</td><td><span class="ch">Chapters 46–52 and the Coda</span><br>Into the dungeon, the rescue, and forgiveness. Reading skill: <strong>how characters change</strong>. Word part: over. Grammar: commas in a series.</td><td>Publish the story</td></tr>
<tr><td class="day-n">15</td><td><span class="ch">Key scenes</span><br>Rereading turning points and Reader’s Theater. Reading skill: <strong>rereading to understand more</strong>.</td><td>Explain how Despereaux changed</td></tr>
<tr><td class="day-n">16</td><td><span class="ch">Comparing characters</span><br>Despereaux and Roscuro: what they share and how their paths differ, then a celebration.</td><td>Compare Despereaux and Roscuro</td></tr>
<tr><td class="day-n">17</td><td><span class="ch">Spotlight week</span><br>A project week, with no daily lessons.</td><td></td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Wk 8 · Seed ideas</span><span>Wk 9 · Develop</span><span>Wk 10 · Draft</span><span>Wks 11–12 · Revise</span><span>Wk 14 · Publish</span></div>
<p>Your student writes a <strong>made-up story</strong>, step by step. First they create an unusual character, the way the book introduces Despereaux. Then they give the character a problem, draft the story, and revise it twice (once for cause and effect, once for the setting) before publishing it. In weeks 13, 15 and 16, the writing turns to the book itself. An example writer named Clara shows each step first, with her character Wren, a girl who can hear what plants are feeling.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✅</span><h2>How Learning Is Checked</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas: two chapter questions, a word study answer, and the day’s writing step</li>
<li>A fluency recording each week</li>
<li>A Canvas check-in quiz at the end of each week</li>
<li>The published story (week 14)</li>
</ul>
</section>

<section class="card">
<div class="card-head"><span class="ico">💛</span><h2>Good to Know Ahead of Time</h2></div>
<div class="grid2">
<div class="box b-plum"><div class="box-label">Sad and scary parts</div>The book has dark moments: Despereaux is sent to a dungeon full of rats, the queen dies suddenly, and a girl named Mig is treated badly by grown-ups. Everything turns out well in the end, with forgiveness.</div>
<div class="box b-gold"><div class="box-label">Read it together</div>The chapters are short, and the narrator’s voice is great for reading aloud. Let your student pick voices for the mice and rats.</div>
<div class="box b-sky"><div class="box-label">Real old pictures</div>The lessons show real paintings of castles, music, knights and ladies, each with a short note.</div>
<div class="box b-green"><div class="box-label">A made-up character</div>Anything works: a kid, an animal, something magic. Small and unusual is great, like a cat who is afraid of yarn.</div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">🤝</span><h2>How to Help (Without Doing It for Them)</h2></div>
<div class="grid2">
<div>
<h3 style="font-size:19px;margin-bottom:6px;">Try this</h3>
<ul class="check">
<li>Ask “Who was kind to Despereaux today? Who wasn’t?”</li>
<li>Ask about their character like they’re a real person: “What does she love most?”</li>
<li>Point them to Opti’s tips and the hint buttons before you step in.</li>
<li>Be the first reader of the published story.</li>
</ul>
</div>
<div>
<h3 style="font-size:19px;margin-bottom:6px;">Try to avoid</h3>
<ul class="check dont">
<li>Typing or wording answers for them. Teachers need to see your student’s own thinking.</li>
<li>Choosing the character for them. A character they invent is easier to write about.</li>
<li>Reading ahead and telling them what happens. The surprises are part of the book.</li>
</ul>
</div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>Where the Unit Fits</h2></div>
<p>Before: <a href="parent-guide-nonfic-unit.html">Letters and Maps</a> (weeks 6–7). After: <a href="parent-guide-wb-unit.html"><em>The Whipping Boy</em></a> (weeks 18–22). Each week also has its own family guide: <a href="parent-guide-week-08.html">Week 8</a>.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · The Tale of Despereaux Unit Guide</p>
</div>
</body>
</html>
'''
io.open('parent-guide-desp-unit.html', 'w', encoding='utf-8').write(page)
print('ok')
