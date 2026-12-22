#!/usr/bin/env python3
"""Lesson 11.1 DATA (Refresh 1, week 11 Day 1): The Tale of Despereaux, Chapters 24-25 (Book the Third begins).
Book details checked in Planning docs/despereaux_ocr.txt, Chapters 24-25 only (lines 2448-2565). Mig's hard start is
told plainly and briefly. Scripts follow the five writing rules; examples are never answers on the page or in the word
game. Week 11 glossary, notes, word game and helper live here (Days 2-4 copy them). Writer's Workshop: Revise for cause
and effect (Wren, from weeks 8-10)."""
import sys, os, io, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
W10 = day1(10)
GL = ["capital", "endmark", "i", "andthen"]
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "revise",
 "carryLids": ["10.1", "10.2"], "carryTitle": "Your draft: beginning and middle",
 "connector": "Last week you met Roscuro and drafted your whole story. This week the book goes back in time again, to a girl named Miggery Sow, and you start revising.",
 "transcripts": {"welcome": "Welcome back! Last week, you finished Book the Second and drafted your whole story. This week, Book the Third starts, and you meet a girl named Miggery Sow. Here’s something to watch for: every big thing that happens to Mig has a cause."},
 "glossary": [
  {"w": "revise", "m": "to make your writing better by changing it"},
  {"w": "cause", "m": "why something happens"},
  {"w": "effect", "m": "what happens because of something else"},
  {"w": "suffix", "m": "a word part added to the end of a word, like ness in sadness"},
  {"w": "agree", "m": "in grammar, when the verb matches its subject: Mig hopes, the girls hope"},
  {"w": "possessive", "m": "a word that shows who owns something: Mig’s ears"},
  {"w": "plural", "m": "a word that means more than one: two hens"},
  {"w": "clout", "m": "a hard hit, like a smack on the ear"},
  {"w": "servant", "m": "someone whose job is to work in another person’s house"}],
 "sayWords": ["resemble", "unconcerned", "billowing", "duty"],
 "notes": {
  "wgrd": "Good readers track cause and effect: why something happens, and what happens because of it.",
  "vocab": [["resemble", "to look like something else"], ["unconcerned", "not caring or worrying about something"],
            ["billowing", "puffing out in the wind, like a sail"], ["duty", "something you must do because it’s your job"]],
  "wordParts": "The suffix ness turns a describing word into a thing: sad + ness = sadness, the state of being sad.",
  "grammar": "The verb agrees with its subject. One: the verb usually gets an s (Mig hopes). More than one: no s (the girls hope).",
  "spelling": "A plural means more than one and has no apostrophe (two cats). A possessive shows who owns something, with ’s (the cat’s bowl)."},
 "dol": {
  "a": {"raw": "the birds sings in the tree every morning",
        "fixed": "<strong>T</strong>he birds <strong>sing</strong> in the tree every morning<strong>.</strong>",
        "why": "The sentence starts with a capital. Birds is more than one, so the verb has no s: sing. The sentence ends with a period."},
  "b": {"raw": "my sister walk the dog after school",
        "fixed": "<strong>M</strong>y sister <strong>walks</strong> the dog after school<strong>.</strong>",
        "why": "The sentence starts with a capital. Sister is one, so the verb gets an s: walks. The sentence ends with a period."}},
 "hints": {
  "fill1": {"h1": "Cover the ness at the end of sickness. Type the word that’s left.", "why": "sick + ness = sickness, the state of being sick."},
  "fill2": {"h1": "Cover the ness at the end of weakness. Type the word that’s left.", "why": "weak + ness = weakness, the state of being weak."},
  "fill3": {"h1": "Cover the ness at the end of loudness. Type the word that’s left.", "why": "loud + ness = loudness, how loud something is."},
  "fill4": {"h1": "Cover the ness at the end of brightness. Type the word that’s left.", "why": "bright + ness = brightness, how bright something is."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell who has the red tablecloth by the end of Chapter 18.", "journal-q3": "… and tell where the author says nobody would want to be."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Mig’s father walks away and never looks back.", "ok": False, "why": "Mig is crying for him, and he doesn’t even turn around."},
   {"t": "Uncle never says thank you to Mig for her work.", "ok": False, "why": "She works hard every day, and he never thanks her."},
   {"t": "Even when Uncle is mean, Mig answers him politely: “No, thank you, Uncle.”", "ok": True, "why": "She stays polite to someone who is unkind to her."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 26, Mig sees something glowing on the horizon. What do you think it is?",
  "opts": ["The sun setting", "The royal family", "A fire"]},
 "wordgame": dict(W10["wordgame"], title="Mig’s Wish",
  sub="Mig wishes she could be a princess. Every right answer lights a step up the tower.",
  winWeek="You reached the glowing window at the top. Gor!",
  items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>goodness</b>?", "opts": ["good", "goodn"], "a": 0, "why": "good + ness. Goodness is the state of being good.", "miss": {"1": "Goodn isn’t a word. Cover the ness at the end. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>neatness</b> mean?", "opts": ["being messy", "being neat"], "a": 1, "why": "neat + ness. Neatness is the state of being neat.", "miss": {"0": "Cover the ness. Neat is left. Does neatness mean messy, or neat?"}},
   {"title": "Pick the word", "q": "Which word means <b>the state of being fresh</b>?", "opts": ["freshness", "freshly"], "a": 0, "why": "fresh + ness = freshness.", "miss": {"1": "Freshly ends in ly. That tells how something is done. Which one ends in ness?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>sweet</b>?", "opts": ["sweater", "sweetness"], "a": 1, "why": "sweet + ness. Sweetness is how sweet something is.", "miss": {"0": "Cover the er in sweater. Sweat is left, not sweet."}},
   {"title": "Owner or more than one?", "q": "The cradle belongs to the <b>baby</b>. Which is right?", "opts": ["the baby’s cradle", "the babys cradle"], "a": 0, "why": "The baby owns the cradle, so add an apostrophe and s: the baby’s cradle.", "miss": {"1": "Who owns the cradle? The baby. An owner needs an apostrophe."}},
   {"title": "Owner or more than one?", "q": "There are three of them. Which is right for more than one <b>tiger</b>?", "opts": ["three tiger’s", "three tigers"], "a": 1, "why": "Three tigers just means more than one. No apostrophe.", "miss": {"0": "The tigers don’t own anything here. A plural has no apostrophe."}},
   {"title": "Owner or more than one?", "q": "The buzz belongs to the <b>bee</b>. Which is right?", "opts": ["the bees buzz", "the bee’s buzz"], "a": 1, "why": "The bee owns the buzz, so add an apostrophe and s: the bee’s buzz.", "miss": {"0": "Who owns the buzz? The bee. An owner needs an apostrophe."}},
   {"title": "Owner or more than one?", "q": "There are many of them. Which is right for more than one <b>apple</b>?", "opts": ["many apples", "many apple’s"], "a": 0, "why": "Many apples just means more than one. No apostrophe.", "miss": {"1": "The apples don’t own anything. A plural has no apostrophe."}}])),
 "miss": {"match": VOCAB_MISS_W11A,
  "sort": {"Mig hopes": "Mig is one person, and the verb hopes ends in s. That’s one.",
           "Uncle laughs": "Uncle is one person, and the verb laughs ends in s. That’s one.",
           "the princess waves": "The princess is one person, and the verb waves ends in s. That’s one.",
           "Louise shouts": "Louise is one person, and the verb shouts ends in s. That’s one.",
           "the sheep eat": "Here sheep means many sheep, and the verb eat has no s. That’s more than one.",
           "the soldiers ride": "Soldiers is more than one, and the verb ride has no s.",
           "the horses prance": "Horses is more than one, and the verb prance has no s.",
           "the girls sing": "Girls is more than one, and the verb sing has no s.",
           "Mig’s ears": "See the apostrophe? The ears belong to Mig. That shows who owns them.",
           "Uncle’s hut": "See the apostrophe? The hut belongs to Uncle. That shows who owns it.",
           "the king’s men": "See the apostrophe? The men belong to the king. That shows who owns them.",
           "the girl’s hand": "See the apostrophe? The hand belongs to the girl. That shows who owns it.",
           "two hens": "No apostrophe. Two hens just means more than one hen.",
           "many sheep": "Sheep doesn’t add s, but many sheep still means more than one. No one owns anything.",
           "three kettles": "No apostrophe. Three kettles just means more than one kettle.",
           "some cigarettes": "No apostrophe. It just means more than one."}},
 "guess": [
  {"id": "morph", "reveal": "#morphNotice", "q": "Look at sadness, softness and goodness. What does ness do?", "opts": [
   {"t": "It makes a word mean the state of being that way", "ok": True, "why": "Yes! Sadness is the state of being sad. Softness is the state of being soft."},
   {"t": "It makes a word mean not", "ok": False, "why": "Dis and un mean not. Does sadness mean not sad?"},
   {"t": "It makes a word mean more than one", "ok": False, "why": "That’s s or es. Is sadness more than one sad?"}]},
  {"id": "gram", "reveal": "#gramNotice", "q": "Pick the verb that agrees: The sheep ___ grass. (more than one sheep)", "opts": [
   {"t": "eat", "ok": True, "why": "Yes! More than one sheep, so the verb has no s: the sheep eat."},
   {"t": "eats", "ok": False, "why": "Eats with an s goes with one, like Mig eats. Here there are many sheep."},
   {"t": "eated", "ok": False, "why": "That isn’t a word. Is it eat or eats?"}]},
  {"id": "spell", "reveal": "#spellNotice", "q": "The wool belongs to the sheep. Which is right?", "opts": [
   {"t": "the sheep’s wool", "ok": True, "why": "Yes! The sheep owns the wool, so it gets an apostrophe and s."},
   {"t": "the sheeps wool", "ok": False, "why": "No apostrophe means it’s not showing who owns it. Who owns the wool?"},
   {"t": "the sheep wool", "ok": False, "why": "That leaves out the part that shows who owns it. Add an apostrophe and s."}]},
  {"id": "ww", "q": "Which one shows the cause?", "opts": [
   {"t": "Wren ran to the garden.", "ok": False, "why": "We see what she does, but not why. Which one tells the cause?"},
   {"t": "Wren heard the bulldozer, so she ran to the garden.", "ok": True, "why": "Yes! Hearing the bulldozer is the cause. Running is the effect."},
   {"t": "Wren ran and ran and ran.", "ok": False, "why": "That’s more running, but still no reason. Which one tells why?"}]}],
 "demos": [
  {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "darkness", "end": "Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "ness", "say": "Here’s a word: darkness. Look at the end. See the n, e, s, s? Cover it with your finger. Dark is left, and dark is a real word."},
   {"who": "opti", "act": "replace", "find": "darkness", "text": "dark + ness", "say": "So the word has two parts: the base word dark, plus the suffix ness."},
   {"who": "opti", "act": "type", "find": "dark + ness", "text": "\n= the state of being dark", "say": "Dark describes a place. Darkness is the thing itself: the state of being dark. Roscuro was born in the darkness of the dungeon."}]},
  {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
   "doc": "…Mig’s ears came to resemble not so much ears as pieces of cauliflower stuck to either side of her head.\nWhat’s happening: Mig’s ears have been hurt again and again.",
   "end": "Here’s the trick. When an author compares two things, ask what they have in common. Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "resemble", "say": "Here’s a new word: resemble. It’s about Mig’s ears."},
   {"who": "opti", "act": "highlight", "find": "pieces of cauliflower", "say": "The author compares her ears to pieces of cauliflower. Cauliflower is lumpy and bumpy. So her ears look lumpy, like cauliflower."},
   {"who": "opti", "act": "highlight", "find": "not so much ears", "say": "Not so much ears means they don’t look much like ears anymore. They look like something else."},
   {"who": "opti", "act": "type", "find": "hurt again and again.", "text": "\nresemble = to look like something else", "say": "So resemble means to look like something else."}]},
  {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "Wren water the tomatoes. The kids helps her.",
   "end": "One subject? The verb usually gets an s. More than one? No s. Read the subject, then check the verb.", "moves": [
   {"who": "clara", "act": "none", "say": "Here are two sentences from my story. Something sounds a little off."},
   {"who": "opti", "act": "highlight", "find": "Wren water", "say": "Who is the subject? Wren. That’s one girl. When the subject is one, the verb usually gets an s."},
   {"who": "clara", "act": "replace", "find": "Wren water", "text": "Wren waters", "say": "Wren waters the tomatoes. That sounds right."},
   {"who": "opti", "act": "highlight", "find": "The kids helps", "say": "Now, the kids. That’s more than one. When the subject is more than one, the verb has no s."},
   {"who": "clara", "act": "replace", "find": "The kids helps", "text": "The kids help", "say": "The kids help her. Now both verbs agree."}]},
  {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "the ___ bowl (the bowl belongs to one cat)\ntwo ___ (more than one cat)",
   "end": "Ask: does it show who owns something? Then use ’s. Does it just mean more than one? Then just add s, with no apostrophe.", "moves": [
   {"who": "opti", "act": "highlight", "find": "the ___ bowl (the bowl belongs to one cat)", "say": "The bowl belongs to the cat. The cat is the owner, so I need an apostrophe and s."},
   {"who": "opti", "act": "replace", "find": "the ___ bowl", "text": "the cat’s bowl", "say": "The cat’s bowl."},
   {"who": "opti", "act": "highlight", "find": "two ___ (more than one cat)", "say": "Now two cats. They don’t own anything here. It just means more than one."},
   {"who": "opti", "act": "replace", "find": "two ___", "text": "two cats", "say": "So I just add s. Two cats. No apostrophe."}]}],
 "clues": {
  "unconcerned": {"lead": "Mig’s mother and father never asked what she wanted.", "clue": [
    {"t": "as her mother and father had been", "ok": True, "why": "Yes! Her parents didn’t care what she wanted, and Uncle is the same."},
    {"t": "what Mig wanted", "ok": False, "why": "That tells what Uncle is unconcerned about. Look for who else acted the same way."},
    {"t": "Uncle seemed", "ok": False, "why": "That tells who. Look for the words that compare him to other people."}],
   "mean": [
    {"t": "Not caring or worrying about something", "ok": True, "why": "Yes! Check the card."},
    {"t": "Very worried", "ok": False, "why": "Uncle doesn’t care at all about what Mig wants. Look at your clue."},
    {"t": "Very happy", "ok": False, "why": "The word is about caring, not about being happy. Look at your clue."}]},
  "billowing": {"lead": "Mig’s father has just traded her away and is leaving.", "clue": [
    {"t": "out behind him", "ok": True, "why": "Yes! The cloth puffs out behind him as he walks, like a flag in the wind."},
    {"t": "walk away", "ok": False, "why": "That tells what her father does. Look for what the tablecloth does."},
    {"t": "the red tablecloth", "ok": False, "why": "That tells what is billowing. Look for where it goes."}],
   "mean": [
    {"t": "Puffing out in the wind, like a sail", "ok": True, "why": "Yes! Check the card."},
    {"t": "Folded up small", "ok": False, "why": "The cloth goes out behind him. Is it folded up? Look at your clue."},
    {"t": "Falling on the ground", "ok": False, "why": "It’s on his shoulders, flying out behind. Look at your clue."}]},
  "duty": {"lead": "The author has just told how Mig was sold, and now she talks to you, the reader.", "clue": [
    {"t": "You must", "ok": True, "why": "Yes! The author says you must read on. A duty is something you must do."},
    {"t": "frightened though you may be", "ok": False, "why": "That tells how you might feel. Look for what you have to do."},
    {"t": "see for yourself", "ok": False, "why": "That’s part of what you’ll do. Look for the words that say you have to."}],
   "mean": [
    {"t": "Something you must do because it’s your job", "ok": True, "why": "Yes! Check the card."},
    {"t": "Something you do for fun", "ok": False, "why": "The author says you must. Is that for fun? Look at your clue."},
    {"t": "A kind of book", "ok": False, "why": "It’s about reading, but the word means something you have to do. Look at your clue."}]}},
 "rules": {
  "morph": {"rule": "The suffix ness means the state of being. It turns a describing word into a thing.", "ex": "dark → darkness"},
  "vocab": {"rule": "When an author compares two things, ask what they have in common.", "ex": "resemble → ears like cauliflower"},
  "gram": {"rule": "One subject: the verb usually gets an s. More than one: no s.", "ex": "Wren waters. The kids help."},
  "spell": {"rule": "A possessive shows who owns something, with ’s. A plural just means more than one, with no apostrophe.", "ex": "the cat’s bowl, two cats"}},
 "demo": {"title": "Clara shows the cause", "doc": "Mason tore down the posters.", "moves": [
   {"who": "clara", "act": "none", "say": "This is my revising week. Here’s a sentence from my middle. Mason tore down the posters."},
   {"who": "opti", "act": "highlight", "find": "Mason tore down the posters.", "say": "I see what he did. But why? When the reader knows the cause, the story makes sense. The book does that with Mig. Uncle hits her ears, so she can’t hear, so she makes mistakes."},
   {"who": "clara", "act": "none", "say": "Hmm. Mason thinks it’s weird that Wren talks to plants."},
   {"who": "clara", "act": "replace", "find": "Mason tore down the posters.", "text": "Mason thought talking to plants was weird, so he tore down the posters.", "say": "Mason thought talking to plants was weird, so he tore down the posters."},
   {"who": "opti", "highlight": True, "act": "highlight", "find": "so he tore down the posters", "say": "Now we know the cause, and we see the effect. The word so joins them together."}],
  "end": "Now it’s your turn. Find one part of your story where something just happens. Add the reason, with because or so.",
  "ask": {"who": "clara", "q": "Which part of your story needs a reason?", "opts": [
   {"t": "The beginning", "reply": "Good. Why does your character start where they are?"},
   {"t": "The middle", "reply": "Nice. Why does the troublemaker make things harder?"},
   {"t": "The worst moment", "reply": "Ooh. What causes everything to go wrong?"},
   {"t": "I’m not sure yet", "reply": "Read your story and look for a sentence where something happens, but you never said why."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My revised part: the cause", "glasses": GL, "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My revised part: the cause", "min": 40, "items": [
   "I picked a part of my story where something just happens.", "I added the reason it happens.", "I used because or so to join the cause and the effect."],
  "next": "Next time, you’ll link two events so one causes the next."},
 "helper": {"idle": W10["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "Ask two questions: why did this happen? And what happened because of it?",
    "ask": [{"q": "What’s the difference between a cause and an effect?", "a": "The cause is why. The effect is what happens. It rained, so the game was canceled. Rain is the cause."}]},
   {"find": "Daily Oral", "say": "Find the subject. Is it one, or more than one? Then check the verb."},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Cover the ness at the end. Is the word that’s left a real word?",
    "ask": [{"q": "Does every word that ends in ness have the suffix?", "a": "Not always! In harness, if you cover ness, only har is left. That’s not a word."}]},
   {"find": "Vocabulary", "say": "Read the What’s happening line first. Then look for a comparison or a clue."},
   {"find": "Grammar", "say": "Find who is doing it. One person? Look for an s on the verb."},
   {"find": "Spelling", "say": "Ask: does it show who owns something, or just more than one?"},
   {"find": "Mig’s Wish", "say": "Read both choices out loud. You can scroll up to look at today’s rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop. Some parts of these chapters are sad."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about what has been glowing all through this book."},
   {"find": "Kindness Watch", "say": "Ask: does this help someone feel cared for, or not?"},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 24 and 25. Use a detail from the book in each answer."},
   {"find": "Writer", "say": "Find a sentence where something happens. Ask: why? Then add the reason.",
    "ask": [{"q": "Do I have to rewrite my whole story?", "a": "Not today! Just pick one part and make it better."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] This week, Book the Third goes back in time to tell the story of a girl named Miggery Sow. Watch for cause and effect. A cause is why something happens. The effect is what happens because of it. For example, you forget your umbrella, so you get soaked. Forgetting is the cause, and getting soaked is the effect. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. This week, check that the verb matches its subject. If the subject is one, the verb usually gets an s. For example: My cat sleeps. If it’s more than one, no s: My cats sleep. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll learn a new suffix: ness. Ness goes at the end of a word. It turns a describing word into a thing. For example, glad is how you feel, and gladness is the feeling itself. Watch me take one apart. Then you’ll find some base words.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll learn four words from Chapters 24 and 25. Here’s a detective trick: when an author compares two things, ask what they have in common. For example: His hands were as cold as ice. Ice is cold, so his hands were very cold. Watch me try resemble.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll learn subject-verb agreement. That means the verb has to match its subject. For example: The toddler cries. One toddler, so cries gets an s. The toddlers cry. More than one, so no s. Watch Clara and me fix her sentences.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll tell possessives from plurals. Both can end in s, so they’re easy to mix up. For example, the bike that belongs to my sister is my sister’s bike, with an apostrophe. But two sisters just means more than one, with no apostrophe. Watch me try two.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 24 and 25. Book the Third starts here. Some parts are sad, because Mig has a hard start in life. Read the Pause and Think question first. It’s in Chapter 24, when Mig’s father walks away. Stop there and say your answer out loud. Then read on.",
      "Read the question first. Then read Chapters 24 and 25 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud who Miggery Sow is named after. Then answer the two questions in full sentences. When you explain a cause and an effect, use because. For example: The plant died because nobody watered it.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] This week, you’ll revise your story. To revise means to make it better. Today, you’ll show what causes something. When a reader knows why something happens, the story makes sense. For example, instead of, Pebble hid in his shell, try, The crab snapped his claws, so Pebble hid in his shell. Now we know why. Let’s see how Clara does it.",
      "Tap Opti: today’s goal and listen. Then find Revise on the path below. That’s your step today.", "Opti: today’s goal")]}
}
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-11-1-teach-" + m["id"]
for m in D["demo"]["moves"]: m.pop("highlight", None) if m.get("highlight") is True else None

def _check_clues():
    import re, html as H
    pg = io.open(PR + 'lesson-11-1-despereaux.html', encoding='utf-8').read()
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
    check_mail(D, 11, 1, sorted(glob.glob(PR + 'lesson-11-[1-4]-*.html')))
    write('lesson-11-1.json', D)
