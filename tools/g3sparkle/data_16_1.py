#!/usr/bin/env python3
"""Lesson 16.1 DATA (Refresh 1, week 16 Day 1): The Tale of Despereaux, compare week: reread Chapter 4 and the start of
Chapter 16 (what Despereaux and Roscuro share). Book details checked in Planning docs/despereaux_ocr.txt (Ch. 1 =
lines 128-222, Ch. 4 = 412-494, Ch. 13 = 1278-1392, Ch. 16 = 1623-1776, Ch. 20 = 2073-2166, Ch. 22 = 2247-2305,
Ch. 40 = 4064-4195). Botticelli's lesson on hurting prisoners isn't retold. Scripts follow the five writing rules;
examples are never answers on the page or in the word game. Week 16 glossary, notes, word game and helper live here
(Days 2-4 copy them). Writer's Workshop: Compare Despereaux and Roscuro (alike and different lists)."""
import sys, os, io, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
W15 = day1(15)
GL = ["capital", "endmark", "i", "andthen"]
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "response",
 "carryLids": ["15.4"], "carryTitle": "Your explanation of how Despereaux changes",
 "connector": "Last week, you explained how Despereaux changes. This week, you put him side by side with Roscuro, the rat, and compare them. Then you celebrate finishing the book.",
 "transcripts": {"welcome": "Welcome back! This is the last week with Despereaux. This week, you’ll put Despereaux and Roscuro side by side. A mouse and a rat sound like opposites. Here’s something to watch for: what do they both love?"},
 "glossary": [
  {"w": "compare", "m": "to tell how two things are alike and how they are different"},
  {"w": "alike", "m": "the same in some way"},
  {"w": "different", "m": "not the same"},
  {"w": "perspective", "m": "how one character sees things"},
  {"w": "suffix", "m": "a word part added to the end of a word, like est in darkest"},
  {"w": "closed syllable", "m": "a syllable that ends with a consonant, so the vowel is short: nap"},
  {"w": "open syllable", "m": "a syllable that ends with a vowel, so the vowel says its name: ti in tiger"},
  {"w": "silent e syllable", "m": "a syllable that ends with a consonant and an e, so the vowel says its name: home"},
  {"w": "free verse", "m": "a poem with no rhymes and no steady beat"}],
 "sayWords": ["dreamily", "revealed", "glimmer", "longed"],
 "notes": {
  "wgrd": "Good readers compare two characters: how are they alike, and how are they different?",
  "vocab": [["dreamily", "in a happy, faraway way, like in a dream"], ["revealed", "showed something that was hidden"],
            ["glimmer", "a tiny, faint bit of light"], ["longed", "wanted something very, very much"]],
  "wordParts": "The suffix est means the most. It compares three or more things: dark, darker, darkest.",
  "grammar": "Commas have two jobs: between the talking and said (“Sit,” said Mom.), and after each thing in a list except the last (red, blue, and green).",
  "spelling": "Closed syllables end with a consonant (short vowel). Open syllables end with a vowel (long vowel). Silent e syllables end with a consonant and a quiet e (long vowel)."},
 "dol": {
  "a": {"raw": "we need cups plates and forks said dad",
        "fixed": "<strong>&ldquo;W</strong>e need cups<strong>,</strong> plates<strong>,</strong> and forks<strong>,&rdquo;</strong> said <strong>D</strong>ad<strong>.</strong>",
        "why": "Put quotation marks around the words Dad says. Cups, plates and forks are a list, so put a comma after cups and after plates. A comma goes inside the closing marks. Dad is used as a name, so it gets a capital. The sentence ends with a period."},
  "b": {"raw": "i saw a fox an owl and a deer said kim",
        "fixed": "<strong>&ldquo;I</strong> saw a fox<strong>,</strong> an owl<strong>,</strong> and a deer<strong>,&rdquo;</strong> said <strong>K</strong>im<strong>.</strong>",
        "why": "Put quotation marks around the words Kim says, and I is always a capital. A fox, an owl and a deer are a list, so put a comma after fox and after owl. A comma goes inside the closing marks. Kim is a name, so it gets a capital."}},
 "hints": {
  "mfill1": {"h1": "Cover the est at the end of kindest. Type the word that’s left.", "why": "kind + est = kindest, the most kind."},
  "mfill2": {"h1": "Cover the est at the end of softest. Type the word that’s left.", "why": "soft + est = softest, the most soft."},
  "mfill3": {"h1": "Cover the est at the end of longest. Type the word that’s left.", "why": "long + est = longest, the most long."},
  "mfill4": {"h1": "Cover the est in bravest. Brav isn’t a word. Put the e back on.", "why": "brave + est = bravest. The e at the end of brave and the e in est share."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what each one does because of the thing he loves.", "journal-q3": "… and tell where each one ends up at the end of the book."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "The Pea says the mouse is frightened, and asks her father to play music for him.", "ok": True, "why": "She notices how the little mouse feels and wants to help him."},
   {"t": "Gregory holds a lit match right in front of young Roscuro’s face.", "ok": False, "why": "It scares the young rat and burns off his whiskers."},
   {"t": "Botticelli tells young Roscuro that life is about making others suffer.", "ok": False, "why": "He teaches Roscuro to be cruel."}]},
 "wordgame": dict(W15["wordgame"], title="Light and Dark",
  sub="A mouse who loves music and a rat who loves light. Every right answer lights a candle in the castle.",
  winWeek="You lit every candle, from the dungeon to the banquet hall!",
  items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>newest</b>?", "opts": ["newe", "new"], "a": 1, "why": "new + est = newest, the most new.", "miss": {"0": "Newe isn’t a word. Cover the est. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>greatest</b> mean?", "opts": ["the most great", "more great"], "a": 0, "why": "Est means the most. The greatest is the most great of all.", "miss": {"1": "More great would be greater, with er. What does est mean?"}},
   {"title": "Pick the word", "q": "Which word means <b>the most proud</b>?", "opts": ["prouder", "proudest"], "a": 1, "why": "proud + est = proudest, the most proud of all.", "miss": {"0": "Prouder has er. It compares just two. Which word means the most?"}},
   {"title": "Fill the blank", "q": "Three dogs ran a race. Rex was the ___ of all.", "opts": ["fastest", "faster"], "a": 0, "why": "Three dogs, and Rex beat them all, so it’s fastest.", "miss": {"1": "Faster compares two. There are three dogs. Which word picks the top one?"}},
   {"title": "What kind?", "q": "What kind of syllable is the first syllable of <b>napkin</b>?", "opts": ["closed, so the a is short", "open, so the a is long"], "a": 0, "why": "Nap ends with p, a consonant. It’s closed, so the a is short.", "miss": {"1": "Say nap. Is the a long, like in cake? Look at how nap ends."}},
   {"title": "Where does it split?", "q": "How do you split <b>tiny</b> into syllables?", "opts": ["tin · y", "ti · ny"], "a": 1, "why": "Ti ends with the vowel, so the i says its name: ti · ny.", "miss": {"0": "Say it. Is the i long, like in kite? Then split right after it."}},
   {"title": "Silent e", "q": "Which word starts with a silent e syllable?", "opts": ["timeless", "timid"], "a": 0, "why": "Time ends with a consonant and an e. The i says its name, and the e is quiet: time · less.", "miss": {"1": "Timid splits ti · mid. There’s no e. Which word has a quiet e?"}},
   {"title": "Open or not?", "q": "Which word starts with an open syllable?", "opts": ["robin", "rodent"], "a": 1, "why": "Ro ends with the vowel, so the o is long: ro · dent.", "miss": {"0": "Rob ends with b, so the o in robin is short. Which one has a long o?"}}])),
 "miss": {"match": VOCAB_MISS_W16A,
  "sort": {"“Come here,” said Mom.": "Check it: a comma after the talking, inside the marks. Is anything wrong?",
           "I ate eggs, toast, and jam.": "Check it: a comma after eggs and after toast. Is anything wrong?",
           "Ben said, “I can swim.”": "Check it: a comma after said, before the talking. Is anything wrong?",
           "“We need nails, wood, and glue,” said Pa.": "Check it: commas in the list, and one after the talking. Is anything wrong?",
           "“Come here” said Mom.": "Look right after here, inside the marks. What’s missing before said?",
           "I ate eggs toast, and jam.": "Look after eggs. Each thing in the list needs a comma, except the last.",
           "Ben said “I can swim.”": "Look right after said. What mark comes before the talking starts?",
           "“We need nails, wood, and glue” said Pa.": "The list is right. Look right after glue, inside the marks. What’s missing?",
           "basket": "Split it: bas · ket. Bas ends with s, a consonant, so the a is short.",
           "picnic": "Split it: pic · nic. Pic ends with c, a consonant, so the i is short.",
           "sudden": "Split it: sud · den. Sud ends with d, a consonant, so the u is short.",
           "music": "Split it: mu · sic. Mu ends with the vowel, so the u says its name.",
           "pilot": "Split it: pi · lot. Pi ends with the vowel, so the i says its name.",
           "open": "Split it: o · pen. O ends with the vowel, so it says its name.",
           "homework": "Split it: home · work. Home has a quiet e at the end, so the o says its name.",
           "baseball": "Split it: base · ball. Base has a quiet e at the end, so the a says its name.",
           "lonely": "Split it: lone · ly. Lone has a quiet e at the end, so the o says its name."}},
 "guess": [
  {"id": "morph", "reveal": "#morphNotice", "q": "Of the three sisters, Mia is the youngest. What does est mean?", "opts": [
   {"t": "the most", "ok": True, "why": "Yes! Mia is the most young of all three."},
   {"t": "more", "ok": False, "why": "That’s what er means, and it compares just two. There are three sisters."},
   {"t": "not", "ok": False, "why": "That’s what un and non mean. Is Mia not young?"}]},
  {"id": "gram", "reveal": "#gramNotice", "q": "Which sentence has the commas right?", "opts": [
   {"t": "“I like red, blue, and green,” said Lu.", "ok": True, "why": "Yes! Commas in the list, and one after the talking, inside the marks."},
   {"t": "“I like red blue and green,” said Lu.", "ok": False, "why": "The talking is right. Count the colors. Three! Where are the commas?"},
   {"t": "“I like red, blue, and green” said Lu.", "ok": False, "why": "The list is right. Look right after green, inside the marks."}]},
  {"id": "spell", "reveal": "#spellNotice", "q": "Which word has a silent e syllable?", "opts": [
   {"t": "kit", "ok": False, "why": "Kit ends with t, so the i is short. It’s closed."},
   {"t": "kite", "ok": True, "why": "Yes! The quiet e at the end makes the i say its name."},
   {"t": "kitten", "ok": False, "why": "Kit · ten has two closed syllables. Where’s a quiet e?"}]},
  {"id": "ww", "q": "Clara’s idea: Despereaux starts his life upstairs, but Roscuro starts his life in the dungeon. Is that alike or different?", "opts": [
   {"t": "Alike", "ok": False, "why": "Upstairs and the dungeon are two different places. Look at the word but."},
   {"t": "Different", "ok": True, "why": "Yes! One starts in the light, and one starts in the dark."}]}],
 "demos": [
  {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "dark     darker     darkest", "end": "Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "darker", "say": "Here are three words. Dark. Darker means more dark. Er compares two things, like a night that’s darker than the day."},
   {"who": "opti", "act": "highlight", "find": "darkest", "say": "Darkest has e, s, t at the end. Cover it, and dark is left. Est means the most, so darkest means the most dark of all."},
   {"who": "opti", "act": "type", "find": "darkest", "text": "\ner compares two things\nest picks the most of all", "say": "So when you compare three or more things, use est to pick the one at the very top. The dungeon is the darkest place in the castle."}]},
  {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
   "doc": "He wandered through the rooms of the castle, staring dreamily at the light streaming in through the stained-glass windows.\nWhat’s happening: Despereaux’s family has given up on teaching him to be a mouse.",
   "end": "Here’s the trick. Look for a smaller word you know inside the big word. Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "dreamily", "say": "Here’s a word: dreamily. Look inside it. I see the word dream."},
   {"who": "opti", "act": "highlight", "find": "staring", "say": "Despereaux is staring at the colored light. He isn’t busy. He’s wandering and looking, the way you look when you’re daydreaming."},
   {"who": "opti", "act": "type", "find": "teaching him to be a mouse.", "text": "\ndreamily = in a happy, faraway way, like in a dream", "say": "So dreamily means in a happy, faraway way, like in a dream. The l, y tells how he stares."}]},
  {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "Grandpa Joe said bring the seeds the shovel and the hose",
   "end": "Talking and a list in one sentence? Use commas for both jobs.", "moves": [
   {"who": "clara", "act": "none", "say": "Here’s a sentence from my story. Grandpa Joe is talking, and he lists three things. It needs a lot of fixing."},
   {"who": "opti", "act": "highlight", "find": "bring the seeds the shovel and the hose", "say": "First, the talking. These are Grandpa Joe’s exact words. They need quotation marks, and a comma after said."},
   {"who": "clara", "act": "replace", "find": "said bring the seeds the shovel and the hose", "text": "said, “Bring the seeds the shovel and the hose.”", "say": "Said, comma, quotation marks, and a capital B on Bring."},
   {"who": "opti", "act": "highlight", "find": "the seeds the shovel and the hose", "say": "Now count the things he asks for. Seeds, a shovel, a hose. Three. That’s a list."},
   {"who": "clara", "act": "replace", "find": "the seeds the shovel and the hose", "text": "the seeds, the shovel, and the hose", "say": "So a comma after seeds, and a comma after shovel. Two jobs in one sentence!"}]},
  {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "cupcake",
   "end": "Look at how each syllable ends. A consonant? Closed. A vowel? Open. A consonant and a quiet e? Silent e.", "moves": [
   {"who": "opti", "act": "replace", "find": "cupcake", "text": "cup · cake", "say": "Here’s a word: cupcake. I split it into two syllables: cup, cake."},
   {"who": "opti", "act": "highlight", "find": "cup", "say": "Cup ends with p, a consonant. The p closes in the u, so it’s short. That’s a closed syllable."},
   {"who": "opti", "act": "type", "find": "cup · cake", "text": "\ncup: closed, short u\ncake: silent e, long a", "say": "Cake ends with k and an e. The e is quiet, but it makes the a say its name. That’s a silent e syllable."}]}],
 "clues": {
  "revealed": {"lead": "Despereaux is hiding in a hole in the wall, but the music pulls him out.", "clue": [
    {"t": "he was spied by the sharp-eyed Princess Pea", "ok": True, "why": "Yes! The princess can see him now. He came out of hiding."},
    {"t": "in no time at all", "ok": False, "why": "That tells how fast it happened. Look for what happens because of it."},
    {"t": "because of this", "ok": False, "why": "That points back to the music. Look for what happens next."}],
   "mean": [
    {"t": "Showed something that was hidden", "ok": True, "why": "Yes! Check the card."},
    {"t": "Hid even better", "ok": False, "why": "If he hid better, could the Pea see him? Look at your clue."},
    {"t": "Ran away fast", "ok": False, "why": "The Pea spots him. Look at your clue."}]},
  "glimmer": {"lead": "Roscuro has seen light for the first time, and now he wants more.", "clue": [
    {"t": "on the lookout for light", "ok": True, "why": "Yes! A glimmer is a kind of light, a very small one."},
    {"t": "in the darkness of the dungeon", "ok": False, "why": "That tells where he is. Look for what he’s searching for."},
    {"t": "He was always", "ok": False, "why": "That tells how often. Look for what he’s searching for."}],
   "mean": [
    {"t": "A tiny, faint bit of light", "ok": True, "why": "Yes! Check the card."},
    {"t": "A loud noise", "ok": False, "why": "Is Roscuro listening or looking? Look at your clue."},
    {"t": "A big, bright fire", "ok": False, "why": "The sentence says the smallest glimmer. Is that big?"}]},
  "longed": {"lead": "Roscuro can’t stop thinking about light.", "clue": [
    {"t": "the only thing that gave life meaning", "ok": True, "why": "Yes! If light is the only thing that matters to him, he must want it very much."},
    {"t": "His rat soul", "ok": False, "why": "That tells who is doing it. Look for how much light matters to him."},
    {"t": "he began to think", "ok": False, "why": "That tells that he’s thinking. Look for what he thinks about light."}],
   "mean": [
    {"t": "Wanted something very, very much", "ok": True, "why": "Yes! Check the card."},
    {"t": "Didn’t care about something", "ok": False, "why": "Light is the only thing that matters to him. Look at your clue."},
    {"t": "Was afraid of something", "ok": False, "why": "Is he afraid of light, or does he want it? Look at your clue."}]}},
 "rules": {
  "morph": {"rule": "Est means the most. Use it to compare three or more things.", "ex": "dark, darker, darkest"},
  "vocab": {"rule": "Look for a smaller word you know inside the big word.", "ex": "dreamily → dream"},
  "gram": {"rule": "Commas have two jobs: between the talking and said, and after each thing in a list except the last.", "ex": "said, “Bring the seeds, the shovel, and the hose.”"},
  "spell": {"rule": "Closed ends with a consonant (short). Open ends with a vowel (long). Silent e ends with a consonant and a quiet e (long).", "ex": "cup · cake"}},
 "demo": {"title": "Clara makes two lists", "doc": "Alike:\nDifferent:", "moves": [
   {"who": "clara", "act": "none", "say": "This week I’m comparing Despereaux and Roscuro. First, I make two lists: how they’re alike, and how they’re different."},
   {"who": "clara", "act": "type", "find": "Alike:", "text": " Both love light. (Chapters 1 and 16)", "say": "Alike: both of them love light. Baby Despereaux smiles at it in Chapter 1, and Roscuro falls in love with it in Chapter 16."},
   {"who": "opti", "act": "highlight", "find": "Alike:", "say": "Good. What else is the same? Think about how other characters treat them."},
   {"who": "clara", "act": "type", "find": "(Chapters 1 and 16)", "text": " Both get hurt by others. (Chapters 13 and 20)", "say": "Both get hurt. Despereaux’s own brother takes him to the dungeon, and the Pea calls Roscuro a rat."},
   {"who": "clara", "act": "type", "find": "Different:", "text": " Despereaux forgives, but Roscuro wants revenge. (Chapters 22 and 40)", "say": "Different: Despereaux forgives his father, but Roscuro wants revenge."},
   {"who": "opti", "act": "highlight", "find": "but", "say": "See the word but? It shows the two characters going different ways."}],
  "end": "Now it’s your turn. Write two ways they’re alike and two ways they’re different, with a chapter for each.",
  "ask": {"who": "clara", "q": "Which list will be easier for you?", "opts": [
   {"t": "Alike", "reply": "Good. Start with what they both love."},
   {"t": "Different", "reply": "Nice. Think about where each one starts, and what each one chooses."},
   {"t": "Both the same", "reply": "Great. Fill in one of each, then go back for more."},
   {"t": "I’m not sure yet", "reply": "Think about Chapter 1 and Chapter 16. What do they both see and love?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My alike and different lists", "glasses": GL, "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My alike and different lists", "min": 50, "items": [
   "I wrote two ways they’re alike.", "I wrote two ways they’re different.", "I wrote a chapter for each one."],
  "next": "Next time, you’ll turn your lists into a paragraph."},
 "helper": {"idle": W15["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "Think about what Despereaux loves and what Roscuro loves. Are they so different?",
    "ask": [{"q": "How do I compare?", "a": "Ask two questions: how are they the same, and how are they different? For example: Cats and dogs are both pets, but cats meow and dogs bark."}]},
   {"find": "Daily Oral", "say": "Find the talking first, then the list. Each one needs its own commas."},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Cover the est at the end. If the word that’s left looks strange, try putting an e back.",
    "ask": [{"q": "When do I use er, and when do I use est?", "a": "Er compares two things: bigger than my brother. Est picks the top of three or more: the biggest in my class."}]},
   {"find": "Vocabulary", "say": "Read the What’s happening line first. Then look for a clue in the sentence."},
   {"find": "Grammar", "say": "Check two things: the talking, and any list. Does each have its commas?"},
   {"find": "Spelling", "say": "Look at how the first syllable ends. A consonant, a vowel, or a consonant and a quiet e?"},
   {"find": "Light and Dark", "say": "Read both choices out loud. You can scroll up to look at today’s rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s in Chapter 4. In Chapter 16, stop when Roscuro talks about light."},
   {"find": "Kindness Watch", "say": "Ask: is this really kind, or does it only look kind?"},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 4 and 16. Find what each character loves, and where he starts out."},
   {"find": "Writer", "say": "Two lists: alike and different. Write a chapter next to each idea.",
    "ask": [{"q": "What if I can only think of one?", "a": "Think about what they love, how others treat them, and what they choose at the end. That’s three ideas already."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] This week, you’ll compare two characters, Despereaux and Roscuro. To compare, ask how they’re alike and how they’re different. For example, a cat and a dog are both pets, but one purrs and one barks. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. This week, the sentences have talking and lists, so the commas have two jobs. For example: Pass the salt, please, said Grandpa, with quotation marks around the talking. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll learn the suffix e, s, t. It means the most. For example: a mountain, a hill and a bump. The mountain is the highest, the most high of all three. Watch me compare three words. Then you’ll find some base words.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll learn four words from Chapters 4 and 16. Here’s a detective trick: look for a smaller word you know inside the big word. For example, in the word thankful, I see thank. Watch me try dreamily.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll review commas. They have two jobs. One job: a comma goes between the talking and said, like this: Let’s eat, said Dad. The other job: a comma goes after each thing in a list. Watch Clara fix a sentence that needs both.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll name three kinds of syllables. Look at how the syllable ends. For example, hat ends with t, so it’s closed and the a is short. But go ends with o, so it’s open and the o says its name. Watch me try a long word.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll reread Chapter 4 and the start of Chapter 16. Chapter 4 is when Despereaux finds the music and the princess. In Chapter 16, Roscuro sees light for the first time. Read the Pause and Think question first. It’s in Chapter 4. Stop there and say your answer out loud.",
      "Read the question first. Then reread Chapter 4 and the start of Chapter 16."),
  mod("chq", "Chapter Thinking", "Now show what you noticed. First, say out loud what Roscuro sees that makes him love light. Then answer the two questions in full sentences. When you compare, use both for what’s the same, and but for what’s different. For example: Both twins love soccer, but Max plays goalie and Sam plays forward.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] This week, you’ll write a paragraph comparing Despereaux and Roscuro. Today, you make two lists: how they’re alike, and how they’re different. For example, if you compared pizza and tacos, you could say both are yummy, but one is round and one is folded. Watch Clara make her lists.",
      "Tap Opti: today’s goal and listen. Then find Alike and Different on the path below. That’s your step today.", "Opti: today’s goal")]}
}
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-16-1-teach-" + m["id"]

def _check_clues():
    import re, html as H
    pg = io.open(PR + 'lesson-16-1-despereaux.html', encoding='utf-8').read()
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
    check_mail(D, 16, 1, sorted(glob.glob(PR + 'lesson-16-[1-4]-*.html')))
    write('lesson-16-1.json', D)
