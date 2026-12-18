"""Week 2 family guide (Semester Refresh 1; Flat Stanley, Chapters 1-2). Head/CSS and How the Lesson Pages Work from
week 22, with the same fluency line as week 1 (recording works right on the page). Every line comes from the refreshed
week 2 lessons and DATA (Lessons 2.1-2.4). No week 2 plate yet, so the hero reuses week 1's Office Board. Run from the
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
WORDS = [('cheerfully', 'in a happy, bright way'), ('politeness', 'good manners: speaking and acting kindly'),
         ('measurements', 'how tall, wide or thick something is'), ('altered', 'changed so it fits or is different'),
         ('grating', 'metal bars that cover a hole'), ('envelope', 'a paper cover for mailing letters'),
         ('valuable', 'worth a lot, or very important'), ('limber', 'able to bend and move easily')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 2 Family Guide · Flat Stanley · 3rd Grade ELA')
assert 'Week 2 Family Guide' in week
week += """<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src=\"""" + OWL + """\" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 2: Flat Stanley</h1>
<div class="sub">Characters, settings and problems, and a plan for a true story</div>
<div class="chips">
<span class="chip">4 lessons + fluency</span>
<span class="chip">Chapters 1–2</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url('""" + ART + """stanley-office-board.jpg');background-position:center 40%;" role="img" aria-label="A painting of an old board with letters and an envelope tucked behind ribbons"></div>
</header>

""" + howto + """

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>Your student keeps reading <strong><em>Flat Stanley</em></strong> by Jeff Brown. They read Chapter 1 twice more, looking closely at the characters, and then read Chapter 2, <em>Being Flat</em>. Stanley gets used to his new shape, and being flat turns out to be useful: when his mother’s ring falls through a grating, Stanley is the one who can go down and get it.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>Find the characters, the setting and the problem.</strong> Who is in the story, where it happens, and what goes wrong.</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>Can something that starts as a problem turn out to help?</strong></div>
</div>
<p class="quote">“Being flat could also be helpful, Stanley found.”<small>Jeff Brown, <em>Flat Stanley</em>, Chapter 2</small></p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">2.1<span>Day 1</span></td>
<td><span class="ch">All of Chapter 1</span><br>Reads the whole chapter like a detective, looking for the characters, the setting and the problem. Watches Opti teach the prefix re, nouns and verbs, and short and long vowels, then tries each one.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Mail Stanley</span><span class="pill p-extra">Manners Watch</span></td>
<td>Map the story: beginning, middle, end</td></tr>
<tr><td class="day-n">2.2<span>Day 2</span></td>
<td><span class="ch">Chapter 1 again</span><br>Rereads to notice what the characters say and do, like Mr. Lambchop’s “Hay is for horses, Arthur, not people,” and what it shows about him. Makes a guess about Chapter 2.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span><span class="pill p-extra">What will happen next?</span></td>
<td>Put events in order with first, next, then, finally</td></tr>
<tr><td class="day-n">2.3<span>Day 3</span></td>
<td><span class="ch">Chapter 2: Being Flat</span><br>Reads about a new setting and a new problem: Mrs. Lambchop’s lost ring. Meets four new words and pins the ring rescue on a bulletin board in order.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Pin It Up</span><span class="pill p-extra">Manners Watch</span></td>
<td>Find the heart of the story</td></tr>
<tr><td class="day-n">2.4<span>Day 4</span></td>
<td><span class="ch">Look back at Chapters 1 and 2</span><br>Skims both chapters to see what changed, and writes their own sentences with two of the new words.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>Check the plan and make one fix</td></tr>
<tr class="extra-row"><td class="day-n">🎙️<span>Fluency</span></td>
<td colspan="2">Your student reads the first three sentences of Chapter 2 out loud three times (for accuracy, then smoothness, then expression) and records the last reading.</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: nouns and verbs, the prefix re, short and long vowels, a new word, a short passage about Chapters 1 and 2, and their story plan.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">Use them at home!</span></div>
<div class="words">
""" + '\n'.join(w(a, b) for a, b in WORDS) + """
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Prefix re</div><strong>Re</strong> at the front of a word means <strong>again</strong>.<span class="eg">paint → repaint (paint again)</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div>A <strong>silent e</strong> makes the vowel say its name. An <strong>open syllable</strong> ends with the vowel, so it says its name too.<span class="eg">hop (short) · hope (long) · go (open)</span></div>
<div class="box b-green"><div class="box-label">Grammar</div>A <strong>noun</strong> names a person, place or thing. A <strong>verb</strong> shows what happened.<span class="eg">My cat (noun) jumped (verb) on the table (noun).</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New This Week</h2></div>
<div class="extras">
<div class="box b-plum"><div class="box-label">✉️ Mail Stanley</div>The word game keeps going, with new words every day: the prefix re and short, long and open vowels.</div>
<div class="box b-gold"><div class="box-label">🦉 Watch Opti first</div>On Day 1, Opti shows each Word Study skill on the page, and your student tries one together with him. Days 2 to 4 start with a short reminder, then practice.</div>
<div class="box b-sky"><div class="box-label">🗺️ Story map</div>Clara shows how she maps her bird story, and your student sorts her events into beginning, middle and end before mapping their own.</div>
<div class="box b-green"><div class="box-label">📒 My Writer’s Notebook</div>Last week’s notebook pages come back at the start of the week, so your student plans from the moment they already picked.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Wk 1 · Seed Ideas</span><span class="now">Wk 2 · Plan: map the story in order</span><span>Wk 3 · Draft</span><span>Wk 4 · Revise</span><span>Wk 5 · Publish</span></div>
<p>Last week your student picked one <strong>small moment</strong> for a true story. This week they plan it: a map with a beginning, a middle and an end, the events in order with <strong>time-order words</strong> (first, next, then, finally), the <strong>heart</strong> of the story (the part with the biggest feeling), and one fix after reading the plan out loud. Next week, the plan turns into sentences.</p>
<p class="small">Clara, the example writer, plans her story about finding a baby bird on her porch.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">Who are the characters in <em>Flat Stanley</em> so far?</span><span class="listen">Listen for: Stanley, Arthur, Mr. and Mrs. Lambchop, Dr. Dan, and in Chapter 2, the policemen.</span></li>
<li><span class="q">How did Stanley help his mother in Chapter 2?</span><span class="listen">Listen for: her ring fell through a grating, she lowered him down on a long lace, and he found it.</span></li>
<li><span class="q">What’s the heart of your story?</span><span class="listen">Listen for: the part where they had their biggest feeling.</span></li>
<li><span class="q">What does refill mean?</span><span class="listen">Listen for: fill again, because re means again.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The fluency recording</li>
<li>The Week 2 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>Tell the story of your day with first, next, then and finally</li>
<li>Point to things around the house and take turns: is it a noun, or a verb you can do?</li>
<li>Ask your student about a time a problem turned out to help</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up in Week 3</h2></div>
<p><strong>The rest of Flat Stanley.</strong> Your student reads Chapters 3 to 5, starting with <em>Stanley the Kite</em>, and talks about the whole book. In Writer’s Workshop, they start writing their draft.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 2 Family Guide</p>
</div>
</body>
</html>
"""
io.open('parent-guide-week-02.html', 'w', encoding='utf-8').write(week)
print('ok')
