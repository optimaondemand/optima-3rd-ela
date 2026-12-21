#!/usr/bin/env python3
"""Week 4 check-in as a Canvas quiz: JSON source of truth + readable key (Semester Refresh 1).
Audited against the old week-04-checkin.html. Every question traces to Lessons 4.1-4.4 as refreshed. The story passage
is checked against Planning docs/flat_stanley_text.txt (lines 125-155): the old one said the Lambchops folded Stanley and
wrote "FRAGILE — DO NOT BEND" on his envelope. In the book, the envelope is folded to fit the mailbox slot, and it's
Thomas Jeffrey who letters "Valuable" and "Fragile" and "This End Up" on the envelope that brings Stanley home.
The informational passage is written for the course (USPS: First-Class Mail takes 1 to 5 days). DRAFT until Bethany
approves; QTI only after that."""
import json, io, html
Q = {
 "id": "g3-ela-wk04-checkin",
 "title": "Week 4 Check-In · Flat Stanley and the Real World",
 "description": "This week you compared Flat Stanley with true articles about mail, maps and museums. You learned about proper nouns, the prefix pre, and the vowel teams ai, ay, oa and ow. You also revised your true story. Show what you know!",
 "quarter": 1, "chapters": "Extension texts",
 "questions": [
  {"n":1,"section":"Grammar","type":"multiple_choice_question","points":1,"text":"Which of these is a proper noun that needs a capital letter?",
   "options":["city","los angeles","museum"],"answer":1,"from":"4.1 sort, 4.2 tap the proper noun, 4.4 find the name","status":"kept"},
  {"n":2,"section":"Grammar","type":"essay_question","points":1,"text":"Fix the capital letters in this sentence. Write it the right way: on tuesday, stanley got mail from his friend in california.",
   "from":"4.1–4.4 DOL and Grammar (names, places, days)","status":"fixed (the old sentence said Stanley mailed a letter to Chicago, which isn’t in the book)"},
  {"n":3,"section":"Grammar","type":"essay_question","points":1,"text":"Write one sentence with at least two proper nouns in it. Then write the two proper nouns.",
   "from":"4.2 Show What You Know","status":"fixed (asked students to underline or circle, which a Canvas box can’t do)"},
  {"n":4,"section":"Prefix pre","type":"essay_question","points":1,"text":"The prefix pre means before. Break the word preview into its prefix and base word. Then tell what the whole word means.",
   "from":"4.1 Try one together and So the rule is…, 4.2 match (preview)","status":"kept"},
  {"n":5,"section":"Prefix pre","type":"multiple_choice_question","points":1,"text":"Read the sentence. What does prepaid mean? The ticket was prepaid, so we didn’t need any money at the door.",
   "options":["Paid after you get there","Paid ahead of time, before it is used","Too expensive to pay for"],"answer":1,"from":"4.1 build the word (prepay), 4.3 fill-in","status":"fixed (the old sentence said Mr. Lambchop used a prepaid envelope, which isn’t in the book)"},
  {"n":6,"section":"Prefix pre","type":"essay_question","points":1,"text":"Use the word preschool in a sentence that shows what it means. Remember: pre means before.",
   "from":"4.1 build the word, 4.3 fill-in, 4.4 spotter","status":"kept"},
  {"n":7,"section":"Spelling","type":"essay_question","points":1,"text":"Sort these words by their vowel team. Write each one under ai, ay, oa or ow: rain, play, boat, snow",
   "from":"4.1 sort, 4.2 pick the right spelling","status":"kept"},
  {"n":8,"section":"Spelling","type":"essay_question","points":1,"text":"Ai and ay both say long a. When do you use ai, and when do you use ay? Give one example of each.",
   "from":"4.1 So the rule is…, 4.3 Show What You Know","status":"kept (wording made plainer)"},
  {"n":9,"section":"Spelling","type":"essay_question","points":1,"text":"One of these words is misspelled: sayl, coast, train. Write it the right way.",
   "from":"4.4 find the misspelled word","status":"kept"},
  {"n":10,"section":"Reading","type":"essay_question","points":1,"text":"What words did Thomas Jeffrey write on the envelope that brought Stanley home? What does the article say about mail marked Fragile?",
   "from":"4.1 article (real mail), 4.1 Manners Watch (Fragile)","status":"fixed (passages rewritten to match the book)"},
  {"n":11,"section":"Reading","type":"essay_question","points":1,"text":"Both passages are about mail. Tell one way the story passage is different from the informational passage.",
   "from":"4.1–4.4 What Good Readers Do (compare a story and a true text), 4.4 article","status":"kept"},
  {"n":12,"section":"Reading","type":"essay_question","points":1,"text":"In the story, Stanley travels to California by mail. Could a real person travel by mail? Use a fact from the informational passage.",
   "from":"4.1 Pause and Think, 4.1 Story and Article","status":"fixed (the old one asked if the article would agree with Stanley’s attitude, which is hard to answer from facts)"},
  {"n":13,"section":"Writing","type":"essay_question","points":1,"text":"Model: “He told it to Mr. Dart.” The author uses a very short sentence for a big moment. Write one very short sentence about a big moment in your life.",
   "from":"4.2 Read like a writer","status":"new (the old model put an “I can” list in Stanley’s mouth that isn’t in the book)"},
  {"n":14,"section":"Writing","type":"essay_question","points":1,"text":"This week you revised your true story. Copy one sentence from your draft. Then write it again, better. Tell what you changed.",
   "from":"4.1–4.4 Writer’s Workshop (Revise: detail, talking, strong words, read it out loud)","status":"kept"}
 ],
 "passage": {"before": 10, "title": "Two passages: a story and an article",
   "text": "Story passage (a summary of Flat Stanley, Chapter 2): Stanley was invited to visit his friend Thomas Jeffrey in California. A ticket cost too much, so his parents mailed him in a big brown envelope, with stamps for airmail and insurance. Stanley loved his visit. When it was time to go home, the Jeffreys made him a white envelope, and Thomas wrote “Valuable” and “Fragile” and “This End Up” on it.\n\nInformational passage: In the United States, the Postal Service delivers billions of letters and packages every year. Each piece of mail needs the right address and a ZIP code. Most letters travel by truck or airplane and arrive in 1 to 5 days. Packages with breakable things inside should be marked Fragile, so they are handled gently. Envelopes and packages can only be so big and so heavy, and people can’t be mailed at all."}
}
io.open('assessments/g3-ela-wk04-checkin.json', 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=1))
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
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week 4 Check-In Key</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#F0F2F8;color:#24324F}
h1{font-size:22px;color:#0E1C42}.q,.psg{background:#fff;border:1px solid #D9E0F0;border-radius:10px;padding:12px 16px;margin:12px 0}
.q.new{border-left:5px solid #2B5BA8}.psg{background:#FFF8E6}.h{font-weight:700;color:#0E1C42}.n{display:inline-block;background:#0E1C42;color:#fff;border-radius:50%%;width:26px;height:26px;text-align:center;line-height:26px;margin-right:6px}
.ok{color:#24502A;font-weight:700}.m{font-size:13px;color:#6B7690;margin-top:6px}</style></head><body>
<h1>%s</h1><p>%s</p><p><b>Quarter 1 · %s · %d questions · %d points.</b> Blue edge = new question (the old one tested something week 4 doesn’t teach).</p>%s</body></html>''' % (
    e(Q['title']), e(Q['description']), e(Q['chapters']), len(Q['questions']), sum(q['points'] for q in Q['questions']), rows)
io.open('assessments/g3-ela-wk04-checkin-key.html', 'w', encoding='utf-8').write(page)
print('ok')
