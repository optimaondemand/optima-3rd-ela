"""Week 3 family guide (Semester Refresh 1; Flat Stanley, Chapters 3-5). Head/CSS and How the Lesson Pages Work from
week 22, with the same fluency line as week 1 (recording works right on the page). Every line comes from the refreshed
week 3 lessons and DATA (Lessons 3.1-3.4). No week 3 plate yet, so the hero reuses week 1's Office Board. Run from the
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
WORDS = [('jealous', 'wanting what someone else has'), ('spool', 'a round holder that string winds around'),
         ('breeze', 'a gentle wind'), ('cross', 'angry or annoyed'),
         ('museum', 'a building where art is kept for people to see'), ('sneak', 'to move quietly so no one notices you'),
         ('frightened', 'very scared'), ('disguise', 'clothes that make you look like someone else'),
         ('gloomy', 'sad, with no hope'), ('brave', 'able to face something hard or scary'),
         ('pump', 'a tool that pushes air in'), ('celebrate', 'do something fun because something good happened')]
week = H0.replace('Week 22 Family Guide · The Whipping Boy · 3rd Grade ELA', 'Week 3 Family Guide · Flat Stanley · 3rd Grade ELA')
assert 'Week 3 Family Guide' in week
week += """<body>
<div class="wrap">

