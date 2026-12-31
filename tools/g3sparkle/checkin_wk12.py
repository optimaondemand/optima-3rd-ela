#!/usr/bin/env python3
"""Week 12 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
The old week-12-checkin.html was an end-of-book check-in (Chapters 46-52 and the Coda; commas in a series, character
change), from before the weeks shifted; week 12 is now Chapters 31-38 (v4 scope). Rewritten against Lessons 12.1-12.4
as refreshed: punctuating dialogue, base word + suffix, long words with familiar suffixes, setting, the "We two..."
Read like a writer, and the setting revision. The reading passage is a retelling written for the course, checked
against the OCR text of Chapters 31-38; the knife is left out. Words that are this week's game or page answers were
avoided. DRAFT until Bethany approves; QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk12-checkin",
 "title": "Week 12 Check-In · The Tale of Despereaux, Chapters 31–38",
 "description": "This week Mig went down to the dungeon, Roscuro made her a promise, and the princess was taken. You learned how to punctuate dialogue, how base words and suffixes work, and how to spell long words with suffixes. You also revised your story’s setting. Show what you know!",
 "quarter": 2, "chapters": "Chapters 31–38",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Which line of dialogue is punctuated right?",
   "options":["“Come here” said Mom.","“Come here,” said Mom.","“come here,” said Mom."],"answer":1,"from":"12.1 sort, 12.2 pick the right one","status":"new (the old one tested commas in a series, which week 12 doesn’t teach)"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"Add quotation marks, a comma and capital letters. Write the sentence the right way: please pass the salt said grandpa",
   "from":"12.1–12.4 Daily Oral Language, 12.3 find the mistake","status":"new"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write a short talk between Mig and Roscuro. Give each one line, and punctuate both lines the right way.",
   "from":"12.1 journal, 12.2 Show What You Know, 12.4 journal","status":"new"},
  {"n":4,"section":"Base word + suffix","type":"essay_question","points":1,"text":"Break the word thoughtful into its base word and suffix. Then tell what thoughtful means.",
   "from":"12.1 Opti’s demo and find the base word","status":"new (thoughtful is Opti’s demo word, taught on 12.1, not a game answer)"},
  {"n":5,"section":"Base word + suffix","type":"multiple_choice_question","points":1,"text":"The runner moved swiftly down the path. What does swiftly mean?",
   "options":["one who is swift","without speed","in a swift, fast way"],"answer":2,"from":"12.2 match, 12.4 pick the right suffix","status":"new"},
  {"n":6,"section":"Base word + suffix","type":"essay_question","points":1,"text":"Add the suffix ly to the word proud to make proudly. Write a sentence with proudly that shows what it means.",
   "from":"12.3 build the word","status":"new"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Put the parts together. Write each word: hand + ful; price + less; settle + ment",
   "from":"12.1 sort, 12.3 put the parts together","status":"kept the shape of the old break-apart question (new words)"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"How many l’s are at the end of the suffix ful? How many s’s are at the end of less? Write one word with each suffix.",
   "from":"12.1 So the rule is…, 12.3 Show What You Know","status":"new"},
  {"n":9,"section":"Spelling","type":"essay_question","points":1,"text":"One word is spelled wrong: The tearfull boy felt hopeless. Write the sentence the right way.",
   "from":"12.2 tap the right spelling","status":"kept the shape (new words)"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"Name two sounds you would hear in the dungeon. Why isn’t Mig afraid of them? Use a detail from the passage.",
   "from":"12.1 What Good Readers Do and Chapter Thinking","status":"new (the old passage was from the end of the book)"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"How is the kitchen different from the dungeon? Use one detail about each place.",
   "from":"12.2 What Good Readers Do and Chapter Thinking","status":"new"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"Mig climbs the stairs late at night, when the castle is dark and everyone is asleep. Why do you think the plan happens then?",
   "from":"12.3 and 12.4 What Good Readers Do and Chapter Thinking","status":"new"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model: “We two are perfectly suited, each to the other.” Roscuro talks in fancy, polite words, and that shows what kind of character he is. Write one line a character might say that shows what kind of person they are. Punctuate it with quotation marks.",
   "from":"12.2 Read like a writer","status":"new (the old model sentence was made up)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"This week you revised the setting of your story. Write one sentence from your story with a detail your reader can see, hear or smell.",
   "from":"12.1–12.4 Writer’s Workshop","status":"new (checks the revision, the week’s writing)"}
 ],
 "passage": {"before": 10, "title": "Reading passage (a retelling of Chapters 31–38)",
   "text": "Mig carried a tray down the stairs to the dungeon, with the jailer’s lunch on it. The dungeon was quiet in a scary way. Water oozed down the walls, someone moaned in the dark, and rats’ nails clicked on the stones. But Mig’s ears had been hurt so many times that she heard none of it, so she was not afraid at all. On the stairs, a rat named Roscuro spoke to her, and she could hear him just fine. He promised that she could be a princess. Up in the bright, busy kitchen, a mouse named Despereaux tumbled out of a napkin into a cup of oil. He got away, but he lost his tail. Late that night, when the castle was dark and everyone was asleep, Mig climbed the stairs to the princess’s room, carrying one candle.\n— Retold from The Tale of Despereaux by Kate DiCamillo"}
}
io.open('assessments/g3-ela-wk12-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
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
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 12 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter %d · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 12 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), Q['quarter'], e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk12-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
