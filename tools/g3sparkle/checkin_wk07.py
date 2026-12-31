#!/usr/bin/env python3
"""Week 7 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
The old week-07-checkin.html was a Tale of Despereaux check-in (dialogue punctuation, Despereaux's motivation): the
weeks shifted, and week 7 is now Letters and Maps (v4 scope). Rewritten whole against Lessons 7.1-7.4 as refreshed: commas
in dates and places, the suffix ful, doubling the last letter, text features, and the travel guide. The ful and
doubling questions keep the old ones' shapes. DRAFT until Bethany approves; QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk07-checkin",
 "title": "Week 7 Check-In · Letters and Maps",
 "description": "This week you read about text features, how people send messages, the regions of the United States and travel guides. You learned the ending ful, doubled the last letter of short-vowel words, and put commas in dates and places. You also published a travel guide. Show what you know!",
 "quarter": 1, "chapters": "Four nonfiction articles",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Which sentence has the commas in the right places?",
   "options":["We moved to Austin Texas on June 5, 2026.","We moved to Austin, Texas, on June 5, 2026.","We moved to Austin, Texas on June, 5 2026."],"answer":1,"from":"7.1 find the one written right, 7.2 find the sentence written right","status":"new (the old one tested dialogue punctuation)"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"Fix the capitals and commas. Write the sentence the right way: my aunt lives in reno nevada",
   "from":"7.1–7.4 Daily Oral Language, 7.3–7.4 find the missing comma","status":"new (the old one tested dialogue punctuation)"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write one sentence with a date and a city and state in it. Put in all the commas.",
   "from":"7.2 Show What You Know","status":"new (the old one asked for Despereaux dialogue)"},
  {"n":4,"section":"Suffix ful","type":"essay_question","points":1,"text":"The suffix ful means full of. Break the word thankful into its base word and suffix. Then tell what it means.",
   "from":"7.1 build the word, 7.2 and 7.4 match","status":"kept the shape (hopeful was a week 7 word-game answer, so the word changed)"},
  {"n":5,"section":"Suffix ful","type":"multiple_choice_question","points":1,"text":"Which word means full of care?",
   "options":["caring","careful","cared"],"answer":1,"from":"7.3 which one means full of?","status":"new (the old one quoted a made-up Despereaux line)"},
  {"n":6,"section":"Suffix ful","type":"essay_question","points":1,"text":"Choose one word: colorful, cheerful or skillful. Write a sentence that shows what it means.",
   "from":"7.1–7.4 Morphology","status":"kept the shape (new words from this week)"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Add the ending to each word. Write the new word: hop + ing, sad + est, jump + ed",
   "from":"7.1 sort, 7.3 add the ending, 7.4 sort","status":"kept the shape (jump added, a word that doesn’t double)"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"Why do we double the last letter in sit before adding ing, but not in jump?",
   "from":"7.1 So the rule is…, 7.3 Show What You Know","status":"kept the shape"},
  {"n":9,"section":"Spelling","type":"essay_question","points":1,"text":"One of these words is misspelled: running, swiming, rained. Write it the right way.",
   "from":"7.2 pick the right spelling","status":"kept the shape (new words)"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"Which text feature helps you find what a hard word means? Use the passage.",
   "from":"7.1 article and Article Thinking","status":"new (the old passage was from The Tale of Despereaux)"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"What is the difference between a heading and a caption?",
   "from":"7.1 Article Thinking","status":"new"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"Name the three parts of a good travel guide.",
   "from":"7.4 article and Article Thinking","status":"new"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model: “California alone has forests, deserts, mountains, and beaches all in one state.” The author lists four details so you can picture the place. Write a sentence about a place you know with four details in a row.",
   "from":"7.3 Read like a writer","status":"new (the old model sentence was a Despereaux line)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"You published a travel guide this week. Write one helpful tip for a visitor to your place, with a reason.",
   "from":"7.3 and 7.4 Writer’s Workshop","status":"new (checks the travel guide, the week’s writing)"}
 ],
 "passage": {"before": 10, "title": "Reading passage (from Text Features Help Readers)",
   "text": "When you open a nonfiction book, you’ll find tools that help you understand it. A heading is a title for one part of the text. A caption is a sentence under a picture that tells what you are looking at. A glossary, at the back, tells what the important words mean. A diagram is a drawing with labels and arrows that shows how something works. Good readers use these features on purpose.\n— Text Features Help Readers"}
}
io.open('assessments/g3-ela-wk07-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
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
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 7 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter 1 · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 7 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk07-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
