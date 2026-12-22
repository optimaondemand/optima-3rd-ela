#!/usr/bin/env python3
"""Lesson 12.2 DATA (Refresh 1): The Tale of Despereaux, Chapters 33-34 (Roscuro meets Mig; Despereaux escapes the
kitchen). Book details checked in Planning docs/despereaux_ocr.txt, Chapters 33-34 only (lines 3290-3568). The lost
tail is told plainly and briefly. Scripts follow the five writing rules; examples are never answers on the page or in
the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W12 = day1(12)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "revise",
 "carryLids": ["11.4", "12.1"], "carryTitle": "Your story and your setting details",
 "connector": "Last time, Mig carried a tray down to the dungeon, and you added setting details. Today Roscuro makes Mig a promise, and you use your setting to show a feeling.",
 "transcripts": {"welcome": "Welcome back! Last time, Mig took Gregory his lunch, and Roscuro followed her down the stairs. Today, he finally talks to her. Here’s something to watch for: the story moves from the dark stairs to the bright kitchen. How does each place feel?"},
 "glossary": W12["glossary"] + [{"w": "rhymed verse", "m": "a poem where the ends of lines sound alike"},
                                 {"w": "repeat", "m": "to say something again"}],
 "sayWords": ["aspirations", "triumph", "diabolical", "skedaddle"],
 "notes": dict(W12["notes"], vocab=[["aspirations", "big hopes and dreams for what you want to be"], ["triumph", "a big win or success"],
                                    ["diabolical", "very wicked and evil"], ["skedaddle", "to run away fast"]]),
 "dol": {
  "a": {"raw": "where is my hat asked lily",
        "fixed": "<strong>“W</strong>here is my hat<strong>?”</strong> asked <strong>L</strong>ily<strong>.</strong>",
        "why": "Quotation marks go around Lily’s exact words, and the first word starts with a capital. It’s a question, so a question mark goes inside the closing marks. Lily is a name, so it needs a capital. The sentence ends with a period."},
  "b": {"raw": "the bus is here called dad",
        "fixed": "<strong>“T</strong>he bus is here<strong>,”</strong> called <strong>D</strong>ad<strong>.</strong>",
        "why": "Quotation marks go around Dad’s exact words, and the first word starts with a capital. A comma goes inside the closing marks, because called comes after. Dad is used as a name, so it needs a capital. The sentence ends with a period."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Roscuro takes off his head when he bows.", "journal-q3": "… and tell where Despereaux hides at the end."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Mig says, “Poor little meecy,” and pulls the mouse out of the oil.", "ok": True, "why": "She feels sorry for him and saves him from sinking."},
   {"t": "Cook tells Mig to get rid of the mouse.", "ok": False, "why": "Cook only wants him gone. She doesn’t care about the little mouse."},
   {"t": "Roscuro promises Mig she can be a princess.", "ok": False, "why": "It sounds kind, but it’s a trick. He only wants her help with his plan."}]},
 "since": {"reveal": {"12.1": "He wants Mig to help him with a plan, and he promises she can be a princess!"}},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 35, Despereaux is out of the dungeon at last. What do you think he will do?",
  "opts": ["Rest and get better", "Go home to his family", "Go back to the dungeon"]},
 "wordgame": dict(W12["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>smartest</b>?", "opts": ["smart", "smar"], "a": 0, "why": "smart + est. Smartest means the most smart.", "miss": {"1": "Smar isn’t a word. Cover the est. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>toothless</b> mean?", "opts": ["full of teeth", "without teeth"], "a": 1, "why": "tooth + less. Less means without, so toothless means without teeth.", "miss": {"0": "Full of is what ful means. This word ends in less. What does less mean?"}},
   {"title": "Pick the word", "q": "Which word means <b>in a sad way</b>?", "opts": ["sadly", "sadder"], "a": 0, "why": "sad + ly. The suffix ly means in a way.", "miss": {"1": "Sadder ends in er. It means more sad. Which one ends in ly?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>fast</b>?", "opts": ["festival", "fastest"], "a": 1, "why": "fast + est. Fastest means the most fast.", "miss": {"0": "Festival starts with f, but fast isn’t hiding inside it."}},
   {"title": "Which spelling is right?", "q": "Which word means <b>without a name</b>?", "opts": ["nameless", "namless"], "a": 0, "why": "name + less. Less starts with a consonant, so the e in name stays.", "miss": {"1": "Spell the base word first: n, a, m, e. Did the e get lost?"}},
   {"title": "Which spelling is right?", "q": "Which word means <b>full of rest</b>?", "opts": ["restfull", "restful"], "a": 1, "why": "rest + ful. The suffix ful has only one l.", "miss": {"0": "Count the l’s at the end. The suffix ful has only one."}},
   {"title": "Which spelling is right?", "q": "Which word means <b>the act of placing</b>?", "opts": ["placement", "placment"], "a": 0, "why": "place + ment. Ment starts with a consonant, so the e in place stays.", "miss": {"1": "Spell the base word first: p, l, a, c, e. Did the e get lost?"}},
   {"title": "Which spelling is right?", "q": "Which word means <b>the state of being happy</b>?", "opts": ["happiness", "happyness"], "a": 0, "why": "happy + ness. The y changes to i: happiness.", "miss": {"1": "Happy ends in y. Remember the rule: change the y to i before you add the suffix."}}])),
 "miss": {"match": VOCAB_MISS_W12B,
  "morph": {"fearless": "Cover the less. Fear is left. Less means without. Which meaning fits?",
            "painter": "Cover the er. Paint is left. Er can mean one who. Which meaning fits?",
            "softly": "Cover the ly. Soft is left. Ly means in a way. Which meaning fits?",
            "colorful": "Cover the ful. Color is left. Ful means full of. Which meaning fits?"},
  "spot": {"gspot1": "Look between Gor and the closing marks. Said comes after, so what mark goes there?",
           "gspot2": "Look right after said. What mark comes before the talking starts?",
           "gspot3": "Find the exclamation point. Does it go inside the closing marks, or outside?",
           "gspot4": "Look at the first word Cook says. What does the first spoken word need?",
           "spell1": "Count the l’s at the end. The suffix ful has only one.",
           "spell2": "Spell the base word first: c, a, r, e. Did the e get lost?",
           "spell3": "Say the end slowly: ment. Which vowel do you hear in ment?",
           "spell4": "Count the s’s at the end. The suffix ness ends in two."}},
 "guess": [
  {"id": "ww", "q": "Which setting feels scary?", "opts": [
   {"t": "The sun was shining, and birds sang in the trees.", "ok": False, "why": "Sunshine and singing birds feel happy. Which one feels scary?"},
   {"t": "The wind howled, and the dark hallway creaked under her feet.", "ok": True, "why": "Yes! The howling wind, the dark and the creaking make you feel scared."},
   {"t": "The kitchen had a table and four chairs.", "ok": False, "why": "That tells what’s there, but it doesn’t give you a feeling. Which one feels scary?"}]}],
 "demo": {"title": "Clara makes the setting match the feeling", "doc": "The bulldozer rolled into the garden.", "moves": [
   {"who": "clara", "act": "none", "say": "This is my worst moment. The bulldozer rolled into the garden."},
   {"who": "opti", "act": "highlight", "find": "The bulldozer rolled into the garden.", "say": "How should your reader feel here? Scared. The book does this. Mig goes down dark stairs with only one candle, and the dark makes us feel afraid."},
   {"who": "clara", "act": "none", "say": "So the setting can feel scary, too. Maybe the sky gets gray, and the bulldozer makes a big shadow."},
   {"who": "clara", "act": "replace", "find": "The bulldozer rolled into the garden.", "text": "Gray clouds hung low as the bulldozer rumbled into the garden, and its long shadow fell over the tomato vines.", "say": "Gray clouds hung low as the bulldozer rumbled into the garden, and its long shadow fell over the tomato vines."},
   {"who": "opti", "act": "highlight", "find": "its long shadow fell over the tomato vines", "say": "Gray clouds and a long shadow. Now the setting feels as scary as the moment."}],
  "end": "Now it’s your turn. Pick a moment in your story. Name the feeling. Then add setting details that match it.",
  "ask": {"who": "clara", "q": "What feeling will your setting show?", "opts": [
   {"t": "Scared", "reply": "Try dark places, strange sounds or a cold wind."},
   {"t": "Happy", "reply": "Try sunshine, bright colors or music."},
   {"t": "Sad", "reply": "Try rain, gray skies or an empty room."},
   {"t": "I’m not sure yet", "reply": "Find the biggest moment in your story. How does your character feel right then?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My setting that shows a feeling", "glasses": W12["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My setting that shows a feeling", "min": 40, "items": [
   "I picked one moment in my story.", "I named the feeling.", "I added setting details that match the feeling."],
  "next": "Next time, you’ll tell when and where each scene happens."},
 "helper": {"idle": W12["helper"]["idle"], "spots": [s for s in W12["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "The Candle’s Light", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Find the two places: the dungeon stairs and the kitchen. What light is in each one?"},
   {"find": "Poetry", "say": "Find the question that comes back. Then say the last word of each line out loud."},
   {"find": "Morphology", "say": "Cover the suffix. Say the base word. Then think about what the suffix means."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Check the capital, the comma and both quotation marks."},
   {"find": "Spelling", "say": "Spell the base word first. Then check the suffix: ful has one l, less and ness have two s’s."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s at the end of Chapter 33."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about how tired and hurt Despereaux is."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 33 and 34. Find one detail about the dark and one about the light."},
   {"find": "Writer", "say": "How does your character feel? Now make the place feel that way, too.",
    "ask": [{"q": "Can the weather be part of the setting?", "a": "Yes! Rain, sun, wind and clouds are all part of the setting."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, the story moves from one place to another. Watch how the setting changes, and how each place feels. For example, you step out of a warm, cozy house into a cold, windy snowstorm. Same day, but a totally different feeling. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Find the exact words someone says, and put quotation marks around them. If it’s a question, the question mark goes inside the marks. For example: Is it raining? asked Jo. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll match each long word to what it means. Here’s the trick: cover the suffix, say the base word, then add the suffix’s meaning. For example, gently. Cover the ly, and gentle is left. Ly means in a way, so gently means in a gentle way.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four new words from Chapters 33 and 34. First, read each sentence and flip its card. Then match each word to its meaning. Here’s a tip: picture the scene. For example: The puppy zoomed out the door and was gone in a flash. I can picture him running away fast.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll pick the line where the dialogue is punctuated right. Check three things: quotation marks on both sides, a capital on the first word someone says, and a comma or end mark inside the closing marks. For example: See you later, said Nia. Then you’ll explain the rule in your own words.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll pick the right spelling for long words. Spell the base word, then check the suffix. Remember, ful has only one l, and less and ness end in two s’s. For example, mouthful: mouth, then f, u, l, with just one l.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 33 and 34. Read the Pause and Think question first. Stop at the end of Chapter 33 and say your answer out loud. Then read Chapter 34. That’s where Book the Fourth begins, and Despereaux is back in the story.",
      "Read the question first. Then read Chapters 33 and 34 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud why Mig can hear Roscuro so well. Then answer the two questions in full sentences. When you compare two places, use a detail from each one. For example: The library was quiet, but the lunchroom was loud and smelled like pizza.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you added details your reader can see, hear and smell. Today, you’ll make your setting show a feeling. If your character is scared, make the place feel scary, too. For example, instead of, Pebble hid under a rock, try, The pond went dark and cold, and Pebble hid under a rock. Watch Clara try it.",
      "Tap Opti: today’s goal and listen. Then find Revise on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 12, 2, sorted(glob.glob(PR + 'lesson-12-[1-4]-*.html')))
    write('lesson-12-2.json', D)
