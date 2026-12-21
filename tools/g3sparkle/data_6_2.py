#!/usr/bin/env python3
"""Lesson 6.2 DATA (Refresh 1, week 6 Day 2): How Does a Letter Travel? + heading and greeting. Article facts:
USPS First-Class Mail standard 1-5 days (about.usps.com, 2025 fact sheet). Scripts follow the five writing rules;
examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W6 = day1(6)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "letter",
 "carryLids": ["6.1"], "carryTitle": "Your letter plan",
 "connector": "Last time, you read about maps, and you planned your friendly letter. Today you’ll read how a letter travels, and you’ll write the top of your letter.",
 "transcripts": {"welcome": "Welcome back! Last time, you read about maps, and you met the five parts of a friendly letter. Today you’ll find out what happens to a letter after you drop it in a mailbox. Here’s something to think about: how does a letter know which house to go to?"},
 "glossary": W6["glossary"] + [{"w": "heading", "m": "the top of a letter, with your address and the date"},
                               {"w": "greeting", "m": "the part of a letter that says hello, like Dear Grandma,"}],
 "sayWords": ["carrier", "sort", "ZIP code", "deliver"], "notes": dict(W6["notes"], vocab=[
   ["carrier", "a person whose job is to pick up and bring the mail"], ["sort", "to put things into groups"],
   ["ZIP code", "a five-number code that tells which town and neighborhood mail is going to"], ["deliver", "to bring something to the place where it’s going"]]),
 "dol": {
  "a": {"raw": "sam got a letter from aunt rosa on friday",
        "fixed": "<strong>S</strong>am got a letter from <strong>A</strong>unt <strong>R</strong>osa on <strong>F</strong>riday<strong>.</strong>",
        "why": "Sam and Rosa are names. Aunt goes with her name, so it gets a capital too: Aunt Rosa. Friday is a day of the week, so it’s a name. A period ends the sentence."},
  "b": {"raw": "the mail carrier came to elm street",
        "fixed": "<strong>T</strong>he mail carrier came to <strong>E</strong>lm <strong>S</strong>treet<strong>.</strong>",
        "why": "The starts the sentence. Elm Street is the name of a street, so both words get capitals. Mail carrier isn’t a name, so it stays small."}},
 "flags": {"journal-q2": {"quote": False, "count": 3}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and tell what happens at the very end, when the letter arrives.", "journal-q3": "… and tell what might happen to a letter with no ZIP code."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "A girl writes a thank-you letter to her mail carrier.", "ok": True, "why": "Thanking someone for their work is kind. Carriers bring mail in rain and heat."},
   {"t": "A boy writes the right ZIP code so his letter gets to his grandma.", "ok": True, "why": "Taking care with the address helps the mail workers, and it gets the letter to the right place."},
   {"t": "A girl opens her brother’s letter before he gets home.", "ok": False, "why": "That letter belongs to her brother. Only the person it’s for should open it."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "Next time, you’ll read about postcards. What do you think was on the very first postcards?",
  "opts": ["A big, bright photo", "Nothing but room for a short message", "A map of the world"]},
 "wordgame": dict(W6["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>buzzing</b>?", "opts": ["buzz", "buzzi"], "a": 0, "why": "buzz + ing. The base word is buzz.", "miss": {"1": "Buzzi isn’t a word. Cover the ing. What’s left?"}},
   {"title": "Which one is going on?", "q": "The baby is ___ across the rug.", "opts": ["crawled", "crawling"], "a": 1, "why": "The baby is crawling. Ing tells the crawling is going on.", "miss": {"0": "Read it out loud: the baby is crawled. Is goes with an ing word. Which one ends with ing?"}},
   {"title": "Find the base word", "q": "What is the base word in <b>fixing</b>?", "opts": ["fixi", "fix"], "a": 1, "why": "fix + ing. The base word is fix.", "miss": {"0": "Fixi isn’t a word. Cover the ing. What real word is left?"}},
   {"title": "Add the ending", "q": "Add ing to <b>wish</b>.", "opts": ["wishing", "wishhing"], "a": 0, "why": "wish + ing = wishing. Wish ends with two consonants, s and h, so just add ing.", "miss": {"1": "Wish ends with two letters, s and h. Only one last consonant gets doubled. Just add ing."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["takeing", "taking"], "a": 1, "why": "Take ends with a silent e. Drop it, then add ing: taking.", "miss": {"0": "Take ends with a silent e. Drop the e before you add ing."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["batted", "bated"], "a": 0, "why": "Bat has a short a and one last consonant, so double the t: batted.", "miss": {"1": "Bat has a short a and ends with one t. Double the t before you add ed."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["shoutted", "shouted"], "a": 1, "why": "Shout has two vowels before the t, so just add ed: shouted.", "miss": {"0": "Shout has two vowels, o and u, before the t. Don’t double. Just add ed."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["diving", "diveing"], "a": 0, "why": "Dive ends with a silent e. Drop it, then add ing: diving.", "miss": {"1": "Dive ends with a silent e. Drop the e before you add ing."}}])),
 "miss": {"match": VOCAB_MISS_W6B,
  "morph": {"dreaming": "Cover the ing in dreaming. What word is left?", "kicking": "Cover the ing in kicking. What word is left?",
            "floating": "Cover the ing in floating. What word is left?", "ringing": "Cover the ing in ringing. What word is left?"},
  "spot": {"bakeing": "Bake ends with a silent e. The e drops before ing.", "bakking": "Bake has a long a, so the k doesn’t double. Drop the e, then add ing.",
           "swiming": "Swim has a short i and one last letter, m. Double the m before ing.", "swimeing": "Swim doesn’t end with an e. Look for the one that doubles the m.",
           "playd": "Play needs the whole ending: e, d.", "playyed": "Play ends with a vowel and y. Don’t double. Just add ed.",
           "joged": "Jog has a short o and one last letter, g. Double the g before ed.", "jogeed": "Jog doesn’t end with an e. Look for the one that doubles the g.",
           "gram1": "That word isn’t a name. Which word names one special state?", "gram2": "That word isn’t a name. Which word names one special person?",
           "gram3": "That word isn’t a name. Which word names one special day?", "gram4": "That word isn’t a name. Which word names one special city?",
           "My": "My starts the sentence, so it has a capital. But it isn’t a name. Which word names one special place?",
           "Our": "Our starts the sentence, so it has a capital. But it isn’t a name. Which word names one special day?",
           "The": "The starts the sentence, so it has a capital. But it isn’t a name. Which word names one special person?",
           "carrier": "A carrier could be any mail carrier. Which word is a person’s name?", "postcard": "A postcard could be any postcard. Which word is a person’s name?",
           "uncle": "Uncle could be anyone’s uncle here. Which word names one special city?", "post": "Post office could be any post office. Which word names one special day?",
           "letter": "Letter could be any letter. Which word names one special state?"}},
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "We go to the library every tuesday. Which word needs a capital?", "opts": [
   {"t": "tuesday", "ok": True, "why": "Yes! Days of the week are names, so Tuesday gets a capital."},
   {"t": "library", "ok": False, "why": "Library could be any library. It isn’t a name. Which word names one special day?"},
   {"t": "every", "ok": False, "why": "Every isn’t a name. Which word names one special day of the week?"}]},
  {"id": "ww", "q": "Which greeting is written the right way?", "opts": [
   {"t": "Dear Grandma,", "ok": True, "why": "Yes! Dear has a capital, Grandma has a capital, and a comma comes after the name."},
   {"t": "dear Grandma,", "ok": False, "why": "Look at the very first letter. A greeting starts with a capital: Dear."},
   {"t": "Dear Grandma.", "ok": False, "why": "Look at the very end. A greeting ends with a comma, not a period."}]}],
 "demo": {"title": "Clara fixes her heading", "doc": "october 3\n\ndear Stanley!", "moves": [
   {"who": "clara", "act": "none", "say": "I started my letter, Opti. But you said my heading is missing some things."},
   {"who": "opti", "act": "highlight", "find": "october 3", "say": "The heading needs your address, so Stanley knows where to write back. It needs the whole date, too, with the year."},
   {"who": "clara", "act": "replace", "find": "october 3", "text": "12 Oak Lane\nOrlando, FL 32801\nOctober 3, 2026", "say": "My street goes on the first line. My city, state and ZIP code go on the next line. October is a month, so it gets a capital. And I added the year, with a comma after the day."},
   {"who": "opti", "act": "highlight", "find": "Orlando, FL", "say": "Look at the comma between Orlando and F L. A comma goes between a city and its state."},
   {"who": "clara", "act": "replace", "find": "dear Stanley!", "text": "Dear Stanley,", "say": "Now my greeting. Dear gets a capital letter. And a greeting ends with a comma, not an exclamation mark."}],
  "end": "Now it’s your turn. Write your heading on three lines. Skip a line. Then write your greeting.",
  "ask": {"who": "clara", "q": "What will your greeting say?", "opts": [
   {"t": "Dear and a name", "reply": "Great. Don’t forget the comma after the name."},
   {"t": "Dear and a family word, like Dear Grandpa", "reply": "Nice. Grandpa is used like a name there, so it gets a capital."},
   {"t": "Hi and a name", "reply": "That works for a friendly letter too! Most letters use Dear, but Hi is friendly. Put a comma after the name."},
   {"t": "I’m not sure yet", "reply": "Look back at your plan. Who did you pick? Write Dear, then their name, then a comma."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My heading and greeting", "glasses": ["capital", "i"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My heading and greeting", "min": 15, "items": [
   "My heading has an address and the date.", "A comma goes between my city and state, and between the day and the year.", "My greeting starts with a capital and ends with a comma."],
  "next": "Next time, you’ll write the body of your letter."},
 "helper": {"idle": W6["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "Look for the words First, Next and Then in the article. Each one starts a new step."},
   {"find": "Daily Oral", "say": "Look for names: people, places and days of the week. Each one gets a capital."},
   {"find": "Poetry", "say": "Read it like you are the letter. Where did you go?"},
   {"find": "Morphology", "say": "Cover the ing with your finger. The word that’s left is the base word."},
   {"find": "Vocabulary", "say": "Think about the trip a letter takes. Which job or step does each word name?"},
   {"find": "Grammar", "say": "Ask: is this the name of one special person, place or day? If yes, it’s the proper noun."},
   {"find": "Spelling", "say": "Find the base word first. Does it end with a silent e? Does it have one short vowel and one last letter?"},
   {"find": "Send the Letter", "say": "Read both choices out loud. You can scroll up to look at the rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about what a card looks like with no envelope."},
   {"find": "Manners Watch", "say": "Think about how each person treats someone else, or someone else’s things."},
   {"find": "Article Thinking", "say": "Look back at the article. Find the words First, Next and Then."},
   {"find": "Writer", "say": "Look at Clara’s heading. Copy her shape: street, then city and state, then the date.",
    "ask": [{"q": "Do I have to use my real address?", "a": "No. You can use your own address, or make one up for practice."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today’s article explains how something happens, step by step. Good readers find the central idea, and then follow the steps in order. Little words help. For example, in a recipe: first, crack the egg. Next, stir it. Then, cook it. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Look for names. People’s names get capitals. So do days of the week. For example, Wednesday always starts with a capital W. And when a word like aunt goes with a name, like Aunt Jo, it gets a capital too. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the suffix ing tells that an action is going on. Today you’ll find the base word inside each ing word. Here’s a trick: cover the ing with your finger. For example, cover the ing in talking, and talk is left. Then match.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll match four mail words to their meanings: carrier, sort, ZIP code and deliver. You’ll see them all in today’s article. Here’s a tip: think about the trip a letter takes. For example, the person who drives the mail truck is part of that trip. Which word is a person?", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Remember, a proper noun is a name, so it starts with a capital letter. Names of days are proper nouns too. Today you’ll find the proper noun in each sentence. For example, in, We swim on Saturday, Saturday is the name of a day. Try one with me first.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. Remember the three ways to add ed or ing: just add it, drop the silent e, or double the last letter. Today you’ll pick the right spelling. Find the base word first. For example, in skating, the base word is skate. It ends with a silent e, so the e drops: s, k, a, t, i, n, g.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read a true article called How Does a Letter Travel? Read the Pause and Think question first. Stop after the part about ZIP codes, and say the steps so far, in order. Then read to the end, and look at the author’s first sentence below it.",
      "Read the question first. Then read the article."),
  mod("chq", "Article Thinking", "Now show what you understood. First, say out loud where a letter goes right after the mailbox. Then answer the two questions in full sentences. To tell steps, use first, next and then. For example: First, I brush my teeth. Next, I put on my pajamas. Then I go to bed.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll write the top of your letter. First comes the heading. That’s your address on two lines, and then the date. Then you skip a line and write the greeting. It starts with Dear, then the name, then a comma. For example: Dear Uncle Ray, with a comma after Ray. Watch Clara fix hers.",
      "Tap Opti: today’s goal and listen. Then find Heading and Greeting on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 6, 2, sorted(glob.glob(PR + 'lesson-6-[1-4]-*.html')))
    write('lesson-6-2.json', D)
