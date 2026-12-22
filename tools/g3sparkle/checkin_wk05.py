#!/usr/bin/env python3
"""Week 5 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
Audited against the old week-05-checkin.html. Every question traces to Lessons 5.1-5.4 as refreshed. The passage is an
original summary checked against Planning docs/flat_stanley_text.txt: the old one said Stanley dressed up as a
painting (he dressed as a shepherdess and stood in an empty frame, lines 284-299) and that he "never forgot his flat
adventures", which the book doesn't say. Q2 said the police called Stanley for help (it was Mr. Dart, lines 266-274).
The old Q13 model sentence was made up and put in Stanley's story. DRAFT until Bethany approves; QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk05-checkin",
 "title": "Week 5 Check-In · Flat Stanley",
 "description": "This is the last check-in for Flat Stanley! This week you summarized the book, learned the ending ed and its three sounds, and kept your verbs in the past. You also published your true story. Show what you know!",
 "quarter": 1, "chapters": "Whole book",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Which sentence uses the past tense the right way?",
   "options":["Stanley slide under the door last night.","Stanley slid under the door last night.","Stanley slides under the door last night."],"answer":1,"from":"5.1 sort, 5.2 tap the past-tense verb, 5.4 find the verb that slipped","status":"kept"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"Fix the verbs so the sentence tells about the past. Write it the right way: Yesterday, Arthur find a pump and help his brother.",
   "from":"5.2 Writer’s Workshop (verbs), 5.4 find the verb that slipped","status":"fixed (the old sentence said the police called Stanley for help; it was Mr. Dart)"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write one sentence in the past tense about something that happened in Flat Stanley.",
   "from":"5.2 Show What You Know","status":"kept"},
  {"n":4,"section":"Suffix ed","type":"essay_question","points":1,"text":"The ending ed shows that something already happened. Break the word folded into its base word and ending. Then tell what the whole word means.",
   "from":"5.1 build the word, 5.2 match, 5.3 find the base word","status":"kept"},
  {"n":5,"section":"Suffix ed","type":"multiple_choice_question","points":1,"text":"Read the sentence. What does flattened mean? The big bulletin board flattened Stanley while he slept.",
   "options":["Made something very tall","Made something flat by pressing on it","Made something bounce"],"answer":1,"from":"5.3 find the base word (flattened → flatten)","status":"kept (sentence made plainer and true to Chapter 1)"},
  {"n":6,"section":"Suffix ed","type":"essay_question","points":1,"text":"Use the word cheered in a sentence about a character from Flat Stanley. Remember: ed shows it already happened.",
   "from":"5.1–5.3 Morphology","status":"kept"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Ed can sound like t (jumped), like d (stayed) or add an extra beat (wanted). Sort these words into those three groups: walked, played, printed, mailed, pressed, folded",
   "from":"5.1 sort, 5.2 sound detective, 5.3 t, d or extra beat","status":"kept"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"When does ed add a whole extra beat, like in wanted? Look at the last letter of the base word in wanted, printed and folded.",
   "from":"5.1 So the rule is…, 5.3 Show What You Know","status":"kept"},
  {"n":9,"section":"Spelling","type":"essay_question","points":1,"text":"One of these words is misspelled: laughed, grinnd, waited. Write it the right way.",
   "from":"5.1–5.4 Spelling, 5.3 Grammar (double the last letter)","status":"kept"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"Summarize Flat Stanley in 2 or 3 sentences, in your own words. Tell the beginning, one big middle event and the end.",
   "from":"5.1 Book Thinking (summary), 5.4 one-sentence summary","status":"kept"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"An important event changes the story. Which event in the passage is the most important? Tell why.",
   "from":"5.1 What Good Readers Do (big events and small details)","status":"kept"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"At the end, Stanley is round again and his family celebrates. What lesson do you think the author wants readers to learn? Write one sentence.",
   "from":"5.4 Book Thinking, week 4 (Mrs. Lambchop’s lesson)","status":"fixed (the old one quoted a line that isn’t in the book)"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model: “Everyone was terribly excited and happy, of course.” The words of course make it sound like the author is talking to you. Write your own sentence about something that turned out well, and end it with of course.",
   "from":"5.2 Read like a writer","status":"new (the old model sentence was made up and isn’t in the book)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"You published your true story this week! Copy the sentence you’re proudest of. Then tell one thing you would change if you had more time.",
   "from":"5.4 Writer’s Workshop (Publish)","status":"kept"}
 ],
 "passage": {"before": 10, "title": "Reading passage (a summary of Flat Stanley)",
   "text": "One night, a big bulletin board fell on Stanley Lambchop while he slept, and he woke up flat. Being flat turned out to be useful. He could slide under doors, fly like a kite and even travel to California inside an envelope. His biggest adventure was at the Famous Museum of Art. Dressed as a shepherdess, he stood very still in an empty picture frame and helped catch two sneak thieves. But after a while, some kids made fun of him, and he was tired of being flat. His brother Arthur found an old bicycle pump and blew him back up. The whole family was so happy that they had hot chocolate in the middle of the night.\n— A summary of Flat Stanley"}
}
io.open('assessments/g3-ela-wk05-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
e = html.escape
rows = ''
for q in Q['questions']:
    if q['n'] == Q['passage']['before']:
        rows += '<div class="psg"><b>%s</b><p>%s</p></div>' % (e(Q['passage']['title']), e(Q['passage']['text']).replace('\n','<br>'))
    opts = ''
    if 'options' in q:
        opts = '<ol type="A">' + ''.join('<li%s>%s%s</li>' % (' class="ok"' if i == q['answer'] else '', e(o), ' ✓' if i == q['answer'] else '') for i, o in enumerate(q['options'])) + '</ol>'
    kind = 'Multiple choice (auto-graded)' if q['type'] != 'essay_question' else 'Written (teacher-graded)'
    rows += ('<div class="q %s"><div class="h"><span class="n">%d</span> %s · %s · %d pt</div><p>%s</p>%s<div class="m">Taught in: %s<br>Audit: %s</div></div>'
             % ('new' if q['status'].startswith('new') else '', q['n'], e(q['section']), kind, q['points'], e(q['text']), opts, e(q['from']), e(q['status'])))
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 5 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter 1 · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 5 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk05-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
