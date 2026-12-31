#!/usr/bin/env python3
"""Week 16 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
Rewritten against Lessons 16.1-16.4 as refreshed: commas in talking and lists, the suffix est, closed/open/silent e
syllables, comparing Despereaux and Roscuro, the scope's "light, the smallest glimmer, the tiniest shimmer" mentor
sentence and the comparison paragraph. The reading passage is a retelling written for the course, checked against
the OCR text of Chapters 1, 13, 16, 20, 22, 40 and 52. Words that are this week's game or page answers were avoided
(smartest, heaviest, picture, frozen, sidewalk, kitten, planet). DRAFT until Bethany approves; QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk16-checkin",
 "title": "Week 16 Check-In · The Tale of Despereaux, Comparing Despereaux and Roscuro",
 "description": "This week you compared Despereaux and Roscuro, a mouse and a rat who both loved light, and you celebrated finishing The Tale of Despereaux. You reviewed commas in talking and lists, the suffix est and three kinds of syllables. Show what you know!",
 "quarter": 2, "chapters": "Key scenes from the whole book",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Which sentence has the commas right?",
   "options":["“I see a cat a dog and a bird,” said Ivy.","“I see a cat, a dog, and a bird,” said Ivy.","“I see a cat, a dog, and a bird” said Ivy."],"answer":1,"from":"16.1 sort, 16.3 pick the right one","status":"new (review of dialogue and commas, the scope’s week 16 grammar)"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"Add the commas, the quotation marks and the capitals. Write the sentence the right way: the princess said bring soup bread and candles",
   "from":"16.1–16.4 Daily Oral Language","status":"new"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write a sentence where a character from the book says a list of three things. Use quotation marks and commas.",
   "from":"16.1 journal, 16.2 Show What You Know","status":"new"},
  {"n":4,"section":"Suffix est","type":"essay_question","points":1,"text":"Break the word smartest into its base word and suffix. Then tell what smartest means.",
   "from":"16.1 find the base word, 16.3 build the word","status":"new"},
  {"n":5,"section":"Suffix est","type":"multiple_choice_question","points":1,"text":"Of the three boxes, the red one is the heaviest. What does heaviest mean?",
   "options":["the most heavy","more heavy","not heavy"],"answer":0,"from":"16.2 match, 16.4 er or est","status":"new"},
  {"n":6,"section":"Suffix est","type":"essay_question","points":1,"text":"Write one sentence that uses er to compare two things, and one that uses est to compare three or more.",
   "from":"16.1 Opti’s demo and So the rule is…, 16.4 er or est","status":"new"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Tell what kind of syllable the first syllable is in each word (closed, open or silent e): picture, frozen, sidewalk",
   "from":"16.1 sort, 16.2 name the syllable, 16.4 sort","status":"new"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"How can you tell a closed syllable from an open syllable? Give an example of each.",
   "from":"16.1 So the rule is…, 16.3 Show What You Know","status":"new"},
  {"n":9,"section":"Spelling","type":"essay_question","points":1,"text":"One word is split the wrong way: kit · ten, pla · net. Write the wrong one the right way.",
   "from":"16.3 find the first syllable, game items on splitting","status":"new"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"What do Despereaux and Roscuro both love? Use a detail from the passage for each.",
   "from":"16.1 What Good Readers Do and Chapter Thinking","status":"new"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"Both characters are hurt. What does each one choose to do next?",
   "from":"16.2 What Good Readers Do and Chapter Thinking","status":"new"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"How is Roscuro’s ending different from Despereaux’s ending?",
   "from":"16.3 Chapter Thinking","status":"new (the week’s reading skill: compare characters)"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model: “…on the lookout for light, the smallest glimmer, the tiniest shimmer.” The sentence gets smaller as it goes. Write your own sentence that gets smaller as it goes.",
   "from":"16.1 Read like a writer","status":"new (the scope’s mentor sentence)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"Write the last sentence of your comparison, the one that starts with So. Then give one detail from the book that supports it.",
   "from":"16.1–16.4 Writer’s Workshop","status":"new (checks the week’s writing)"}
 ],
 "passage": {"before": 10, "title": "Reading passage (a retelling: a mouse and a rat)",
   "text": "Despereaux was born upstairs in the castle, and on his first day he smiled at sunlight shining on the ceiling. Roscuro was born in the dark dungeon. He first saw light when the jailer lit a match right in front of his face. After that, he wanted light more than anything. Both of them were hurt. Despereaux’s own brother took him to the dungeon. When the princess saw Roscuro hanging from a chandelier, she shouted, “A rat!” He fell into the queen’s soup, his heart broke, and he wanted revenge. Later, Despereaux’s heart almost broke, too, but he forgave his father. At the end, Despereaux and the princess became friends. Roscuro was allowed to go upstairs and down, but he never really belonged in either place.\n— Retold from The Tale of Despereaux by Kate DiCamillo"}
}
io.open('assessments/g3-ela-wk16-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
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
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 16 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter %d · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 16 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), Q['quarter'], e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk16-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
