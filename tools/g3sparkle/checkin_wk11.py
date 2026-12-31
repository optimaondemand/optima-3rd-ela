#!/usr/bin/env python3
"""Week 11 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
The old week-11-checkin.html was a Book the Fourth check-in (Despereaux trying to save the Pea; possessive nouns,
-ness, possessives vs. plurals), from before the weeks shifted; week 11 is now Chapters 24-30, Miggery Sow (v4 scope). Rewritten against Lessons
11.1-11.4 as refreshed: subject-verb agreement, the suffix ness, possessives vs. plurals, cause and effect, and the
revised story. The reading passage is a retelling written for the course, checked against the OCR text of Chapters
24-30, and told gently. Words that are this week's game or page answers were avoided. DRAFT until Bethany approves;
QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk11-checkin",
 "title": "Week 11 Check-In · The Tale of Despereaux, Chapters 24–30",
 "description": "This week Book the Third began, and you met Miggery Sow, a girl who wants to be a princess. You learned subject-verb agreement, the suffix ness, and how to tell possessives from plurals. You also revised your story for cause and effect. Show what you know!",
 "quarter": 2, "chapters": "Chapters 24–30",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Which sentence has a verb that agrees with its subject?",
   "options":["The ducks swims in the pond.","The duck swim in the pond.","The ducks swim in the pond."],"answer":2,"from":"11.1 sort, 11.3 pick the right sentence","status":"new (the old one tested possessive nouns, last week’s skill here)"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"Fix the capital letter and the two verbs. Write the sentence the right way: my aunt bake pies and my cousins eats them",
   "from":"11.1–11.4 Daily Oral Language, 11.4 find the verb that doesn’t match","status":"new"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write two sentences about Mig. In one, Mig is the subject. In the other, Mig and the Pea are the subject. Make each verb agree.",
   "from":"11.2 Show What You Know, 11.3 journal","status":"new"},
  {"n":4,"section":"Suffix ness","type":"essay_question","points":1,"text":"The suffix ness means the state of being. Break the word darkness into its base word and suffix. Then tell what darkness means.",
   "from":"11.1 Opti’s demo and find the base word","status":"kept the shape (darkness is Opti’s demo word, taught on 11.1, not a game answer)"},
  {"n":5,"section":"Suffix ness","type":"multiple_choice_question","points":1,"text":"The puppy’s friendliness made everyone smile. What does friendliness mean?",
   "options":["being friendly","being sleepy","being loud"],"answer":0,"from":"11.2 match, 11.4 build the word (y to i)","status":"kept the shape (new word)"},
  {"n":6,"section":"Suffix ness","type":"essay_question","points":1,"text":"Add ness to the word bold to make boldness. Write a sentence with boldness that shows what it means.",
   "from":"11.3 build the word","status":"kept the shape (new word)"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Write each one the right way: the bone that belongs to the dog; more than one shoe; the hat that belongs to the clown",
   "from":"11.1 sort, 11.2 tap the right spelling","status":"kept the shape (new words)"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"Why does the cat’s bowl have an apostrophe, but two cats does not?",
   "from":"11.1 So the rule is…, 11.3 Show What You Know","status":"new"},
  {"n":9,"section":"Spelling","type":"essay_question","points":1,"text":"One word is spelled wrong: The farmer’s three cow’s ate grass. Write the sentence the right way.",
   "from":"11.3 find the mistake","status":"new"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"Mig’s ears stop working well. What causes it, and what happens because of it? Use a detail from the passage.",
   "from":"11.1 What Good Readers Do and Chapter Thinking","status":"new (the old passage was from Book the Fourth)"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"What causes Mig to feel hope for the first time?",
   "from":"11.2 What Good Readers Do and Chapter Thinking","status":"new"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"The king made soup against the law. Explain how that led to Mig going to the castle.",
   "from":"11.3 What Good Readers Do and Chapter Thinking","status":"new"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model: “You want me to paddle?” The soldier said castle, but Mig heard paddle. The author shows Mig’s wrong guess instead of telling you she can’t hear well. Write a short talk between two people where one of them hears a word wrong.",
   "from":"11.3 Read like a writer","status":"new (the old model sentence was made up)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"This week you revised your story for cause and effect. Write one sentence from your story that uses so or because to join a cause and an effect.",
   "from":"11.1–11.4 Writer’s Workshop","status":"new (checks the revision, the week’s writing)"}
 ],
 "passage": {"before": 10, "title": "Reading passage (a retelling of Chapters 24–30)",
   "text": "Long before Despereaux was born, a girl named Miggery Sow lived with a man she had to call Uncle. Mig worked hard, tending his sheep and scrubbing his kettle, but he was never kind to her. He hit her on the ears so often that she could barely hear. Because she couldn’t hear, she made mistakes, and because she made mistakes, she got in more trouble. One day, Mig saw the royal family ride by, glittering like the sun, and for the first time, she hoped. Years later, the king made soup against the law, and a soldier came to take Uncle’s kettle. He took Mig to the castle, too, to be a servant.\n— Retold from The Tale of Despereaux by Kate DiCamillo"}
}
io.open('assessments/g3-ela-wk11-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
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
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 11 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter %d · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 11 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), Q['quarter'], e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk11-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
