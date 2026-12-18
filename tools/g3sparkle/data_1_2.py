#!/usr/bin/env python3
"""Lesson 1.2 DATA (Refresh 1). Book details checked in Planning docs/flat_stanley_text.txt, Chapter 1 only
(lines 45-78). Scripts follow the five writing rules; examples are never answers on the page or in Mail Stanley."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W1 = day1(1)
G = "Tap Opti: today’s goal and listen."
D = {
 "refresh": 1, "mic": 1, "wsprog": 1, "writingFocus": "seed ideas",
 "connector": "Last time, the bulletin board fell on Stanley in the night, and he woke up flat. Today you’ll read all of Chapter 1 and find out what the Lambchops do about it.",
 "transcripts": {"welcome": "Welcome back! Last time, the bulletin board fell on Stanley, and he woke up flat. Today you’ll read the rest of Chapter 1 and find out what the Lambchops do about it. Here’s something to think about while you read: if you woke up flat, what would you want to do first?"},
 "glossary": W1["glossary"], "sayWords": W1["sayWords"], "notes": W1["notes"],
 "dol": {
  "a": {"raw": "oh no said mrs lambchop",
        "fixed": "<strong>“O</strong>h no<strong>!”</strong> said <strong>M</strong>rs<strong>.</strong> <strong>L</strong>ambchop<strong>.</strong>",
        "why": "The words she says go inside quotation marks, and the exclamation point goes inside too. Mrs. needs a period. Names start with capitals."},
  "b": {"raw": "hooray yelled arthur",
        "fixed": "<strong>“H</strong>ooray<strong>!”</strong> yelled <strong>A</strong>rthur<strong>.</strong>",
        "why": "The word Arthur yells goes inside quotation marks, with the exclamation point inside. Arthur is a name, so it gets a capital."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and tell how the family found out.", "journal-q3": "… and tell what Stanley says to Dr. Dan."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Dr. Dan asks Stanley, “How do you feel? Does it hurt very much?”", "ok": True, "why": "He asks kindly and cares how Stanley feels."},
   {"t": "Stanley answers Dr. Dan and tells him how he feels.", "ok": True, "why": "He answers the doctor’s question clearly and politely."},
   {"t": "Mr. Lambchop says, “Darndest thing I’ve ever seen.”", "ok": False, "why": "The Lambchops like careful speech, but darndest isn’t very careful! Even Mr. Lambchop slips."}]},
 "since": {"reveal": {"1.1": "After they lift the board, Mrs. Lambchop says they will all have breakfast. Then she will take Stanley to see Dr. Dan."}},
 "wordgame": dict(W1["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>kicked</b>?", "opts": ["kick", "ked"], "a": 0, "why": "kick + ed. Kick means something all by itself.", "miss": {"1": "ked is not a word. Take off the ending."}},
   {"title": "Find the base word", "q": "What is the base word in <b>untie</b>?", "opts": ["un", "tie"], "a": 1, "why": "un + tie. Tie is the base word.", "miss": {"0": "un is a part added to the front. Which part is a whole word?"}},
   {"title": "Find the base word", "q": "What is the base word in <b>reread</b>?", "opts": ["read", "rere"], "a": 0, "why": "re + read. Read means something all by itself.", "miss": {"1": "rere is not a word. Cover the re at the front."}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>fold</b>?", "opts": ["unfold", "fond"], "a": 0, "why": "un + fold. Fold is hiding inside.", "miss": {"1": "Fond starts the same way, but it is a different word."}},
   {"title": "Closed or not?", "q": "Which word has a short vowel closed in by a consonant?", "opts": ["pin", "pine"], "a": 0, "why": "In pin, the n closes in the i, so it says its short sound.", "miss": {"1": "Pine has a silent e, so the i says its name. Try the other one."}},
   {"title": "Closed or not?", "q": "Which word is a closed syllable?", "opts": ["tube", "tub"], "a": 1, "why": "Tub ends with the consonant b, and the u is short.", "miss": {"0": "Tube has a silent e, so the u says its name."}},
   {"title": "Closed or not?", "q": "Which word does <b>not</b> have a closed syllable?", "opts": ["hide", "hid"], "a": 0, "why": "Hide has a silent e, so the i says its name. It is not closed.", "miss": {"1": "Hid ends with d, and the i is short. It is closed."}},
   {"title": "Put it together", "q": "In <b>wished</b>, what is the base word, and is it closed?", "opts": ["wish, and it is closed", "wishe, and it is not closed"], "a": 0, "why": "wish + ed. The sh closes in the i, so it is short.", "miss": {"1": "Wishe is not a word. Take off the ending first."}}])),
 "miss": {"match": VOCAB_MISS_W1,
  "morph": {"playing": "Cover the ing at the end of playing. What real word is left?", "unhappy": "Cover the un at the front of unhappy. What real word is left?",
            "jumping": "Cover the ing at the end of jumping. What real word is left?", "redo": "Cover the re at the front of redo. What word is left?"},
  "spot": {"Stanley was half an inch thick.": "That one has who (Stanley) and what happened (was half an inch thick). It’s whole. Tap the other one.",
           "The doctor examined Stanley.": "That one has who (the doctor) and what happened (examined Stanley). It’s whole. Tap the other one.",
           "Stanley flew like a kite.": "That one has who (Stanley) and what happened (flew like a kite). It’s whole. Tap the other one.",
           "Arthur laughed at the flat boy.": "That one has who (Arthur) and what happened (laughed). It’s whole. Tap the other one.",
           "bed": "Bed has a short e, like egg. Listen for the short a in flat.", "hop": "Hop has a short o, like octopus. Listen for the short a in flat.",
           "jump": "Jump has a short u, like up. Listen for the short a in flat.",
           "desk": "Desk has a short e, like egg. Listen for the short i in slid.", "stamp": "Stamp has a short a, like apple. Listen for the short i in slid.",
           "shut": "Shut has a short u, like up. Listen for the short i in slid.",
           "help": "Help has a short e, like egg. Listen for the short o in plop.", "stump": "Stump has a short u, like up. Listen for the short o in plop.",
           "trip": "Trip has a short i, like itch. Listen for the short o in plop.",
           "lost": "Lost has a short o, like octopus. Listen for the short u in bump.", "shelf": "Shelf has a short e, like egg. Listen for the short u in bump.",
           "hint": "Hint has a short i, like itch. Listen for the short u in bump."}},
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "Which one is a whole sentence?", "opts": [
   {"t": "Stanley felt tickly.", "ok": True, "why": "Yes! It tells who (Stanley) and what happened (felt tickly)."},
   {"t": "Under the big board.", "ok": False, "why": "It tells where, but not who or what happened. We’re left waiting."}]},
  {"id": "ww", "kind": "order", "q": "What happened first in Clara’s story? Tap the parts in order.",
   "items": ["I opened the screen door and almost stepped on something.", "I saw a tiny brown bird on the welcome mat. It was shaking.", "I ran inside to get my mom."],
   "shuffle": [1, 2, 0], "miss": "Not that one yet. What did Clara do before that?", "done": "That’s Clara’s story in order: first, next, last."}],
 "demo": {"title": "Clara tells her story", "doc": "The morning I found a baby bird", "moves": [
   {"who": "opti", "act": "none", "say": "Clara, before you write, can you tell us your story out loud?"},
   {"who": "clara", "act": "type", "text": "\nFirst: I opened the screen door and almost stepped on something.", "say": "Okay! First, I opened the screen door and almost stepped on something."},
   {"who": "clara", "act": "type", "text": "\nNext: a tiny brown bird was on the welcome mat. It was shaking.", "say": "Next, I looked down. A tiny brown bird was sitting on the welcome mat, and it was shaking."},
   {"who": "clara", "act": "type", "text": "\nLast: I ran inside to get my mom.", "say": "Last, I ran inside to get my mom."},
   {"who": "opti", "act": "highlight", "find": "First", "say": "Did you hear that? Clara told her story in three parts: first, next and last. Telling it out loud first helps you find the order before you write."}],
  "end": "Now it’s your turn. Tell your moment out loud in three parts. Then write one sentence about what happened first.",
  "ask": {"who": "clara", "q": "When you tell your story, what will you say first?", "opts": [
   {"t": "Where I was", "reply": "Good idea! Then your reader can picture where you were."},
   {"t": "What I saw first", "reply": "Nice. That’s how I started mine. I saw the bird!"},
   {"t": "What I heard first", "reply": "Ooh, a sound is a great way to start."},
   {"t": "I’m not sure yet", "reply": "That’s okay. Close your eyes and picture the start. What’s the first thing you see?"}]}},
 "record": {"host": ".g3-record-host", "title": "Tell your story", "sub": "Hear yourself tell it. Your recording stays on this computer.",
            "todo": "Tap Record. Tell your moment in three parts: first, next, last. Tap Stop. Then tap Play to hear yourself."},
 "studio": {"boxes": ["journal-writing"], "label": "What happened first", "glasses": [], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "What happened first", "min": 8, "items": [
   "I told my story out loud in three parts.", "I wrote one sentence about what happened first.", "My sentence starts with I."],
  "next": "Next time, you’ll add details you saw, heard and felt."},
 "helper": {"idle": W1["helper"]["idle"], "spots": [s for s in W1["helper"]["spots"] if s.get("find") in ("Daily Oral", "Morphology", "Grammar", "Spelling")] + [
   {"find": "What Good Readers", "say": "Read the chapter title. Then finish this question: I wonder why…"},
   {"find": "Vocabulary", "say": "Say the word in a sentence from the story. Then ask yourself what it means there."},
   {"find": "Read:", "say": "Read the Pause and Think question before you start, so you know where to stop."},
   {"find": "Chapter Thinking", "say": "Start your answer with words from the question. For example: The problem in Chapter 1 is…"},
   {"find": "Writer", "say": "Close your eyes and picture your moment. What happened first? Say it out loud, then type it."}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Good readers ask questions before they read. Then they read to find the answers. For example, the title of Chapter 1 is The Big Bulletin Board. I wonder, what happens with that board? That’s a question I can read to answer. Pick one of the two lenses below. Then write your own question in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept", ":scope > .socratic-box"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, Arthur is shouting, so his exact words go inside quotation marks. The exclamation point goes inside the closing mark, because it belongs to his words. And He ran is a whole sentence: who, and what happened. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, a base word makes sense all by itself. For example, take the ing off singing, and sing is left. Sing is the base word. Today you’ll match each long word to the base word hiding inside it.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll match our four words to their meanings: bulletin, examined, enormous and marvel. If you get stuck, say the word in a sentence from the story. For example, say: Dr. Dan examined Stanley. Then ask yourself, what did Dr. Dan do?", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Remember, a whole sentence tells who or what, and what happened. Today you’ll find word groups that are missing a part. For example: Under the table. That tells where, but not who or what happened. So it isn’t a whole sentence yet.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. Remember, in a closed syllable, a consonant closes the vowel in, so the vowel sounds short. For example, in cat, the t closes in the a. Today you’re a sound detective. Say all four words in a row, and listen for the vowel sound that matches.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read all of Chapter 1. Read the Pause and Think question first, so you know where to stop. It’s the part where Dr. Dan says he’ll keep an eye on Stanley. Stop there and say your answer out loud. Then keep reading to the end of the chapter, where the nurse measures Stanley.",
      "Read the question first. Then read all of Chapter 1 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud where Chapter 1 happens. Name two places. Then answer the two questions in full sentences. A full sentence with a detail sounds like this: Stanley’s mom took him to see a doctor. That’s a detail from the book. Use details like that in your answers.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you picked one small moment. Today you’ll tell it out loud before you write it. Writers do this because talking helps you find the order. For example, Clara will tell her bird story in three parts: what happened first, next and last. After you tell yours, you’ll write one sentence about the very first thing that happened.",
      "Tap Opti: today’s goal and listen. Then find Seed Ideas on the path below. That’s your step today.", "Opti: today’s goal")]}
}
if __name__ == '__main__':
    write('lesson-1-2.json', D)
