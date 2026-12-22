#!/usr/bin/env python3
"""Lesson 7.3 DATA (Refresh 1, week 7 Day 3): U.S. Regions + Things to Do and Helpful Tips. Article facts: Great Lakes
about one-fifth of the world's surface fresh water (EPA); Grand Canyon about a mile deep. Scripts follow the five writing
rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W7 = day1(7)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "travel",
 "carryLids": ["7.1", "7.2"], "carryTitle": "Your travel guide so far",
 "connector": "Last time, you read how people sent messages long ago, and you wrote About the Place. Today you’ll read about five regions of the United States, and you’ll write Things to Do and Helpful Tips.",
 "transcripts": {"welcome": "Welcome back! Last time, you read how people sent messages, and you wrote the first section of your travel guide. Today you’ll travel across the whole United States, one region at a time. Here’s something to think about: if you could visit any place in the country, where would you go?"},
 "glossary": W7["glossary"] + [{"w": "region", "m": "a big part of a country, with places that are alike"}],
 "sayWords": ["region", "climate", "canyon", "desert"], "notes": dict(W7["notes"], vocab=[
   ["region", "a big part of a country, with places that are alike"], ["climate", "the kind of weather a place usually has"],
   ["canyon", "a deep valley with steep sides, often cut by a river"], ["desert", "a dry place that gets very little rain"]]),
 "dol": {
  "a": {"raw": "we flew to boston massachusetts on june 1 2026",
        "fixed": "<strong>W</strong>e flew to <strong>B</strong>oston<strong>,</strong> <strong>M</strong>assachusetts<strong>,</strong> on <strong>J</strong>une 1<strong>,</strong> 2026<strong>.</strong>",
        "why": "We starts the sentence. Boston, Massachusetts and June are names. Commas go between the city and the state, after the state, and between the day and the year."},
  "b": {"raw": "the great lakes are in the midwest",
        "fixed": "<strong>T</strong>he <strong>G</strong>reat <strong>L</strong>akes are in the <strong>M</strong>idwest<strong>.</strong>",
        "why": "The starts the sentence. Great Lakes is the name of five special lakes, and Midwest is the name of a region, so they get capitals."}},
 "hints": {
  "fill1": {"h1": "Shop has a short o and ends with one p. What happens to the p?", "why": "Double the p, then add ing: shopping."},
  "fill2": {"h1": "Thin has a short i and ends with one n. What happens to the n?", "why": "Double the n, then add er: thinner."},
  "fill3": {"h1": "Rest ends with two consonants, s and t. Does anything double?", "why": "Two consonants at the end, so just add ed: rested."},
  "fill4": {"h1": "Sad has a short a and ends with one d. What happens to the d?", "why": "Double the d, then add est: saddest."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and tell which bold word helped you find each fact.", "journal-q3": "… and tell what you would pack for the trip."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "A family stays on the trail at the Grand Canyon, so they don’t harm the plants.", "ok": True, "why": "Following the rules keeps a special place safe for the next visitors."},
   {"t": "A girl thanks the park ranger for answering her question.", "ok": True, "why": "Saying thank you to someone who helps you is good manners."},
   {"t": "A boy carves his name into a tree at the park.", "ok": False, "why": "That hurts the tree, and the park belongs to everyone."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "Next time, you’ll publish your travel guide. What goes at the very top of it?",
  "opts": ["A title", "A helpful tip", "Your favorite thing to do"]},
 "wordgame": dict(W7["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>lawful</b>?", "opts": ["lawf", "law"], "a": 1, "why": "law + ful. Lawful means following the law.", "miss": {"0": "Lawf isn’t a word. Cover the ful. What real word is left?"}},
   {"title": "What does it mean?", "q": "What does <b>respectful</b> mean?", "opts": ["full of respect", "no respect at all"], "a": 0, "why": "respect + ful. Ful means full of.", "miss": {"1": "Ful means full, not none. Look at the ending again."}},
   {"title": "Pick the word", "q": "Which word means <b>full of sorrow</b>?", "opts": ["sorrowing", "sorrowful"], "a": 1, "why": "sorrow + ful. Ful means full of.", "miss": {"0": "Sorrowing ends with ing, which tells it’s going on. Which ending means full of?"}},
   {"title": "Find the base word", "q": "What is the base word in <b>dreadful</b>?", "opts": ["dread", "dreadf"], "a": 0, "why": "dread + ful. Dread is a feeling of fear.", "miss": {"1": "Dreadf isn’t a word. Cover the ful. What’s left?"}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["huging", "hugging"], "a": 1, "why": "Hug has a short u and ends with one g, so double the g: hugging.", "miss": {"0": "Hug has a short u and one last consonant. Double the g before you add ing."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["flatter", "flater"], "a": 0, "why": "Flat has a short a and ends with one t, so double the t: flatter. Just like Stanley!", "miss": {"1": "Flat has a short a and one last consonant. Double the t before you add er."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["mixxed", "mixed"], "a": 1, "why": "The letter x never doubles, so just add ed: mixed.", "miss": {"0": "The letter x never doubles. Just add ed."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["chatted", "chated"], "a": 0, "why": "Chat has a short a and ends with one t, so double the t: chatted.", "miss": {"1": "Chat has a short a and one last consonant. Double the t before you add ed."}}])),
 "miss": {"match": VOCAB_MISS_W7C,
  "spot": {"caring": "Caring ends with ing. Which word ends with ful, full of care?", "cared": "Cared ends with ed. Which word ends with ful, full of care?",
           "wondering": "Wondering ends with ing. Which word ends with ful?", "wondered": "Wondered ends with ed. Which word ends with ful?",
           "powers": "Powers just means more than one power. Which word ends with ful?", "powered": "Powered ends with ed. Which word ends with ful?",
           "peace": "Peace is the base word. Which word has ful on the end?", "pieces": "Pieces sounds like peace, but it means parts. Which word ends with ful?",
           "gram1": "Read it out loud. Where do the city and the state meet? The comma goes there.",
           "gram2": "Read it out loud. Where do the day and the year meet? The comma goes there.",
           "gram3": "Read it out loud. Where do the city and the state meet? The comma goes there."}},
 "guess": [
  {"id": "ww", "q": "Which tip helps a visitor the most?", "opts": [
   {"t": "Go in the morning, when the ducks are hungry and the paths aren’t crowded.", "ok": True, "why": "Yes! It tells when to go and why. That’s a helpful tip."},
   {"t": "Go.", "ok": False, "why": "Go when? A tip needs details. Which one tells when and why?"},
   {"t": "Bring stuff.", "ok": False, "why": "What stuff? A visitor wouldn’t know what to pack. Which one tells exactly what and why?"}]}],
 "demo": {"title": "Clara makes her tips helpful", "doc": "Go in the morning. Bring stuff.", "moves": [
   {"who": "clara", "act": "none", "say": "Here are my Helpful Tips. Are they helpful?"},
   {"who": "opti", "act": "highlight", "find": "Bring stuff.", "say": "Bring what? A visitor won’t know. And a good tip tells why, too."},
   {"who": "clara", "act": "replace", "find": "Bring stuff.", "text": "Bring bug spray, because mosquitoes love the lake in the summer.", "say": "Bring bug spray, because mosquitoes love the lake in the summer."},
   {"who": "opti", "act": "highlight", "find": "Go in the morning.", "say": "And why the morning?"},
   {"who": "clara", "act": "replace", "find": "Go in the morning.", "text": "Go in the morning, when the ducks are hungry and the paths aren’t crowded.", "say": "Because the ducks are hungry then, and the paths aren’t crowded!"},
   {"who": "opti", "act": "highlight", "find": "because mosquitoes love the lake", "say": "Now each tip says what to do and why. A visitor could use these tomorrow."}],
  "end": "Now it’s your turn. Write Things to Do, then two Helpful Tips, each with a reason.",
  "ask": {"who": "clara", "q": "What’s the best thing to do at your place?", "opts": [
   {"t": "Play or explore", "reply": "Great. Tell exactly where, like the tallest slide or the shady trail."},
   {"t": "Eat something yummy", "reply": "Yum! Name the food, so your reader can almost taste it."},
   {"t": "Watch or learn something", "reply": "Nice. Tell what they’ll see or learn there."},
   {"t": "I’m not sure yet", "reply": "Think about what you do every time you go. Start there."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "Things to Do and Helpful Tips", "glasses": ["capital", "i", "repeat"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "Things to Do and Helpful Tips", "min": 40, "items": [
   "I wrote the headings Things to Do and Helpful Tips.", "I named at least two things to do.", "Each tip tells what to do and why."],
  "next": "Next time, you’ll put your whole travel guide together and publish it."},
 "helper": {"idle": W7["helper"]["idle"], "spots": [
   {"find": "Daily Oral", "say": "Find the city and state, and the date. Each one needs a comma."},
   {"find": "Copywork", "say": "Copy one word at a time. Count the commas in the list."},
   {"find": "Morphology", "say": "Look for the ful at the end. That’s the one that means full of."},
   {"find": "Vocabulary", "say": "Think about the article. Which word is about weather? Which is about a deep valley?"},
   {"find": "Grammar", "say": "Read the sentence out loud. Find where the city meets the state, or the day meets the year."},
   {"find": "Spelling", "say": "Look at the end of the base word. One short vowel and one consonant? Double it.",
    "ask": [{"q": "Why doesn’t rest double?", "a": "Rest ends with two consonants, s and t. Only one last consonant doubles."}]},
   {"find": "Send the Letter", "say": "Read both choices out loud. You can scroll up to look at the rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "What Good Readers", "say": "Find the bold words. Each one names a region."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about the top of a book cover."},
   {"find": "Manners Watch", "say": "Think about how each person treats a special place and the people there."},
   {"find": "Article Thinking", "say": "Use the bold words to find each region fast."},
   {"find": "Writer", "say": "For each tip, ask yourself: why? Then write the because.",
    "ask": [{"q": "How many tips?", "a": "At least two, each with a reason."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("dol", "Daily Oral", "Let’s fix a sentence. Look for a city, a state and a date. Commas go between the city and the state, after the state, and between the day and the year. For example: We moved to Austin, Texas, on May 4, 2025. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll find the word that means full of something. Look for the ending ful. Other endings mean other things. For example, in helping, the ing tells it’s going on. In helpful, the ful means full of help. So the ful word is the one you want.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll match four words about places: region, climate, canyon and desert. You’ll see them in today’s article. Here’s a tip: think of a real place. For example, the Sahara is a huge desert. It’s dry and sandy, with very little rain.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Each sentence is missing one comma. Find where it goes. Read it out loud and listen for where a city meets its state, or a day meets its year. For example, in, I was born on June 8 2018, the comma goes after the 8: June 8, 2018.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll add endings to four words, and then explain the rule. Look at the end of each base word. One short vowel and one consonant? Double it, like fan becomes fanned. Two consonants at the end? Just add it, like fold becomes folded.", G, "Opti: today’s goal"),
  mod("wgrd", "What Good Readers", "[warmly] Today’s article splits the United States into five parts, with a bold word for each one. Good readers use bold words like headings, to find a fact fast. For example, in a recipe book, you don’t read every page to find pancakes. You look for the heading Breakfast. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read a true article called Interesting Places in the United States. Read the Pause and Think question first. Stop after the Midwest, and use the bold words to find the region with the Great Lakes. Then read to the end, and look at the author’s sentence about California.",
      "Read the question first. Then read the article."),
  mod("chq", "Article Thinking", "Now show what you understood. First, say out loud the five regions in the article. Then answer the two questions in full sentences. When you use a fact, tell where it came from. For example: The article says the Southwest is dry.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll write two sections: Things to Do and Helpful Tips. Name the best things to do. Then give tips, and give each tip a reason. For example, instead of, bring a jacket, try, bring a jacket, because the museum is cold inside. Watch Clara fix her tips.",
      "Tap Opti: today’s goal and listen. Then find Draft Sections 2 and 3 on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 7, 3, sorted(glob.glob(PR + 'lesson-7-[1-4]-*.html')))
    write('lesson-7-3.json', D)
