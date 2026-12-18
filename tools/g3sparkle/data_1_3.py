#!/usr/bin/env python3
"""Lesson 1.3 DATA (Refresh 1): Chapter 1 reread. Book details checked in flat_stanley_text.txt, Ch. 1 (lines 45-78).
Scripts follow the five writing rules; examples are never answers on the page or in Mail Stanley."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W1 = day1(1)
G = "Tap Opti: today’s goal and listen."
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "seed ideas",
 "connector": "Today you’ll reread Chapter 1. Reading something twice is like watching a movie again: you notice things you missed.",
 "transcripts": {"welcome": "Welcome back! Today you’ll reread Chapter 1. Reading something a second time is like watching a movie again: you notice things you missed. Here’s something to look for: what does Stanley say when his family finds him under the board?"},
 "glossary": W1["glossary"], "sayWords": W1["sayWords"], "notes": W1["notes"],
 "dol": {
  "a": {"raw": "whats going on asked arthur",
        "fixed": "<strong>“W</strong>hat<strong>’</strong>s going on<strong>?”</strong> asked <strong>A</strong>rthur<strong>.</strong>",
        "why": "Arthur is asking, so the question mark goes inside the closing quotation mark. What’s needs an apostrophe. Arthur is a name, so it gets a capital."},
  "b": {"raw": "where is my shoe asked stanley",
        "fixed": "<strong>“W</strong>here is my shoe<strong>?”</strong> asked <strong>S</strong>tanley<strong>.</strong>",
        "why": "Stanley is asking, so the question mark goes inside the closing quotation mark. Stanley is a name, so it gets a capital."}},
 "hints": {
  "fill1": {"h1": "Take off the ending. What word is left?", "why": "sleep + ing. Sleep means something all by itself."},
  "fill2": {"h1": "Take off the ending ful, then ly. What word is left?", "why": "cheer + ful + ly. Cheer is the base word."},
  "fill3": {"h1": "Take off ed. The base word ended in y before the ending was added.", "why": "hurry + ed = hurried. The y changed to i when ed was added."},
  "fill4": {"h1": "Cover the un at the front. What word is left?", "why": "un + roll. Roll is the base word."},
  "vcloze1": {"h1": "Which word means very, very big?", "why": "A whale that looks like an island is enormous: very, very big."},
  "vcloze2": {"h1": "Which word means looked at very carefully?", "why": "A vet examines a puppy: looks at it very carefully."},
  "vcloze3": {"h1": "Which word goes with board, a place to pin things up?", "why": "A bulletin board is where you pin up messages and pictures."},
  "vcloze4": {"h1": "Which word means to be amazed?", "why": "We marvel at fireworks: we’re amazed by them."},
  "gfill1": {"h1": "It tells what. Does it tell what happened?", "why": "The big bulletin board… what? It’s missing what happened: the predicate."},
  "gfill2": {"h1": "It tells what happened. Does it tell who did it?", "why": "Who laughed? It’s missing who: the subject."},
  "gfill3": {"h1": "It tells who. Does it tell what they did?", "why": "Arthur and his brother… did what? It’s missing the predicate."},
  "gfill4": {"h1": "It tells what happened. Who ran?", "why": "Ran down the hall tells what happened, but not who. It’s missing the subject."}},
 "flags": {"journal-q2": {"quote": False, "count": 3}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and tell which event you think matters most.", "journal-q3": "… and tell what Stanley says from under the board."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Mr. Lambchop reminds Arthur, “Hay is for horses, Arthur, not people.”", "ok": True, "why": "He teaches Arthur to use polite, careful words."},
   {"t": "Stanley calls out cheerfully from under the board.", "ok": True, "why": "He stays cheerful and doesn’t complain, even under a big board."},
   {"t": "Arthur yells “Hey!” to get his parents to come look.", "ok": False, "why": "Shouting “Hey!” isn’t careful speech. That’s why his dad reminds him."}]},
 "wordgame": dict(W1["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>dusted</b>?", "opts": ["dust", "dusted"], "a": 0, "why": "dust + ed. Dust is the base word.", "miss": {"1": "That’s the whole word. Take off the ending."}},
   {"title": "Find the base word", "q": "What is the base word in <b>unzip</b>?", "opts": ["un", "zip"], "a": 1, "why": "un + zip. Zip means something all by itself.", "miss": {"0": "un is a part added to the front. Which part is a whole word?"}},
   {"title": "Find the base word", "q": "What is the base word in <b>retell</b>?", "opts": ["tell", "ret"], "a": 0, "why": "re + tell. Retell means tell again.", "miss": {"1": "ret is not a word. Cover the re at the front."}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>fast</b>?", "opts": ["faster", "feast"], "a": 0, "why": "fast + er. Fast is hiding inside.", "miss": {"1": "Feast looks a little like fast, but it’s a different word."}},
   {"title": "Closed or not?", "q": "Which word has a short vowel closed in by a consonant?", "opts": ["cap", "cape"], "a": 0, "why": "In cap, the p closes in the a, so it says its short sound.", "miss": {"1": "Cape has a silent e, so the a says its name."}},
   {"title": "Closed or not?", "q": "Which word is a closed syllable?", "opts": ["note", "not"], "a": 1, "why": "Not ends with t, and the o is short.", "miss": {"0": "Note has a silent e, so the o says its name."}},
   {"title": "Closed or not?", "q": "Which word does <b>not</b> have a closed syllable?", "opts": ["bike", "bit"], "a": 0, "why": "Bike has a silent e, so the i says its name.", "miss": {"1": "Bit ends with t, and the i is short. It is closed."}},
   {"title": "Split it", "q": "Where does <b>tennis</b> split?", "opts": ["ten · nis", "te · nnis"], "a": 0, "why": "ten · nis. Each part ends with a consonant, so both vowels are short.", "miss": {"1": "Say it slowly: ten, nis. Where do you hear the break?"}}])),
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "Which one is a whole sentence?", "opts": [
   {"t": "The bird sang.", "ok": True, "why": "Yes! Who: the bird. What happened: sang."},
   {"t": "Sang in the tree.", "ok": False, "why": "It tells what happened, but not who did it. It’s missing the subject."}]},
  {"id": "ww", "q": "Which detail helps you picture Clara’s bird?", "opts": [
   {"t": "I saw a bird.", "ok": False, "why": "That’s true, but you can’t picture much. What size? What color? Where was it?"},
   {"t": "A tiny brown bird was shaking on the welcome mat.", "ok": True, "why": "Yes! You can see its size, its color, what it was doing and where it was."}]}],
 "demo": {"title": "Clara finds her details", "doc": "I saw:\nI also saw:\nI heard:\nI felt:", "moves": [
   {"who": "opti", "act": "none", "say": "Clara, close your eyes and picture that morning. What do you see?"},
   {"who": "clara", "act": "type", "find": "I saw:", "text": " a tiny brown bird on the welcome mat", "say": "I see a tiny brown bird. It’s sitting right on the welcome mat."},
   {"who": "clara", "act": "type", "find": "I also saw:", "text": " its feathers shaking", "say": "And its feathers are shaking. It looks scared."},
   {"who": "clara", "act": "type", "find": "I heard:", "text": " the screen door creak", "say": "Oh! I heard the screen door creak when I pushed it open."},
   {"who": "clara", "act": "type", "find": "I felt:", "text": " my heart jump", "say": "And I felt my heart jump."},
   {"who": "opti", "act": "highlight", "find": "a tiny brown bird on the welcome mat", "say": "Clara didn’t just say bird. She said a tiny brown bird on the welcome mat. Details like that help your reader picture it, because they tell size, color and place."}],
  "end": "Now it’s your turn. Picture your moment. Write two things you saw, one thing you heard and one thing you felt.",
  "ask": {"who": "clara", "q": "What’s one thing you remember seeing in your moment?", "opts": [
   {"t": "Something small", "reply": "Small details are the best ones! Write it down."},
   {"t": "Someone’s face", "reply": "Faces show feelings. That’s a great detail."},
   {"t": "Something moving", "reply": "Ooh, moving things are easy to picture."},
   {"t": "I’m not sure yet", "reply": "Close your eyes and picture where you were. What color do you see first?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My details", "glasses": [], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My details", "min": 20, "items": [
   "I wrote two things I saw.", "I wrote one thing I heard.", "I wrote one thing I felt."],
  "next": "Next time, you’ll check that your moment will make a great story."},
 "helper": {"idle": W1["helper"]["idle"], "spots": [
   {"find": "Daily Oral", "say": "Look at where the question mark sits in the correct sentence. Put yours in the same spot."},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Cover the ending with your finger. What word is left? Check that it’s a real word."},
   {"find": "Vocabulary", "say": "Try each word from the word bank in the blank. Read the sentence out loud. Which one makes sense?"},
   {"find": "Grammar", "say": "Ask two questions: Who or what? What happened? The one you can’t answer is what’s missing."},
   {"find": "Spelling", "say": "Clap the word slowly. Each clap is one beat. The split goes between the beats."},
   {"find": "What Good Readers", "say": "Find Chapter 2 on the contents page. Read its title, then finish this: I wonder…"},
   {"find": "Read:", "say": "Read the question before you start, so you know where to stop."},
   {"find": "Chapter Thinking", "say": "Start each event with an order word: first, next or last."},
   {"find": "Writer", "say": "Close your eyes. What colors do you see? What sounds? How did your body feel?"}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, Mrs. Lambchop is asking a question. So the question mark goes inside the closing quotation mark, because it belongs to her words. For example: “Are you okay?” asked Dad. The question mark is inside. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll type the base word hiding in each long word. Take off the parts at the front or the end, and check that what’s left is a real word. For example, in planted, take off ed. Plant is left, and plant is a real word. So plant is the base word.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll put our four words into new sentences. Read the whole sentence first. Then try each word in the blank, and ask: does it make sense? For example: The puppy was so tiny it fit in my hand. Tiny makes sense there, because it fit in a hand.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Every word group below is missing a part. Type subject if it’s missing who or what. Type predicate if it’s missing what happened. For example: Jumped over the puddle. It tells what happened, but not who did it. So it’s missing the subject.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll split long words into two closed syllables. For example, muffin has two beats: muf, fin. Each beat ends with a consonant, so each vowel is short. Tap each word to see where it splits. Then tell what makes a syllable closed.", G, "Opti: today’s goal"),
  mod("wgrd", "What Good Readers", "[warmly] Good readers keep asking questions, even when they read a chapter again. For example, Chapter 2 is called Being Flat. I wonder, what is it like to be flat? Pick one of the two lenses below. Then write a question you want the rest of the book to answer.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll reread Chapter 1. Reading it again helps you notice things you missed. For example, the first time, you might not notice how tall Stanley is. Read the Pause and Think question first. Stop after the nurse measures Stanley, and say your answer out loud.",
      "Read the question first. Then reread Chapter 1 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. For the first question, tell three things that happen in Chapter 1, in order. Use order words, like this: First, I woke up. Next, I ate breakfast. Last, I went to school. Then answer the second question in a full sentence with a detail from the book.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you told your moment out loud. Today you’ll gather details: things you saw, heard and felt. Details help your reader picture your moment, like they were there. For example, I saw a bird is okay. But a tiny brown bird on the welcome mat lets you really see it. Watch how Clara finds her details.",
      "Tap Opti: today’s goal and listen. Then find Seed Ideas on the path below. That’s your step today.", "Opti: today’s goal")]}
}
if __name__ == '__main__':
    write('lesson-1-3.json', D)
