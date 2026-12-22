#!/usr/bin/env python3
"""Refresh 1 v3 TEST pages (Dec 16 2026): lesson 1.2 (carry-forward + Writer's Studio + Watch Opti demo)
and the week 1 fluency page (Record my reading). These are mechanics tests only: 1.2 and the fluency page
have NOT had their accuracy / plain-language pass yet. Writes data/lesson-1-2.json and data/lesson-1-fluency.json.
Book facts checked in flat_stanley_text.txt (Ch. 1: "Then Stanley and I will go see Dr. Dan")."""
import io, json, os
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

L12 = {
 "refresh": 1, "mic": 1, "wsprog": 1, "writingFocus": "seed ideas",
 "since": {
  "reveal": {"1.1": "After they lift the board, Mrs. Lambchop says they will all have breakfast. Then she will take Stanley to see Dr. Dan."},
  "seed": "Today you’ll zoom in on it, like a camera."
 },
 "studio": {
  "boxes": ["journal-wp"], "label": "Your zoom-in sentence",
  "glasses": ["capital", "endmark", "i"], "stronger": True,
  "addWords": {"big": [["enormous", "an enormous bulletin board"]]}
 },
 "demo": {
  "inAct": "Writer", "title": "Watch Opti zoom in on Clara’s sentence", "who": "Clara’s writing",
  "intro": "Clara’s first try is true, but it’s blurry. Tap Play to watch her zoom in, or Next to go one step at a time.",
  "doc": "I found a bird.",
  "moves": [
   {"act": "highlight", "find": "I found a bird.", "say": "Here’s Clara’s first try. I found a bird. It’s true, but I can’t picture it yet. Where was she? What did she see?"},
   {"act": "replace", "find": "I found a bird.", "text": "I pushed open the screen door and almost stepped on something.", "say": "So Clara starts right in the action. What was she doing the second it happened? Pushing open the screen door."},
   {"act": "type", "find": "something.", "text": " A tiny brown bird was sitting right on the welcome mat, looking up at me.", "say": "Now she zooms in, like a camera. A tiny brown bird. On the welcome mat. Looking up at her."},
   {"act": "glasses", "find": "tiny brown bird", "q": "Can you picture it?", "say": "Tiny, brown, the welcome mat. Those details put you right there on the porch with Clara."}
  ],
  "end": "Your turn. Write one sentence about the very first thing that happened in your small moment. Start right in the action."
 },
 "helper": {"idle": "Scroll to any activity, then tap me. I’ll give you a hint about that part.", "spots": [
  {"find": "Since last time", "say": "This card remembers your last lesson on this computer. Tap to see if your guess was right!"},
  {"find": "Writer", "say": "Close your eyes and picture the very first second of your small moment. Where were you? What did you see? Write that.",
   "ask": [{"q": "What does zoom in mean?", "a": "It means to show one small part up close, like a camera, so a reader can see it."},
           {"q": "Can I talk instead of type?", "a": "Yes! Tap Say it, then fix it, and say your sentence. Then read it and fix anything that’s not right."}]}
 ]}
}
FLU = {
 "refresh": 1, "mic": 1, "howto": True,
 "record": {"after": "The 4 Steps", "title": "Record your reading",
            "todo": "Tap Record. Read the passage out loud. Tap Stop when you finish. Then play it back. Record again later this week and hear how you’ve grown."}
}
if __name__ == '__main__':
    for name, d in (('lesson-1-2.json', L12), ('lesson-1-fluency.json', FLU)):
        io.open(os.path.join(REPO, 'data', name), 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
        print('wrote', name)
