#!/usr/bin/env python3
"""Week 13 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
The old week-13-checkin.html tested the suffix ly and the au pattern (neither is week 13's skill in the v4 scope) and
its "adapted from" passage had Despereaux walking deep into the dungeon with his thread, which is Chapter 46+. Week 13
is Chapters 39-45 (v4 scope). Rewritten against Lessons 13.1-13.4 as refreshed: adjectives and comparing, the prefix
non, closed syllables, theme clues, the interrupted sentence and the literary response. The reading passage is a
retelling written for the course, checked against the OCR text of Chapters 39-45. Words that are this week's game or
page answers were avoided (nondairy, puzzle, puppy, summer). DRAFT until Bethany approves; QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk13-checkin",
 "title": "Week 13 Check-In · The Tale of Despereaux, Chapters 39–45",
 "description": "This week Despereaux forgave his father, set out on a quest and shared soup with Cook. You learned about adjectives and comparing, the prefix non, and closed syllables. You also wrote your first literary response. Show what you know!",
 "quarter": 2, "chapters": "Chapters 39–45",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Which sentence compares two things the right way?",
   "options":["My cat is more fluffier than your cat.","My cat is fluffier than your cat.","My cat is fluffiest than your cat."],"answer":1,"from":"13.1 So the rule is…, 13.3 build the comparing word, 13.4 pick the right one","status":"new (the old one only asked which sentence had an adjective)"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"Fix the capital letter and the comparing word. Write the sentence the right way: this is the most longest bridge in the city",
   "from":"13.1–13.4 Daily Oral Language","status":"new"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write two sentences about Cook. Use an adjective in the first one. In the second one, compare Cook to someone else with an er word.",
   "from":"13.1 journal, 13.2 Show What You Know, 13.4 journal","status":"kept the shape (adjectives about a character)"},
  {"n":4,"section":"Prefix non","type":"essay_question","points":1,"text":"Break the word nonstick into its prefix and base word. Then tell what nonstick means.",
   "from":"13.1 Opti’s demo and find the base word","status":"new (nonstick is Opti’s demo word, taught on 13.1, not a game answer; the old questions tested the suffix ly)"},
  {"n":5,"section":"Prefix non","type":"multiple_choice_question","points":1,"text":"Mom bought nondairy ice cream for my cousin. What does nondairy mean?",
   "options":["made with lots of milk","made with no milk","made on a farm"],"answer":1,"from":"13.1 find the base word, 13.4 pick the word that fits","status":"new"},
  {"n":6,"section":"Prefix non","type":"essay_question","points":1,"text":"Write a word that starts with the prefix non. Then use it in a sentence that shows what it means.",
   "from":"13.3 build the word","status":"new"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Split each word into syllables: puzzle, pencil, traffic",
   "from":"13.1 sort, 13.2 which split is right, 13.3 find the first syllable","status":"new (the old questions tested au, which week 13 doesn’t teach)"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"What is a closed syllable? Why is the a in the first syllable of basket short?",
   "from":"13.1 So the rule is…, 13.3 Show What You Know","status":"new"},
  {"n":9,"section":"Spelling","type":"essay_question","points":1,"text":"One word is split the wrong way: pu · ppy, sum · mer. Write the one that’s wrong the right way.",
   "from":"13.2 which split is right","status":"new"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"What does Lester ask Despereaux, and what does Despereaux answer? Use a detail from the passage.",
   "from":"13.1 What Good Readers Do and Chapter Thinking","status":"new (the old passage described events after Chapter 45)"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"The king won’t help, so what does Despereaux decide to do?",
   "from":"13.2 What Good Readers Do and Chapter Thinking","status":"new"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"Cook used to hate mice. How does she treat Despereaux in Chapter 45? What theme do you think this shows?",
   "from":"13.3 and 13.4 What Good Readers Do and Chapter Thinking","status":"new"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model: “The king, as I have already mentioned, had several faults.” The author puts an extra part in the middle, between two commas. Write your own interrupted sentence about someone in this week’s chapters.",
   "from":"13.2–13.4 Read like a writer","status":"new (the scope’s mentor idea for week 13)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"This week you wrote a literary response. Write your theme in one sentence. Then write one piece of evidence from the book that proves it.",
   "from":"13.1–13.4 Writer’s Workshop","status":"new (checks the week’s writing)"}
 ],
 "passage": {"before": 10, "title": "Reading passage (a retelling of Chapters 39–45)",
   "text": "When Despereaux woke up, the princess was gone. He went to find the king, and on the way he came upon the Mouse Council. His father, Lester, looked old and gray. Lester said he had been wrong to beat the drum that sent his son to the dungeon, and he asked, “Will you forgive me?” Despereaux said, “I forgive you, Pa.” Then he found the king, but the king would not listen to a mouse. So Despereaux decided to save the princess himself. Hovis gave him a spool of red thread and a needle. At midnight, Despereaux pushed the thread into the kitchen, where Cook was secretly making soup. Cook laughed at him. Then she gave him a saucer of soup and held the dungeon door open.\n— Retold from The Tale of Despereaux by Kate DiCamillo"}
}
io.open('assessments/g3-ela-wk13-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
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
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 13 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter %d · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 13 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), Q['quarter'], e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk13-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
