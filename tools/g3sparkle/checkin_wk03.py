#!/usr/bin/env python3
"""Week 3 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
Audited against the old week-03-checkin.html. Every question traces to Lessons 3.1-3.4 as refreshed. The passage is an
original summary of Chapters 3-5, checked against Planning docs/flat_stanley_text.txt (lines 156-463): the old one said
the police called Stanley, that he dressed up as a painting, that the thieves walked past him and that his legs were
tired from hanging on the wall. None of that is in the book (Mr. Dart asks for help; Stanley stands in an empty frame
as a shepherdess and shouts for the police). DRAFT until Bethany approves; QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk03-checkin",
 "title": "Week 3 Check-In · Flat Stanley",
 "description": "This week you finished Flat Stanley, Chapters 3 to 5. You learned about subjects and predicates, the prefix un, and long vowels with a silent e. You also noticed how events change characters, and you drafted your true story. Show what you know!",
 "quarter": 1, "chapters": "Chs. 3–5",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Read this sentence: The sneak thieves came up through a trapdoor. Which part is the subject?",
   "options":["came up through a trapdoor","The sneak thieves","a trapdoor"],"answer":1,"from":"3.1 sort, 3.2 tap the subject, 3.3 subject or predicate?","status":"fixed (the old sentence said the museum sent Stanley a letter, which never happens)"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"This sentence is missing a predicate that tells what they did. Add one, and write the whole sentence: Arthur and his mother at the kitchen table.",
   "from":"3.1–3.3 Grammar (the predicate tells what they did)","status":"kept"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write one sentence about Flat Stanley. Then write it again with a / between the subject and the predicate.",
   "from":"3.2 Show What You Know","status":"fixed (asked students to draw a line, which a Canvas box can’t do)"},
  {"n":4,"section":"Prefix un","type":"essay_question","points":1,"text":"The prefix un means not. Break the word unhappy into its prefix and base word. Then tell what the whole word means.",
   "from":"3.1 Try one together and So the rule is…, 3.3 find the base word","status":"kept"},
  {"n":5,"section":"Vocabulary","type":"multiple_choice_question","points":1,"text":"Read the sentence. What does brave mean? My little sister was brave and didn’t cry when she got her shot.",
   "options":["Very sleepy","Able to face something hard or scary","Wanting what someone else has"],"answer":1,"from":"3.3 new words and fill-ins, 3.4 Quick Match","status":"new (the old Q5 tested unexpected, which isn’t taught, with a made-up book sentence)"},
  {"n":6,"section":"Prefix un","type":"essay_question","points":1,"text":"Use the word unfair in a sentence that shows what it means. Remember: un means not.",
   "from":"3.1 Try one together (unfair), 3.3 find the base word","status":"kept"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Sort these words into two groups, short vowel and long vowel with a silent e: dim, dime, kit, kite",
   "from":"3.1 sort, 3.2 sound detective, 3.4 add the silent e","status":"kept"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"How can you tell if a word has a long vowel because of a silent e? Tell the rule in your own words.",
   "from":"3.1 So the rule is…, 3.3 Show What You Know","status":"kept"},
  {"n":9,"section":"Spelling","type":"multiple_choice_question","points":1,"text":"Which word has a long o that says its name?",
   "options":["rob","rope","rod"],"answer":1,"from":"3.3 which vowel says its name? (long o), 3.4 add the silent e","status":"new (the old Q9 found the misspelling strane, which this week doesn’t teach)"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"What was Stanley’s plan to catch the thieves? Use one detail from the passage.",
   "from":"3.2 Chapter Thinking (the plan in order)","status":"kept (passage rewritten to match the book)"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"Kids made fun of Stanley for being flat. How did that event change how he felt? Use a detail from the passage.",
   "from":"3.1–3.4 What Good Readers Do (how events change characters), 3.3 Chapter Thinking","status":"fixed (the old one asked how catching thieves affected him, using events that aren’t in the book)"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"How did Arthur help Stanley at the end? How did the family feel after that?",
   "from":"3.3 Chapter Thinking, 3.3 Pin It Up","status":"fixed (the old one asked about a disguise detail that isn’t in the book)"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model: “First, Stanley climbed into the frame. Next, the thieves came. Then he shouted for the police.” Write your own three sentences about something you do, in order. Start them with First, Next and Then.",
   "from":"3.2 Read like a writer (clear order), 3.2 Writer’s Workshop (time-order words)","status":"fixed (model rewritten to match the book; the old one said Stanley climbed onto the wall)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"This week you drafted your true story. Copy 2 or 3 sentences from your draft, the part you like best. It can be your beginning, middle, heart or ending.",
   "from":"3.1–3.4 Writer’s Workshop (Draft)","status":"kept"}
 ],
 "passage": {"before": 10, "title": "Reading passage (a summary of Chapters 3 to 5)",
   "text": "Paintings kept disappearing from the Famous Museum, and Mr. Dart, the director, didn’t know how to stop the sneak thieves. Stanley had an idea. That night, he put on a shepherdess disguise and stood very still in an empty picture frame. When two thieves came up through a trapdoor, Stanley shouted for the police, and the thieves were caught. Stanley was a hero! But after a while, people began to make fun of him for being flat. He felt sad, and he wanted to be round again. One night, Arthur found an old bicycle pump and blew his brother back up. Everyone was so happy that they had a little party with hot chocolate.\n— A summary of Flat Stanley, Chapters 3–5"}
}
io.open('assessments/g3-ela-wk03-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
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
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 3 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter 1 · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 3 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk03-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
