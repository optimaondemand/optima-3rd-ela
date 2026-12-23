#!/usr/bin/env python3
"""Week 15 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
The old week-15-checkin.html tested quotation marks, re/un and au (not week 15's skills in the v4 scope: adverbs, the
suffix er and r-controlled syllables), and its passage was "adapted" with a made-up line ("no other mouse in the
kingdom had ever been born that way"). Week 15 is the reread week (key excerpts, Reader's Theater, performance task).
Rewritten against Lessons 15.1-15.4 as refreshed. The reading passage is a retelling written for the course, checked
against the OCR text of Chapters 1, 11, 20-21, 40 and 51. Words that are this week's game or page answers were avoided
(painter, fresher, garden, hornet, perhaps, dirt, porch). DRAFT until Bethany approves; QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk15-checkin",
 "title": "Week 15 Check-In · The Tale of Despereaux, Rereading Key Scenes",
 "description": "This week you reread the best parts of The Tale of Despereaux, performed a scene out loud and explained how Despereaux changes. You learned adverbs, the suffix er and r-controlled syllables. Show what you know!",
 "quarter": 2, "chapters": "Key scenes from the whole book",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Which sentence uses an adverb correctly?",
   "options":["The mouse crept quiet down the hall.","The mouse crept quietly down the hall.","The mouse crept quietlly down the hall."],"answer":1,"from":"15.3 pick the right one, 15.4 find the mistake","status":"new (the old questions tested quotation marks, which week 15 doesn’t teach)"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"Fix the capital and the adverb. Write the sentence the right way: the mouse ran swift down the stairs",
   "from":"15.1–15.4 Daily Oral Language","status":"new"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write a sentence about a character in the book with an adverb that tells how. Then write the adverb by itself.",
   "from":"15.1 sort and journal, 15.2 Show What You Know","status":"new"},
  {"n":4,"section":"Suffix er","type":"essay_question","points":1,"text":"Break the word painter into its base word and suffix. Then tell what painter means.",
   "from":"15.1 find the base word, 15.3 build the word","status":"new (the old questions tested re and un)"},
  {"n":5,"section":"Suffix er","type":"multiple_choice_question","points":1,"text":"This bread is fresher than that bread. What does fresher mean?",
   "options":["more fresh","one who is fresh","not fresh"],"answer":0,"from":"15.2 match, 15.4 pick the word that fits","status":"new"},
  {"n":6,"section":"Suffix er","type":"essay_question","points":1,"text":"Write one word where er means one who, and one word where er means more. Use each word in a sentence.",
   "from":"15.1 Opti’s demo, So the rule is… and Show What You Know","status":"new"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Split each word into syllables: garden, hornet, perhaps",
   "from":"15.2 which split is right, 15.3 find the first syllable","status":"new (the old questions tested au, which week 15 doesn’t teach)"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"What does an r do to the vowel right in front of it? Why doesn’t the a in car sound like the a in cat?",
   "from":"15.1 So the rule is…, 15.3 Show What You Know","status":"new"},
  {"n":9,"section":"Spelling","type":"essay_question","points":1,"text":"One word is spelled wrong: dirt, frist, porch. Write it the right way.",
   "from":"15.1 sort, 15.4 sort","status":"new"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"How does Despereaux’s family treat him when he is born? Use a detail from the passage.",
   "from":"15.1 reread Chapter 1 and Chapter Thinking","status":"new"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"Roscuro’s fall into the queen’s soup is a turning point. What happens because of it?",
   "from":"15.2 What Good Readers Do and Chapter Thinking","status":"new"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"How does Despereaux change from the beginning of the book to the end? Give one example from each.",
   "from":"15.4 What Good Readers Do, Chapter Thinking and Writer’s Workshop","status":"new (the week’s performance task)"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model: “‘No,’ said Despereaux. And this time, he did not whisper the word.” The words around the talking tell you how to say it. Write a line of talking, then tell the reader how to say it.",
   "from":"15.3 Read like a writer","status":"new (Reader’s Theater day)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"Finish this sentence: Despereaux changes from ___ to ___. Then name one scene that proves it, with its chapter.",
   "from":"15.1–15.4 Writer’s Workshop","status":"new (checks the week’s writing)"}
 ],
 "passage": {"before": 10, "title": "Reading passage (a retelling of key scenes)",
   "text": "When Despereaux was born, his eyes were open and his ears were too big. His father said there was something wrong with him, and his brothers and sisters stepped away from him. Years before, a rat named Roscuro had fallen from a chandelier into the queen’s soup. Soon after, the queen died, and the sad king made soup against the law. Later, the Mouse Council told Despereaux to say he was sorry for loving the princess. He said no, and they sent him to the dungeon. Near the end of the book, Despereaux came home and forgave his father. Then he went back down into the dungeon to save the princess. When he found her, she offered the rat some soup, and she called Despereaux her knight.\n— Retold from The Tale of Despereaux by Kate DiCamillo"}
}
io.open('assessments/g3-ela-wk15-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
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
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 15 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter %d · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 15 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), Q['quarter'], e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk15-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
