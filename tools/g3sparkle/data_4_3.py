#!/usr/bin/env python3
"""Lesson 4.3 DATA (Refresh 1): Flat Stanley and museums. Book details checked in Planning docs/flat_stanley_text.txt,
Chapter 4 (lines 244-384). Scripts follow the five writing rules; examples are never answers on the page or in
Mail Stanley."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W4 = day1(4)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "revise",
 "carryLids": ["3.1", "3.2", "3.3", "3.4", "4.1", "4.2"],
 "connector": "Last time, you read about maps, and you added what someone said to your story. Today you’ll read about real museums, and you’ll swap tired words for strong ones.",
 "transcripts": {"welcome": "Welcome back! Remember the Famous Museum of Art, where Stanley caught the sneak thieves? Today you’ll read about real museums. Here’s something to think about: what does a real museum have that the Famous Museum didn’t?"},
 "glossary": W4["glossary"] + [{"w": "museum", "m": "a building where special things are kept for people to see"},
                               {"w": "gallery", "m": "a room in a museum where art hangs"},
                               {"w": "simile", "m": "a comparison that uses like or as, such as fast as a rocket"}],
 "sayWords": W4["sayWords"], "notes": W4["notes"],
 "dol": {
  "a": {"raw": "max and luther tried to steal a painting",
        "fixed": "<strong>M</strong>ax and <strong>L</strong>uther tried to steal a painting<strong>.</strong>",
        "why": "Max and Luther are names, so they get capitals. Painting could be any painting, so it stays small. The sentence ends with a period."},
  "b": {"raw": "stanley caught the thieves in the main hall",
        "fixed": "<strong>S</strong>tanley caught the thieves in the main hall<strong>.</strong>",
        "why": "Stanley is a name, so it gets a capital. Main hall isn’t a name, so it stays small."}},
 "hints": {
  "fill1": {"h1": "What do you do to an oven before you bake?", "why": "preheat: heat it before."},
  "fill2": {"h1": "Which word means look at before?", "why": "preview: see it before everyone else."},
  "fill3": {"h1": "Which word means pay before?", "why": "prepay: pay before you get your lunch."},
  "fill4": {"h1": "Which word means school before kindergarten?", "why": "preschool: school for little kids, before kindergarten."},
  "vfill1": {"h1": "Which word means mail that flies?", "why": "airmail: it flew on an airplane."},
  "vfill2": {"h1": "Which word is about getting your money back if something gets lost?", "why": "insurance pays you back."},
  "vfill3": {"h1": "Which word means costing a lot of money?", "why": "expensive: it costs a lot."},
  "vfill4": {"h1": "Which word is a card with a picture on the front?", "why": "postcard: a picture card you mail."},
  "gfill1": {"h1": "Count the first word, then count the names.", "why": "Stanley is the first word, and it’s a name too. That’s 1 word."},
  "gfill2": {"h1": "Count the first word, then count the names.", "why": "My (first word) and Ohio (a state). That’s 2."},
  "gfill3": {"h1": "Count the first word, then count the names.", "why": "Only The, the first word. Boy and letter aren’t names. That’s 1."},
  "gfill4": {"h1": "Count the first word, then look for a city and a month.", "why": "We, Chicago and June. That’s 3."},
  "sfill1": {"h1": "The long a is in the middle of the word.", "why": "wait: ai goes in the middle."},
  "sfill2": {"h1": "The long a is at the very end of the word.", "why": "say: ay goes at the end."},
  "sfill3": {"h1": "The long o is in the middle of the word.", "why": "float: oa goes in the middle."},
  "sfill4": {"h1": "The long o is at the very end of the word.", "why": "know: ow goes at the end."}},
 "flags": {"journal-q2": {"quote": False, "count": 1}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what the Famous Museum’s most expensive painting showed.", "journal-q3": "… and tell which museum you’d rather visit, and why."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "A visitor reads the sign that says Please don’t touch, and keeps her hands to herself.", "ok": True, "why": "Following a museum’s rules protects the art for everyone."},
   {"t": "Stanley puts on the shepherdess dress, even though he wanted his cowboy suit.", "ok": True, "why": "He was a good sport about it. He didn’t whine."},
   {"t": "A visitor uses a big camera flash right in front of an old painting.", "ok": False, "why": "Bright flashes can hurt old paintings, so museums ask you not to."}]},
 "since": {"reveal": {"4.2": "Guards and cameras! Real museums also use alarms. The Famous Museum’s guards couldn’t stay awake all night, so Mr. Dart needed Stanley’s plan."}},
 "wordgame": dict(W4["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>preset</b>?", "opts": ["set", "pres"], "a": 0, "why": "pre + set. Preset means set before.", "miss": {"1": "Pres isn’t a word. Cover the pre at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>prebake</b> mean?", "opts": ["bake again", "bake before"], "a": 1, "why": "pre + bake. Pre means before.", "miss": {"0": "Re means again. Pre means before."}},
   {"title": "Pick the word", "q": "Which word means <b>before the flight</b>?", "opts": ["preflight", "reflight"], "a": 0, "why": "pre + flight. Pre means before.", "miss": {"1": "Re means again. Which prefix means before?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>sort</b>?", "opts": ["sorted", "presort"], "a": 1, "why": "pre + sort. Presort means sort before.", "miss": {"0": "Sorted has sort in it, but no prefix at the front. Which one starts with pre?"}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["tail", "tayl"], "a": 0, "why": "The long a is in the middle, so it uses ai.", "miss": {"1": "Ay goes at the end of a word. This long a is in the middle."}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["strai", "stray"], "a": 1, "why": "The long a is at the very end, so it uses ay.", "miss": {"0": "Ai goes in the middle of a word. This long a is at the end."}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["cowch", "coach"], "a": 1, "why": "The long o is in the middle, so it uses oa.", "miss": {"0": "Ow goes at the end of a word. This long o is in the middle."}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["mow", "moa"], "a": 0, "why": "The long o is at the very end, so it uses ow.", "miss": {"1": "Oa goes in the middle of a word. This long o is at the end."}}])),
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "my birthday is in may. How many words need a capital?", "opts": [
   {"t": "2: My and May", "ok": True, "why": "Yes! My starts the sentence, and May is the name of a month."},
   {"t": "1: My", "ok": False, "why": "My starts the sentence, so it needs one. But May is the name of a month. Names get capitals too."},
   {"t": "3: My, Birthday and May", "ok": False, "why": "Birthday isn’t a name. Everyone has a birthday. Which words are the first word or a name?"}]},
  {"id": "ww", "q": "Clara wrote: I went to the door. Which word is stronger than went?", "opts": [
   {"t": "dashed", "ok": True, "why": "Yes! Dashed tells you she moved fast. You can picture her running."},
   {"t": "moved", "ok": False, "why": "Moved is just as tired as went. It doesn’t tell you how she moved. Which word shows it?"},
   {"t": "got", "ok": False, "why": "I got to the door tells you even less. Which word shows how she moved?"}]}],
 "demo": {"title": "Clara swaps her words", "doc": "I went back out and looked at the bird. It was really small.", "moves": [
   {"who": "clara", "act": "none", "say": "Opti, I read this part out loud, and it sounds kind of flat. Like, flat as Stanley."},
   {"who": "opti", "act": "highlight", "find": "went", "say": "Let’s look for tired words. Went is tired. It doesn’t tell me how you moved."},
   {"who": "clara", "act": "replace", "find": "went", "text": "tiptoed", "say": "I didn’t want to scare the bird, so I tiptoed. I tiptoed back out."},
   {"who": "opti", "act": "highlight", "find": "looked at", "say": "Good. What about looked at?"},
   {"who": "clara", "act": "replace", "find": "looked at", "text": "peeked at", "say": "I peeked at the bird, because I was being quiet."},
   {"who": "clara", "act": "replace", "find": "really small", "text": "so tiny it fit in my hand", "say": "And really small is tired too. It was so tiny it fit in my hand."},
   {"who": "opti", "act": "highlight", "find": "tiptoed", "say": "Now I can see you being quiet and careful. A strong word shows how something happened, so your reader doesn’t have to guess."}],
  "end": "Now it’s your turn. Type one or two sentences from your story. Find two tired words and swap them for strong ones.",
  "ask": {"who": "clara", "q": "Which tired word will you look for first?", "opts": [
   {"t": "went", "reply": "Good one. Did you run, skip, stomp or tiptoe?"},
   {"t": "said", "reply": "Nice. Did they shout, whisper or giggle?"},
   {"t": "good or nice", "reply": "Those are so tired! Try a word like cozy, delicious or amazing."},
   {"t": "I’m not sure yet", "reply": "Tap the Stronger words button. It shows you tired words and strong ones."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My sentences with stronger words", "glasses": W4["studio"]["glasses"], "stronger": True},
 "wwcheck": {"box": "journal-writing", "title": "My sentences with stronger words", "min": 10, "items": [
   "I found two tired words.", "I swapped them for strong words.", "I read my sentences out loud, and they still make sense."],
  "next": "Next time, you’ll read your whole story out loud and fix what sounds wrong."},
 "helper": {"idle": W4["helper"]["idle"], "spots": [s for s in W4["helper"]["spots"] if s.get("find") in ("Mail Stanley", "My Word Study Week", "Manners Watch", "Story and Article", "What Good Readers")] + [
   {"find": "Daily Oral", "say": "Find the names. Each name gets a capital letter."},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Read the sentence and try each word in the blank. Which one makes sense?"},
   {"find": "Vocabulary", "say": "Read the whole sentence first. Then try each word in the blank."},
   {"find": "Grammar", "say": "Count the first word. Then count every name: people, places and months."},
   {"find": "Spelling", "say": "Say the word slowly. Is the long sound in the middle or at the end?",
    "ask": [{"q": "How do I know which one?", "a": "Middle: ai or oa. End: ay or ow. For example, rain has ai, and day has ay."}]},
   {"find": "Read:", "say": "Read the Pause and Think question first. Look for how museums keep art safe."},
   {"find": "Writer", "say": "Find a tired word, like went or said. Ask: how did it really happen?",
    "ask": [{"q": "What’s a tired word?", "a": "A word that doesn’t tell much, like went, said, good or nice."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today the true text is about museums. Remember the Famous Museum of Art in Chapter 4? Compare it with real museums. For example, real museums have guards, just like the Famous Museum did. But in real life, a boy doesn’t hide in a picture frame. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Look for the names. In the correct one, the Famous Museum of Art is the name of one museum, so its big words get capitals. Small words, like of, stay small. For example, the Statue of Liberty. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the prefix pre means before. Today you’ll put the right pre word in each sentence. Here’s a trick: read the whole sentence first, then try each word. For example, We prewashed the muddy shirt. We washed it before.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll use our four mail words in sentences: airmail, insurance, expensive and postcard. Read the whole sentence, then pick the word that fits. For example, if a sentence talks about a picture on the front, think postcard.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Remember, two kinds of words get capitals: the first word in a sentence, and every name. Today you’ll count them. For example, in, Today Sam went to Utah, Today is the first word, Sam is a name and Utah is a name. That’s three.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. Remember, ai and oa go in the middle of a word, and ay and ow go at the end. Today you’ll type the missing team. For example, in roast, the long o is in the middle, so it’s o a. Read each clue, say the word, then type.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read a true article about museums. Read the Pause and Think question first. It’s the part about guards and cameras. Stop there and say your answer out loud. Then read to the end, and look at the author’s light bulb words below it.",
      "Read the question first. Then read the article."),
  mod("chq", "Story and Article", "Now show what you understood. First, say out loud two ways real museums keep art safe. Then answer the two questions in full sentences. To compare, tell what’s the same, then what’s different. For example: Both my cat and dog have fur, but only my dog barks.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll swap tired words for strong ones. A tired word, like went or said, doesn’t tell your reader much. A strong word shows how it happened. For example, instead of, The dog went across the yard, try, The dog zoomed across the yard. Now you can see how fast it was. Watch Clara swap her words.",
      "Tap Opti: today’s goal and listen. Then find Revise on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 4, 3, sorted(glob.glob(PR + 'lesson-4-[1-4]-*.html')))
    write('lesson-4-3.json', D)
