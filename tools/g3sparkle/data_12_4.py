#!/usr/bin/env python3
"""Lesson 12.4 DATA (Refresh 1): The Tale of Despereaux, Chapters 37-38 (the princess is taken). Book details checked
in Planning docs/despereaux_ocr.txt, Chapters 37-38 only (lines 3730-3985). Roscuro's threats aren't quoted; the knife
is named plainly and once. Scripts follow the five writing rules; examples are never answers on the page or in the
word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W12 = day1(12)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "revise",
 "carryLids": ["12.1", "12.2", "12.3"], "carryTitle": "Your setting revisions this week",
 "connector": "Last time, Mig climbed the stairs late at night, and you told when and where each scene happens. Today the princess is taken, and you read your whole revised story.",
 "transcripts": {"welcome": "Welcome back! Last time, Mig climbed the dark stairs to the princess’s room, with Roscuro in her pocket. Today, she wakes the Pea. Here’s something to watch for: the whole castle is dark and asleep, and there’s only one light. What does it shine on?"},
 "glossary": W12["glossary"] + [{"w": "rhymed verse", "m": "a poem where the ends of lines sound alike"},
                                 {"w": "empathy", "m": "understanding how someone else feels"}],
 "sayWords": ["annoyed", "defiant", "sorrow", "empathy"],
 "notes": dict(W12["notes"], vocab=[["annoyed", "a little angry or bothered"], ["defiant", "standing up to someone; refusing to give in"],
                                    ["sorrow", "deep sadness"], ["empathy", "understanding how someone else feels"]]),
 "dol": {
  "a": {"raw": "i found it shouted ana",
        "fixed": "<strong>“I</strong> found it<strong>!”</strong> shouted <strong>A</strong>na<strong>.</strong>",
        "why": "Quotation marks go around Ana’s exact words. I is always a capital. Ana is shouting, so an exclamation point goes inside the closing marks. Ana is a name, so it needs a capital. The sentence ends with a period."},
  "b": {"raw": "can i have a turn asked leo",
        "fixed": "<strong>“C</strong>an <strong>I</strong> have a turn<strong>?”</strong> asked <strong>L</strong>eo<strong>.</strong>",
        "why": "Quotation marks go around Leo’s exact words, and the first word starts with a capital. I is always a capital. It’s a question, so the question mark goes inside the closing marks. Leo is a name, so it needs a capital. The sentence ends with a period."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what the candle shines on.", "journal-q3": "… and tell the four things on the map of the Pea’s heart."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Even as she’s taken to the dungeon, the Pea thinks, Poor Mig.", "ok": True, "why": "She thinks about how Mig feels, even when Mig is doing something wrong to her."},
   {"t": "Roscuro makes fun of the Pea for not wanting to look at a rat.", "ok": False, "why": "He’s mocking her to hurt her feelings."},
   {"t": "Mig wakes the Pea in the night with a knife in her hand.", "ok": False, "why": "She frightens the princess and forces her to come."}]},
 "since": {"reveal": {"12.3": "She goes with Mig. She’s angry and scared, but she walks tall in the candlelight."}},
 "wordgame": dict(W12["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>quietly</b>?", "opts": ["quietl", "quiet"], "a": 1, "why": "quiet + ly. Quietly means in a quiet way.", "miss": {"0": "Quietl isn’t a word. Cover the ly. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>pointless</b> mean?", "opts": ["without a point", "full of points"], "a": 0, "why": "point + less. Less means without, so pointless means without a point.", "miss": {"1": "Full of is what ful means. This word ends in less. What does less mean?"}},
   {"title": "Pick the word", "q": "Which word means <b>one who hunts</b>?", "opts": ["hunted", "hunter"], "a": 1, "why": "hunt + er. The suffix er can mean one who.", "miss": {"0": "Hunted ends in ed. That tells something already happened. Which one means one who?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>deep</b>?", "opts": ["deepest", "decent"], "a": 0, "why": "deep + est. Deepest means the most deep, like the deepest part of the dungeon.", "miss": {"1": "Decent starts with d, e, but deep isn’t hiding inside it."}},
   {"title": "Which spelling is right?", "q": "Which word means <b>full of peace</b>?", "opts": ["peacefull", "peaceful"], "a": 1, "why": "peace + ful. The suffix ful has only one l.", "miss": {"0": "Count the l’s at the end. The suffix ful has only one."}},
   {"title": "Which spelling is right?", "q": "Which word means <b>without a breath</b>?", "opts": ["breathless", "brethless"], "a": 0, "why": "breath + less. Spell breath first: b, r, e, a, t, h.", "miss": {"1": "Spell the base word first: breath has an a after the e."}},
   {"title": "Which spelling is right?", "q": "Which word means <b>the act of arranging</b>?", "opts": ["arrangement", "arangement"], "a": 0, "why": "arrange + ment. Arrange has two r’s, and the e stays.", "miss": {"1": "Spell the base word first: arrange starts with a, r, r."}},
   {"title": "Which spelling is right?", "q": "Which word means <b>the state of being ready</b>?", "opts": ["readyness", "readiness"], "a": 1, "why": "ready + ness. The y changes to i: readiness.", "miss": {"0": "Ready ends in y. Change the y to i before you add the suffix."}}])),
 "miss": {"match": VOCAB_MISS_W12D,
  "spot": {"mspot1": "Louder ends in er. It means more loud. Which suffix means in a way?",
           "mspot2": "Singing ends in ing. That tells what someone is doing. Which suffix means one who?",
           "mspot3": "Taller ends in er. It means more tall. Which suffix means the most?",
           "mspot4": "Painful ends in ful, which means full of. Which suffix means without?",
           "gspot1": "Mig? is the question. Does the question mark go inside the quotation marks, or at the very end?",
           "gspot2": "Look between you and the closing marks. Said comes after. What mark is missing?",
           "gspot3": "Look right after whispered, and at the first spoken word. What’s missing?",
           "gspot4": "Look at the name at the end. What does a name always need?"},
  "sort": {"wonderful": "Clap it: won, der, ful. How many beats?",
           "excitement": "Clap it: ex, cite, ment. How many beats?",
           "powerful": "Clap it: pow, er, ful. How many beats?",
           "beautiful": "Clap it: beau, ti, ful. How many beats?",
           "playful": "Clap it: play, ful. How many beats?",
           "harmless": "Clap it: harm, less. How many beats?",
           "statement": "Clap it: state, ment. How many beats?",
           "fitness": "Clap it: fit, ness. How many beats?"}},
 "guess": [
  {"id": "ww", "kind": "yesno", "q": "Is each one true about Clara’s revised story? Tap Yes or Not yet.", "items": [
   {"t": "We can see and smell Wren’s garden.", "ok": True, "why": "Yes. Tomato vines climb the fence, and the dirt smells like rain."},
   {"t": "The bulldozer part feels scary.", "ok": True, "why": "Yes. Gray clouds hang low, and a long shadow falls over the garden."},
   {"t": "We know where Mason tears down the posters.", "ok": False, "why": "Not yet! Clara found this gap when she read her story out loud. She adds that it happens in the school hallway."},
   {"t": "We know when Wren makes the posters.", "ok": True, "why": "Yes. She makes them that night, at her kitchen table."}]}],
 "demo": {"title": "Clara reads her story out loud", "doc": "…That night, at her kitchen table, Wren made posters for the garden. The next day, Mason tore them down.", "moves": [
   {"who": "clara", "act": "none", "say": "I’m reading my whole revised story out loud. I’m in the middle now."},
   {"who": "opti", "act": "none", "say": "Good. As you read, ask at each new part: can my reader picture where this is happening?"},
   {"who": "clara", "act": "highlight", "find": "The next day, Mason tore them down.", "say": "Wait. Mason tore them down. But where? I never said."},
   {"who": "opti", "act": "none", "say": "You found a gap. Reading out loud helps you catch it. Where were the posters?"},
   {"who": "clara", "act": "replace", "find": "The next day, Mason tore them down.", "text": "The next day, in the school hallway, Mason tore them down.", "say": "The next day, in the school hallway, Mason tore them down."},
   {"who": "opti", "act": "none", "say": "Now every part has a place. That’s revising: you read it, you find a gap, and you fix it."}],
  "end": "Now it’s your turn. Write your whole story with your revisions in it. Then read it out loud, and check that your reader can picture where and when each part happens.",
  "ask": {"who": "clara", "q": "What did you find when you read your story out loud?", "opts": [
   {"t": "A part with no setting", "reply": "Great catch! Add where it happens, and one thing your reader can see or hear."},
   {"t": "A scene with no when", "reply": "Add a few words at the start, like that afternoon or the next day."},
   {"t": "It all makes sense!", "reply": "Nice work. Read it one more time to someone at home."},
   {"t": "I’m not sure yet", "reply": "Read slowly, one part at a time. After each one, ask: where am I?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My revised story", "glasses": W12["studio"]["glasses"], "stronger": False, "compareNb": ["11.4"]},
 "wwcheck": {"box": "journal-writing", "title": "My revised story", "min": 100, "items": [
   "I wrote my whole story with my revisions in it.", "I read it out loud, from beginning to end.", "My reader can picture where and when each part happens."],
  "next": "Next week, you’ll start something new: writing about a book you read."},
 "helper": {"idle": W12["helper"]["idle"], "spots": [s for s in W12["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "The Candle’s Light", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Find who is asleep in the castle. Then find the one light. How does it make you feel?"},
   {"find": "Poetry", "say": "Find three things the wind does. Then say the rhyming pairs out loud."},
   {"find": "Morphology", "say": "Read the meaning. Then look at the end of each word. Which suffix matches?"},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Check the capital, the comma and both quotation marks. Which line has them all?"},
   {"find": "Spelling", "say": "Say the word slowly and clap each beat."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s in Chapter 37."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 37 and 38. The author tells you about the Pea’s heart near the end."},
   {"find": "Writer", "say": "Read your whole story out loud. At each new part, ask: where am I? When is it?",
    "ask": [{"q": "Can I see my old story?", "a": "Yes! Tap Before and after in the writing box to see last week’s story next to this one."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, watch how the setting makes you feel. The author puts the Pea in a big, dark, sleeping castle, with only one small light. For example, an empty playground at sunset, with the swings creaking in the wind, feels lonely. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Look for every capital this one needs: the first spoken word, any name, and the word I. For example: Are we there yet? asked Ivy. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Each pair of words has the same base word, but a different suffix. Read the meaning, and pick the suffix that matches. For example: one who bakes. Baker ends in er, which means one who. Baking doesn’t.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four words from Chapters 37 and 38 and match them to their meanings. Then you’ll use two of them in sentences about the Pea. Here’s a tip: say your sentence out loud first, then write it. For example, if the word is brave: The Pea was brave on the dark stairs.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Each pair has the same words, but only one is punctuated right. Check the quotation marks, the capitals and the comma. For example: Good night, said Mom. The comma goes inside the marks, and Mom gets a capital.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll clap the beats in long words. Each beat is a syllable. For example, government: gov, ern, ment. That’s three beats. Clapping helps you spell a long word one part at a time.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 37 and 38. Mig wakes the princess, and some parts are scary. Read the Pause and Think question first. It’s in Chapter 37, when Roscuro asks the Pea if she knows him. Stop there and say your answer out loud. Then read to the end.",
      "Read the question first. Then read Chapters 37 and 38 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what the Pea is dreaming about when Mig wakes her. Then answer the two questions in full sentences. Use details from the book. For example: The empty gym felt spooky because the lights were off.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today, you’ll put all your setting revisions together and read your whole story out loud. As you read, ask at each new part: can my reader picture where and when this is? For example, if you read, Pebble found his friend, ask: where? In the reeds, by the old log. Then make sure that’s in the story. Watch Clara read hers.",
      "Tap Opti: today’s goal and listen. Then find Revise on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 12, 4, sorted(glob.glob(PR + 'lesson-12-[1-4]-*.html')))
    write('lesson-12-4.json', D)
