#!/usr/bin/env python3
"""Lesson 7.2 DATA (Refresh 1, week 7 Day 2): How People Communicate Across Distance + About the Place.
First phone call: Alexander Graham Bell, Boston, March 10, 1876. Scripts follow the five writing rules; examples are
never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W7 = day1(7)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "travel",
 "carryLids": ["7.1"], "carryTitle": "Your travel guide plan",
 "connector": "Last time, you read about text features, and you planned your travel guide. Today you’ll read how people sent messages long ago, and you’ll write About the Place.",
 "transcripts": {"welcome": "Welcome back! Last time, you learned about text features, and you picked a place for your travel guide. Today you’ll read how people sent messages across long distances, from signal fires to email. Here’s something to think about: if you had no phone, how would you send a message to a friend in another state?"},
 "glossary": W7["glossary"] + [{"w": "invention", "m": "something new that someone made for the first time"},
                               {"w": "vivid", "m": "clear and bright, so you can picture it"}],
 "sayWords": ["telegraph", "invention", "scroll", "instant"], "notes": dict(W7["notes"], vocab=[
   ["telegraph", "a machine that sent messages as signals along wires"], ["invention", "something new that someone made for the first time"],
   ["scroll", "a long piece of paper that people wrote on and rolled up"], ["instant", "right away, with no waiting"]]),
 "dol": {
  "a": {"raw": "my pen pal lives in salem oregon",
        "fixed": "<strong>M</strong>y pen pal lives in <strong>S</strong>alem<strong>,</strong> <strong>O</strong>regon<strong>.</strong>",
        "why": "My starts the sentence. Salem and Oregon are names, so they get capitals. A comma goes between the city and the state, and a period ends the sentence."},
  "b": {"raw": "the telegraph sent a message on may 24 1844",
        "fixed": "<strong>T</strong>he telegraph sent a message on <strong>M</strong>ay 24<strong>,</strong> 1844<strong>.</strong>",
        "why": "The starts the sentence. May is a month, so it gets a capital. A comma goes between the day and the year."}},
 "flags": {"journal-q2": {"quote": False, "count": 1}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and name the sentence in the article that pulls the facts together.", "journal-q3": "… and tell which one you think changed things the most."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "A girl writes back to her grandma’s letter the same week.", "ok": True, "why": "Writing back shows you’re glad someone wrote to you."},
   {"t": "A boy texts “thank you” after his aunt sends him a birthday card.", "ok": True, "why": "Saying thank you, any way you send it, is good manners."},
   {"t": "A boy reads his sister’s text messages without asking.", "ok": False, "why": "Messages belong to the person they’re for. He should ask first."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "Next time, you’ll read about the regions of the United States. Which region do you think has the Grand Canyon?",
  "opts": ["The Southwest", "The Northeast", "The Midwest"]},
 "wordgame": dict(W7["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>mindful</b>?", "opts": ["mind", "mindf"], "a": 0, "why": "mind + ful. Mindful means full of care, paying attention.", "miss": {"1": "Mindf isn’t a word. Cover the ful. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>boastful</b> mean?", "opts": ["never bragging", "full of bragging"], "a": 1, "why": "boast + ful. To boast is to brag, and ful means full of.", "miss": {"0": "Ful means full of, not never. To boast is to brag."}},
   {"title": "Pick the word", "q": "Which word means <b>full of thought</b>?", "opts": ["thoughtful", "thinking"], "a": 0, "why": "thought + ful. Ful means full of.", "miss": {"1": "Thinking ends with ing, which tells it’s going on. Which ending means full of?"}},
   {"title": "Find the base word", "q": "What is the base word in <b>spoonful</b>?", "opts": ["spoonf", "spoon"], "a": 1, "why": "spoon + ful. A spoonful is as much as a spoon holds.", "miss": {"0": "Spoonf isn’t a word. Cover the ful. What real word is left?"}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["siting", "sitting"], "a": 1, "why": "Sit has a short i and ends with one t, so double the t: sitting.", "miss": {"0": "Sit has a short i and one last consonant. Double the t before you add ing."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["clapped", "claped"], "a": 0, "why": "Clap has a short a and ends with one p, so double the p: clapped.", "miss": {"1": "Clap has a short a and one last consonant. Double the p before you add ed."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["rainned", "rained"], "a": 1, "why": "Rain has two vowels, a and i, so the n doesn’t double: rained.", "miss": {"0": "Rain has two vowels before the n. Don’t double. Just add ed."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["swimmer", "swimer"], "a": 0, "why": "Swim has a short i and ends with one m, so double the m: swimmer.", "miss": {"1": "Swim has a short i and one last consonant. Double the m before you add er."}}])),
 "miss": {"match": VOCAB_MISS_W7B,
  "morph": {"cheerful": "Cover the ful in cheerful. What word is left?", "fearful": "Cover the ful in fearful. What word is left?",
            "restful": "Cover the ful in restful. What word is left?", "harmful": "Cover the ful in harmful. What word is left?"},
  "spot": {"We visited Atlanta Georgia in May.": "Look between Atlanta and Georgia. A comma goes between the city and the state, and another after the state.",
           "We visited, Atlanta Georgia in May.": "That comma is after visited. Commas go between the city and the state, and after the state.",
           "My cousin was born on April, 9 2019.": "The comma is after the month. It goes after the day, before the year.",
           "My cousin was born on April 9 2019.": "Look between the 9 and the 2019. A comma goes between the day and the year.",
           "The parade is in Mobile Alabama.": "Look between Mobile and Alabama. A comma goes between the city and the state.",
           "The parade is in Mobile, alabama.": "The comma is right, but Alabama is a name. It needs a capital A.",
           "biger": "Big has a short i and ends with one g. Double the g before er.", "bigeer": "Big doesn’t end with an e. Double the g, then add er.",
           "diging": "Dig has a short i and ends with one g. Double the g before ing.", "diggin": "The g doubles, but the ending is spelled i, n, g, with a g at the end.",
           "wetest": "Wet has a short e and ends with one t. Double the t before est.", "wetttest": "That has three t’s. Wet doubles to two t’s, then est.",
           "helpped": "Help ends with two consonants, l and p. Only one last consonant gets doubled. Just add ed.", "helpd": "The ending is spelled e, d. Just add ed to help."}},
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "Which place is written the right way?", "opts": [
   {"t": "Reno, Nevada", "ok": True, "why": "Yes! Both names have capitals, and a comma goes between the city and the state."},
   {"t": "Reno Nevada", "ok": False, "why": "Look between Reno and Nevada. Something is missing there."},
   {"t": "Reno, nevada", "ok": False, "why": "The comma is right, but Nevada is a name. It needs a capital N."}]},
  {"id": "ww", "q": "Which sentence helps you picture Lakeside Park?", "opts": [
   {"t": "A big blue lake sits in the middle, with tall oak trees all around it.", "ok": True, "why": "Yes! You can see the blue lake and the tall trees. Those are vivid details."},
   {"t": "Lakeside Park is a nice park.", "ok": False, "why": "Nice doesn’t help you see anything. Which sentence tells what it looks like?"},
   {"t": "I like Lakeside Park a lot.", "ok": False, "why": "That tells how Clara feels, but not what the park looks like. Which one paints a picture?"}]}],
 "demo": {"title": "Clara paints a picture", "doc": "Lakeside Park is a nice park. It is near my house.", "moves": [
   {"who": "clara", "act": "none", "say": "I wrote my About the Place section. It’s two sentences."},
   {"who": "opti", "act": "highlight", "find": "is a nice park", "say": "Nice doesn’t help me picture it. A visitor has never been there. What would they see?"},
   {"who": "clara", "act": "replace", "find": "is a nice park.", "text": "has a big blue lake, with tall oak trees all around it.", "say": "It has a big blue lake, with tall oak trees all around it."},
   {"who": "opti", "act": "highlight", "find": "It is near my house.", "say": "And a visitor doesn’t know where your house is. Where is the park?"},
   {"who": "clara", "act": "replace", "find": "It is near my house.", "text": "It is in Orlando, Florida, just two blocks from my house.", "say": "It’s in Orlando, Florida, just two blocks from my house. Commas go around the state!"},
   {"who": "clara", "act": "type", "find": "from my house.", "text": " In the morning, you can hear the ducks quacking.", "say": "And something you can hear: in the morning, the ducks quack."},
   {"who": "opti", "act": "highlight", "find": "you can hear the ducks quacking", "say": "Now a visitor can see it and hear it, and they know where it is. That’s About the Place."}],
  "end": "Now it’s your turn. Write where your place is, and what it looks, sounds or feels like.",
  "ask": {"who": "clara", "q": "What will a visitor notice first at your place?", "opts": [
   {"t": "Something they see", "reply": "Great. A color, a size or a shape helps them picture it."},
   {"t": "Something they hear", "reply": "Ooh, sounds make a place feel real. Put that in."},
   {"t": "Something they smell", "reply": "Fun! Popcorn, flowers, the ocean. Smells are great details."},
   {"t": "I’m not sure yet", "reply": "Close your eyes and pretend you’re there. What’s the first thing you notice?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "About the Place", "glasses": ["capital", "i", "repeat"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "About the Place", "min": 30, "items": [
   "My section starts with the heading About the Place.", "I wrote where my place is.", "I wrote at least one vivid detail: something you see, hear or feel."],
  "next": "Next time, you’ll write Things to Do and Helpful Tips."},
 "helper": {"idle": W7["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "Look for a sentence that doesn’t add a new fact, but sums up the facts before it."},
   {"find": "Daily Oral", "say": "Find the city and the state. A comma goes between them."},
   {"find": "Poetry", "say": "Read it slowly, so every line is easy to hear."},
   {"find": "Morphology", "say": "Cover the ful with your finger. The word that’s left is the base word."},
   {"find": "Vocabulary", "say": "Think about how messages traveled. Which word is a machine? Which word means right away?"},
   {"find": "Grammar", "say": "Check each comma: between the day and the year, between the city and the state, and after the state."},
   {"find": "Spelling", "say": "Find the base word first. One short vowel and one consonant at the end? Look for the double letter."},
   {"find": "Send the Letter", "say": "Read both choices out loud. You can scroll up to look at the rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about where the desert is."},
   {"find": "Manners Watch", "say": "Think about how each person treats someone else, or someone else’s things."},
   {"find": "Article Thinking", "say": "Look back at the bold words. Each one is a way to send a message."},
   {"find": "Writer", "say": "Pretend a visitor has never been there. Tell them where it is and what they’ll see.",
    "ask": [{"q": "Do I need the heading?", "a": "Yes. Type About the Place on the first line. Real travel guides use headings."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today’s article tells how sending messages changed over time, from long ago to today. Good readers find the central idea. Sometimes the author hands it to you in one sentence that sums up all the facts. For example, after telling about bikes, cars and trains, an author might write: each one helped people travel farther. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Look for a city and a state. A comma goes between them, like Austin, Texas. And watch the middle of a sentence: when the state isn’t the last word, a comma goes after it too. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the suffix ful means full of. Today you’ll find the base word inside each ful word. Here’s a trick: cover the ful with your finger. For example, cover the ful in painful, and pain is left. Then match.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll match four words to their meanings: telegraph, invention, scroll and instant. You’ll see them all in today’s article. Here’s a tip: some words have a smaller word inside. For example, in invention, I hear invent, and to invent is to make something new.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Remember where commas go: between the day and the year, and between a city and its state. Today you’ll find whole sentences with every comma right. For example: We swam in Naples, Florida, on June 3, 2025. Count the commas: there are three. Try one with me first.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. Remember, one short vowel plus one last consonant means double it. Today you’ll pick the right spelling. Find the base word first. For example, in fanning, the base word is fan. Short a, one n, so the n doubles: f, a, n, n, i, n, g.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read a true article called How People Communicate Across Distance. Read the Pause and Think question first. Stop after the part about the telegraph and the telephone, and put three ways of sending messages in order. Then read to the end, and look at the author’s sentence below it.",
      "Read the question first. Then read the article."),
  mod("chq", "Article Thinking", "Now show what you understood. First, say out loud what people used long ago to send messages. Then answer the two questions in full sentences. To tell how something helped, try: it let people. For example: The bus let people ride across town.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll write the first section of your travel guide: About the Place. Tell where your place is, and what it looks, sounds or feels like. Remember, a visitor has never been there. For example, instead of, the beach is pretty, try, the sand is white and soft, and the waves are loud. Watch Clara paint a picture.",
      "Tap Opti: today’s goal and listen. Then find Draft Section 1 on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 7, 2, sorted(glob.glob(PR + 'lesson-7-[1-4]-*.html')))
    write('lesson-7-2.json', D)
