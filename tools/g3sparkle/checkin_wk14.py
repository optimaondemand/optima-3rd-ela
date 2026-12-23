#!/usr/bin/env python3
"""Week 14 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
The old week-14-checkin.html kept commas in a series but tested un/ness and au (not week 14's skills in the v4 scope:
over and open syllables). Week 14 is Chapters 46-52 and the Coda (v4 scope). Rewritten against Lessons 14.1-14.4 as
refreshed: commas in a series, the prefix over, open syllables, character change, the "tiny, white, glowing" mentor
sentence and the published story. The reading passage is a retelling written for the course, checked against the OCR
text of Chapters 46-52; the dungeon and the knife are told plainly. Words that are this week's game or page answers
were avoided (overjoyed, overcast, pupil, begin, hero, soda). DRAFT until Bethany approves; QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk14-checkin",
 "title": "Week 14 Check-In · The Tale of Despereaux, Chapters 46–52 and Coda",
 "description": "This week you finished The Tale of Despereaux! Despereaux went into the dungeon, found the princess and chose not to hurt the rat. You learned commas in a series, the prefix over and open syllables, and you published your own story. Show what you know!",
 "quarter": 2, "chapters": "Chapters 46–52 and Coda",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Which sentence uses commas in a series correctly?",
   "options":["Despereaux was small brave and kind.","Despereaux was small, brave, and kind.","Despereaux was, small, brave, and kind."],"answer":1,"from":"14.1 sort, 14.3 pick the right one","status":"kept (the skill is still commas in a series)"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"Add the commas and the capital letter. Write the sentence the right way: the princess mig and despereaux ate soup",
   "from":"14.1–14.4 Daily Oral Language, 14.2 find the missing comma","status":"kept the shape (new sentence)"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write a sentence that lists three things Despereaux did to save the princess. Use commas correctly.",
   "from":"14.1 journal, 14.2 Show What You Know","status":"kept"},
  {"n":4,"section":"Prefix over","type":"essay_question","points":1,"text":"Break the word overfill into its prefix and base word. Then tell what overfill means.",
   "from":"14.1 Opti’s demo and find the base word","status":"new (overfill is Opti’s demo word, taught on 14.1, not a game answer; the old questions tested un and ness)"},
  {"n":5,"section":"Prefix over","type":"multiple_choice_question","points":1,"text":"Lily was overjoyed when her lost dog came home. What does overjoyed mean?",
   "options":["very, very happy","a little sad","not happy at all"],"answer":0,"from":"14.2 match, 14.4 pick the word that fits","status":"new"},
  {"n":6,"section":"Prefix over","type":"essay_question","points":1,"text":"The word overcast means the sky is covered in clouds. Here, does over mean too much? Explain how you know.",
   "from":"14.1 Show What You Know, game items on over that doesn’t mean too much","status":"new"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Split each word into syllables: pupil, begin, hero",
   "from":"14.1 sort, 14.2 which split is right, 14.3 find the first syllable","status":"new (the old questions tested au, which week 14 doesn’t teach)"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"What is an open syllable? Why does the a in the first syllable of paper say its name?",
   "from":"14.1 So the rule is…, 14.3 Show What You Know","status":"new"},
  {"n":9,"section":"Spelling","type":"essay_question","points":1,"text":"One word is split the wrong way: ti · ny, sod · a. Write the one that’s wrong the right way.",
   "from":"14.2 which split is right, 14.4 sort","status":"new"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"What happens to Despereaux’s spool of thread on the dungeon stairs? Use a detail from the passage.",
   "from":"14.1 Read and Chapter Thinking","status":"new"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"How does Mig change in the dungeon? What does she finally say she wants?",
   "from":"14.2 What Good Readers Do and Chapter Thinking","status":"new"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"How did Despereaux change from the beginning of the book to the end? Give one example from each.",
   "from":"14.1 and 14.4 What Good Readers Do, 14.4 Chapter Thinking","status":"new (the week’s reading skill)"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model: “Everywhere there were tiny white bones glowing in the darkness.” Three small words carry the fear: tiny, white, glowing. Write a sentence about a place that uses three small describing words to give the reader a feeling.",
   "from":"14.2 Read like a writer","status":"new (the scope’s mentor sentence)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"This week you published your story. Write its title and the sentence you’re proudest of. Tell why you’re proud of it.",
   "from":"14.1–14.4 Writer’s Workshop","status":"new (checks the week’s writing)"}
 ],
 "passage": {"before": 10, "title": "Reading passage (a retelling of Chapters 46–52)",
   "text": "Despereaux pushed his spool of red thread down the dark dungeon stairs, but it rolled away from him and was gone. A rat named Botticelli offered to lead him to the princess. It was a trick, but Despereaux held on to the rat’s tail anyway. Deep in the dungeon, the princess asked Mig, “What do you want?” Mig cried that she wanted her mother, and she would not chain the princess up. When Despereaux arrived, the princess called his name. Despereaux held his needle to Roscuro’s heart, but he chose not to hurt him. The princess offered the rat some soup. At the end, they all went upstairs, and Despereaux and the princess became friends.\n— Retold from The Tale of Despereaux by Kate DiCamillo"}
}
io.open('assessments/g3-ela-wk14-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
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
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 14 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter %d · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 14 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), Q['quarter'], e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk14-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