<header class="hero">
<div class="hero-text">
<div class="brand"><img src=\"""" + OWL + """\" alt="Optima Academy Online">Family Guide · 3rd Grade ELA</div>
<h1>Week 3: Flat Stanley</h1>
<div class="sub">How events change characters, and a first draft of a true story</div>
<div class="chips">
<span class="chip">4 lessons + fluency</span>
<span class="chip">Chapters 3–5</span>
<span class="chip">Check-In at week’s end</span>
</div>
<button class="print-btn" onclick="window.print()">🖨️ Print this guide</button>
</div>
<div class="hero-art" style="background-image:url('""" + ART + """stanley-office-board.jpg');background-position:center 40%;" role="img" aria-label="A painting of an old board with letters and an envelope tucked behind ribbons"></div>
</header>

""" + howto + """

<section class="card">
<div class="card-head"><span class="ico">🧭</span><h2>This Week at a Glance</h2></div>
<p>Your student finishes <strong><em>Flat Stanley</em></strong> by Jeff Brown. Stanley flies as his brother’s kite, helps catch two thieves at the Famous Museum, and then gets tired of being flat. In the last chapter, his brother Arthur comes up with a clever way to make him round again. On Day 4, your student looks back at the whole book.</p>
<div class="glance">
<div class="box b-sky"><div class="box-label">Reading skill</div><strong>Notice how events change characters.</strong> Something happens, and a character feels or acts differently because of it.</div>
<div class="box b-green"><div class="box-label">Big idea</div><strong>What can a brother or a friend do when someone feels left out?</strong></div>
</div>
<p class="quote">“He took hold of Stanley’s hand.”<small>Jeff Brown, <em>Flat Stanley</em>, Chapter 5</small></p>
<p class="small">Chapter 5 includes some teasing: other kids make fun of Stanley for looking different, and he cries at night. The chapter handles it kindly, and it ends happily. It can be a good chance to talk together about being kind to people who look different.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">📅</span><h2>Day by Day</h2></div>
<table class="days">
<thead><tr><th>Lesson</th><th>What your student does</th><th>Writing step</th></tr></thead>
<tbody>
<tr><td class="day-n">3.1<span>Day 1</span></td>
<td><span class="ch">Chapter 3: Stanley the Kite</span><br>Reads about the kite day at the park and how it leaves Stanley cross with Arthur. Watches Opti teach the prefix un, subjects and predicates, and the silent e, then tries each one.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Mail Stanley</span><span class="pill p-extra">Manners Watch</span><span class="pill p-extra">What will happen next?</span></td>
<td>Start the story right in the moment</td></tr>
<tr><td class="day-n">3.2<span>Day 2</span></td>
<td><span class="ch">Chapter 4: The Museum Thieves</span><br>Reads how Stanley’s plan catches the sneak thieves, and tells the plan in order. Meets four new words on flip cards.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span><span class="pill p-extra">What will happen next?</span></td>
<td>Write the middle in order</td></tr>
<tr><td class="day-n">3.3<span>Day 3</span></td>
<td><span class="ch">Chapter 5: Arthur’s Good Idea</span><br>Reads the last chapter and notices how sad events and kind events change how Stanley feels. Pins the bicycle pump rescue on a bulletin board in order.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Pin It Up</span><span class="pill p-extra">Manners Watch</span></td>
<td>Slow down at the heart of the story</td></tr>
<tr><td class="day-n">3.4<span>Day 4</span></td>
<td><span class="ch">Look back at the whole book</span><br>Flips back through all five chapters to see how Stanley changed from beginning to end, and what lesson the book teaches.<br><span class="pill p-guide">Guide: Opti</span><span class="pill p-extra">Manners Watch</span></td>
<td>Write the ending and read the whole draft</td></tr>
<tr class="extra-row"><td class="day-n">🎙️<span>Fluency</span></td>
<td colspan="2">Your student reads three sentences from Chapter 3, when Stanley goes up as a kite, out loud three times (for accuracy, then smoothness, then expression) and records the last reading.</td></tr>
<tr class="extra-row"><td class="day-n">📋<span>Check-In</span></td>
<td colspan="2">A 14-point check in Canvas: subjects and predicates, the prefix un, long vowels with a silent e, a new word, a short passage about Chapters 3 to 5, and a few sentences from their draft.</td></tr>
</tbody>
</table>
</section>

<section class="card">
<div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2><span class="tag">Use them at home!</span></div>
<div class="words">
""" + '\n'.join(w(a, b) for a, b in WORDS) + """
</div>
<div class="skills">
<div class="box b-sky"><div class="box-label">Prefix un</div><strong>Un</strong> at the front of a word means <strong>not</strong>. Cover the un: if a real word is left, it’s a prefix.<span class="eg">lucky → unlucky (not lucky) · but not uncle</span></div>
<div class="box b-gold"><div class="box-label">Spelling</div>A <strong>silent e</strong> at the end makes the vowel say its name. With no silent e, the vowel is short.<span class="eg">rip (short) · ripe (long)</span></div>
<div class="box b-green"><div class="box-label">Grammar</div>The <strong>subject</strong> tells who or what. The <strong>predicate</strong> tells what they did.<span class="eg">My dog | dug a hole in the yard.</span></div>
</div>
</section>

<section class="card">
<div class="card-head"><span class="ico">✨</span><h2>New This Week</h2></div>
<div class="extras">
<div class="box b-plum"><div class="box-label">✉️ Mail Stanley</div>The word game keeps going, with new words every day: the prefix un and short and long vowels.</div>
<div class="box b-gold"><div class="box-label">🦉 Watch Opti first</div>On Day 1, Opti shows each Word Study skill on the page, and your student tries one together with him. Days 2 to 4 start with a short reminder, then practice.</div>
<div class="box b-sky"><div class="box-label">✍️ Clara drafts too</div>Each day, Clara writes one part of her bird story while your student watches, then your student writes the same part of theirs.</div>
<div class="box b-green"><div class="box-label">📒 My Writer’s Notebook</div>Your student’s plan from last week comes back on the page, so they write their draft from the plan they already made.</div>
</div>
<p class="small" style="margin-top:12px;">For now, Opti’s and Clara’s lines are read by the computer’s built-in voice.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">✍️</span><h2>Your Student’s Writing</h2><span class="tag">Writer’s Workshop</span></div>
<div class="essay"><span>Wk 1 · Seed Ideas</span><span>Wk 2 · Plan</span><span class="now">Wk 3 · Draft: write it in sentences</span><span>Wk 4 · Revise</span><span>Wk 5 · Publish</span></div>
<p>Last week your student planned their true story. This week the plan turns into sentences, one part a day: a <strong>beginning</strong> that starts right in the moment, a <strong>middle</strong> in order with time-order words, the <strong>heart</strong> slowed down with what they saw, heard and felt, and an <strong>ending</strong> that tells how they felt. On Day 4, they read the whole draft out loud. Next week, they make it even better.</p>
<p class="small">Clara, the example writer, drafts her story about finding a baby bird on her porch.</p>
</section>

<section class="card">
<div class="card-head"><span class="ico">💬</span><h2>Ask at Home</h2></div>
<ol class="ask">
<li><span class="q">How did Stanley catch the museum thieves?</span><span class="listen">Listen for: he wore a shepherdess disguise, stood still in an empty picture frame, and shouted for the police when the thieves came.</span></li>
<li><span class="q">How did Arthur help Stanley at the end of the book?</span><span class="listen">Listen for: he found an old bicycle pump and blew Stanley back up.</span></li>
<li><span class="q">Read me the beginning of your story.</span><span class="listen">Listen for: a first sentence that puts you right in the moment.</span></li>
<li><span class="q">What does unkind mean?</span><span class="listen">Listen for: not kind, because un means not.</span></li>
</ol>
</section>

<div class="two">
<section class="card">
<div class="card-head"><span class="ico">📬</span><h2>What Gets Turned In</h2></div>
<ul class="check">
<li>Each lesson’s work, copied and pasted into Canvas</li>
<li>The fluency recording</li>
<li>The Week 3 Check-In in Canvas</li>
</ul>
</section>
<section class="card">
<div class="card-head"><span class="ico">🏡</span><h2>Try at Home</h2></div>
<ul class="check">
<li>Take turns saying un words and what they mean: unlock, unpack, unhappy</li>
<li>Say a sentence, and have your student split it: who did it, and what did they do?</li>
<li>Talk about a time someone helped your family when things were hard</li>
</ul>
</section>
</div>

<section class="card next">
<div class="card-head"><span class="ico">🔜</span><h2>Coming Up in Week 4</h2></div>
<p><strong>Flat Stanley and the real world.</strong> Your student reads short true texts about real mail, maps, museums and art, and compares them with the story. In Writer’s Workshop, they reread their draft and make it better.</p>
</section>

<p class="foot">Optima Academy Online · 3rd Grade ELA · Week 3 Family Guide</p>
</div>
</body>
</html>
"""
io.open('parent-guide-week-03.html', 'w', encoding='utf-8').write(week)
print('ok')
