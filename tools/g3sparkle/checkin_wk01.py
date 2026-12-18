#!/usr/bin/env python3
"""Week 1 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
Every question traces to Lessons 1.1-1.4 as refreshed. The passage is an original summary of Chapter 1, checked
against Planning docs/flat_stanley_text.txt (lines 45-78). DRAFT until Bethany approves; QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk01-checkin",
 "title": "Week 1 Check-In · Flat Stanley",
 "description": "This week you started Flat Stanley. You learned what makes a whole sentence, what a base word is, and how a closed syllable makes a short vowel. You also found a small moment for your true story. Show what you know!",
 "quarter": 1, "chapters": "Ch. 1",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Which of these is a whole sentence?",
   "options":["Flat and very surprised.","Arthur pointed to the bed.","Because the board fell in the night."],"answer":1,"from":"1.1–1.4 Grammar (complete sentences; 1.4 because/when/after)","status":"fixed (option B was an invented mirror scene; now a sentence that matches the book)"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"Fix this word group. Rewrite it as one whole sentence: Running down the hall and shouting for his parents.",
   "from":"1.2 find the one missing a part, 1.3 what is missing?","status":"kept"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write one whole sentence about something that would be tricky to do if you were as flat as a pancake.",
   "from":"1.1–1.4 Grammar","status":"kept"},
  {"n":4,"section":"Base Words","type":"essay_question","points":1,"text":"Look at the word helpful. What is the base word? What does the base word mean all by itself?",
   "from":"1.1 Opti’s demo and Try one together, 1.2 match, 1.3 type the base word","status":"kept"},
  {"n":5,"section":"Base Words","type":"multiple_choice_question","points":1,"text":"What is the base word in unlocked?",
   "options":["un","lock","locked"],"answer":1,"from":"1.1–1.4 Morphology (front and end parts come off)","status":"new (old Q5 tested the word flatten with an invented book quote; flatten isn’t taught)"},
  {"n":6,"section":"Base Words","type":"essay_question","points":1,"text":"Write one word that has a base word inside it, with a part added to the front or the end. Then write the base word.",
   "from":"1.1 So the rule is…, 1.2–1.4 Morphology","status":"new (old Q6 used smoothly, not taught, and asked students to circle, which Canvas can’t do)"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Sort these words into two groups: short vowel or long vowel. cap, cape, bit, bite",
   "from":"1.1 Opti’s pond and robe demo, 1.2 sound detective, 1.4 dice","status":"kept"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"In a closed syllable, a consonant closes the vowel in. In your own words, what happens to the vowel sound?",
   "from":"1.3 Show What You Know, 1.1 So the rule is…","status":"kept"},
  {"n":9,"section":"Spelling","type":"multiple_choice_question","points":1,"text":"Which word is a closed syllable?",
   "options":["kite","kit","cute"],"answer":1,"from":"1.1 sort, 1.2–1.4 Spelling","status":"new (old Q9 tested spelling family, which this week doesn’t teach)"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"What happened to Stanley while he slept? Use one detail from the passage.",
   "from":"1.1–1.2 Reading, Chapter Thinking","status":"kept (passage rewritten to match the book)"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"Good readers ask questions before and while they read. Write one question you have about Stanley.",
   "from":"1.2 and 1.3 What Good Readers Do (ask questions)","status":"kept"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"Predict one good thing and one hard thing about being flat like Stanley. Write one sentence for each.",
   "from":"1.1 prediction, 1.4 Prediction check","status":"kept"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model sentence: “Stanley was only half an inch thick, but he said he felt fine.” It tells something surprising, then how the character felt. Write your own sentence with the same pattern: [Someone] was [something surprising], but [they felt or did something].",
   "from":"1.3 Read like a writer (sentences that turn with But)","status":"fixed (the old model said Stanley smiled and decided everything would be all right, which the book doesn’t say)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"This quarter you’re writing a true story about one small moment. Write 1–2 sentences about the small moment you picked, and why you picked it.",
   "from":"1.1–1.4 Writer’s Workshop (Seed Ideas)","status":"kept (now asks for the moment the student starred this week)"}
 ],
 "passage": {"before": 10, "title": "Reading passage (a summary of Chapter 1)",
   "text": "One night, the big bulletin board in the boys’ bedroom fell on Stanley Lambchop while he slept. In the morning, his family lifted it off. Stanley was not hurt, but he was flat! His mother took him to see Dr. Dan. Stanley told the doctor he felt fine. The nurse measured him: Stanley was four feet tall, about a foot wide and only half an inch thick.\n— A summary of Flat Stanley, Chapter 1"}
}
io.open('assessments/g3-ela-wk01-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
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
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 1 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter 1 · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 1 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk01-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
