#!/usr/bin/env python3
"""Week 6 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
Audited against the old week-06-checkin.html. Every question traces to Lessons 6.1-6.4 as refreshed.
The old Morphology and Spelling questions (4-9) tested compound words, which week 6 doesn't teach: the scope is
the suffix ing and adding ed and ing. Rewritten. The passage now matches the 6.2 article (the old one was fine on
facts but said "a sorting center, where workers and machines read the address"; kept the idea, plainer words).
Q13's model sentence was made up ("A letter travels by truck, plane, and on foot"); it's now the 6.2 mentor
sentence. Q14 now checks the friendly letter. DRAFT until Bethany approves; QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk06-checkin",
 "title": "Week 6 Check-In · Letters and Maps",
 "description": "This week you read four true articles, about maps, mail, postcards and letters. You learned the ending ing, added ed and ing to words, and sorted common and proper nouns. You also wrote a friendly letter. Show what you know!",
 "quarter": 1, "chapters": "Four nonfiction articles",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Which sentence uses capital letters the right way?",
   "options":["stanley traveled to california.","Stanley traveled to California.","stanley traveled to California."],"answer":1,"from":"6.1 sort, 6.2 tap the proper noun, 6.3 find the missing capital","status":"kept"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"Fix the capital letters. Write the sentence the right way: stanley mailed a letter to his friend thomas in july.",
   "from":"6.2–6.4 Daily Oral Language, 6.3 find the missing capital","status":"fixed (new york city → a month, which week 6 teaches)"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write a sentence about a place you would like to visit. Use one proper noun and one common noun.",
   "from":"6.2 Show What You Know","status":"kept (asks for both kinds of noun, like the lesson)"},
  {"n":4,"section":"Suffix ing","type":"essay_question","points":1,"text":"Break the word jumping into its base word and ending. Then tell what the ending ing tells you.",
   "from":"6.1 build the word, 6.2 and 6.4 match, 6.1 Show What You Know","status":"new (the old one tested compound words)"},
  {"n":5,"section":"Suffix ing","type":"multiple_choice_question","points":1,"text":"In which word is ing a real ending?",
   "options":["king","sleeping","string"],"answer":1,"from":"6.3 real ending or just letters?","status":"new (the old one tested compound words)"},
  {"n":6,"section":"Suffix ing","type":"essay_question","points":1,"text":"Write a sentence about something you are doing right now. Use a word that ends with ing.",
   "from":"6.1 Show What You Know","status":"new (the old one tested compound words)"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Add the ending to each word. Write the new word: hop + ed, bake + ing, fish + ing",
   "from":"6.1 sort, 6.3 add the ending, 6.4 sort","status":"new (the old one tested compound words)"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"When do you drop the e before you add ing? Use the word ride to explain.",
   "from":"6.1 So the rule is…, 6.3 Show What You Know","status":"new (the old one tested compound words)"},
  {"n":9,"section":"Spelling","type":"essay_question","points":1,"text":"One of these words is misspelled: running, smileing, looked. Write it the right way.",
   "from":"6.2 pick the right spelling","status":"new (the old one tested compound words)"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"What is the central idea of the passage? Use a detail from the passage in your answer.",
   "from":"6.1–6.4 What Good Readers Do (central idea and details)","status":"kept"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"What happens at the big mail center? Explain in your own words.",
   "from":"6.2 article and Article Thinking","status":"kept (sorting center → mail center, like the article)"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"Tell the steps a letter takes in order. Use the words first, next and then.",
   "from":"6.2 What Good Readers Do and Article Thinking","status":"new (the old one asked how Stanley felt, which no article tells)"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model: “First, a mail carrier picks it up and takes it to the post office.” The word First tells you this is the first step. Write the first step of something you know how to do. Start with First.",
   "from":"6.2 Read like a writer","status":"new (the old model sentence was made up)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"You wrote a friendly letter this week. Write a greeting and a closing for a letter to someone you know. Remember the commas.",
   "from":"6.2 and 6.4 Writer’s Workshop","status":"new (checks the letter, the week’s writing)"}
 ],
 "passage": {"before": 10, "title": "Reading passage (from How Does a Letter Travel?)",
   "text": "When you drop a letter in a mailbox, it starts a trip. First, a mail carrier picks it up and takes it to the post office. Next, the letter goes to a big mail center. There, machines sort the letters by ZIP code. Then the letters ride in trucks, and letters going far away may fly on airplanes. At the end, a mail carrier delivers each letter to the right mailbox. A letter going across the country can take up to five days.\n— How Does a Letter Travel?"}
}
io.open('assessments/g3-ela-wk06-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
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
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 6 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter 1 · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 6 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk06-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
