#!/usr/bin/env python3
"""Lesson 8.1 DATA (Refresh 1, week 8 Day 1): The Tale of Despereaux, Chapters 1-2. Book details checked in
Planning docs/despereaux_ocr.txt, Chapters 1-2 only (lines 128-291). Scripts follow the five writing rules; examples are
never answers on the page or in the word game. Week 8 glossary, notes, word game and helper live here (Days 2-4 copy
them). First week of the made-up story (fictional narrative): Seed Ideas. Clara's character is Wren, from the old page."""
import sys, os, io, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
HELPER_IDLE = day1(7)["helper"]["idle"]
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "seed",
 "connector": "Last week you published your travel guide. This week you start a new book, The Tale of Despereaux, and a new story that you make up yourself.",
 "transcripts": {"welcome": "Welcome to week 8! Today you’ll start a brand-new book, The Tale of Despereaux. It’s about a very small mouse with very big ears, who lives in a castle. Here’s something to watch for: the first things an author tells you about a character are clues. What do you find out about Despereaux first?"},
 "glossary": [
  {"w": "character", "m": "a person or animal in a story"},
  {"w": "introduce", "m": "to tell about someone for the first time"},
  {"w": "unusual", "m": "not like everyone else"},
  {"w": "suffix", "m": "a word part added to the end of a word, like less in fearless"},
  {"w": "singular", "m": "a noun that names one: cat"},
  {"w": "plural", "m": "a noun that names more than one: cats"},
  {"w": "silent e", "m": "an e at the end of a word that you don’t say"},
  {"w": "litter", "m": "all the babies a mother animal has at one time"}],
 "sayWords": ["sickly", "ridiculous", "disappointment", "determined"],
 "notes": {
  "wgrd": "Good readers notice how an author introduces a character. The first things the author tells you are clues about who that character is.",
  "vocab": [["sickly", "sick a lot of the time"], ["ridiculous", "so silly or strange that it’s hard to believe"],
            ["disappointment", "a sad feeling when things don’t turn out the way you hoped"], ["determined", "not giving up, even when something is hard"]],
  "wordParts": "The suffix less means without: sleep + less = sleepless, without sleep.",
  "grammar": "A singular noun names one (a cat). A plural noun names more than one (two cats). After s, x, ch or sh, add es (buses). A few change their middle (man, men).",
  "spelling": "When a word ends in a silent e, look at the ending. A vowel ending drops the e (hope, hoping). A consonant ending keeps it (hope, hopeful)."},
 "dol": {
  "a": {"raw": "max found three snakes and two mouses in the shed",
        "fixed": "<strong>M</strong>ax found three snakes and two <strong>mice</strong> in the shed<strong>.</strong>",
        "why": "Max is a name, so it needs a capital. More than one mouse is mice, not mouses. The sentence ends with a period."},
  "b": {"raw": "lily counted four dishs and two cups on the table",
        "fixed": "<strong>L</strong>ily counted four <strong>dishes</strong> and two cups on the table<strong>.</strong>",
        "why": "Lily is a name, so it needs a capital. Dish ends in sh, so it adds es: dishes. The sentence ends with a period."}},
 "hints": {
  "fill1": {"h1": "Cover the less at the end of fearless. Type the word that’s left.", "why": "fear + less = fearless. It means without fear."},
  "fill2": {"h1": "Cover the less at the end of endless. Type the word that’s left.", "why": "end + less = endless. It means without an end."},
  "fill3": {"h1": "Cover the less at the end of harmless. Type the word that’s left.", "why": "harm + less = harmless. It means without harm, so it won’t hurt you."},
  "fill4": {"h1": "Cover the less at the end of pointless. Type the word that’s left.", "why": "point + less = pointless. It means without a point, or no reason to do it."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell how Despereaux acts when they say it.", "journal-q3": "… and tell what Despereaux says the sound is like."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Aunt Florence says Despereaux’s ears are much too big, right in front of him.", "ok": False, "why": "She says it to make fun of him, and he can hear her. That isn’t kind."},
   {"t": "Toulèse says Despereaux’s big ears aren’t attached right to his brain.", "ok": False, "why": "He’s teasing his little brother for hearing something different. That isn’t kind."},
   {"t": "Despereaux’s mother gives him a name, even on a sad day.", "ok": True, "why": "She is sad, but she still names her baby. Giving him a name is a kind thing to do."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 3, Despereaux’s brother and sister try to teach him how to be a regular mouse. What do you think will happen?",
  "opts": ["He learns fast and acts like every other mouse", "He gets distracted by something he loves", "He runs away from the castle"]},
 "wordgame": {"type": "tower", "title": "Up to the Music",
  "sub": "Despereaux follows a sweet sound through the castle. Every right answer lights a step.",
  "look": "This is a castle tower at night. Tiny stairs zig-zag up the stone wall. You light 8 steps each day this week. On Day 4 you reach the glowing window at the top.",
  "todo": "Read the question. Tap the answer you think is right. A right answer lights the next step.",
  "win": "Today’s 8 steps are lit. Come back next lesson to climb higher.",
  "winWeek": "You reached the glowing window at the top of the tower!",
  "items": mail([
   {"title": "Find the base word", "q": "What is the base word in <b>seedless</b>?", "opts": ["seed", "seedl"], "a": 0, "why": "seed + less. Seedless means without seeds.", "miss": {"1": "Seedl isn’t a word. Cover the less at the end. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>leafless</b> mean?", "opts": ["full of leaves", "without leaves"], "a": 1, "why": "leaf + less. Less means without.", "miss": {"0": "Ful means full of. Less means something else. Think of sleepless: without sleep."}},
   {"title": "Pick the word", "q": "Which word means <b>without rain</b>?", "opts": ["rainless", "rainy"], "a": 0, "why": "rain + less. Less means without.", "miss": {"1": "Rainy means lots of rain. Which word has the ending that means without?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>wire</b>?", "opts": ["wiper", "wireless"], "a": 1, "why": "wire + less. Wireless means without wires.", "miss": {"0": "Wiper is built on wipe, not wire. Cover the ending. Which one leaves wire?"}},
   {"title": "Drop the e?", "q": "<b>joke</b> + ing. Which spelling is right?", "opts": ["jokeing", "joking"], "a": 1, "why": "Ing starts with a vowel, so the silent e drops: joking.", "miss": {"0": "Ing starts with i, a vowel. What happens to the silent e before a vowel ending?"}},
   {"title": "Drop the e?", "q": "<b>ride</b> + er. Which spelling is right?", "opts": ["rider", "rideer"], "a": 0, "why": "Er starts with a vowel, so the silent e drops: rider.", "miss": {"1": "Er starts with e, a vowel. Drop the silent e first."}},
   {"title": "Drop the e?", "q": "<b>wave</b> + ed. Which spelling is right?", "opts": ["waveed", "waved"], "a": 1, "why": "Ed starts with a vowel, so the silent e drops: waved.", "miss": {"0": "Ed starts with e, a vowel. The silent e drops, so there’s only one e."}},
   {"title": "Keep the e?", "q": "<b>like</b> + ly. Which spelling is right?", "opts": ["likly", "likely"], "a": 1, "why": "Ly starts with l, a consonant, so the e stays: likely.", "miss": {"0": "Ly starts with l. That’s a consonant, not a vowel. Does the e drop or stay?"}}])},
 "miss": {"match": VOCAB_MISS_W8A,
  "sort": {"castle": "Say a castle. That’s just one. One goes in singular.",
           "crumb": "One crumb. There’s no s, so it names just one.",
           "window": "One window. There’s no s, so it names just one.",
           "tooth": "One tooth. More than one would be teeth. Tooth names just one.",
           "mice": "Mice is more than one mouse. It changes its middle instead of adding s.",
           "feet": "Feet is more than one foot. It changes its middle instead of adding s.",
           "songs": "Songs ends in s. It names more than one song.",
           "children": "Children is more than one child. It changes instead of adding s.",
           "hiding": "Take off the ing. The base word is hide, with a silent e. Ing starts with a vowel, so the e dropped.",
           "baked": "Take off the ed. The base word is bake, with a silent e. Ed starts with a vowel, so the e dropped.",
           "wider": "Take off the er. The base word is wide, with a silent e. Er starts with a vowel, so the e dropped.",
           "chased": "Take off the ed. The base word is chase, with a silent e. Ed starts with a vowel, so the e dropped.",
           "lonely": "Take off the ly. The base word is lone, and the e is still there. Ly starts with a consonant.",
           "useful": "Take off the ful. Use still has its e. Ful starts with a consonant, so the e stayed.",
           "statement": "Take off the ment. State still has its e. Ment starts with a consonant, so the e stayed.",
           "safely": "Take off the ly. Safe still has its e. Ly starts with a consonant, so the e stayed."}},
 "guess": [
  {"id": "morph", "reveal": "#morphNotice", "q": "Look at toothless, cloudless and sugarless. What does less mean?", "opts": [
   {"t": "without", "ok": True, "why": "Yes! A toothless baby has no teeth. A cloudless sky has no clouds. Sugarless gum has no sugar."},
   {"t": "full of", "ok": False, "why": "Ful means full of. Is a cloudless sky full of clouds, or does it have none?"},
   {"t": "again", "ok": False, "why": "Re means again, at the front of a word. Less is at the end. Is a toothless baby getting teeth again?"}]},
  {"id": "gram", "reveal": "#gramNotice", "q": "One brush. Two ______. Which word fits?", "opts": [
   {"t": "brushes", "ok": True, "why": "Yes! Brush ends in sh, so it adds es."},
   {"t": "brushs", "ok": False, "why": "Say brushs out loud. It’s hard to say! Brush ends in sh. What do words like that add?"},
   {"t": "brush", "ok": False, "why": "Brush names just one. The sentence says two."}]},
  {"id": "spell", "reveal": "#spellNotice", "q": "smile + ed. Which one is right?", "opts": [
   {"t": "smiled", "ok": True, "why": "Yes! Ed starts with a vowel, so the silent e drops."},
   {"t": "smileed", "ok": False, "why": "Look: two e’s in a row. Ed starts with a vowel, so the silent e drops first."},
   {"t": "smilled", "ok": False, "why": "Smile ends in a silent e, not one consonant, so nothing doubles. Just drop the e."}]},
  {"id": "ww", "q": "Which character idea is unusual?", "opts": [
   {"t": "A boy who likes pizza.", "ok": False, "why": "Lots of kids like pizza. What would make him different from everyone else?"},
   {"t": "A turtle who is scared of water.", "ok": True, "why": "Yes! Turtles love water, so a turtle who is scared of it is different. You want to know what happens to him."},
   {"t": "A girl who goes to school.", "ok": False, "why": "Almost every kid goes to school. Which one is not like everyone else?"}]}],
 "demos": [
  {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "sleepless", "end": "Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "less", "say": "Here’s a word: sleepless. Look at the very end. See the l, e, s, s? Cover it with your finger. Sleep is left, and sleep is a real word."},
   {"who": "opti", "act": "replace", "find": "sleepless", "text": "sleep + less", "say": "So the word has two parts: the base word sleep, plus the suffix less."},
   {"who": "opti", "act": "type", "find": "sleep + less", "text": "\n= without sleep", "say": "Less means without. A sleepless night is a night without any sleep. Maybe a thunderstorm kept you up!"}]},
  {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
   "doc": "And he was sickly. He coughed and sneezed so often…\nWhat’s happening: Despereaux’s aunt and uncle are talking about him.",
   "end": "Here’s the trick. When a sentence doesn’t tell you enough, read the next one. It often shows what the word means. Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "sickly", "say": "Here’s a new word: sickly. The author uses it about Despereaux."},
   {"who": "opti", "act": "none", "say": "And he was sickly. That sentence doesn’t tell me much by itself. So I read the next sentence."},
   {"who": "opti", "act": "highlight", "find": "He coughed and sneezed so often", "say": "He coughed and sneezed so often. You cough and sneeze when you’re sick. And so often means a lot of the time."},
   {"who": "opti", "act": "type", "find": "so often…", "text": "\nsickly = sick a lot of the time", "say": "So sickly means sick a lot of the time."}]},
  {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "At the farm, I saw two goose and three fox.",
   "end": "A plural noun names more than one. Most add s. After s, x, ch or sh, add es. A few change their middle.", "moves": [
   {"who": "clara", "act": "none", "say": "I wrote about my trip to the farm. At the farm, I saw two goose and three fox."},
   {"who": "opti", "act": "highlight", "find": "two goose", "say": "Two means more than one. So goose has to change. More than one goose is geese."},
   {"who": "clara", "act": "replace", "find": "two goose", "text": "two geese", "say": "Two geese! Goose changes in the middle."},
   {"who": "opti", "act": "highlight", "find": "three fox", "say": "Three is more than one again. Fox ends in x, so it adds es."},
   {"who": "clara", "act": "replace", "find": "three fox", "text": "three foxes", "say": "Three foxes. Now each noun matches how many I saw."}]},
  {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "time + ing =\ntime + less =",
   "end": "Look at the first letter of the ending. A vowel? Drop the e. A consonant? Keep it.", "moves": [
   {"who": "opti", "act": "highlight", "find": "time + ing =", "say": "Here’s time. It ends in a silent e. Let’s add ing."},
   {"who": "opti", "act": "replace", "find": "time + ing =", "text": "time + ing = timing", "say": "Ing starts with i. That’s a vowel, so the silent e drops: timing. If you kept the e, you’d get two vowels bumping together."},
   {"who": "opti", "act": "highlight", "find": "time + less =", "say": "Now time plus less. Less starts with l. That’s a consonant."},
   {"who": "opti", "act": "replace", "find": "time + less =", "text": "time + less = timeless", "say": "So the e stays: timeless. A timeless story never gets old."}]}],
 "clues": {
  "ridiculous": {"lead": "Despereaux’s aunt Florence looks at him for the first time.", "clue": [
    {"t": "No mouse has ever, ever been this small", "ok": True, "why": "Yes! She can’t believe a mouse could be that small. That’s what ridiculous means."},
    {"t": "It’s", "ok": False, "why": "It’s is a little word that’s in lots of sentences. Look for the words that tell what she can’t believe."},
    {"t": "mouse", "ok": False, "why": "That tells who she’s talking about. Look for the words that tell what’s strange about him."}],
   "mean": [
    {"t": "So silly or strange it’s hard to believe", "ok": True, "why": "Yes! Check the card."},
    {"t": "Very kind and gentle", "ok": False, "why": "Look at your clue: no mouse has ever been this small. Does she sound kind?"},
    {"t": "Very large", "ok": False, "why": "Your clue says he is small, not large. What does she think about how small he is?"}]},
  "disappointment": {"lead": "Despereaux’s mother has just found out only one baby lived.", "clue": [
    {"t": "All of that work for nothing", "ok": True, "why": "Yes! She feels like all her work was for nothing. That’s a let-down feeling."},
    {"t": "said the mother", "ok": False, "why": "That tells who is talking. Look for what she says about how she feels."},
    {"t": "such the", "ok": False, "why": "Those little words don’t tell much. Look for what she says first."}],
   "mean": [
    {"t": "A sad feeling when things don’t go the way you hoped", "ok": True, "why": "Yes! Check the card."},
    {"t": "A happy surprise", "ok": False, "why": "Look at your clue: all of that work for nothing. Does she sound happy?"},
    {"t": "A new baby", "ok": False, "why": "Despereaux is the new baby, but this word is about how his mother feels. Look at your clue again."}]},
  "determined": {"lead": "Despereaux has just been born. A little sunlight comes into the room.", "clue": [
    {"t": "shone through a castle window", "ok": True, "why": "Yes! The sun was weak, but it still shone through. It didn’t give up."},
    {"t": "April", "ok": False, "why": "That tells when. Look for what the weak sun still did."},
    {"t": "The", "ok": False, "why": "The is in almost every sentence. Look for what the sun did."}],
   "mean": [
    {"t": "Not giving up, even when something is hard", "ok": True, "why": "Yes! Check the card."},
    {"t": "Very hot", "ok": False, "why": "The sun was weak, so it wasn’t very hot. Look at your clue: it still shone through."},
    {"t": "Tired and ready to stop", "ok": False, "why": "Look at your clue. Did the sun stop, or did it keep shining?"}]}},
 "rules": {
  "morph": {"rule": "The suffix less means without.", "ex": "sleep → sleepless"},
  "vocab": {"rule": "When a sentence doesn’t tell you enough, read the next one. It often shows what the word means.", "ex": "sickly → He coughed and sneezed so often"},
  "gram": {"rule": "A plural noun names more than one. Most add s. After s, x, ch or sh, add es. A few change their middle.", "ex": "goose → geese, fox → foxes"},
  "spell": {"rule": "Before an ending that starts with a vowel, drop the silent e. Before a consonant, keep it.", "ex": "timing, timeless"}},
 "demo": {"title": "Clara finds her character", "doc": "My character ideas:\nA girl who likes animals.\nA boy who is fast.\nA cat.", "moves": [
   {"who": "clara", "act": "none", "say": "I made a list of character ideas for my made-up story. My first one is a girl who likes animals."},
   {"who": "opti", "act": "highlight", "find": "A girl who likes animals.", "say": "Lots of kids like animals. What makes your girl different from everyone else? Despereaux was born with his eyes open, and no other mouse was."},
   {"who": "clara", "act": "replace", "find": "A girl who likes animals.", "text": "A girl named Wren who can hear what plants are feeling.", "say": "Oh! What if she can hear what plants are feeling? Her name is Wren."},
   {"who": "opti", "act": "none", "say": "Now I want to read about her! That’s unusual. Unusual means not like everyone else."},
   {"who": "clara", "act": "replace", "find": "A cat.", "text": "A cat who is afraid of yarn.", "say": "My cat could be unusual too. A cat who is afraid of yarn!"},
   {"who": "clara", "act": "replace", "find": "A girl named Wren", "text": "* A girl named Wren", "say": "I like Wren best, so I’ll put a star by her."}],
  "end": "Now it’s your turn. Write three character ideas. Tell who it is and what makes them different. Then put a star by your favorite.",
  "ask": {"who": "clara", "q": "What kind of character will you make up?", "opts": [
   {"t": "A kid", "reply": "Great! What can your kid do that no one else can?"},
   {"t": "An animal", "reply": "Fun! Think about what that animal would never usually do."},
   {"t": "Something magic", "reply": "Ooh. What’s the magic, and who knows about it?"},
   {"t": "I’m not sure yet", "reply": "Think of a regular kid or animal. Then ask: what if they were different in one big way?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My character ideas", "glasses": ["capital", "i"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My character ideas", "min": 25, "items": [
   "I wrote three character ideas.", "Each idea tells who it is and what makes them different.", "I put a star by the one I like best."],
  "next": "Next time, you’ll give your character a name and a look."},
 "helper": {"idle": HELPER_IDLE, "spots": [
   {"find": "What Good Readers", "say": "Look at the first things the author tells you about Despereaux. How does he look? What do others say?",
    "ask": [{"q": "What counts as a detail?", "a": "Anything the author tells you. His ears are big. That’s a detail."}]},
   {"find": "Daily Oral", "say": "Look at the correct sentence. Which nouns mean more than one? How did they change?"},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Cover the less at the end. Is the word that’s left a real word?",
    "ask": [{"q": "Is less a word by itself?", "a": "Yes, but at the end of a word it’s a suffix. It means without."}]},
   {"find": "Vocabulary", "say": "Read the What’s happening line first. Then read the sentence. Which words help you most?"},
   {"find": "Grammar", "say": "Ask: is it one, or more than one? Then look at the end of the word."},
   {"find": "Spelling", "say": "Take off the ending. Then ask: did the base word end in a silent e?"},
   {"find": "Up to the Music", "say": "Read both choices out loud. Which one sounds right? You can scroll up to look at today’s rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about what Despereaux cares about more than crumbs."},
   {"find": "Kindness Watch", "say": "Think about how the mouse on the other end would feel. Would it make them feel good, or bad?"},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 1 and 2. Use a detail from the book in each answer."},
   {"find": "Writer", "say": "Start with a regular kid or animal. Then ask: what if they were different in one big way?",
    "ask": [{"q": "Can my character be an animal?", "a": "Yes! Despereaux is a mouse. Your character can be a person, an animal, or something you make up."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] This week, watch how an author introduces a character. The first things the author tells you are clues about who that character is. For example, if a story starts with a boy reading under his blanket with a flashlight, you already know he loves books. Pick one of the two lenses below. Then write about one detail in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. This week, watch for nouns that mean more than one. Most add s, like one cat, two cats. Words that end in x add es, like one box, two boxes. And a few change in the middle, like one man, two men. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll learn a new suffix: less. Less means without. For example, a sleepless night is a night without sleep. Less is the opposite of ful, which you learned last week. Watch me take one apart. Then you’ll find some base words.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll learn four words from Chapters 1 and 2. Here’s a detective trick: when you meet a new word, read the next sentence too. It often shows what the word means. For example: Sam was famished. He ate three sandwiches and still wanted more. The second sentence shows that famished means very hungry. Watch me try sickly.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll sort nouns into one and more than one. One is called singular. More than one is called plural. Most plurals just add s. For example: one dog, two dogs. But a word that ends in s, x, ch or sh adds es: one bus, two buses. Watch Clara and me fix her sentence.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll learn when to drop a silent e. Look at the first letter of the ending. For example, hope plus ing. Ing starts with i, a vowel, so the e drops: hoping. But hope plus ful keeps the e, because f is a consonant: hopeful. Watch me try two endings.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll start The Tale of Despereaux. Read Chapters 1 and 2. Read the Pause and Think question first. It’s at the very end of Chapter 1. Stop there and say your answer out loud. Then read Chapter 2, and listen with Despereaux for a sweet sound.",
      "Read the question first. Then read Chapters 1 and 2 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud how Despereaux is different from the other mice, even on the day he’s born. Then answer the two questions in full sentences. When you decide if something is kind, give a reason with because. For example: It was kind, because she shared her umbrella in the rain.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] This week you’ll start a brand-new story, and this time you get to make it up. Every good made-up story starts with a character. The best ones are different from everyone else, like a mouse who reads books instead of eating them. For example, instead of a dog who plays fetch, try a dog who is afraid of tennis balls. Let’s see how Clara finds her character.",
      "Tap Opti: today’s goal and listen. Then find Seed Ideas on the path below. That’s your step today.", "Opti: today’s goal")]}
}
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-8-1-teach-" + m["id"]

def _check_clues():
    import re, html as H
    pg = io.open(PR + 'lesson-8-1-despereaux.html', encoding='utf-8').read()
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
    check_mail(D, 8, 1, sorted(glob.glob(PR + 'lesson-8-[1-4]-*.html')))
    write('lesson-8-1.json', D)
