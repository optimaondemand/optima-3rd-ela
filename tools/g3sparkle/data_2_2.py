#!/usr/bin/env python3
"""Lesson 2.2 DATA (Refresh 1): Chapter 1 reread, character details. Book details checked in
Planning docs/flat_stanley_text.txt, Chapter 1 only (lines 45-81). Scripts follow the five writing rules; examples
are never answers on the page or in Mail Stanley."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W2 = day1(2)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "plan",
 "carryLids": ["2.1"],
 "connector": "Last time, you found the characters, the setting and the problem in Chapter 1. Today you’ll read it again and look closely at what the characters say and do.",
 "transcripts": {"welcome": "Welcome back! Last time, you found the characters, the setting and the problem in Chapter 1. Today you’ll read it one more time, and you’ll listen to the characters. What people say and do tells you what they’re like. Here’s something to look for: what does Mr. Lambchop say when Arthur yells hey?"},
 "glossary": W2["glossary"], "sayWords": W2["sayWords"], "notes": W2["notes"],
 "dol": {
  "a": {"raw": "thank you said stanley to the nurse",
        "fixed": "<strong>“T</strong>hank you<strong>,”</strong> said <strong>S</strong>tanley to the nurse<strong>.</strong>",
        "why": "His words go inside quotation marks, with a comma inside the closing mark. Thank starts with a capital, and so does the name Stanley."},
  "b": {"raw": "you are welcome said mrs lambchop",
        "fixed": "<strong>“Y</strong>ou are welcome<strong>,”</strong> said <strong>M</strong>rs<strong>.</strong> <strong>L</strong>ambchop<strong>.</strong>",
        "why": "Her words go inside quotation marks, with a comma inside the closing mark. Mrs. needs a period, and Lambchop is a name."}},
 "flags": {"journal-q2": {"quote": False, "count": 1}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Mr. Lambchop would say if Arthur yelled hey again.", "journal-q3": "… and tell which brother you’re more like, and why."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Mr. Lambchop reminds Arthur to use careful words.", "ok": True, "why": "He teaches his son good manners in a calm way."},
   {"t": "Mrs. Lambchop says, “Let’s all have breakfast.” Then she takes Stanley to the doctor.", "ok": True, "why": "She stays calm, takes care of her family and gets Stanley help."},
   {"t": "Mr. Lambchop calls it the “darndest thing” he’s ever seen.", "ok": False, "why": "Darndest isn’t very careful speech. Even Mr. Lambchop slips when he’s surprised!"}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 2, Stanley gets used to being flat. What do you think being flat will be like?",
  "opts": ["Fun, and even helpful", "Scary, so he stays in bed", "Boring, because nothing changes"]},
 "wordgame": dict(W2["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>refold</b>?", "opts": ["ref", "fold"], "a": 1, "why": "re + fold. Refold means fold again.", "miss": {"0": "Ref is not the base word. Cover the re at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>recheck</b> mean?", "opts": ["check again", "check first"], "a": 0, "why": "re + check. Re means again.", "miss": {"1": "Re doesn’t mean first. Think of redo: do it again."}},
   {"title": "Pick the word", "q": "Which word means <b>lock again</b>?", "opts": ["unlock", "relock"], "a": 1, "why": "re + lock. Re means again.", "miss": {"0": "Un means not. Which prefix means again?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>place</b>?", "opts": ["replace", "palace"], "a": 0, "why": "re + place. Replace means place again, or put back.", "miss": {"1": "Palace has some of the same letters, but place isn’t hiding inside it."}},
   {"title": "Short or long?", "q": "Which word has a long a that says its name?", "opts": ["fat", "fate"], "a": 1, "why": "Fate has a silent e, so the a says its name.", "miss": {"0": "In fat, the t closes in the a, so it’s short. Which word ends with a silent e?"}},
   {"title": "CVC or CVCe?", "q": "Which word is CVCe?", "opts": ["slime", "slim"], "a": 0, "why": "Slime ends with a silent e, so the i says its name.", "miss": {"1": "Slim ends with m. The m closes in the i, so it’s short. That’s CVC."}},
   {"title": "Open syllable", "q": "Which word ends with the vowel, so the vowel says its name?", "opts": ["hi", "him"], "a": 0, "why": "Hi ends with i, so the i says its name. That’s an open syllable.", "miss": {"1": "Him ends with m. The m closes in the i, so it’s short."}},
   {"title": "What did the e do?", "q": "<b>hug</b> becomes <b>huge</b>. What did the silent e do?", "opts": ["It made the u say its name.", "It made no change."], "a": 0, "why": "Hug has a short u. Add a silent e, and huge says its name: you.", "miss": {"1": "Say hug, then huge. Listen to the u. Did it change?"}}])),
 "miss": {"match": VOCAB_MISS_W2A,
  "morph": {"reopen": "Cover the re at the front of reopen. What real word is left?", "reheat": "Cover the re at the front of reheat. What real word is left?",
            "recount": "Cover the re at the front of recount. What real word is left?", "reuse": "Cover the re at the front of reuse. What real word is left?"},
  "spot": {"gspot1": "That word doesn’t show what happened. Ask: what did the board do?",
           "gspot2": "That word doesn’t show what happened. Ask: what did the nurse do?",
           "gspot3": "That word doesn’t show what happened. Ask: what did Arthur do?",
           "gspot4": "That word doesn’t show what happened. Ask: what did Mrs. Lambchop do?",
           "lip": "Lip has a short i, closed in by the p. Look for a silent e at the end of a word.",
           "sun": "Sun has a short u, closed in by the n. Look for a silent e at the end of a word.",
           "mop": "Mop has a short o, closed in by the p. Look for a silent e at the end of a word.",
           "fog": "Fog has a short o, closed in by the g. Which word ends with a silent e?",
           "tub": "Tub has a short u, closed in by the b. Which word ends with a silent e?",
           "wet": "Wet has a short e, closed in by the t. Which word ends with a silent e?",
           "sad": "Sad has a short a, closed in by the d. Look for the word with a silent e.",
           "rug": "Rug has a short u, closed in by the g. Look for the word with a silent e.",
           "hid": "Hid has a short i, closed in by the d. Look for the word with a silent e.",
           "lock": "Lock has a short o, closed in by the ck. Which word ends with a silent e?",
           "gum": "Gum has a short u, closed in by the m. Which word ends with a silent e?",
           "pen": "Pen has a short e, closed in by the n. Which word ends with a silent e?"}},
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "The baby giggled. Which word is the verb?", "opts": [
   {"t": "giggled", "ok": True, "why": "Yes! Giggled shows what the baby did."},
   {"t": "baby", "ok": False, "why": "Baby names a person. That makes it a noun. Which word shows what the baby did?"}]},
  {"id": "ww", "kind": "pick", "q": "Clara’s events, mixed up",
   "choices": ["First", "Next", "Then", "Finally"],
   "items": [
    {"t": "___, Mom and I put the bird in a shoebox.", "a": [1, 2], "why": "Next or Then both work here. This happens in the middle.",
     "miss": {"0": "First is for the very first thing. Clara had to find the bird before she could put it in a box.", "3": "Finally is for the very last thing. They still have to drive to the wildlife center."}},
    {"t": "___, I pushed open the screen door.", "a": 0, "why": "First. This is the very first thing Clara does.",
     "miss": {"1": "Next means something already happened. Opening the door is the very first thing.", "2": "Then means something already happened. Opening the door is the very first thing.", "3": "Finally is for the very last thing. This is how Clara’s story starts."}},
    {"t": "___, we drove the bird to the wildlife center.", "a": 3, "why": "Finally. This is the last thing that happens.",
     "miss": {"0": "First is for the very first thing. This is how Clara’s story ends.", "1": "Next means more is coming. After this, the story is over.", "2": "Then means more is coming. After this, the story is over."}},
    {"t": "___, I saw a tiny bird shaking on the mat.", "a": [1, 2], "why": "Next or Then both work. Clara opened the door, and then she saw the bird.",
     "miss": {"0": "Clara opened the screen door before she saw the bird. So this isn’t the first thing.", "3": "Finally is for the very last thing. Clara still has to help the bird."}}],
   "done": "Clara’s events are in order: First, Next, Then, Finally."}],
 "demo": {"title": "Clara adds time-order words", "doc": "I push open the screen door.\nI see a tiny bird shaking on the mat.\nMom and I put it in a shoebox.\nWe drive to the wildlife center.", "moves": [
   {"who": "opti", "act": "none", "say": "Clara, your map has your events. How will your reader know what order they go in?"},
   {"who": "clara", "act": "replace", "find": "I push open", "text": "First, I push open", "say": "I’ll put First in front of the very first thing. First, I push open the screen door."},
   {"who": "clara", "act": "replace", "find": "I see a tiny", "text": "Next, I see a tiny", "say": "Then the next thing that happened. Next, I see a tiny bird shaking on the mat."},
   {"who": "clara", "act": "replace", "find": "Mom and I put", "text": "Then Mom and I put", "say": "Then Mom and I put it in a shoebox."},
   {"who": "clara", "act": "replace", "find": "We drive", "text": "Finally, we drive", "say": "And the last one gets Finally. Finally, we drive to the wildlife center."},
   {"who": "opti", "act": "highlight", "find": "Finally,", "say": "Those four words are called time-order words. They work like signs on a road. First tells your reader where to start, and Finally tells them the story is ending."}],
  "end": "Now it’s your turn. Write your events in order, one on each line. Start the lines with First, Next, Then and Finally.",
  "ask": {"who": "clara", "q": "Which time-order word is your favorite?", "opts": [
   {"t": "First", "reply": "Me too! It tells my reader, this is where it all starts."},
   {"t": "Next or Then", "reply": "Those are good helpers in the middle. You can use both."},
   {"t": "Finally", "reply": "Finally sounds so grown-up. It tells my reader the end is coming."},
   {"t": "I’m not sure yet", "reply": "That’s okay. Try all four in your writing, and see how they sound."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My events in order", "glasses": [], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My events in order", "min": 30, "items": [
   "My events are in the order they happened.", "Each line starts with a time-order word.", "I used Finally for the last event."],
  "next": "Next time, you’ll find the heart of your story: the most important part."},
 "helper": {"idle": W2["helper"]["idle"], "spots": [s for s in W2["helper"]["spots"] if s.get("find") in ("Morphology", "Mail Stanley", "My Word Study Week", "Manners Watch")] + [
   {"find": "What Good Readers", "say": "Pick one character. What did they say? What did they do? Those are your clues about what they’re like."},
   {"find": "Daily Oral", "say": "Look at the correct sentence. The comma goes inside the closing quotation mark, right before said."},
   {"find": "Poetry", "say": "Read it once to know the words. Then read it again, like you’re telling a friend something funny."},
   {"find": "Vocabulary", "say": "Say the word in a sentence from the story. Then ask yourself what it means there."},
   {"find": "Grammar", "say": "Ask: what did they do? The word that answers is the verb.",
    "ask": [{"q": "Can a sentence have two nouns?", "a": "Yes. The nurse measured Stanley has two nouns: nurse and Stanley."}]},
   {"find": "Spelling", "say": "Say each word slowly. Then look at the end. The word with a silent e has the vowel that says its name."},
   {"find": "Read:", "say": "Read the Pause and Think question first. Then listen for what each character says."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about what you could do if you were flat."},
   {"find": "Chapter Thinking", "say": "Start your answer with words from the question. For example: Mr. Lambchop says… This shows that he…"},
   {"find": "Writer", "say": "Look at your map from last time. Put First in front of the beginning and Finally in front of the end.",
    "ask": [{"q": "Do I have to use all four words?", "a": "Use First for the start and Finally for the end. Next and Then go in the middle, as many times as you need."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Good readers learn about characters from what they say and what they do. The author doesn’t always tell you. For example, if a girl shares her lunch with a new kid, the author doesn’t need to say she’s kind. You can tell from what she does. Pick one of the two lenses below. Then write about one character in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, Arthur is talking, so his exact words go inside quotation marks. His words end with a comma, not a period, because the sentence keeps going: said Arthur. And the comma goes inside the closing mark. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the prefix re means again. For example, take re off rewrap, and wrap is left. Rewrap means wrap again. Today you’ll match each word to the base word hiding after re.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll match our four words to their meanings: cheerfully, politeness, measurements and altered. If you get stuck, think about who said it in the story. For example, the nurse took Stanley’s measurements. So ask yourself, what did the nurse find out?", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Remember, a verb shows what happened. Today you’ll find the verb in each sentence. Here’s a trick: ask, what did they do? For example: The puppy barked at the mail. What did the puppy do? It barked. So barked is the verb.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. Remember, a silent e at the end makes the vowel say its name. For example, in time, the e is silent, and the i says its name: eye. Today you’re a sound detective. Say all four words in a row, and find the one where the vowel says its name.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll reread Chapter 1, and you’ll listen to the characters. Read the Pause and Think question first. It’s the part where Mr. Lambchop tells Arthur what hay is for. Stop there and say your answer out loud. Then keep reading, and notice what each person says and does.",
      "Read the question first. Then reread Chapter 1 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what Mrs. Lambchop says or does. Then answer the two questions in full sentences. Use the word but to show a difference. For example: My cat sleeps all day, but my dog runs around the yard. That’s how you can tell two characters apart.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you made a story map. Today you’ll put your events in order, and you’ll use time-order words. Time-order words tell your reader what happened when. They’re words like first, next, then and finally. For example: First, I mixed the batter. Then I poured it in the pan. Finally, we ate the cake. Without those words, your reader might get lost. Watch how Clara adds them.",
      "Tap Opti: today’s goal and listen. Then find Plan on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 2, 2, sorted(glob.glob(PR + 'lesson-2-[1-4]-*.html')))
    write('lesson-2-2.json', D)
