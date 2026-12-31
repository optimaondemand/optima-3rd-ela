#!/usr/bin/env python3
"""Week 8 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
The old week-08-checkin.html was a Book Two check-in (Chapters 16-23: Roscuro, Gregory, pronouns), from before the weeks
shifted; week 8 is now Chapters 1-7 (v4 scope). Rewritten against Lessons 8.1-8.4 as refreshed: singular and plural
nouns, the suffix less, dropping the silent e, introducing a character, and the character card. The less and drop-e
questions keep the old ones' shapes. Words that are this week's game answers (careless, writing, shining) were swapped.
The reading passage is a retelling written for the course (the book is under copyright). DRAFT until Bethany approves;
QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk08-checkin",
 "title": "Week 8 Check-In · The Tale of Despereaux, Chapters 1–7",
 "description": "This week you started The Tale of Despereaux and met a very small mouse with very big ears. You learned singular and plural nouns, the suffix less, and when to drop a silent e. You also made up your own unusual character. Show what you know!",
 "quarter": 1, "chapters": "Chapters 1–7",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Which sentence uses the right plural noun?",
   "options":["Two mouses hid in the wall.","Two mice hid in the wall.","Two mices hid in the wall."],"answer":1,"from":"8.1 sort, 8.4 find the wrong ending","status":"new (the old one tested pronouns, which week 8 doesn’t teach)"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"Fix the capital letter and the two plural nouns. Write the sentence the right way: the foxs chased three bunnys across the field",
   "from":"8.1–8.4 Daily Oral Language, 8.3 write the plural","status":"new (the old one tested pronouns)"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write two sentences about Despereaux. Use a plural noun in each one.",
   "from":"8.2 Show What You Know, 8.3 journal","status":"new (the old one asked for a pronoun)"},
  {"n":4,"section":"Suffix less","type":"essay_question","points":1,"text":"The suffix less means without. Break the word hopeless into its base word and suffix. Then tell what it means.",
   "from":"8.1 find the base word, 8.2 match","status":"kept"},
  {"n":5,"section":"Suffix less","type":"multiple_choice_question","points":1,"text":"The sky was cloudless, so the sun shone all day. What does cloudless mean?",
   "options":["full of clouds","without clouds","covered in rain clouds"],"answer":1,"from":"8.1 try one together, 8.3 full of or without?","status":"kept the shape (the old sentence was about Roscuro, Chapter 18+)"},
  {"n":6,"section":"Suffix less","type":"essay_question","points":1,"text":"Add less to the word use to make useless. Write a sentence with useless that shows what it means.",
   "from":"8.4 build the less word","status":"kept the shape (careless is a week 8 game answer, so the word changed)"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Add ing to each word. Write the new words: make, smile, close",
   "from":"8.1 sort, 8.3 add the ending","status":"kept the shape (writing and shining are week 8 game answers, so the words changed)"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"Why do we drop the silent e in hope + ing, but keep it in hope + ful?",
   "from":"8.1 So the rule is…, 8.3 Show What You Know","status":"kept the shape"},
  {"n":9,"section":"Spelling","type":"essay_question","points":1,"text":"One of these words is misspelled: giving, comeing, moving. Write it the right way.",
   "from":"8.2 find the dropped e, 8.4 sort","status":"kept the shape (new words)"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"How is Despereaux different from the other mice? Use a detail from the passage.",
   "from":"8.1 What Good Readers Do and Chapter Thinking","status":"new (the old passage was from Book Two)"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"When the Princess Pea sees Despereaux, what does she do? When his brother Furlough sees him, what does Furlough do?",
   "from":"8.3 What Good Readers Do and Chapter Thinking","status":"new"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"At the end of Chapter 6, Despereaux’s father calls the Mouse Council. What do you think will happen to Despereaux? Give a reason.",
   "from":"8.4 Chapter Thinking","status":"new"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model: “…the light pouring in through the stained-glass windows…” Pouring is a word we use for water, but the author uses it for light. Write a sentence about light coming into a room. Use a water word.",
   "from":"8.2 Read like a writer","status":"new (the old model sentence was made up and said to be by the author)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"This week you made up an unusual character. Write 2 or 3 sentences: who your character is, what makes them unusual and how someone treats them.",
   "from":"8.1–8.4 Writer’s Workshop","status":"new (checks the character card, the week’s writing)"}
 ],
 "passage": {"before": 10, "title": "Reading passage (a retelling of Chapters 1–7)",
   "text": "Despereaux Tilling was the smallest mouse anyone in the castle had ever seen. He was born with his eyes open, and his ears were huge. The other mice hunted for crumbs, but Despereaux listened to music and read a story in a book. One night, he followed the music to the princess’s room. The Princess Pea touched the top of his head, and he fell in love with her. But a mouse is never supposed to let a human see him.\n— Retold from The Tale of Despereaux by Kate DiCamillo"}
}
io.open('assessments/g3-ela-wk08-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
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
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 8 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter 1 · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 8 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk08-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
