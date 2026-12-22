#!/usr/bin/env python3
"""Week 9 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
The old week-09-checkin.html was a Chapters 24-30 check-in (Roscuro and the soup, subject-verb agreement, cause and
effect), from before the weeks shifted; week 9 is now Chapters 8-15 (v4 scope). Rewritten against Lessons 9.1-9.4 as
refreshed: possessive nouns, the prefix dis, changing y to i, and building a story problem. The dis and y-to-i questions
keep the old ones' shapes; words that are this week's game or page answers (disobey, disagree, carried, tried, hurried)
were swapped. The reading passage is a retelling written for the course (the book is under copyright), checked against
the OCR text of Chapters 8-14. DRAFT until Bethany approves; QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk09-checkin",
 "title": "Week 9 Check-In · The Tale of Despereaux, Chapters 8–15",
 "description": "This week the Mouse Council sent Despereaux to the dungeon, and he had to find his courage in the dark. You learned possessive nouns, the prefix dis, and when to change y to i. You also gave your own character a problem. Show what you know!",
 "quarter": 1, "chapters": "Chapters 8–15",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Which sentence uses the apostrophe the right way to show who owns something?",
   "options":["The cooks spoon fell on the floor.","The cook’s spoon fell on the floor.","The cooks’s spoon fell on the floor."],"answer":1,"from":"9.1 sort, 9.2 Show What You Know","status":"new (the old one tested subject-verb agreement, which week 9 doesn’t teach)"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"Fix the capital letter and the missing apostrophe. Write the sentence the right way: the knights sword was very shiny",
   "from":"9.1–9.4 Daily Oral Language, 9.4 add the missing apostrophe","status":"new (the old one tested subject-verb agreement)"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write two sentences about the story. Use a possessive noun in each one, like the mouse’s tail.",
   "from":"9.2 Show What You Know, 9.3 tap the possessive","status":"new (the old one asked for subject-verb agreement)"},
  {"n":4,"section":"Prefix dis","type":"essay_question","points":1,"text":"The prefix dis can mean not or the opposite of. Break the word discover into its prefix and base word. Then tell what the base word means.",
   "from":"9.1 find the base word, 9.3 real prefix or just letters?","status":"kept the shape (disobey is a week 9 game answer, so the word changed; discover shows up only as a wrong choice in the 9.3 word game)"},
  {"n":5,"section":"Prefix dis","type":"multiple_choice_question","points":1,"text":"The guard was dishonest. He told the king the dungeon was clean, but it was full of rats. What does dishonest mean?",
   "options":["very honest","not honest","honest only at night"],"answer":1,"from":"9.1 Opti’s goal, 9.4 add the prefix","status":"kept the shape (the old sentence was about Roscuro, Chapter 24+)"},
  {"n":6,"section":"Prefix dis","type":"essay_question","points":1,"text":"Add dis to the word like to make dislike. Write a sentence with dislike that shows what it means.",
   "from":"9.1 guess the meaning, 9.2 match","status":"kept the shape (disagree is a week 9 page answer, so the word changed)"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Each word ends in a consonant and y. Add the ending and write the new word: fancy + er, cozy + est, envy + ed",
   "from":"9.1 sort, 9.3 fill in the word","status":"kept the shape (carried, tried and hurried are week 9 page answers, so the words changed)"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"Why does the y change to i in sleepy + er (sleepier), but stay a y in gray + er (grayer)?",
   "from":"9.1 So the rule is…, 9.3 Show What You Know","status":"kept the shape"},
  {"n":9,"section":"Spelling","type":"essay_question","points":1,"text":"One of these words is misspelled: cozily, fussier, sneakyest. Write it the right way.",
   "from":"9.2 tap the right spelling, 9.4 sort","status":"kept the shape (new words)"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"Why does the Mouse Council send Despereaux to the dungeon? Use a detail from the passage.",
   "from":"9.1 What Good Readers Do and Chapter Thinking","status":"new (the old passage was from Chapters 24–26)"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"The Council gives Despereaux one chance to stay out of the dungeon. What is the chance, and what does he choose? Why do you think he chooses that?",
   "from":"9.2 What Good Readers Do and Chapter Thinking","status":"new"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"Alone in the dark, Despereaux says “Once upon a time” out loud. Why do you think those words help him feel braver?",
   "from":"9.4 Chapter Thinking","status":"new"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model: “His father met his gaze and then shook his head and looked away.” The author doesn’t say how Lester feels. She shows it with what he does. Write a sentence that shows a feeling only with what a character does.",
   "from":"9.2 Read like a writer","status":"new (the old model sentence was made up and said to be by the author)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"This week you gave your character a problem. Write 2 or 3 sentences: what your character wants, what is in the way and who helps or makes it harder.",
   "from":"9.1–9.4 Writer’s Workshop","status":"new (checks the story plan, the week’s writing)"}
 ],
 "passage": {"before": 10, "title": "Reading passage (a retelling of Chapters 8–14)",
   "text": "Despereaux’s father, Lester, beat his drum to call the Mouse Council. The mice were afraid, because Despereaux had let a human touch him. The Head Mouse said Despereaux must go to the dungeon, where the rats live. The Council gave him one chance: say he was sorry for loving the Princess Pea. Despereaux said no. The threadmaster tied a red thread around his neck. Then two mice in black hoods took him to the top of the dungeon stairs and pushed him down into the dark.\n— Retold from The Tale of Despereaux by Kate DiCamillo"}
}
io.open('assessments/g3-ela-wk09-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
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
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 9 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter 1 · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 9 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk09-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
