"""Week 5 family guide (Semester Refresh 1; Flat Stanley finale). Head/CSS and How the Lesson Pages Work from
week 22, with the same fluency line as week 1 (recording works right on the page). Every line comes from the refreshed
week 5 lessons and DATA (Lessons 5.1-5.4). No week 5 plate yet, so the hero reuses week 1's Office Board. Run from the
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
WORDS = [('marvel', 'to be amazed or surprised by something (week 1)'), ('measurements', 'how tall, wide or thick something is (week 2)'),
         ('jealous', 'wanting what someone else has (week 3)'), ('expensive', 'costing a lot of money (week 4)')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 5 Family Guide · Flat Stanley · 3rd Grade ELA')
assert 'Week 5 Family Guide' in week
week += """<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src=\"""" + OWL + """\" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 5: Flat Stanley, the Finale</h1>
<div class="sub">Summarizing a whole book, and publishing a true story</div>
<div class="chips">
<span class="chip">4 lessons + fluency</span>
<span class="chip">Look back at the whole book</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url('""" + ART + """stanley-office-board.jpg');background-position:center 40%;" role="img" aria-label="A painting of an old board with letters and an envelope tucked behind ribbons"></div>
</header>

""" + howto + """

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>This is the last week of <strong><em>Flat Stanley</em></strong>. There’s no new reading. Your student looks back at the book and learns to <strong>summarize</strong>: telling only the most important events, in order. In Writer’s Workshop, the true story they’ve worked on for five weeks gets edited, copied out with a title, and <strong>published</strong>: on Day 4, your student reads it aloud and records it.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>Summarize.</strong> Keep the big events that change the story. Leave out the small details.</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>You’re an author now.</strong> A true story goes from a first idea to a finished piece that other people can read.</div>
</div>
<p class="quote">“Everyone was terribly excited and happy, of course.”<small>Jeff Brown, <em>Flat Stanley</em>, Chapter 5</small></p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">5.1<span>Day 1</span></td>
<td><span class="ch">The whole book</span><br>Picks the three most important events and writes a summary. Watches Opti teach the ending ed, past-tense verbs and the three sounds of ed, then tries each one.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Mail Stanley</span><span class="pill p-extra">Manners Watch</span><span class="pill p-extra">What will happen next?</span></td>
<td>Edit: capitals and end marks</td></tr>
<tr><td class="day-n">5.2<span>Day 2</span></td>
<td><span class="ch">Chapter 5, looked back</span><br>Summarizes the last chapter with Somebody, Wanted, But, So, Then.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>Edit: keep every verb in the past</td></tr>
<tr><td class="day-n">5.3<span>Day 3</span></td>
<td><span class="ch">Chapter 4, looked back</span><br>Summarizes the museum chapter the same way.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>Final copy, with a title</td></tr>
<tr><td class="day-n">5.4<span>Day 4</span></td>
<td><span class="ch">The end of the book</span><br>Tells the whole book in one sentence, and decides whether to recommend it to a friend.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>Publish: read it aloud, record it and celebrate</td></tr>
<tr class="extra-row"><td class="day-n">🎙️<span>Fluency</span></td>
<td colspan="2">Your student reads the happy ending of Chapter 5, from Stanley’s thank-you to Mrs. Lambchop’s shout, out loud three times (for accuracy, then smoothness, then expression) and records the last reading.</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: past-tense verbs, the ending ed and its three sounds, a summary of the book, and the sentence they’re proudest of in their story.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">One word from each week</span></div>
<div class="words">
""" + '\n'.join(w(a, b) for a, b in WORDS) + """
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Ending ed</div><strong>Ed</strong> at the end of a word means it <strong>already happened</strong>.<span class="eg">jump → jumped</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div>Ed has three sounds: <strong>t</strong>, <strong>d</strong>, or an <strong>extra beat</strong> after a t or d.<span class="eg">jumped (t) · called (d) · wanted (want-ed)</span></div>
<div class="box b-green"><div class="box-label">Grammar</div>A <strong>past-tense verb</strong> tells about something that already happened. A true story stays in the past.<span class="eg">I run (now) → I ran (yesterday)</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New This Week</h2></div>
<div class="extras">
<div class="box b-plum"><div class="box-label">🎙️ Record your story</div>On Day 4, your student records themselves reading their finished story, right on the page. The recording stays on this computer, and there’s a button to save a copy.</div>
<div class="box b-gold"><div class="box-label">📝 Summaries</div>Each day practices summarizing in a new way: the three biggest events, Somebody-Wanted-But-So-Then, and the whole book in one sentence.</div>
<div class="box b-sky"><div class="box-label">🎨 A picture</div>On Day 3, your student draws the most important moment of their story on paper. It’s a lovely thing to keep with the recording.</div>
<div class="box b-green"><div class="box-label">📒 My Writer’s Notebook</div>Each day’s writing comes back the next day, so the story builds right up to publish day.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Wk 1 · Seed Ideas</span><span>Wk 2 · Plan</span><span>Wk 3 · Draft</span><span>Wk 4 · Revise</span><span class="now">Wk 5 · Publish: edit, finish, share</span></div>
<p>This is the finale. First your student <strong>edits</strong>: capitals and end marks on Day 1, and past-tense verbs on Day 2. On Day 3 they write a clean <strong>final copy</strong> with a title. On Day 4 they <strong>publish</strong>: they read the story aloud, record it, and pick the sentence they’re proudest of. Please ask to hear it! A real listener at home makes publishing feel real.</p>
<p class="small">Clara, the example writer, publishes her story, The Bird on the Welcome Mat.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">Tell me Flat Stanley in one sentence.</span><span class="listen">Listen for: who, the big problem and how it ended.</span></li>
<li><span class="q">Will you read me your published story?</span><span class="listen">Listen for: a title, a beginning, a middle and an ending, all in the past tense.</span></li>
<li><span class="q">Which sentence are you proudest of? Why?</span><span class="listen">Listen for: a reason, like a strong word, a detail or someone talking.</span></li>
<li><span class="q">How does jumped sound different from wanted?</span><span class="listen">Listen for: jumped sounds like jumpt; wanted has an extra beat, want-ed.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The fluency recording</li>
<li>The Week 5 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>Be your student’s audience on publish day, and tell them your favorite part</li>
<li>At dinner, summarize your day in three sentences each</li>
<li>Listen for ed words: does it sound like t, d or an extra beat?</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up in Week 6</h2></div>
<p><strong>True texts and friendly letters.</strong> Your student reads short nonfiction about maps, mail and postcards, and starts writing a friendly letter.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 5 Family Guide</p>
</div>
</body>
</html>
"""
io.open('parent-guide-week-05.html', 'w', encoding='utf-8').write(week)
print('ok')
