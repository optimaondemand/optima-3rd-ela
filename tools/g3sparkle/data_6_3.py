#!/usr/bin/env python3
"""Lesson 6.3 DATA (Refresh 1, week 6 Day 3): A Short History of Postcards + the body of the letter. Article facts:
Austria-Hungary issued the first government postcard in October 1869; picture postcards boomed in the early 1900s.
Scripts follow the five writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W6 = day1(6)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "letter",
 "carryLids": ["6.1", "6.2"], "carryTitle": "Your letter so far",
 "connector": "Last time, you read how a letter travels, and you wrote your heading and greeting. Today you’ll read about postcards, and you’ll write the body of your letter.",
 "transcripts": {"welcome": "Welcome back! Last time, you followed a letter from the mailbox all the way to the right house. Today you’ll read the story of postcards, from long ago until now. Here’s something to think about: why would someone send a card with no envelope?"},
 "glossary": W6["glossary"] + [{"w": "body", "m": "the biggest part of a letter, where you share news and ask questions"},
                               {"w": "time order", "m": "telling things in the order they happened, from first to last"}],
 "sayWords": ["souvenir", "collect", "popular", "message"], "notes": dict(W6["notes"], vocab=[
   ["souvenir", "something you keep to remember a place you visited"], ["collect", "to save lots of one kind of thing"],
   ["popular", "liked by lots of people"], ["message", "words you send to someone"]]),
 "dol": {
  "a": {"raw": "we got a postcard from mexico in july",
        "fixed": "<strong>W</strong>e got a postcard from <strong>M</strong>exico in <strong>J</strong>uly<strong>.</strong>",
        "why": "We starts the sentence. Mexico is the name of a country, and July is the name of a month, so they get capitals. A period ends the sentence."},
  "b": {"raw": "aunt jo sent a postcard from maine",
        "fixed": "<strong>A</strong>unt <strong>J</strong>o sent a postcard from <strong>M</strong>aine<strong>.</strong>",
        "why": "Aunt Jo is a name, so both words get capitals. Maine is the name of a state. Postcard could be any postcard, so it stays small."}},
 "hints": {
  "fill1": {"h1": "Hop has a short o and ends with one p. What happens to the p?", "why": "Double the p, then add ed: hopped."},
  "fill2": {"h1": "Wave ends with a silent e. What happens to the e?", "why": "Wave already ends with e, so just add d: waved."},
  "fill3": {"h1": "Mix ends with x. An x is never doubled. What do you do?", "why": "Just add ed: mixed. An x never gets doubled."},
  "fill4": {"h1": "Clap has a short a and ends with one p. What happens to the p?", "why": "Double the p, then add ed: clapped."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell how postcards are still used today.", "journal-q3": "… and tell where you would send a postcard from."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "A girl sends her grandma a postcard from her trip to the beach.", "ok": True, "why": "She thought of her grandma, even on vacation. That’s kind."},
   {"t": "A boy writes “Thank you for the souvenir!” on a card to his uncle.", "ok": True, "why": "Saying thank you for a gift is good manners."},
   {"t": "A boy reads his neighbor’s postcard out loud to his friends.", "ok": False, "why": "A postcard has no envelope, but the message is still for the neighbor, not for everyone."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "Next time, you’ll finish your letter. Where does your name go?",
  "opts": ["At the very top", "Under the closing", "Right after Dear"]},
 "wordgame": dict(W6["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>drinking</b>?", "opts": ["drinki", "drink"], "a": 1, "why": "drink + ing. The base word is drink.", "miss": {"0": "Drinki isn’t a word. Cover the ing. What real word is left?"}},
   {"title": "Which one is going on?", "q": "The kids are ___ at the funny dog.", "opts": ["laughing", "laughed"], "a": 0, "why": "The kids are laughing. Ing tells the laughing is going on.", "miss": {"1": "Read it out loud: the kids are laughed. Are goes with an ing word. Which one ends with ing?"}},
   {"title": "Find the base word", "q": "What is the base word in <b>packing</b>?", "opts": ["pack", "packi"], "a": 0, "why": "pack + ing. The base word is pack.", "miss": {"1": "Packi isn’t a word. Cover the ing. What’s left?"}},
   {"title": "Add the ending", "q": "Add ing to <b>count</b>.", "opts": ["countting", "counting"], "a": 1, "why": "count + ing = counting. Count ends with two consonants, n and t, so just add ing.", "miss": {"0": "Count ends with two letters, n and t. Only one last consonant gets doubled. Just add ing."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["making", "makeing"], "a": 0, "why": "Make ends with a silent e. Drop it, then add ing: making.", "miss": {"1": "Make ends with a silent e. Drop the e before you add ing."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["grined", "grinned"], "a": 1, "why": "Grin has a short i and one last consonant, so double the n: grinned.", "miss": {"0": "Grin has a short i and ends with one n. Double the n before you add ed."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["mailed", "mailled"], "a": 0, "why": "Mail has two vowels before the l, so just add ed: mailed.", "miss": {"1": "Mail has two vowels, a and i, before the l. Don’t double. Just add ed."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["saveing", "saving"], "a": 1, "why": "Save ends with a silent e. Drop it, then add ing: saving.", "miss": {"0": "Save ends with a silent e. Drop the e before you add ing."}}])),
 "miss": {"match": VOCAB_MISS_W6C,
  "spot": {"king": "Cover the ing in king. Just k is left, and k isn’t a word. So that ing is just letters.",
           "thing": "Cover the ing in thing. Th is left, and that isn’t a word. So that ing is just letters.",
           "bring": "Cover the ing in bring. Br is left. That isn’t a word, so that ing is just letters.",
           "spring": "Cover the ing in spring. Spr is left. That isn’t a word, so that ing is just letters.",
           "string": "Cover the ing in string. Str is left. That isn’t a word, so that ing is just letters.",
           "sting": "Cover the ing in sting. St is left. That isn’t a word, so that ing is just letters.",
           "swing": "Cover the ing in swing. Sw is left. That isn’t a word, so that ing is just letters.",
           "wing": "Cover the ing in wing. Just w is left, and w isn’t a word. So that ing is just letters.",
           "gram1": "That word doesn’t need a capital. Look for the name of a state.", "gram2": "That word doesn’t need a capital. Look for the name of a day.",
           "gram3": "That word doesn’t need a capital. Look for the dog’s name.", "gram4": "That word doesn’t need a capital. Look for the name of a month.",
           "My": "My already has its capital. Look for a name that’s still small.", "The": "The already has its capital. Look for a name that’s still small.",
           "Our": "Our already has its capital. Look for a name that’s still small.", "We": "We already has its capital. Look for a name that’s still small.",
           "dog": "Dog could be any dog, so it stays small. What is this dog’s name?", "beach": "Beach could be any beach, so it stays small. Which word names a month?",
           "card": "Card could be any card, so it stays small. Which word names a day?", "cousin": "Cousin isn’t a name here. Which word names a state?"}},
 "guess": [
  {"id": "ww", "q": "Which sentence asks the reader a question?", "opts": [
   {"t": "Did you see the ocean in California?", "ok": True, "why": "Yes! It asks the reader something, and it ends with a question mark. Now they’ll want to write back."},
   {"t": "I saw the ocean last summer.", "ok": False, "why": "That shares news. It ends with a period. Which one asks the reader something?"},
   {"t": "California has lots of beaches.", "ok": False, "why": "That’s a fact. It ends with a period. Which one asks the reader something?"}]}],
 "demo": {"title": "Clara grows her body", "doc": "I heard about your trip. It sounds fun.", "moves": [
   {"who": "clara", "act": "none", "say": "I wrote the body of my letter, Opti. It’s two sentences. Is that enough?"},
   {"who": "opti", "act": "highlight", "find": "It sounds fun.", "say": "Stanley will read it and wonder, what else? A body shares news, tells how you feel and asks a question."},
   {"who": "clara", "act": "replace", "find": "I heard about your trip.", "text": "I heard you traveled all the way to California inside an envelope!", "say": "First, I’ll tell exactly what I heard. That’s more interesting than just, your trip."},
   {"who": "clara", "act": "replace", "find": "It sounds fun.", "text": "What was it like to fly airmail?", "say": "Then I’ll ask him a question, so he’ll want to write back."},
   {"who": "clara", "act": "type", "find": "airmail?", "text": " I have always wanted to visit California.", "say": "And I’ll tell him how I feel. I really do want to go there."},
   {"who": "opti", "act": "highlight", "find": "What was it like to fly airmail?", "say": "Now Stanley gets news, a feeling and a question. That’s a body he’ll love to read."}],
  "end": "Now it’s your turn. Look at your plan. Write at least three sentences: your news, how you feel and a question.",
  "ask": {"who": "clara", "q": "What news will you share in your letter?", "opts": [
   {"t": "Something I did", "reply": "Great. Tell where you were and one thing you saw or heard."},
   {"t": "Something new in my life", "reply": "Fun! A new pet, a new friend, a new skill. Your reader will want to know."},
   {"t": "Something I’m excited about", "reply": "Nice. Tell what’s coming, and why you can’t wait."},
   {"t": "I’m not sure yet", "reply": "Look back at your plan. You wrote two things to tell. Start with one of them."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "The body of my letter", "glasses": ["capital", "endmark", "i", "repeat"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "The body of my letter", "min": 20, "items": [
   "I wrote at least three sentences.", "I shared some news or told how I feel.", "I asked my reader a question."],
  "next": "Next time, you’ll add the closing and signature, and check your whole letter."},
 "helper": {"idle": W6["helper"]["idle"], "spots": [
   {"find": "Daily Oral", "say": "Look for names of places and months. Each one gets a capital."},
   {"find": "Copywork", "say": "Copy one word at a time. Look back after each word to check it."},
   {"find": "Morphology", "say": "Cover the ing. If a real word is left, ing is a real ending."},
   {"find": "Vocabulary", "say": "Think about postcards. Which word is about keeping one from a trip?"},
   {"find": "Grammar", "say": "Look for a name of a person, pet, place, day or month that starts with a small letter."},
   {"find": "Spelling", "say": "Look at the last letters of the base word. Silent e? Short vowel and one consonant? Or neither?",
    "ask": [{"q": "Why doesn’t mix double?", "a": "The letter x never doubles. So you just add ed: mixed."}]},
   {"find": "Send the Letter", "say": "Read both choices out loud. You can scroll up to look at the rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "What Good Readers", "say": "Look for dates and time words, like 1869 and today."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about Clara’s letter."},
   {"find": "Manners Watch", "say": "Think about how each person treats someone else, or someone else’s things."},
   {"find": "Article Thinking", "say": "Look back at the dates in the article: 1869, the early 1900s and today."},
   {"find": "Writer", "say": "Look at your plan. Write one thing you want to tell them. Then ask them a question.",
    "ask": [{"q": "How long should the body be?", "a": "At least three sentences. More is great if you have more to say."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("dol", "Daily Oral", "Let’s fix a sentence. Look for names of places and months. Months are names, so each one gets a capital. For example, March starts with a capital M. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Some words end with the letters i, n, g, but that isn’t the suffix ing. Here’s how to tell. Cover the ing. If a real word is left, it’s a suffix. For example, cover the ing in planting, and plant is left, so it’s real. Cover the ing in fling, and f l is left, so it’s just letters.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll match four postcard words to their meanings: souvenir, collect, popular and message. You’ll see them in today’s article. Here’s a tip: try each meaning in a sentence. For example, if a song is popular, lots and lots of people like it.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Each sentence today has one name that forgot its capital letter. Your job is to find it. Names of people, pets, places, days and months all get capitals. For example, if I wrote, my cat whiskers, the name Whiskers needs a capital W.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll add ed to four words, and then you’ll explain the rule. Look at the end of each word. Silent e? Just add d. One short vowel and one last letter? Double it. For example, pat becomes patted. Watch out for x. The letter x never doubles.", G, "Opti: today’s goal"),
  mod("wgrd", "What Good Readers", "[warmly] Today’s article tells the story of postcards, from long ago until now. That’s called time order. Good readers look for dates and time words. For example, an article about bikes might say, in 1870, bikes had a giant front wheel. Today, both wheels are the same size. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read a true article called A Short History of Postcards. Read the Pause and Think question first. Stop after the part about picture postcards, and say how they were different from the first ones. Then read to the end, and look at the author’s sentence about trading cards.",
      "Read the question first. Then read the article."),
  mod("chq", "Article Thinking", "Now show what you understood. First, say out loud when and where the first government postcards were sold. Then answer the two questions in full sentences. To show a change, try: at first, and later. For example: At first, phones had cords. Later, phones fit in a pocket.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll write the body of your letter. That’s the biggest part. Share your news, tell how you feel and ask your reader a question. A question is important, because it gives them something to write back about. For example: Guess what? We got a puppy! I’m so happy. What should we name her? Watch Clara grow her body.",
      "Tap Opti: today’s goal and listen. Then find Body on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 6, 3, sorted(glob.glob(PR + 'lesson-6-[1-4]-*.html')))
    write('lesson-6-3.json', D)
