#!/usr/bin/env python3
"""Week 2 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
Audited against the old week-02-checkin.html. Every question traces to Lessons 2.1-2.4 as refreshed. The passage is an
original summary of Chapters 1-2, checked against Planning docs/flat_stanley_text.txt (lines 45-155): the old one said
Stanley could "roll up like a poster" (Chapter 3, line 171) and that his family was worried (no one is). DRAFT until
Bethany approves; QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk02-checkin",
 "title": "Week 2 Check-In · Flat Stanley",
 "description": "This week you read Chapters 1 and 2 of Flat Stanley. You learned about nouns and verbs, the prefix re, and CVC, CVCe and open syllables. You also found the characters, setting and problem, and you planned your true story. Show what you know!",
 "quarter": 1, "chapters": "Chs. 1–2",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Read this sentence: Stanley slid under the door. Which word is the verb?",
   "options":["Stanley","door","slid"],"answer":2,"from":"2.1 sort, 2.2 tap the verb, 2.3 noun or verb?, 2.4 wrong labels","status":"fixed (the old sentence added “and surprised his brother”, which the book doesn’t say)"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"This word group is missing a noun that tells who. Add one, and write the whole sentence: Ran down the street and waved at everyone.",
   "from":"2.1–2.4 Grammar (a noun names a person); week 1 subjects","status":"kept (wording made plainer)"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write one sentence about Flat Stanley. Then write one noun and one verb from your sentence.",
   "from":"2.2 Show What You Know, 2.3 journal","status":"fixed (asked students to underline, which a Canvas box can’t do)"},
  {"n":4,"section":"Prefix re","type":"essay_question","points":1,"text":"The prefix re means again. Break the word reread into its prefix and base word. Then tell what the whole word means.",
   "from":"2.1 Try one together and So the rule is…, 2.2–2.4 Morphology","status":"kept"},
  {"n":5,"section":"Vocabulary","type":"multiple_choice_question","points":1,"text":"Read the sentence. What does limber mean? The cat was so limber that it curled up in a tiny box.",
   "options":["Able to bend and move easily","Very hungry","Worth a lot of money"],"answer":0,"from":"2.3 new words and fill-ins, 2.4 Show What You Know","status":"new (the old Q5 tested remarkable, which isn’t taught, with a made-up “book” sentence)"},
  {"n":6,"section":"Prefix re","type":"essay_question","points":1,"text":"Use the word rebuild in a sentence that shows what it means. Remember: re means again.",
   "from":"2.1 add re (rebuild)","status":"kept"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Sort these words into two groups, CVC (short vowel) and CVCe (long vowel): mad, made, hop, hope",
   "from":"2.1 sort and Opti’s hop/hope demo, 2.2 sound detective, 2.3 ladder","status":"kept"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"In a CVCe word, a silent e comes at the end. In your own words, what does the silent e do to the vowel?",
   "from":"2.1 So the rule is…, 2.3 Show What You Know","status":"kept"},
  {"n":9,"section":"Spelling","type":"multiple_choice_question","points":1,"text":"Which word is an open syllable, where the vowel comes last and says its name?",
   "options":["men","me","met"],"answer":1,"from":"2.1 Opti’s go demo and So the rule is…, 2.4 dice (me)","status":"new (the old Q9 found the misspelling doore, which this week doesn’t teach)"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"What does the passage tell you about Stanley’s character? Use one detail from the passage.",
   "from":"2.1–2.2 What Good Readers Do (characters), 2.2 Chapter Thinking","status":"kept (passage rewritten to match the book)"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"Name one setting from the passage and one problem Stanley or his family has. Use details from the passage.",
   "from":"2.1 and 2.3 What Good Readers Do (setting, problem), 2.4 look back","status":"kept"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"The passage says Stanley called out cheerfully from under the board. What does that tell you about how he feels?",
   "from":"2.1 cheerfully (Opti’s demo), 2.2 vocabulary","status":"fixed (the old one asked about “took it in stride”, a phrase that isn’t in the book or the lessons)"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model sentence: “Being flat could also be helpful, Stanley found.” Write your own sentence with the same pattern: [Something] could also be [describing word], [name] found.",
   "from":"2.3 Read like a writer","status":"new (the old model sentence wasn’t taught this week)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"This week you planned your true story. Write a beginning, a middle and an end for your small moment. One sentence for each part is great.",
   "from":"2.1–2.4 Writer’s Workshop (Plan)","status":"kept"}
 ],
 "passage": {"before": 10, "title": "Reading passage (a summary of Chapters 1 and 2)",
   "text": "Stanley Lambchop lived with his parents and his younger brother, Arthur. One night, the big bulletin board in the boys’ bedroom fell on Stanley while he slept. In the morning, he was flat! He wasn’t hurt, and he called out cheerfully from under the board. Soon Stanley got used to being flat, and he enjoyed it. He could slide under closed doors. When his mother’s ring fell through a grating, she lowered him down on a long lace, and he found it. He was even mailed to California in a big envelope.\n— A summary of Flat Stanley, Chapters 1–2"}
}
io.open('assessments/g3-ela-wk02-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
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
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 2 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter 1 · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 2 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk02-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
