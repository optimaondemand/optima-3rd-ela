#!/usr/bin/env python3
"""Lesson 6.4 DATA (Refresh 1, week 6 Day 4): The Five Parts of a Friendly Letter + closing, signature and the whole
letter. Scripts follow the five writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W6 = day1(6)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "letter",
 "carryLids": ["6.2", "6.3"], "carryTitle": "Your letter so far",
 "connector": "Last time, you read about postcards, and you wrote the body of your letter. Today you’ll read about the five parts of a letter, and you’ll finish yours.",
 "transcripts": {"welcome": "Welcome back! Last time, you read the story of postcards, and you wrote the body of your letter. Today you’ll finish it! You’ll read about the five parts of a friendly letter, and then you’ll check that yours has all five. Here’s something to think about: how does a letter say goodbye?"},
 "glossary": W6["glossary"] + [{"w": "closing", "m": "the part of a letter that says goodbye, like Your friend,"},
                               {"w": "signature", "m": "your name, written under the closing"}],
 "sayWords": ["heading", "greeting", "closing", "signature"], "notes": dict(W6["notes"], vocab=[
   ["heading", "the top part of a letter, with your address and the date"], ["greeting", "the part of a letter that says hello, like Dear Grandma,"],
   ["closing", "the part of a letter that says goodbye, like Your friend,"], ["signature", "your name, written at the end of a letter"]]),
 "dol": {
  "a": {"raw": "my friend lily moved to atlanta in april",
        "fixed": "<strong>M</strong>y friend <strong>L</strong>ily moved to <strong>A</strong>tlanta in <strong>A</strong>pril<strong>.</strong>",
        "why": "My starts the sentence. Lily is a name, Atlanta is a city and April is a month, so they all get capitals. A period ends the sentence."},
  "b": {"raw": "uncle leo sent me a letter from peru",
        "fixed": "<strong>U</strong>ncle <strong>L</strong>eo sent me a letter from <strong>P</strong>eru<strong>.</strong>",
        "why": "Uncle Leo is a name, so both words get capitals. Peru is the name of a country. A period ends the sentence."}},
 "flags": {"journal-q2": {"quote": False, "count": 5}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell which part is the biggest.", "journal-q3": "… and tell which part was hardest for you to write, and why."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "A boy gets a letter from his grandpa and writes back the same week.", "ok": True, "why": "Writing back shows you were glad to hear from someone."},
   {"t": "A girl ends her letter with Love, and signs her name.", "ok": True, "why": "A kind closing lets the reader know you care about them."},
   {"t": "A boy gets a birthday card in the mail and never says thank you.", "ok": False, "why": "When someone sends you a gift or a card, a thank-you is good manners."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next week, Opti will show you if you were right.",
  "q": "Next week, you’ll read about travel guides. What do you think a travel guide tells you?",
  "opts": ["Where to go and what to see in a place", "How to fix a car", "How to bake bread"]},
 "wordgame": dict(W6["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>marching</b>?", "opts": ["march", "marchi"], "a": 0, "why": "march + ing. The base word is march.", "miss": {"1": "Marchi isn’t a word. Cover the ing. What’s left?"}},
   {"title": "Which one is going on?", "q": "Dad is ___ the car right now.", "opts": ["washed", "washing"], "a": 1, "why": "Dad is washing the car. Ing tells the washing is going on.", "miss": {"0": "Read it out loud: Dad is washed the car. Is goes with an ing word. Which one ends with ing?"}},
   {"title": "Find the base word", "q": "What is the base word in <b>landing</b>?", "opts": ["landi", "land"], "a": 1, "why": "land + ing. The base word is land.", "miss": {"0": "Landi isn’t a word. Cover the ing. What real word is left?"}},
   {"title": "Add the ending", "q": "Add ing to <b>toss</b>.", "opts": ["tossing", "tosing"], "a": 0, "why": "toss + ing = tossing. Toss already ends with two s’s, so just add ing.", "miss": {"1": "Toss already has two s’s. Keep them both, then add ing."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["likeing", "liking"], "a": 1, "why": "Like ends with a silent e. Drop it, then add ing: liking.", "miss": {"0": "Like ends with a silent e. Drop the e before you add ing."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["chopped", "choped"], "a": 0, "why": "Chop has a short o and one last consonant, so double the p: chopped.", "miss": {"1": "Chop has a short o and ends with one p. Double the p before you add ed."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["parkked", "parked"], "a": 1, "why": "Park ends with two consonants, r and k, so just add ed: parked.", "miss": {"0": "Park ends with two letters, r and k. Don’t double. Just add ed."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["sliding", "slideing"], "a": 0, "why": "Slide ends with a silent e. Drop it, then add ing: sliding.", "miss": {"1": "Slide ends with a silent e. Drop the e before you add ing."}}])),
 "miss": {"match": VOCAB_MISS_W6D,
  "morph": {"camping": "Cover the ing in camping. What word is left?", "melting": "Cover the ing in melting. What word is left?",
            "blinking": "Cover the ing in blinking. What word is left?", "hunting": "Cover the ing in hunting. What word is left?"},
  "spot": {"Leo": "Leo is a boy’s name, so it’s a proper noun. Which word could be any one?",
           "Texas": "Texas is the name of a state, so it’s a proper noun. Which word could be any one?",
           "Kim": "Kim is a girl’s name, so it’s a proper noun. Which word could be any one?",
           "Jay": "Jay is a boy’s name, so it’s a proper noun. Which word could be any one?",
           "Monday.": "Monday is the name of a day, so it’s a proper noun. Which word could be any one?",
           "gram1": "That word isn’t a noun. Look for a thing Leo read.", "gram2": "That word isn’t a noun. Look for a place in Texas.",
           "gram3": "That word isn’t a noun. Look for the thing Kim lost.", "gram4": "That word isn’t a noun. Look for the animal Jay fed."},
  "sort": {"called": "Find the base word: call. Did call change before ed went on?", "asking": "Find the base word: ask. Did ask change before ing went on?",
           "waited": "Find the base word: wait. Did wait change before ed went on?",
           "closing": "Find the base word: close. It ends with a silent e. Is that e still there?", "taped": "Find the base word: tape. It ends with a silent e. Is the second e still there?",
           "writing": "Find the base word: write. It ends with a silent e. Is that e still there?",
           "dropped": "Find the base word: drop. Count the p’s in dropped.", "grabbed": "Find the base word: grab. Count the b’s in grabbed.",
           "planning": "Find the base word: plan. Count the n’s in planning."}},
 "guess": [
  {"id": "ww", "q": "Which closing is written the right way?", "opts": [
   {"t": "Your friend,", "ok": True, "why": "Yes! Your starts with a capital, and a comma comes at the end."},
   {"t": "your friend,", "ok": False, "why": "Look at the very first letter. A closing starts with a capital: Your."},
   {"t": "Your friend.", "ok": False, "why": "Look at the very end. A closing ends with a comma, not a period."}]}],
 "demo": {"title": "Clara finishes her letter", "doc": "I have always wanted to visit California.\n\nClara", "moves": [
   {"who": "clara", "act": "none", "say": "I’m almost done, Opti! I signed my name at the bottom."},
   {"who": "opti", "act": "highlight", "find": "Clara", "say": "Your signature is there. But something is missing right above it. A letter says goodbye before you sign it."},
   {"who": "clara", "act": "replace", "find": "Clara", "text": "Your friend,\nClara", "say": "The closing! I’ll write Your friend on its own line, with a comma after it. Then my name goes under it."},
   {"who": "opti", "act": "highlight", "find": "Your friend,", "say": "Your has a capital letter, and a comma comes after friend. The closing is the words and the comma. Your name under it is the signature."},
   {"who": "clara", "act": "none", "say": "Now I’ll check all five parts: heading, greeting, body, closing and signature. They’re all there. It’s ready to send!"}],
  "end": "Now it’s your turn. Type your whole letter, all five parts. Then check each one.",
  "ask": {"who": "clara", "q": "Which closing will you use?", "opts": [
   {"t": "Your friend,", "reply": "Perfect for a friend. Don’t forget the comma."},
   {"t": "Love,", "reply": "Sweet. That’s a good one for family."},
   {"t": "See you soon,", "reply": "Fun! That works if you’ll see them again soon."},
   {"t": "I’m not sure yet", "reply": "Think about who your letter is for. Love is great for family, and Your friend is great for friends."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My friendly letter", "glasses": ["capital", "i", "repeat"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My friendly letter", "min": 30, "items": [
   "My heading has an address and the date.", "My greeting starts with Dear and ends with a comma.", "My body has at least three sentences and a question.",
   "My closing ends with a comma.", "My signature is under the closing."],
  "next": "Next week, you’ll read about travel guides, and you’ll write one about a place you know."},
 "helper": {"idle": W6["helper"]["idle"], "spots": [
   {"find": "Daily Oral", "say": "Look for names of people, cities and months. And remember, I is always a capital."},
   {"find": "Poetry", "say": "Read it softly, like a letter to a friend far away."},
   {"find": "Morphology", "say": "Cover the ing with your finger. The word that’s left is the base word."},
   {"find": "Vocabulary", "say": "Picture a letter from top to bottom. Which part is at the top? Which part is at the bottom?"},
   {"find": "Grammar", "say": "The name is a proper noun. Find the other noun, the one that could be any one."},
   {"find": "Spelling", "say": "Cover the ending. Find the base word. Did it lose an e, or get a double letter?"},
   {"find": "Send the Letter", "say": "Read both choices out loud. You can scroll up to look at the rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "What Good Readers", "say": "Count the parts the article explains. Each one gets its own few sentences."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about the word guide."},
   {"find": "Manners Watch", "say": "Think about how each person treats someone else."},
   {"find": "Article Thinking", "say": "Look back at the bold words in the article. Each one is a part of a letter."},
   {"find": "Writer", "say": "Copy your heading, greeting and body from last time. Then add your closing and your name.",
    "ask": [{"q": "Do I type it all again?", "a": "Yes. Put all five parts together in one box, so your whole letter is in one place."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("dol", "Daily Oral", "Let’s fix a sentence. Look for names of people, cities and months. Each one gets a capital letter. And remember, the word I is always a capital, even in the middle of a sentence. For example: Can I come too? Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the suffix ing tells that an action is going on. Today you’ll find the base word inside four more ing words. Cover the ing with your finger. For example, cover the ing in standing, and stand is left. Then match.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll match four letter words to their meanings: heading, greeting, closing and signature. They’re the parts of your letter! Here’s a tip: picture a letter from top to bottom. The heading is at the very top, like the head is at the top of your body. Then you’ll use two of this week’s words in sentences.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Today it’s the other way around. Each sentence has a name in it. You’ll find the common noun, the one that could be any one. For example, in, Ben ate an apple, Ben is a name. Apple could be any apple, so apple is the common noun.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll sort nine words by what happened to the base word. Did it stay the same? Did it lose its silent e? Or did its last letter double? For example, danced is dance without the second e, and skipped has two p’s. Find the base word first.", G, "Opti: today’s goal"),
  mod("wgrd", "What Good Readers", "[warmly] Today’s article is organized part by part. Each part of a letter gets its own few sentences. Good readers find the central idea, and then notice how the parts fit together. For example, an article about a house might tell about the kitchen, then the bedroom, then the yard. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read a true article called The Five Parts of a Friendly Letter. Read the Pause and Think question first. Stop after the part about the greeting, and say how a greeting starts and ends. Then read to the end, and look at the author’s last sentence below it.",
      "Read the question first. Then read the article."),
  mod("chq", "Article Thinking", "Now show what you understood. First, say out loud why a letter needs a greeting. Then answer the two questions in full sentences. To tell a job, try: the blank tells, or, the blank is where. For example: The title tells what the book is about.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll finish your letter! First, add the closing. It says goodbye, and it ends with a comma, like Love, with a comma. Then sign your name under it. Then put all five parts together and check each one. If you can, mail it for real. Somebody is going to love finding it in their mailbox. Watch Clara finish hers.",
      "Tap Opti: today’s goal and listen. Then find Closing and Check on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 6, 4, sorted(glob.glob(PR + 'lesson-6-[1-4]-*.html')))
    write('lesson-6-4.json', D)
