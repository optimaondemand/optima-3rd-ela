#!/usr/bin/env python3
"""Lesson 2.4 DATA (Refresh 1): Chapters 1-2 review. Book details checked in Planning docs/flat_stanley_text.txt,
Chapters 1-2 only (lines 45-155). Scripts follow the five writing rules; examples are never answers on the page or
in Mail Stanley."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W2 = day1(2)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
NOTES = dict(W2["notes"], vocab=[["grating", "metal bars that cover a hole"], ["envelope", "a paper cover for mailing letters"],
                                 ["valuable", "worth a lot, or very important"], ["limber", "able to bend and move easily"]])
WRONG_LABEL = "That label is right. Look at the other word in this row. Can you put the in front of it? Can someone do it?"
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "plan",
 "carryLids": ["2.1", "2.2", "2.3"],
 "connector": "This is the last day of week 2. Today you’ll look back at Chapters 1 and 2, and you’ll check your story plan before you start writing next week.",
 "transcripts": {"welcome": "Welcome back! This is the last day of week 2. Today you’ll look back at both chapters, from the board falling all the way to Stanley’s trip to California. Here’s something to think about: in Chapter 1, being flat was a problem. By the end of Chapter 2, is it still a problem?"},
 "glossary": W2["glossary"] + [{"w": "heart of a story", "m": "the most important part, where the biggest feeling is"}],
 "sayWords": ["grating", "envelope", "valuable", "limber"], "notes": NOTES,
 "dol": {
  "a": {"raw": "thomas jeffrey lives in california",
        "fixed": "<strong>T</strong>homas <strong>J</strong>effrey lives in <strong>C</strong>alifornia<strong>.</strong>",
        "why": "Thomas Jeffrey is a person’s name, and California is a place’s name, so they all start with capitals. The sentence ends with a period."},
  "b": {"raw": "the jeffreys sent stanley home in a white envelope",
        "fixed": "<strong>T</strong>he <strong>J</strong>effreys sent <strong>S</strong>tanley home in a white envelope<strong>.</strong>",
        "why": "The sentence starts with a capital. Jeffreys and Stanley are names, so they get capitals. Envelope isn’t a name, so it stays lowercase."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and tell which helper you think did the most.", "journal-q3": "… and use a detail from each chapter."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Mrs. Lambchop tells the policemen to think twice before making rude remarks.", "ok": True, "why": "She stands up for herself in a calm, polite way."},
   {"t": "Arthur gets jealous and tries to slide under a door too.", "ok": False, "why": "Being jealous isn’t rude, but it isn’t kind either. A good brother could cheer Stanley on instead."},
   {"t": "Stanley asks his mother, “Can I eat my sandwich now?”", "ok": True, "why": "He asks first instead of just eating it. That’s polite."}]},
 "wordgame": dict(W2["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>regrow</b>?", "opts": ["grow", "reg"], "a": 0, "why": "re + grow. Regrow means grow again.", "miss": {"1": "Reg isn’t a word. Cover the re at the front."}},
   {"title": "What does it mean?", "q": "What does <b>retrain</b> mean?", "opts": ["train again", "train before"], "a": 0, "why": "re + train. Re means again.", "miss": {"1": "Re doesn’t mean before. Think of redo: do it again."}},
   {"title": "Pick the word", "q": "Which word means <b>visit again</b>?", "opts": ["unvisit", "revisit"], "a": 1, "why": "re + visit. Re means again.", "miss": {"0": "Un means not. Which prefix means again?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>pay</b>?", "opts": ["repay", "play"], "a": 0, "why": "re + pay. Repay means pay back again.", "miss": {"1": "Play has p, a and y, but there’s an l in the middle. Pay isn’t hiding inside it."}},
   {"title": "Short or long?", "q": "Which word has a long o that says its name?", "opts": ["slop", "slope"], "a": 1, "why": "Slope has a silent e, so the o says its name.", "miss": {"0": "In slop, the p closes in the o, so it’s short. Which word ends with a silent e?"}},
   {"title": "CVC or CVCe?", "q": "Which word is CVCe?", "opts": ["shin", "shine"], "a": 1, "why": "Shine ends with a silent e, so the i says its name.", "miss": {"0": "Shin ends with n. The n closes in the i, so it’s short. That’s CVC."}},
   {"title": "Open syllable", "q": "Which word ends with the vowel, so the vowel says its name?", "opts": ["he", "hen"], "a": 0, "why": "He ends with e, so the e says its name. That’s an open syllable.", "miss": {"1": "Hen ends with n. The n closes in the e, so it’s short."}},
   {"title": "What did the e do?", "q": "<b>scrap</b> becomes <b>scrape</b>. What did the silent e do?", "opts": ["It made no change.", "It made the a say its name."], "a": 1, "why": "Scrap has a short a. Add a silent e, and scrape says its name: ay.", "miss": {"0": "Say scrap, then scrape. Listen to the a. Did it change?"}}])),
 "miss": {"morph": {"remake": "Cover the re at the front of remake. What real word is left?", "reset": "Cover the re at the front of reset. What real word is left?",
                    "retie": "Cover the re at the front of retie. What real word is left?", "relearn": "Cover the re at the front of relearn. What real word is left?"},
          "spot": {"gspot1": WRONG_LABEL, "gspot2": WRONG_LABEL, "gspot3": WRONG_LABEL, "gspot4": WRONG_LABEL}},
 "guess": [
  {"id": "ww", "kind": "yesno", "q": "Clara’s plan", "items": [
   {"t": "Clara’s plan has a beginning, a middle and an end.", "ok": True, "why": "It starts at the screen door, the middle is helping the bird, and it ends at the wildlife center."},
   {"t": "Clara’s plan tells about her whole summer.", "ok": False, "why": "Her plan is about one morning on her porch. That’s one small moment, not a whole summer."},
   {"t": "Clara starred the heart of her story.", "ok": True, "why": "She starred the part where the bird was shaking and her heart jumped."},
   {"t": "Clara’s plan is written in long paragraphs.", "ok": False, "why": "A plan is short lines. Clara will write full sentences when she drafts next week."}]}],
 "demo": {"title": "Clara checks her plan", "doc": "First, I push open the screen door.\nNext, I see a tiny bird shaking on the mat. ⭐\nThen Mom and I put it in a shoebox.\nFinally, we drive to the wildlife center.", "moves": [
   {"who": "opti", "act": "none", "say": "Clara, before you start writing, read your plan out loud. Listen for anything that’s missing."},
   {"who": "clara", "act": "highlight", "find": "First, I push open the screen door.", "say": "First, I push open the screen door. Next, I see a tiny bird shaking on the mat."},
   {"who": "clara", "act": "highlight", "find": "Then Mom and I put it in a shoebox.", "say": "Then Mom and I put it in a shoebox. Wait. Where did Mom come from? She wasn’t on the porch!"},
   {"who": "clara", "act": "type", "find": "on the mat. ⭐", "text": "\nThen I run inside and call Mom.", "say": "I skipped a part. I ran inside and called her. I’ll add that line."},
   {"who": "opti", "act": "highlight", "find": "Then I run inside and call Mom.", "say": "Good catch. Reading your plan out loud helps you hear what’s missing. Your reader would have wondered where Mom came from, so now they won’t."}],
  "end": "Now it’s your turn. Read your plan out loud. Find one thing to fix, and write it down.",
  "ask": {"who": "clara", "q": "What do you think you might need to fix in your plan?", "opts": [
   {"t": "A missing part", "reply": "Like my mom! Read it out loud, and listen for a jump."},
   {"t": "The order", "reply": "Check your time-order words. Does First really come first?"},
   {"t": "My heart part", "reply": "Make sure you starred the part with your biggest feeling."},
   {"t": "I’m not sure yet", "reply": "Read your plan out loud, slowly. Your ears will find it."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "One fix to my plan", "glasses": [], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "One fix to my plan", "min": 20, "items": [
   "My plan has a beginning, a middle and an end.", "My events are in order, with time-order words.", "I know the heart of my story.", "I wrote one fix and why I made it."],
  "next": "Next week, you’ll start writing your draft, beginning with the very first moment."},
 "helper": {"idle": W2["helper"]["idle"], "spots": [s for s in W2["helper"]["spots"] if s.get("find") in ("Mail Stanley", "My Word Study Week", "Manners Watch")] + [
   {"find": "Daily Oral", "say": "Find every name in the correct sentence. Names of people and places start with capitals."},
   {"find": "Poetry", "say": "Read it once to know the words. Then read it again, like you’re telling a friend."},
   {"find": "Morphology", "say": "Cover the r and the e with your finger. Tap the word that’s left."},
   {"find": "Vocabulary", "say": "Pick the two words you like best. Then think of a time in your own life you could use each one."},
   {"find": "Grammar", "say": "Check each word with the the test. The board works, so board is a noun. The fell doesn’t, so fell is a verb."},
   {"find": "Spelling", "say": "Say the word out loud. Look at the end. A silent e, or a vowel at the very end, means the vowel says its name."},
   {"find": "What Good Readers", "say": "Think about Chapter 1 and Chapter 2 side by side. What’s different about being flat?"},
   {"find": "Read:", "say": "Skim means read fast, just to find the big parts. Stop when Stanley gets mailed."},
   {"find": "Chapter Thinking", "say": "Give one example from each chapter. For example: In Chapter 1, his parents… In Chapter 2, his mother…"},
   {"find": "Writer", "say": "Read your plan out loud, slowly. Did you skip a part? Is anything out of order?",
    "ask": [{"q": "What if my plan is already good?", "a": "Then make it even clearer. Add one detail to your heart part, and write that as your fix."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, Stanley is the name of a person, and California is the name of a place. Names of people and places always start with capital letters. Envelope is a thing, but it isn’t a name, so it stays lowercase. For example, Texas gets a capital, but state doesn’t. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the prefix re means again. Today you’ll match each word to the base word hiding after re. For example, in reboil, cover the r and the e. Boil is left. So reboil means boil again.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll write your own sentences with two of our words. A good sentence shows what the word means. For example: The pumpkin was so gigantic that it took four people to lift it. The words four people to lift it show that gigantic means very, very big.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Someone labeled some words, and they got one wrong in each row. Here’s the test: put the word the in front. The kite sounds right, so kite is a noun. The flew sounds wrong, so flew is a verb.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. Roll the dice to get a word. Say it out loud, and decide: is it CVC, CVCe or open? For example, in no, nothing comes after the o, so it’s open, and the o says its name. Then tap to check yourself.", G, "Opti: today’s goal"),
  mod("wgrd", "What Good Readers", "[warmly] Good readers look back and notice what changed. For example, in Chapter 1, being flat was a problem, because a board squashed Stanley. In Chapter 2, being flat helped someone. Pick one of the two lenses below. Then write one way being flat is a problem and one way it helps.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll look back at Chapters 1 and 2. Skim means read fast to find the big parts, so you don’t need every word. Read the Pause and Think question first. Stop when Stanley gets mailed from the box on the corner, and say your answer out loud.",
      "Read the question first. Then skim Chapters 1 and 2 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, retell both chapters out loud with First, Next, Then and Finally. Then answer the two questions in full sentences. Give one example from each chapter. For example: In first grade, I learned to ride a bike. In second grade, I learned to ride with no hands. Two times, two examples.",
      "Retell both chapters out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] This week, you made a map, put your events in order and found your heart. Today you’ll check your plan before you write. Writers read their plan out loud, because your ears catch things your eyes miss. For example, if you say, I lost my tooth, and then I found a dollar, you might notice you skipped the part where you put the tooth under your pillow. Watch Clara check hers.",
      "Tap Opti: today’s goal and listen. Then find Plan on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 2, 4, sorted(glob.glob(PR + 'lesson-2-[1-4]-*.html')))
    write('lesson-2-4.json', D)
