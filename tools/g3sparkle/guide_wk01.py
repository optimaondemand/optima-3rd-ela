"""Week 1 family guide (Semester Refresh 1; first week of the year, Flat Stanley). Head/CSS and How the Lesson Pages Work
from week 22. The fluency line is updated: recording now works right on the page (Bethany tested the mic in Canvas).
Every line comes from the refreshed week 1 lessons and DATA (Lessons 1.1-1.4). Run from the repo root."""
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
WORDS = [('bulletin', 'a board where you pin up messages and pictures'), ('examined', 'looked at very carefully, especially by a doctor'),
         ('enormous', 'very, very big'), ('marvel', 'to be amazed or surprised by something')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 1 Family Guide · Flat Stanley · 3rd Grade ELA')
assert 'Week 1 Family Guide' in week
week += '''<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src="''' + OWL + '''" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 1: Flat Stanley</h1>
<div class="sub">A new book, a new year, and the first step of a true story</div>
<div class="chips">
<span class="chip">4 lessons + fluency</span>
<span class="chip">Chapter 1</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url(\'''' + ART + '''stanley-office-board.jpg');background-position:center 40%;" role="img" aria-label="A painting of an old board with letters and an envelope tucked behind ribbons"></div>
</header>

''' + howto + '''

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>Your student starts the year with <strong><em>Flat Stanley</em></strong> by Jeff Brown. In Chapter 1, a big bulletin board falls on Stanley Lambchop in the night, and he wakes up flat. All week, your student reads Chapter 1 closely, learns what makes a whole sentence, and starts a true story about one small moment from their own life.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>Preview a book and ask questions.</strong> Good readers look at the cover and chapter titles first, ask questions, then read to find the answers.</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>What would you do if something very strange happened to you one morning?</strong></div>
</div>
<p class="quote">“As a pancake.”<small>Mr. Lambchop, <em>Flat Stanley</em></small></p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">1.1<span>Day 1</span></td>
<td><span class="ch">Book preview + the start of Chapter 1</span><br>Looks at the cover and chapter titles for clues, then reads until the family lifts the board off Stanley. Pins Chapter 1’s events on a bulletin board and makes a guess about what happens next.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Mail Stanley</span><span class="pill p-extra">Pin It Up</span></td>
<td>List small moments and star one</td></tr>
<tr><td class="day-n">1.2<span>Day 2</span></td>
<td><span class="ch">All of Chapter 1</span><br>Reads the whole chapter, then looks closely at the three-word sentence “Breakfast was ready.” and why it’s a whole sentence.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>Tell the story out loud, then write what happened first</td></tr>
<tr><td class="day-n">1.3<span>Day 3</span></td>
<td><span class="ch">Chapter 1 again</span><br>Rereads the chapter to notice details missed the first time, like Stanley’s measurements, and copies a sentence from the book in their best handwriting.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>Details they saw, heard and felt</td></tr>
<tr><td class="day-n">1.4<span>Day 4</span></td>
<td><span class="ch">Look back at Chapter 1</span><br>Checks the guesses and questions from the week, and explains why the author made Stanley cheerful instead of scared.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>Check the moment will make a good story</td></tr>
<tr class="extra-row"><td class="day-n">🎙️<span>Fluency</span></td>
<td colspan="2">Your student reads the first five sentences of Chapter 1 out loud three times (for accuracy, then smoothness, then expression) and records the last reading.</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: whole sentences, base words, closed syllables, a short passage about Chapter 1, and their small moment.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">Use them at home!</span></div>
<div class="words">
''' + '\n'.join(w(a, b) for a, b in WORDS) + '''
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Base words</div>A <strong>base word</strong> makes sense all by itself. Parts can go on the front or the end.<span class="eg">play → playing, replay</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div>A <strong>closed syllable</strong> ends with a consonant, so the vowel makes its short sound.<span class="eg">cat, desk, jump (but not kite or name)</span></div>
<div class="box b-green"><div class="box-label">Grammar</div>A <strong>whole sentence</strong> tells who or what, and what happened.<span class="eg">Stanley felt fine. (who: Stanley · what happened: felt fine)</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New in the Lessons</h2></div>
<div class="extras">
<div class="box b-plum"><div class="box-label">✉️ Mail Stanley</div>This week’s word game: every right answer about base words and closed syllables adds a stamp to an envelope for Stanley.</div>
<div class="box b-gold"><div class="box-label">🦉 Watch Opti first</div>In Word Study and Writer’s Workshop, Opti shows how each skill works right on the page before your student tries it. On Day 1, your student also tries one together with Opti before working alone.</div>
<div class="box b-sky"><div class="box-label">🔎 Word detective cards</div>For each new word, your student finds the clue in a sentence, then guesses the meaning.</div>
<div class="box b-green"><div class="box-label">📒 My Writer’s Notebook</div>Each Writer’s Workshop day adds a page to a notebook on the screen, so your student can see the story grow across five weeks.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice. Day 1 opens with a real painting: John F. Peto’s <em>Office Board</em> (1885), an old board full of letters, a lot like the Lambchops’ bulletin board.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span class="now">Wk 1 · Seed Ideas: find one small moment</span><span>Wk 2 · Plan</span><span>Wk 3 · Draft</span><span>Wk 4 · Revise</span><span>Wk 5 · Publish</span></div>
<p>Over five weeks, your student writes a <strong>personal narrative</strong>: a true story about one <strong>small moment</strong> from their life (one time, one place, one feeling). This week they list small moments and star one, tell it out loud, list what they saw, heard and felt, and check that it will make a good story. In week 5, it becomes a little book they read out loud.</p>
<p class="small">An example writer named Clara shows each step first, with her story about finding a baby bird on her porch.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">What happened to Stanley in Chapter 1?</span><span class="listen">Listen for: the bulletin board fell on him in the night, he woke up flat, and he felt fine.</span></li>
<li><span class="q">Which small moment did you pick for your true story? Why that one?</span><span class="listen">Listen for: one time and one place, not a whole trip or a whole year.</span></li>
<li><span class="q">Is “Under the big board.” a whole sentence?</span><span class="listen">Listen for: no, because it doesn’t tell who or what happened.</span></li>
<li><span class="q">What’s the base word in replaying?</span><span class="listen">Listen for: play.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The fluency recording</li>
<li>The Week 1 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>Be the audience: ask your student to tell you their small moment in three parts, first, next and last</li>
<li>Find a long word on a cereal box or sign and hunt for the base word together</li>
<li>Talk about a strange thing that could happen overnight, and what you would do</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up in Week 2</h2></div>
<p><strong>More Flat Stanley.</strong> Your student rereads Chapter 1 for character details, then reads Chapter 2, <em>Being Flat</em>. In Writer’s Workshop, they plan their story’s beginning, middle and end.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 1 Family Guide</p>
</div>
</body>
</html>
'''
io.open('parent-guide-week-01.html', 'w', encoding='utf-8').write(week)
print('ok')
