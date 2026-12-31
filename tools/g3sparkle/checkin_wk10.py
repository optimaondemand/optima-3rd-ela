#!/usr/bin/env python3
"""Week 10 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
The old week-10-checkin.html was a Book the Third check-in (Miggery Sow, singular and plural nouns), from before the
weeks shifted; week 10 is now Chapters 16-23, Roscuro's story (v4 scope). Rewritten against Lessons 10.1-10.4 as
refreshed: subject and object pronouns, the prefix mis, plurals with s, es and ies, characters' perspectives, and the
story draft. The mis and plural questions keep the old ones' shapes; words that are this week's game or page answers
were swapped. The reading passage is a retelling written for the course, checked against the OCR text of Chapters
16-21. DRAFT until Bethany approves; QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk10-checkin",
 "title": "Week 10 Check-In · The Tale of Despereaux, Chapters 16–23",
 "description": "This week you went back in time to meet Roscuro, a rat who fell in love with light. You learned subject and object pronouns, the prefix mis, and plurals with s, es and ies. You also drafted your whole story. Show what you know!",
 "quarter": 2, "chapters": "Chapters 16–23",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Which sentence uses the right pronouns?",
   "options":["Him and me went to the park.","He and I went to the park.","Him and I went to the park."],"answer":1,"from":"10.1 sort, 10.3 pick the right pronoun","status":"new (the old one tested singular and plural nouns)"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"Fix the capital letter and the two wrong pronouns. Write the sentence the right way: them gave the puppy to my brother and i",
   "from":"10.1–10.4 Daily Oral Language, 10.4 find the wrong pronoun","status":"new"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write two sentences about Roscuro. Use a subject pronoun (like he) in one and an object pronoun (like him) in the other.",
   "from":"10.2 Show What You Know, 10.3 journal","status":"new"},
  {"n":4,"section":"Prefix mis","type":"essay_question","points":1,"text":"The prefix mis means wrong or badly. Break the word misbehave into its prefix and base word. Then tell what misbehave means.",
   "from":"10.1 Opti’s demo and find the base word","status":"kept the shape (misbehave is Opti’s demo word, taught on 10.1, not a game answer)"},
  {"n":5,"section":"Prefix mis","type":"multiple_choice_question","points":1,"text":"I misspoke and called my teacher Mom by mistake. What does misspoke mean?",
   "options":["said something wrong","said something twice","said something very loudly"],"answer":0,"from":"10.2 match, 10.3 real prefix or just letters?","status":"kept the shape (the old sentence was about Miggery Sow, Book the Third; misheard is a 10.3 page answer, so the word changed)"},
  {"n":6,"section":"Prefix mis","type":"essay_question","points":1,"text":"Add mis to the word match to make mismatch. Write a sentence with mismatch that shows what it means.",
   "from":"10.2 match, 10.4 build the word","status":"kept the shape (mislead is a 10.2 answer; mismatch shows up only in the 10.1 guess)"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Write the plural of each word: torch, fly, ribbon",
   "from":"10.1 sort, 10.3 write the plural","status":"kept the shape (new words)"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"Why do we add es to make the plural of patch (patches), but only s to make the plural of tree (trees)?",
   "from":"10.1 So the rule is…, 10.3 Show What You Know","status":"kept the shape"},
  {"n":9,"section":"Spelling","type":"essay_question","points":1,"text":"One of these plurals is misspelled: tables, bunchs, jellies. Write it the right way.",
   "from":"10.2 tap the right spelling, 10.4 sort","status":"kept the shape (new words)"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"Roscuro and Botticelli both see the light when the dungeon door opens. How does each one feel about it? Use a detail from the passage.",
   "from":"10.1 What Good Readers Do and Chapter Thinking","status":"new (the old passage was from Book the Third)"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"Roscuro had only ever seen the dark dungeon. Why do you think the banquet seems so wonderful to him?",
   "from":"10.2 What Good Readers Do and Chapter Thinking","status":"new"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"The Pea shouts the word rat, and later she glares at Roscuro. How do you think the Pea sees Roscuro? How does Roscuro see himself after that?",
   "from":"10.3 What Good Readers Do and Chapter Thinking","status":"new"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model: “…crept slowly over the damp, weeping stones of the cell floor.” Stones cannot weep, but the author calls them weeping stones. Write a sentence that gives a thing a feeling.",
   "from":"10.2 Read like a writer","status":"new (the old model sentence was made up)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"This week you drafted your whole story. Write the first sentence of your story. Then write 1 or 2 sentences about how your character solves the problem.",
   "from":"10.1–10.4 Writer’s Workshop","status":"new (checks the draft, the week’s writing)"}
 ],
 "passage": {"before": 10, "title": "Reading passage (a retelling of Chapters 16–21)",
   "text": "Long before Despereaux was born, a rat named Roscuro lived in the dark dungeon. One day, Gregory the jailer lit a match right in his face, and Roscuro fell in love with light. His friend Botticelli, an old rat, said light had nothing to do with the meaning of life. But when the dungeon door opened and sunlight poured in, Roscuro stared right into it. At last he climbed upstairs and found a banquet full of music, gold and laughing people. He climbed the chandelier to see it all, until the Princess Pea spotted him and shouted, “A rat!”\n— Retold from The Tale of Despereaux by Kate DiCamillo"}
}
io.open('assessments/g3-ela-wk10-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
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
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 10 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter %d · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 10 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), Q['quarter'], e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk10-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
