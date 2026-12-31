#!/usr/bin/env python3
"""Lesson 7.4 DATA (Refresh 1, week 7 Day 4): What Is a Travel Guide? + publish the travel guide. Scripts follow the
five writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W7 = day1(7)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
GUIDE = "Lakeside Park\n\nAbout the Place\nLakeside Park is in Orlando, Florida, just two blocks from my house.\n\nThings to Do\nYou can feed the ducks and ride a paddleboat.\n\nHelpful Tips\nGo in the morning, when the ducks are hungry."
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "travel",
 "carryLids": ["7.2", "7.3"], "carryTitle": "Your travel guide so far",
 "connector": "Last time, you read about the regions of the United States, and you wrote Things to Do and Helpful Tips. Today you’ll read what makes a good travel guide, and you’ll publish yours.",
 "transcripts": {"welcome": "Welcome back! Last time, you traveled across the United States and wrote two more sections of your guide. Today you’ll read what makes a travel guide great, and then you’ll publish yours. Here’s something to think about: what would make someone want to visit your place?"},
 "glossary": W7["glossary"] + [{"w": "publish", "m": "to finish your writing so other people can read it"}],
 "sayWords": ["vivid", "organize", "located", "explore"], "notes": dict(W7["notes"], vocab=[
   ["vivid", "clear and bright, so you can picture it"], ["organize", "to put things in order so they’re easy to find"],
   ["located", "where something is"], ["explore", "to look around a new place to learn about it"]]),
 "dol": {
  "a": {"raw": "our class trip to raleigh north carolina is on october 9 2027",
        "fixed": "<strong>O</strong>ur class trip to <strong>R</strong>aleigh<strong>,</strong> <strong>N</strong>orth <strong>C</strong>arolina<strong>,</strong> is on <strong>O</strong>ctober 9<strong>,</strong> 2027<strong>.</strong>",
        "why": "Our starts the sentence. Raleigh, North Carolina and October are names. Commas go between the city and the state, after the state, and between the day and the year."},
  "b": {"raw": "the zoo in san diego california opened in 1916",
        "fixed": "<strong>T</strong>he zoo in <strong>S</strong>an <strong>D</strong>iego<strong>,</strong> <strong>C</strong>alifornia<strong>,</strong> opened in 1916<strong>.</strong>",
        "why": "The starts the sentence. San Diego and California are names. A comma goes between the city and the state, and after the state in the middle of a sentence."}},
 "flags": {"journal-q2": {"quote": False, "count": 3}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and give an example of each from your own guide.", "journal-q3": "… and tell which heading in your guide you think a visitor would read first."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "A boy shares his travel guide with a new neighbor who just moved in.", "ok": True, "why": "Helping a newcomer feel at home is kind."},
   {"t": "A girl tells a visitor which trail is safe for little kids.", "ok": True, "why": "A helpful tip keeps someone safe. That’s thoughtful."},
   {"t": "A boy laughs at a visitor who gets lost.", "ok": False, "why": "That’s unkind. A friendly person helps them find the way."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next week, Opti will show you if you were right.",
  "q": "Next week, you’ll start a new book about a very small hero. What kind of animal do you think he is?",
  "opts": ["A mouse", "An elephant", "A whale"]},
 "wordgame": dict(W7["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>armful</b>?", "opts": ["arm", "armf"], "a": 0, "why": "arm + ful. An armful is as much as your arms can hold.", "miss": {"1": "Armf isn’t a word. Cover the ful. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>hurtful</b> mean?", "opts": ["never hurts", "full of hurt"], "a": 1, "why": "hurt + ful. Hurtful words make someone feel hurt.", "miss": {"0": "Ful means full of, not never. Look at the ending again."}},
   {"title": "Pick the word", "q": "Which word means <b>full of fright</b>?", "opts": ["frightful", "frightening"], "a": 0, "why": "fright + ful. Ful means full of.", "miss": {"1": "Frightening ends with ing. Which ending means full of?"}},
   {"title": "Find the base word", "q": "What is the base word in <b>tasteful</b>?", "opts": ["tastef", "taste"], "a": 1, "why": "taste + ful. The e in taste stays, because ful starts with a consonant.", "miss": {"0": "Tastef isn’t a word. Cover the ful. What real word is left?"}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["snapped", "snaped"], "a": 0, "why": "Snap has a short a and ends with one p, so double the p: snapped.", "miss": {"1": "Snap has a short a and one last consonant. Double the p before you add ed."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["plantting", "planting"], "a": 1, "why": "Plant ends with two consonants, n and t, so just add ing: planting.", "miss": {"0": "Plant ends with two consonants. Only one last consonant doubles. Just add ing."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["tanned", "taned"], "a": 0, "why": "Tan has a short a and ends with one n, so double the n: tanned.", "miss": {"1": "Tan has a short a and one last consonant. Double the n before you add ed."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["sleding", "sledding"], "a": 1, "why": "Sled has a short e and ends with one d, so double the d: sledding.", "miss": {"0": "Sled has a short e and one last consonant. Double the d before you add ing."}}])),
 "miss": {"match": VOCAB_MISS_W7D,
  "morph": {"graceful": "Cover the ful in graceful. What word is left?", "skillful": "Cover the ful in skillful. What word is left?",
            "truthful": "Cover the ful in truthful. What word is left?", "forgetful": "Cover the ful in forgetful. What word is left?"},
  "spot": {"gram1": "Find the date. Where do the day and the year meet? The comma goes there.",
           "gram2": "Find the city and the state. Where do they meet? The comma goes there.",
           "gram3": "Find the date. Where do the day and the year meet? The comma goes there.",
           "Boise,": "Boise already has its comma. Look at the date. Is anything missing there?",
           "Idaho,": "Idaho already has its comma. Look at the date. Is anything missing there?"},
  "sort": {"nodded": "Find the base word: nod. Count the d’s in nodded.", "grinning": "Find the base word: grin. Count the n’s in grinning.",
           "spotted": "Find the base word: spot. Count the t’s in spotted.", "slimmer": "Find the base word: slim. Count the m’s in slimmer.",
           "camped": "Find the base word: camp. It ends with two consonants, m and p. Did a letter double?", "fixing": "Find the base word: fix. An x never doubles.",
           "sorted": "Find the base word: sort. It ends with two consonants, r and t. Did a letter double?", "reading": "Find the base word: read. It has two vowels, e and a. Did a letter double?"}},
 "guess": [
  {"id": "ww", "q": "Which is the best title for Clara’s travel guide?", "opts": [
   {"t": "A Visitor’s Guide to Lakeside Park", "ok": True, "why": "Yes! It names the place and tells what kind of writing it is."},
   {"t": "My Writing", "ok": False, "why": "That could be any writing. A title should tell what the guide is about."},
   {"t": "Ducks", "ok": False, "why": "Ducks are one thing to see, but the guide is about the whole park. Which title names the place?"}]}],
 "demo": {"title": "Clara puts it together", "doc": GUIDE, "moves": [
   {"who": "clara", "act": "none", "say": "I put all three sections together! Is my travel guide ready?"},
   {"who": "opti", "act": "highlight", "find": "Lakeside Park", "say": "Almost. The top line is your title. Lakeside Park is the place, but what is this writing?"},
   {"who": "clara", "act": "replace", "find": "Lakeside Park", "text": "A Visitor’s Guide to Lakeside Park", "say": "A Visitor’s Guide to Lakeside Park. Now a reader knows it’s a travel guide."},
   {"who": "opti", "act": "highlight", "find": "Things to Do", "say": "Your headings are all there: About the Place, Things to Do and Helpful Tips. A reader can jump right to the part they want."},
   {"who": "clara", "act": "type", "find": "the ducks are hungry.", "text": " At Lakeside Park, you can almost hear the ducks quacking.", "say": "And I’ll end with a sentence that makes my reader feel like they’re already there."},
   {"who": "opti", "act": "highlight", "find": "you can almost hear the ducks quacking", "say": "A title, three headings and a strong ending. Clara’s guide is published!"}],
  "end": "Now it’s your turn. Put your whole guide together, add a title and end with a sentence that pulls your reader in.",
  "ask": {"who": "clara", "q": "Who would you like to read your travel guide?", "opts": [
   {"t": "Someone in my family", "reply": "Great. Ask them if they want to go there now!"},
   {"t": "A friend", "reply": "Fun! Maybe you can visit your place together."},
   {"t": "Someone who just moved here", "reply": "So kind. Your guide could help them find a favorite spot."},
   {"t": "I’m not sure yet", "reply": "Think about who has never been to your place. They’re the perfect reader."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My travel guide", "glasses": ["capital", "i", "repeat"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My travel guide", "min": 80, "items": [
   "My guide has a title that names my place.", "It has all three headings: About the Place, Things to Do and Helpful Tips.",
   "Each section has at least two sentences.", "My last sentence makes a reader feel like they’re there."],
  "next": "Next week, you’ll start a new book: The Tale of Despereaux."},
 "helper": {"idle": W7["helper"]["idle"], "spots": [
   {"find": "Daily Oral", "say": "Count the commas you need: city and state, after the state, and day and year."},
   {"find": "Poetry", "say": "Read it like you’re inviting a friend to come along."},
   {"find": "Morphology", "say": "Cover the ful with your finger. The word that’s left is the base word."},
   {"find": "Vocabulary", "say": "Think about your travel guide. Which word means putting it in order? Which means where something is?"},
   {"find": "Grammar", "say": "Find the city and the state, or the day and the year. One comma is missing between them."},
   {"find": "Spelling", "say": "Cover the ending. Look at the base word. One short vowel and one consonant at the end? Then it doubled."},
   {"find": "Send the Letter", "say": "Read both choices out loud. You can scroll up to look at the rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "What Good Readers", "say": "Look for First, Second and Third in the article."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think small. Very small."},
   {"find": "Manners Watch", "say": "Think about how each person treats a visitor or a newcomer."},
   {"find": "Article Thinking", "say": "Look back at First, Second and Third. Those are the three parts."},
   {"find": "Writer", "say": "Copy your sections from last time. Then add a title on top and a strong last sentence.",
    "ask": [{"q": "Do I type it all again?", "a": "Yes. Put the whole guide in one box, so it’s all in one place."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("dol", "Daily Oral", "Let’s fix a sentence. It has a city, a state and a date, so count the commas you need: between the city and the state, after the state, and between the day and the year. That’s three. For example: We hiked in Denver, Colorado, on May 2, 2026. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the suffix ful means full of. Today you’ll find the base word inside four more ful words. Cover the ful with your finger. For example, cover the ful in painful, and pain is left. Then match.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll match four travel guide words: vivid, organize, located and explore. Then you’ll use two of this week’s words in sentences. Here’s a tip: try the word in a sentence about your own guide. For example: My guide is organized with three headings.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Each sentence is missing one comma. Read it out loud and find where the city meets the state, or the day meets the year. For example, in, Mom flew to Eugene Oregon, the comma goes after Eugene: Eugene, Oregon.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll sort eight words: did the last letter double, or not? Find the base word first. For example, in planned, the base word is plan. Short a, one n, so it doubled. In wanted, the base word is want. Two consonants at the end, so nothing doubled.", G, "Opti: today’s goal"),
  mod("wgrd", "What Good Readers", "[warmly] Today’s article tells what makes a good travel guide. The author names the parts with First, Second and Third. Good readers find the central idea, then list the parts. For example, a recipe might say: first, mix. Second, bake. Third, let it cool. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read a true article called What Is a Travel Guide? Read the Pause and Think question first. Stop after the three parts, and check: does your guide have all three? Then read to the end, and look at the author’s last sentence below it.",
      "Read the question first. Then read the article."),
  mod("chq", "Article Thinking", "Now show what you understood. First, say out loud what a travel guide helps people do. Then answer the two questions in full sentences. When you list parts, use first, second and third. For example: First, wash your hands. Second, dry them. Third, hang up the towel.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll publish your travel guide! Put all three sections together. Add a title on top that names your place. Check that each section has its heading. Then end with a sentence that makes your reader feel like they’re there. For example: At the beach, you can almost taste the salty air. Watch Clara put hers together.",
      "Tap Opti: today’s goal and listen. Then find Publish on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 7, 4, sorted(glob.glob(PR + 'lesson-7-[1-4]-*.html')))
    write('lesson-7-4.json', D)
