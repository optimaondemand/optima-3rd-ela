#!/usr/bin/env python3
"""Lesson 6.1 DATA (Refresh 1, week 6 Day 1): What Is a Map? + meet the friendly letter. The article is written for
the course (r_6_1.py). Clara's letter to Stanley is true to Flat Stanley Ch. 2 (mailed to California by airmail,
lines 129-137). Scripts follow the five writing rules; examples are never answers on the page or in the word game.
Week 6 glossary, notes and helper live here (Days 2-4 copy them)."""
import sys, os, io, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W5 = day1(5)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
LETTER = "12 Oak Lane\nOrlando, FL 32801\nOctober 3, 2026\n\nDear Stanley,\n\nI heard you traveled all the way to California inside an envelope! What was it like to fly airmail? I have always wanted to visit California.\n\nYour friend,\nClara"
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "letter",
 "carryLids": [],
 "connector": "Last week you published your true story. This week you’ll read true articles about maps and mail, and you’ll write a friendly letter to someone you know.",
 "transcripts": {"welcome": "Welcome to week 6! You finished Flat Stanley and published your true story. This week you’ll read four short true articles, about maps, mail and letters. And you’ll write a real friendly letter. Today it’s maps. Here’s something to think about: how could a map help you find a park you’ve never been to?"},
 "glossary": [
  {"w": "article", "m": "a short piece of writing that gives true facts about a topic"},
  {"w": "central idea", "m": "the one big point a whole article is about"},
  {"w": "detail", "m": "a fact that supports the central idea"},
  {"w": "suffix", "m": "a word part added to the end of a word, like ing in jumping"},
  {"w": "common noun", "m": "a word for any person, place or thing, like city"},
  {"w": "proper noun", "m": "the name of one special person, place or thing, like Orlando; it starts with a capital letter"},
  {"w": "base word", "m": "the word you start with before you add an ending"},
  {"w": "friendly letter", "m": "a letter to someone you know, with five parts: heading, greeting, body, closing and signature"}],
 "sayWords": ["scale", "compass rose", "key", "symbol"],
 "notes": {
  "wgrd": "Good readers find the central idea, the one big point an article is about. Then they find the details, the facts that support it.",
  "vocab": [["scale", "the part of a map that shows how far apart real places are"], ["compass rose", "the part of a map that shows north, south, east and west"],
            ["key", "the box on a map that tells what each symbol means"], ["symbol", "a small picture or mark that stands for something else"]],
  "wordParts": "The suffix ing goes on the end of an action word. It tells that the action is going on: I am reading.",
  "grammar": "A common noun names any person, place or thing, like city. A proper noun names one special one, like Orlando, and starts with a capital letter.",
  "spelling": "Before you add ed or ing, look at the end of the word. Silent e? Drop it: hope, hoping. One short vowel and one last consonant? Double it: run, running. Anything else? Just add it: walk, walked."},
 "dol": {
  "a": {"raw": "my cousin lives in austin texas",
        "fixed": "<strong>M</strong>y cousin lives in <strong>A</strong>ustin<strong>,</strong> <strong>T</strong>exas<strong>.</strong>",
        "why": "My starts the sentence, so it needs a capital. Austin is a city and Texas is a state, so both are names. A comma goes between a city and its state, and a period ends the sentence."},
  "b": {"raw": "my aunt sent me a map of ohio",
        "fixed": "<strong>M</strong>y aunt sent me a map of <strong>O</strong>hio<strong>.</strong>",
        "why": "My starts the sentence. Ohio is the name of a state, so it gets a capital. Aunt and map aren’t names here, so they stay small."}},
 "hints": {
  "fill1": {"h1": "Put ing on the end of jump. Say the new word out loud.", "why": "jump + ing = jumping, like: The frog is jumping."},
  "fill2": {"h1": "Put ing on the end of sing. Say the new word out loud.", "why": "sing + ing = singing, like: We are singing."},
  "fill3": {"h1": "Put ing on the end of fold. Say the new word out loud.", "why": "fold + ing = folding, like: Dad is folding the towels."},
  "fill4": {"h1": "Put ing on the end of rest. Say the new word out loud.", "why": "rest + ing = resting, like: The cat is resting."}},
 "flags": {"journal-q2": {"quote": False, "count": 1}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and name two details from the article that support it.", "journal-q3": "… and tell which kind of map you would use it on."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Clara starts her letter with Dear Stanley.", "ok": True, "why": "Saying hello to someone by name is a polite way to start a letter."},
   {"t": "Clara asks Stanley what it was like to fly airmail.", "ok": True, "why": "Asking about someone’s news shows you care about them."},
   {"t": "A boy borrows his sister’s map and leaves it out in the rain.", "ok": False, "why": "That isn’t careful with someone else’s things. He should keep it safe and give it back."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "Next time, you’ll read how a letter travels. How long can a letter take to cross the whole country?",
  "opts": ["About one hour", "Up to five days", "About one year"]},
 "wordgame": dict(W5["wordgame"], title="Send the Letter", sub="Every right answer adds a stamp to your letter.",
  todo="Read the question. Tap the answer you think is right. A right answer adds a stamp to the envelope.",
  win="Today’s 8 stamps are on. Come back next lesson to add more.", winWeek="The envelope is full of stamps. Your letter is on its way!",
  items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>dusting</b>?", "opts": ["dust", "dusti"], "a": 0, "why": "dust + ing. The base word is dust.", "miss": {"1": "Dusti isn’t a word. Cover the ing at the end. What’s left?"}},
   {"title": "Which one is going on?", "q": "Which word tells that an action is going on?", "opts": ["yelled", "yelling"], "a": 1, "why": "Yelling ends with ing, so the yelling is going on.", "miss": {"0": "Yelled ends with ed. That tells it already happened. Which one ends with ing?"}},
   {"title": "Add the ending", "q": "Add ing to <b>look</b>.", "opts": ["looking", "lookking"], "a": 0, "why": "look + ing = looking. Look ends with o, o, k. Two vowels before the k, so you just add ing.", "miss": {"1": "Look has two vowels before the k, so the k doesn’t double. Just add ing."}},
   {"title": "Find the base word", "q": "What is the base word in <b>playing</b>?", "opts": ["plai", "play"], "a": 1, "why": "play + ing. The base word is play.", "miss": {"0": "Plai isn’t a word. Cover the ing. What real word is left?"}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["smileing", "smiling"], "a": 1, "why": "Smile ends with a silent e. Drop the e, then add ing: smiling.", "miss": {"0": "Smile ends with a silent e. Drop the e before you add ing."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["napped", "naped"], "a": 0, "why": "Nap has one short vowel and one last consonant, so double the p: napped.", "miss": {"1": "Nap has a short a and ends with one p. Double the p before you add ed."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["cleanned", "cleaned"], "a": 1, "why": "Clean has two vowels before the n, so just add ed: cleaned.", "miss": {"0": "Clean has two vowels, e and a, before the n. Don’t double. Just add ed."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["biking", "bikeing"], "a": 0, "why": "Bike ends with a silent e. Drop it, then add ing: biking.", "miss": {"1": "Bike ends with a silent e. Drop the e before you add ing."}}])),
 "miss": {"match": VOCAB_MISS_W6A,
  "sort": {"Arizona": "Arizona is the name of one special state. Names go in the special-one column.",
           "Japan": "Japan is the name of one special country. Names go in the special-one column.",
           "Oregon": "Oregon is the name of one special state. Names go in the special-one column.",
           "Texas": "Texas is the name of one special state. Names go in the special-one column.",
           "river": "River could be any river. It isn’t a name, so it’s a common noun.",
           "country": "Country could be any country. It isn’t a name, so it’s a common noun.",
           "city": "City could be any city. It isn’t a name, so it’s a common noun.",
           "mountain": "Mountain could be any mountain. It isn’t a name, so it’s a common noun.",
           "looked": "Find the base word: look. Did look change before ed went on?", "fishing": "Find the base word: fish. Did fish change before ing went on?",
           "rained": "Find the base word: rain. Did rain change before ed went on?", "helping": "Find the base word: help. Did help change before ing went on?",
           "baked": "Find the base word: bake. It ends with a silent e. Is that e still there?", "hiding": "Find the base word: hide. It ends with a silent e. Is that e still there?",
           "skated": "Find the base word: skate. It ends with a silent e. Is that e still there?", "riding": "Find the base word: ride. It ends with a silent e. Is that e still there?",
           "stopped": "Find the base word: stop. Count the p’s in stopped.", "sitting": "Find the base word: sit. Count the t’s in sitting.",
           "hugged": "Find the base word: hug. Count the g’s in hugged.", "running": "Find the base word: run. Count the n’s in running."}},
 "guess": [
  {"id": "morph", "reveal": "#morphNotice", "q": "Read these: The dog is barking. The baby is sleeping. What does ing tell you?", "opts": [
   {"t": "The action is going on.", "ok": True, "why": "Yes! The barking and the sleeping are going on. That’s what ing tells you."},
   {"t": "The action is all done.", "ok": False, "why": "An ending like ed tells it’s done, like barked. Read it again: the dog is barking. Is it still going on?"},
   {"t": "There is more than one.", "ok": False, "why": "An s at the end tells more than one, like dogs. Ing goes on action words. What does it tell about the action?"}]},
  {"id": "gram", "reveal": "#gramNotice", "q": "my aunt lives in denver. Which word needs a capital because it’s a name?", "opts": [
   {"t": "denver", "ok": True, "why": "Yes! Denver is the name of one special city, so it gets a capital: Denver."},
   {"t": "aunt", "ok": False, "why": "Aunt could be anybody’s aunt. It isn’t her name. Which word names one special place?"},
   {"t": "lives", "ok": False, "why": "Lives tells what she does. It isn’t a name. Which word names one special place?"}]},
  {"id": "spell", "reveal": "#spellNotice", "q": "Shine ends with a silent e. How do you spell shine + ing?", "opts": [
   {"t": "shining", "ok": True, "why": "Yes! Drop the silent e, then add ing: s, h, i, n, i, n, g."},
   {"t": "shineing", "ok": False, "why": "The silent e has to go before you add ing. Take it off, then add ing."},
   {"t": "shinning", "ok": False, "why": "Shine has a long i, so the n doesn’t double. Drop the silent e, then add ing."}]},
  {"id": "ww", "q": "Which part of a letter is “Your friend,”?", "opts": [
   {"t": "The closing", "ok": True, "why": "Yes! The closing says goodbye, right before your name."},
   {"t": "The greeting", "ok": False, "why": "The greeting says hello at the start, like Dear Stanley. Your friend comes at the end. What part says goodbye?"},
   {"t": "The heading", "ok": False, "why": "The heading is at the top, with the address and the date. Your friend comes near the bottom. What part says goodbye?"}]}],
 "demos": [
  {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "I am sending a letter.", "end": "Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "sending", "say": "Here’s a word: sending. Let’s look at the very end of it."},
   {"who": "opti", "act": "highlight", "find": "ing", "say": "See the i, the n and the g at the end? Cover them with your finger. Send is left, and send is a real word."},
   {"who": "opti", "act": "replace", "find": "sending", "text": "send + ing", "say": "So the word has two parts: the base word send, plus the suffix ing."},
   {"who": "opti", "act": "type", "find": "a letter.", "text": "\nI am doing it right now!", "say": "Ing tells that the action is going on. I am sending a letter means I’m doing it right now. I haven’t finished yet."}]},
  {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
   "doc": "The scale helps you figure out real distances. For example, one inch on the map might stand for one mile.",
   "end": "Here’s the trick. Read the sentences around the word, and look for an example. Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "scale", "say": "Here’s a word from today’s article: scale. On a map, what could a scale be?"},
   {"who": "opti", "act": "highlight", "find": "figure out real distances", "say": "The sentence tells what it does. It helps you figure out real distances. A distance is how far it is from one place to another."},
   {"who": "opti", "act": "highlight", "find": "one inch on the map might stand for one mile", "say": "And here’s an example. One inch on the map stands for one mile in real life. The map is small, but the real world is big."},
   {"who": "opti", "act": "type", "find": "one mile.", "text": "\nscale = the part of a map that shows how far apart real places are", "say": "So a scale shows how far apart real places are. If my house and the park are two inches apart on the map, they’re two miles apart for real."}]},
  {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "i live on oak lane in orlando.",
   "end": "A proper noun names one special person, place or thing, so it gets a capital. A common noun doesn’t.", "moves": [
   {"who": "clara", "act": "none", "say": "I wrote where I live, for my letter. But I forgot the capital letters!"},
   {"who": "opti", "act": "replace", "find": "i live", "text": "I live", "say": "The word I is always a capital. And it starts the sentence, too."},
   {"who": "clara", "act": "replace", "find": "oak lane", "text": "Oak Lane", "say": "Oak Lane is the name of my street! So both words get capitals."},
   {"who": "opti", "act": "replace", "find": "orlando", "text": "Orlando", "say": "Orlando is the name of one special city. It’s a proper noun, so it gets a capital too."},
   {"who": "opti", "act": "none", "say": "Now think about a common noun, like city. City could be any city, so it stays small. Orlando is the name of one city, so it gets a capital."}]},
  {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "walk\nhope\ndig",
   "end": "Before you add ed or ing, look at the end of the word. Then decide: just add, drop the e, or double.", "moves": [
   {"who": "opti", "act": "replace", "find": "walk", "text": "walk → walked", "say": "Walk ends with l and k. No silent e, and no short vowel with one last letter. So I just add the ending: walked."},
   {"who": "opti", "act": "replace", "find": "hope", "text": "hope → hoping", "say": "Hope ends with a silent e. Ing starts with a vowel, so the e drops off. Hope becomes hoping."},
   {"who": "opti", "act": "replace", "find": "dig", "text": "dig → digging", "say": "Dig has one short vowel, the short i, and one last letter, the g. So I double the g: digging. With one g, it would look like it has a long i."}]}],
 "clues": {
  "compass rose": {"lead": "The article is telling the four helpful parts of a map.", "clue": [
    {"t": "north, south, east and west", "ok": True, "why": "Yes! Those are the four directions. So a compass rose is about directions."},
    {"t": "The compass rose", "ok": False, "why": "That’s the word you’re figuring out. Look at the words after it. What does it show?"}],
   "mean": [
    {"t": "The part of a map that shows north, south, east and west.", "ok": True, "why": "Yes! Check the card."},
    {"t": "A flower that grows on maps.", "ok": False, "why": "Rose can be a flower, but look at your clue: north, south, east and west. That’s about directions."},
    {"t": "How far apart real places are.", "ok": False, "why": "That’s the scale. Your clue is north, south, east and west. Which meaning is about directions?"}]},
  "key": {"lead": "The article is telling the four helpful parts of a map.", "clue": [
    {"t": "what each symbol on the map means", "ok": True, "why": "Yes! The key tells what the symbols mean."},
    {"t": "on the map", "ok": False, "why": "That tells where the key is. Which words tell what the key does?"}],
   "mean": [
    {"t": "The box on a map that tells what each symbol means.", "ok": True, "why": "Yes! Check the card."},
    {"t": "A thing that opens a door.", "ok": False, "why": "That kind of key opens a lock. On a map, look at your clue: it tells what each symbol means."},
    {"t": "The name of the map.", "ok": False, "why": "That’s the title. Your clue says the key tells what each symbol means."}]},
  "symbol": {"lead": "The article is telling how a map key works.", "clue": [
    {"t": "stand for", "ok": True, "why": "Yes! A symbol stands for something else, like a tree standing for a park."},
    {"t": "tiny", "ok": False, "why": "Tiny tells the size of the tree. Which words tell what the tree does on the map?"},
    {"t": "a park", "ok": False, "why": "That’s what the tree stands for. Which two words tell what a symbol does?"}],
   "mean": [
    {"t": "A small picture or mark that stands for something else.", "ok": True, "why": "Yes! Check the card."},
    {"t": "A very small tree.", "ok": False, "why": "The tree is just one example. Your clue is stand for. Which meaning is about standing for something?"},
    {"t": "A big park.", "ok": False, "why": "The park is the real place. Your clue is stand for. Which meaning tells about the little picture?"}]}},
 "rules": {
  "morph": {"rule": "The suffix ing tells that an action is going on.", "ex": "send → sending"},
  "vocab": {"rule": "Read the sentences around the word, and look for an example.", "ex": "scale → one inch stands for one mile"},
  "gram": {"rule": "A proper noun names one special person, place or thing. It starts with a capital letter.", "ex": "I live on Oak Lane in Orlando."},
  "spell": {"rule": "Silent e? Drop it. One short vowel and one last consonant? Double it. Anything else? Just add ed or ing.", "ex": "walked, hoping, digging"}},
 "demo": {"title": "Clara’s friendly letter", "doc": LETTER, "moves": [
   {"who": "opti", "act": "none", "say": "This is a friendly letter. Clara wrote it to Stanley. It has five parts, and each part has a job."},
   {"who": "opti", "act": "highlight", "find": "October 3, 2026", "say": "At the top is the heading. It has Clara’s address and the date she wrote the letter. That way, Stanley knows where to write back."},
   {"who": "opti", "act": "highlight", "find": "Dear Stanley,", "say": "Next is the greeting. It says hello. It starts with Dear, then the name, then a comma."},
   {"who": "opti", "act": "highlight", "find": "What was it like to fly airmail?", "say": "The middle is the body. That’s where Clara shares her news and asks Stanley a question."},
   {"who": "opti", "act": "highlight", "find": "Your friend,", "say": "Then comes the closing. It says goodbye, and it ends with a comma."},
   {"who": "clara", "act": "highlight", "find": "Clara", "say": "And last is my signature. That’s just my name, under the closing."}],
  "end": "Now plan your own letter. Who will you write to? What will you tell them, and what will you ask?",
  "ask": {"who": "clara", "q": "Who will you write your letter to?", "opts": [
   {"t": "Someone in my family", "reply": "Nice. Family members love getting letters. Think of news they haven’t heard yet."},
   {"t": "A friend", "reply": "Fun! Think of something you did together, or something new you want to tell them."},
   {"t": "A character from a book", "reply": "Like me writing to Stanley! Ask them a question about their story."},
   {"t": "I’m not sure yet", "reply": "Think of someone who would smile when they open the mailbox. Start with them."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My letter plan", "glasses": [], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My letter plan", "min": 15, "items": [
   "I wrote who my letter is for.", "I wrote two things I want to tell them.", "I wrote one question I want to ask them."],
  "next": "Next time, you’ll write the heading and the greeting."},
 "helper": {"idle": W5["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "Ask: what is the whole article about? That’s the central idea."},
   {"find": "Daily Oral", "say": "Look for names of cities and states. Put a comma between a city and its state."},
   {"find": "Copywork", "say": "Copy one word at a time. Look back after each word to check it."},
   {"find": "Morphology", "say": "Say the word with ing on the end. Does it sound like it’s going on right now?",
    "ask": [{"q": "Do I change the word before I add ing?", "a": "Not today. All four words just get ing on the end."}]},
   {"find": "Vocabulary", "say": "Read the What’s happening line first. Then look for the clue in the sentence."},
   {"find": "Grammar", "say": "Ask: could this word name any one, or just one special one? Names get capitals."},
   {"find": "Spelling", "say": "Cover the ending. Find the base word. Did it lose an e, or get a double letter?"},
   {"find": "Send the Letter", "say": "Read both choices out loud. You can scroll up to look at today’s rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about how far a letter might have to go."},
   {"find": "Manners Watch", "say": "Think about how each person treats someone else, or someone else’s things."},
   {"find": "Article Thinking", "say": "Look back at the article. Find the sentence that answers the question."},
   {"find": "Writer", "say": "Think of someone who would love to get mail from you. Start your plan with their name.",
    "ask": [{"q": "Do I write the letter today?", "a": "Not yet. Today you plan it. You’ll write it one part at a time this week."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] This week you’ll read true articles. Good readers look for the central idea. That’s the one big point the whole article is about. Then they look for details, the facts that prove it. For example, an article about dogs might have this central idea: dogs make good pets. A detail would be: dogs can learn to sit. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. This week, watch for names of places. A city and a state are both names, so they get capital letters. And when you write a city and its state together, a comma goes between them. For example: Boston, Massachusetts. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll learn the suffix ing. A suffix is a word part that goes on the end. Ing tells that an action is going on. For example, I am eating means I haven’t finished. I’m still chewing! Watch me take one apart. Then you’ll build some.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll learn four map words from today’s article. Here’s a detective tool: read the sentences around the word, and look for an example. For example, if an article says, a vehicle, like a car or a bus, then car and bus are examples. They tell you a vehicle is something you ride in. Watch me try scale.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll sort common nouns and proper nouns. A common noun, like lake, could be any lake. A proper noun is the name of one special one, like Lake Erie. Names get capitals, because they belong to just one. Watch Clara and me fix her sentence.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll add ed and ing to words. Sometimes the word changes first. If it ends with a silent e, the e drops off. For example, dance becomes dancing. If it has one short vowel and one last letter, you double that letter. For example, skip becomes skipping. Watch me try three words.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read a true article called What Is a Map? Read the Pause and Think question first. It’s about finding how far it is to a park. Stop after the four helpful parts of a map, and say your answer out loud. Then read to the end.",
      "Read the question first. Then read the article."),
  mod("chq", "Article Thinking", "Now show what you understood. First, say out loud what the whole article is about. Then answer the two questions in full sentences. To tell the central idea, start with: The central idea is. For example: The central idea is that bees help flowers grow.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] This week, you’ll write a friendly letter. That’s a letter to someone you know. It has five parts: the heading, the greeting, the body, the closing and the signature. Today you’ll meet all five, and you’ll plan your letter. For example, you might write to your grandpa, tell him about your new puppy, and ask him what his first pet was. Watch me show you Clara’s letter.",
      "Tap Opti: today’s goal and listen. Then find Learn the Parts on the path below. That’s your step today.", "Opti: today’s goal")]}
}
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-6-1-teach-" + m["id"]

def _check_clues():
    import re, html as H
    pg = io.open(PR + 'lesson-6-1-nonfiction-maps.html', encoding='utf-8').read()
    found = set()
    for m in re.finditer(r'<div class="decode-sentence"[^>]*>(.*?)</div>', pg, re.S):
        w = re.search(r'<strong>(.*?)</strong>', m.group(1))
        if not w or w.group(1).lower() not in D["clues"]: continue
        txt = H.unescape(re.sub(r'<[^>]+>', '', m.group(1))); found.add(w.group(1).lower())
        for o in D["clues"][w.group(1).lower()]["clue"]:
            assert o["t"] in txt, 'clue choice "%s" is not in the %s sentence: %s' % (o["t"], w.group(1), txt)
    assert found == set(D["clues"]), found

if __name__ == '__main__':
    _check_clues()
    check_mail(D, 6, 1, sorted(glob.glob(PR + 'lesson-6-[1-4]-*.html')))
    write('lesson-6-1.json', D)
