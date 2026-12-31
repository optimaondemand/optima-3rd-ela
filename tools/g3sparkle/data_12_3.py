#!/usr/bin/env python3
"""Lesson 12.3 DATA (Refresh 1): The Tale of Despereaux, Chapters 35-36 (Despereaux's dream; the plan begins).
Book details checked in Planning docs/despereaux_ocr.txt, Chapters 35-36 only (lines 3569-3729). The knife and the
rope are named once and briefly. Scripts follow the five writing rules; examples are never answers on the page or in
the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W12 = day1(12)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "revise",
 "carryLids": ["12.1", "12.2"], "carryTitle": "Your setting revisions so far",
 "connector": "Last time, Roscuro made Mig a promise, and Despereaux escaped the kitchen. You made your setting show a feeling. Today the plan begins, late at night, and you tell when and where each scene happens.",
 "transcripts": {"welcome": "Welcome back! Last time, Despereaux got away, but he lost his tail. Today, he sleeps and dreams, and late at night, Mig climbs the stairs with Roscuro in her pocket. Here’s something to watch for: why does the plan happen at night?"},
 "glossary": W12["glossary"] + [{"w": "scene", "m": "one part of a story that happens in one place and time"}],
 "sayWords": ["pondering", "gratitude", "exhaustion", "covert"],
 "notes": dict(W12["notes"], vocab=[["pondering", "thinking hard about something"], ["gratitude", "the feeling of being thankful"],
                                    ["exhaustion", "being very, very tired"], ["covert", "secret and hidden"]]),
 "dol": {
  "a": {"raw": "help me yelled sam",
        "fixed": "<strong>“H</strong>elp me<strong>!”</strong> yelled <strong>S</strong>am<strong>.</strong>",
        "why": "Quotation marks go around Sam’s exact words, and the first word starts with a capital. Sam is yelling, so an exclamation point goes inside the closing marks. Sam is a name, so it needs a capital. The sentence ends with a period."},
  "b": {"raw": "dinner is ready said aunt rosa",
        "fixed": "<strong>“D</strong>inner is ready<strong>,”</strong> said <strong>A</strong>unt <strong>R</strong>osa<strong>.</strong>",
        "why": "Quotation marks go around the exact words, and the first word starts with a capital. A comma goes inside the closing marks, because said comes after. Aunt Rosa is a name, so both words need capitals. The sentence ends with a period."}},
 "hints": {
  "mfill1": {"h1": "Build is the base word. Er can mean one who. Add er to the end.", "why": "build + er = builder, one who builds."},
  "mfill2": {"h1": "Brave is the base word. Ly means in a way. Keep the e, and add ly.", "why": "brave + ly = bravely, in a brave way."},
  "mfill3": {"h1": "Sleep is the base word. Less means without. Add less, with two s’s.", "why": "sleep + less = sleepless, without sleep."},
  "mfill4": {"h1": "Cold is the base word. Est means the most. Add est to the end.", "why": "cold + est = coldest, the most cold."},
  "sfill1": {"h1": "Spell rest. Then add less, with two s’s at the end.", "why": "rest + less = restless."},
  "sfill2": {"h1": "Spell cheer. Then add ful, with just one l.", "why": "cheer + ful = cheerful."},
  "sfill3": {"h1": "Spell agree. It ends in two e’s. Then add ment.", "why": "agree + ment = agreement."},
  "sfill4": {"h1": "Spell treat. Then add ment: m, e, n, t.", "why": "treat + ment = treatment."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Mig thinks will happen after her lessons.", "journal-q3": "… and tell the one light Mig carries."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Despereaux is thankful he was saved in time to help the princess.", "ok": True, "why": "Even hurt and tired, he’s thinking about saving someone else."},
   {"t": "Roscuro chews through Gregory’s rope, so the old jailer gets lost.", "ok": False, "why": "Gregory once helped him. Roscuro pays him back by hurting him."},
   {"t": "Mig plans to make the princess her maid.", "ok": False, "why": "She wants to take the Pea’s place, without thinking about how the Pea would feel."}]},
 "since": {"reveal": {"12.2": "He lies on a bag of flour in the pantry and cries. Then he falls asleep and dreams."}},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 37, Mig wakes up the princess. What do you think the Pea will do?",
  "opts": ["Go with Mig", "Call for help", "Run away"]},
 "wordgame": dict(W12["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>greatest</b>?", "opts": ["greate", "great"], "a": 1, "why": "great + est. Greatest means the most great.", "miss": {"0": "Greate isn’t a word. Cover the est. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>speechless</b> mean?", "opts": ["without speech", "full of speech"], "a": 0, "why": "speech + less. Less means without, so speechless means without speech, too surprised to talk.", "miss": {"1": "Full of is what ful means. This word ends in less. What does less mean?"}},
   {"title": "Pick the word", "q": "Which word means <b>one who dances</b>?", "opts": ["dancer", "dancing"], "a": 0, "why": "dance + er. Drop the e so there’s only one: dancer.", "miss": {"1": "Dancing ends in ing. That tells what someone is doing. Which one means one who?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>warm</b>?", "opts": ["wardrobe", "warmest"], "a": 1, "why": "warm + est. Warmest means the most warm.", "miss": {"0": "Wardrobe starts with w, a, r, but warm isn’t hiding inside it."}},
   {"title": "Which spelling is right?", "q": "Which word means <b>full of faith</b>?", "opts": ["faithful", "faithfull"], "a": 0, "why": "faith + ful. The suffix ful has only one l.", "miss": {"1": "Count the l’s at the end. The suffix ful has only one."}},
   {"title": "Which spelling is right?", "q": "Which word means <b>without a friend</b>?", "opts": ["frendless", "friendless"], "a": 1, "why": "friend + less. Spell friend first: f, r, i, e, n, d.", "miss": {"0": "Spell the base word first: friend has an i before the e."}},
   {"title": "Which spelling is right?", "q": "Which word means <b>the act of improving</b>?", "opts": ["improvment", "improvement"], "a": 1, "why": "improve + ment. Ment starts with a consonant, so the e in improve stays.", "miss": {"0": "Spell the base word first: i, m, p, r, o, v, e. Did the e get lost?"}},
   {"title": "Which spelling is right?", "q": "Which word means <b>the state of being lonely</b>?", "opts": ["loneliness", "lonelyness"], "a": 0, "why": "lonely + ness. The y changes to i: loneliness.", "miss": {"1": "Lonely ends in y. Change the y to i before you add the suffix."}}])),
 "miss": {"match": VOCAB_MISS_W12C,
  "spot": {"gspot1": "That part is fine. Look at the name. What does a name always need?",
           "gspot2": "That part is fine. Find where Mig stops talking. Is there a closing quotation mark?",
           "gspot3": "That part is fine. Look at the first word Mig says. What does it need?",
           "gspot4": "That part is fine. Look at the end of Roscuro’s words. Said comes after, so what mark is missing?"}},
 "guess": [
  {"id": "ww", "q": "Which one tells when and where?", "opts": [
   {"t": "Wren watered the plants.", "ok": False, "why": "We know what she did, but not when or where. Which one tells both?"},
   {"t": "Early the next morning, out in the garden, Wren watered the plants.", "ok": True, "why": "Yes! Early the next morning tells when. Out in the garden tells where."},
   {"t": "Wren watered the plants very carefully.", "ok": False, "why": "That tells how she did it. Which one tells when and where?"}]}],
 "demo": {"title": "Clara tells when and where", "doc": "Wren made posters for the garden.", "moves": [
   {"who": "clara", "act": "none", "say": "This is where a new part of my story starts. Wren made posters for the garden."},
   {"who": "opti", "act": "highlight", "find": "Wren made posters", "say": "When does this happen? And where? The book tells you right at the start of a scene. Late at night, when the castle was dark, Mig climbed the stairs. Right away you know it’s night, in the castle."},
   {"who": "clara", "act": "none", "say": "She makes them that same night, at her kitchen table."},
   {"who": "clara", "act": "replace", "find": "Wren made posters for the garden.", "text": "That night, at her kitchen table, Wren made posters for the garden.", "say": "That night, at her kitchen table, Wren made posters for the garden."},
   {"who": "opti", "act": "highlight", "find": "That night, at her kitchen table,", "say": "Now your reader knows when and where before anything happens. A few words make a big difference."}],
  "end": "Now it’s your turn. Find two places where a new scene starts. Add a few words that tell when and where.",
  "ask": {"who": "clara", "q": "Which kind of when will you use?", "opts": [
   {"t": "A time of day", "reply": "Good. Try words like that afternoon or late at night."},
   {"t": "A day", "reply": "Nice. Try words like on Saturday or the next day."},
   {"t": "A season or weather", "reply": "Ooh. Try words like that winter or on a rainy morning."},
   {"t": "I’m not sure yet", "reply": "Read your story and find where something new starts. Ask: when is this happening?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My scenes with when and where", "glasses": W12["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My scenes with when and where", "min": 40, "items": [
   "I found two places where a new scene starts.", "I told when each scene happens.", "I told where each scene happens."],
  "next": "Next time, you’ll read your whole story and check the setting."},
 "helper": {"idle": W12["helper"]["idle"], "spots": [s for s in W12["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "The Candle’s Light", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Find when Mig climbs the stairs. Then think: why would a sneaky plan happen then?"},
   {"find": "Morphology", "say": "Read the meaning. Find the base word in it. Then add the suffix."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Check the capitals, the commas and both quotation marks. Tap the part that’s wrong."},
   {"find": "Spelling", "say": "Spell the base word. Then add the suffix. Ful has one l. Less has two s’s."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s in Despereaux’s dream, in Chapter 35."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about how the Pea treated Mig when they first met."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 35 and 36. Find what Mig thinks will happen, and what Roscuro really plans."},
   {"find": "Writer", "say": "Find where a new part of your story starts. Ask: when is this, and where?",
    "ask": [{"q": "Do I need when and where in every sentence?", "a": "No! Just at the start of a new scene, so your reader knows where they are."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, notice when things happen. The time of day can change how a story feels. For example, hide and seek in the daytime is fun. But hide and seek in the dark feels a lot spookier. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. If someone is yelling, use an exclamation point, and put it inside the quotation marks. For example: Wait up! shouted Kai. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll build long words yourself. Read what the word means, find the base word, then add the suffix. For example: in a kind way. Kind plus ly is kindly.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four words from Chapters 35 and 36. Read each sentence, flip the card, and then match each word to its meaning. Here’s a tip: say the word in your own sentence. For example, if the word is drowsy: After the long car ride, I felt drowsy.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Each line of dialogue has one mistake. Read it carefully and tap the part that’s wrong. For example: Hello said Ana. There’s no comma after Hello, so that part needs fixing.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll spell long words by putting the parts together. Spell the base word, then add the suffix. For example, wish plus ful is wishful, with one l. Then you’ll explain how you spell a long word.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 35 and 36. Read the Pause and Think question first. It’s in Despereaux’s dream, when the knight takes the armor off his head. Stop there and say your answer out loud. Then read Chapter 36, when Mig climbs the stairs late at night.",
      "Read the question first. Then read Chapters 35 and 36 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud where Despereaux falls asleep, and what he dreams about. Then answer the two questions in full sentences. When you explain why something happens at a certain time, give a reason. For example: The owl hunts at night, because that’s when mice come out.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you made your setting show a feeling. Today, you’ll tell when and where each scene happens. Put it right at the start, so your reader isn’t lost. For example, instead of, Pebble found a shiny shell, try, On a foggy morning, down at the beach, Pebble found a shiny shell. Watch Clara try it.",
      "Tap Opti: today’s goal and listen. Then find Revise on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 12, 3, sorted(glob.glob(PR + 'lesson-12-[1-4]-*.html')))
    write('lesson-12-3.json', D)
