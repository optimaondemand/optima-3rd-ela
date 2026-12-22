#!/usr/bin/env python3
"""Lesson 11.4 DATA (Refresh 1): The Tale of Despereaux, Chapter 30. Book details checked in
Planning docs/despereaux_ocr.txt, Chapter 30 only (lines 2994-3136). The book's remarks on Mig's size and wits aren't
repeated. Scripts follow the five writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W11 = day1(11)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "revise",
 "carryLids": ["11.1", "11.2", "11.3"], "carryTitle": "Your revisions this week",
 "connector": "Last time, Mig came to the castle and met the Pea, and you added linking words. Today Mig tries job after job, and you read your whole revised story.",
 "transcripts": {"welcome": "Welcome back! Last time, Mig came to the castle and met the princess up close. Today she tries job after job, and every mistake leads somewhere. Here’s something to watch for: where does Mig’s last mistake send her?"},
 "glossary": W11["glossary"] + [{"w": "consequence", "m": "what happens because of something you did"},
                                 {"w": "rhymed verse", "m": "a poem where the ends of lines sound alike"}],
 "sayWords": ["seamstress", "reputation", "depths", "bungle"],
 "notes": dict(W11["notes"], vocab=[["seamstress", "a woman whose job is to sew clothes"], ["reputation", "what people think and say about someone"],
                                    ["depths", "the deepest parts of something"], ["bungle", "to do something badly; to mess it up"]]),
 "dol": {
  "a": {"raw": "the cook stir the soup and the kids sets the table",
        "fixed": "<strong>T</strong>he cook <strong>stirs</strong> the soup<strong>,</strong> and the kids <strong>set</strong> the table<strong>.</strong>",
        "why": "The sentence starts with a capital. The cook is one, so stirs gets an s. The kids are more than one, so set has no s. A comma comes before and when it joins two sentences. The sentence ends with a period."},
  "b": {"raw": "my friends plays chess and my brother watch",
        "fixed": "<strong>M</strong>y friends <strong>play</strong> chess<strong>,</strong> and my brother <strong>watches</strong><strong>.</strong>",
        "why": "The sentence starts with a capital. Friends is more than one, so play has no s. Brother is one, so watches gets es. A comma comes before and when it joins two sentences. The sentence ends with a period."}},
 "hints": {
  "fill1": {"h1": "Happy ends in a consonant and y. Change the y to i, then add ness.", "why": "happy → happiness."},
  "fill2": {"h1": "Lazy ends in a consonant and y. Change the y to i, then add ness.", "why": "lazy → laziness."},
  "fill3": {"h1": "Empty ends in a consonant and y. Change the y to i, then add ness.", "why": "empty → emptiness."},
  "fill4": {"h1": "Lonely ends in a consonant and y. Change the y to i, then add ness.", "why": "lonely → loneliness."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Cook says Mig will probably do.", "journal-q3": "… and tell what Mig carries to light her way."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Louise keeps finding Mig new jobs instead of sending her away.", "ok": True, "why": "She gives Mig chance after chance."},
   {"t": "Cook calls Mig a good-for-nothing fool.", "ok": False, "why": "Name-calling hurts, even when someone makes mistakes."},
   {"t": "The people of the castle tell each other the howls are only the wind.", "ok": True, "why": "They try to help each other feel less scared."}]},
 "since": {"reveal": {"11.3": "She makes mistake after mistake! Every job goes wrong, until Cook sends her to the dungeon."}},
 "wordgame": dict(W11["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>madness</b>?", "opts": ["madn", "mad"], "a": 1, "why": "mad + ness. Madness is the state of being mad.", "miss": {"0": "Madn isn’t a word. Cover the ness. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>fullness</b> mean?", "opts": ["being full", "being hungry"], "a": 0, "why": "full + ness. Fullness is the state of being full.", "miss": {"1": "Cover the ness. Full is left. Is that hungry, or full?"}},
   {"title": "Pick the word", "q": "Which word means <b>the state of being late</b>?", "opts": ["lately", "lateness"], "a": 1, "why": "late + ness = lateness.", "miss": {"0": "Lately ends in ly. It means not long ago. Which one ends in ness?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>tidy</b>?", "opts": ["tidiness", "tidal"], "a": 0, "why": "tidy + ness. The y changes to i: tidiness.", "miss": {"1": "Tidal is about the ocean’s tides. Tidy isn’t hiding inside it."}},
   {"title": "Owner or more than one?", "q": "The cape belongs to the <b>wizard</b>. Which is right?", "opts": ["the wizard’s cape", "the wizards cape"], "a": 0, "why": "The wizard owns the cape, so add an apostrophe and s.", "miss": {"1": "Who owns the cape? The wizard. An owner needs an apostrophe."}},
   {"title": "Owner or more than one?", "q": "There are six of them. Which is right for more than one <b>cupcake</b>?", "opts": ["six cupcake’s", "six cupcakes"], "a": 1, "why": "Six cupcakes just means more than one. No apostrophe.", "miss": {"0": "The cupcakes don’t own anything. A plural has no apostrophe."}},
   {"title": "Owner or more than one?", "q": "The hat belongs to the <b>pirate</b>. Which is right?", "opts": ["the pirates hat", "the pirate’s hat"], "a": 1, "why": "The pirate owns the hat, so add an apostrophe and s.", "miss": {"0": "Who owns the hat? The pirate. An owner needs an apostrophe."}},
   {"title": "Owner or more than one?", "q": "There are a few of them. Which is right for more than one <b>blanket</b>?", "opts": ["a few blankets", "a few blanket’s"], "a": 0, "why": "A few blankets just means more than one. No apostrophe.", "miss": {"1": "The blankets don’t own anything. A plural has no apostrophe."}}])),
 "miss": {"match": VOCAB_MISS_W11D,
  "spot": {"gspot1": "Read it out loud. Mig is one girl. Which verb needs an s?",
           "gspot2": "Read it out loud. Walls is more than one. Which verb shouldn’t have an s?",
           "gspot3": "Read it out loud. Cook is one person. Which verb needs an s?",
           "gspot4": "Read it out loud. Stairs is more than one. Which verb shouldn’t have an s?"},
  "sort": {"Cook’s kitchen": "See the apostrophe? The kitchen belongs to Cook. That shows who owns it.",
           "the jailer’s meal": "See the apostrophe? The meal belongs to the jailer. That shows who owns it.",
           "the king’s pork chop": "See the apostrophe? The pork chop belongs to the king. That shows who owns it.",
           "Louise’s orders": "See the apostrophe? The orders belong to Louise. That shows who owns them.",
           "the chores": "No apostrophe. The chores just means more than one chore.",
           "two eggshells": "No apostrophe. Two eggshells just means more than one eggshell.",
           "the walls": "No apostrophe. The walls just means more than one wall.",
           "many stairs": "No apostrophe. Many stairs just means more than one stair."}},
 "guess": [
  {"id": "ww", "kind": "yesno", "q": "Is each one true about Clara’s revised story? Tap Yes or Not yet.", "items": [
   {"t": "We know why Mason tears down the posters.", "ok": True, "why": "Yes. He thinks talking to plants is weird, so he tears them down."},
   {"t": "We know why Wren faces the bulldozer alone.", "ok": True, "why": "Yes. The posters were gone, so nobody knew about the garden."},
   {"t": "We know why Principal Ortiz comes outside.", "ok": False, "why": "Not yet! Clara found this gap when she read her story out loud. She adds that the noise brought the principal outside."},
   {"t": "Clara used so or because to join causes and effects.", "ok": True, "why": "Yes. She used so and because to join causes and effects."}]}],
 "demo": {"title": "Clara reads her story out loud", "doc": "…The kids heard Wren, so they ran out to help. Principal Ortiz came outside. She let the garden stay because she saw how many kids cared.", "moves": [
   {"who": "clara", "act": "none", "say": "I’m reading my whole revised story out loud, from the beginning. I’m almost at the end."},
   {"who": "opti", "act": "none", "say": "Good. As you read, ask after every event: why did that happen? Does the reader know?"},
   {"who": "clara", "act": "highlight", "find": "Principal Ortiz came outside.", "say": "Wait. Principal Ortiz came outside. Why? What made her come out?"},
   {"who": "opti", "act": "none", "say": "You found a gap. Reading out loud helps you hear it. What could cause the principal to come out?"},
   {"who": "clara", "act": "replace", "find": "Principal Ortiz came outside.", "text": "All the shouting was so loud that Principal Ortiz came outside to see.", "say": "All the shouting was so loud that Principal Ortiz came outside to see."},
   {"who": "opti", "act": "none", "say": "Now every event has a reason. That’s what revising is: you read it, you find a gap, and you fix it."}],
  "end": "Now it’s your turn. Write your whole story with your revisions in it. Then read it out loud, and check that each event has a reason.",
  "ask": {"who": "clara", "q": "What did you find when you read your story out loud?", "opts": [
   {"t": "A spot with no reason", "reply": "Great catch! Add the cause with so or because."},
   {"t": "A sentence that sounds choppy", "reply": "Try joining it to the sentence next to it with a linking word."},
   {"t": "It all makes sense!", "reply": "Nice work. Read it one more time to someone at home."},
   {"t": "I’m not sure yet", "reply": "Read slowly, one event at a time. After each one, ask: why did that happen?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My revised story", "glasses": W11["studio"]["glasses"], "stronger": False, "compareNb": ["10.1", "10.2", "10.3", "10.4"]},
 "wwcheck": {"box": "journal-writing", "title": "My revised story", "min": 100, "items": [
   "I wrote my whole story with my revisions in it.", "I read it out loud, from beginning to end.", "Every big event has a reason."],
  "next": "Next week, you’ll revise again: you’ll make the setting come alive."},
 "helper": {"idle": W11["helper"]["idle"], "spots": [s for s in W11["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Mig’s Wish", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Pick one job Mig tries. What does she do wrong? What happens because of it?"},
   {"find": "Poetry", "say": "Say the last word of each line. Which two rhyme? Tap your foot to the beat."},
   {"find": "Morphology", "say": "These base words end in y. Change the y to i before you add ness."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Read each sentence out loud. Find the subject. Does the verb match?"},
   {"find": "Spelling", "say": "Ask: does it own something? Only owners get an apostrophe."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s near the end of Chapter 30."},
   {"find": "Chapter Thinking", "say": "Look back at Chapter 30. Find each job, and what went wrong."},
   {"find": "Writer", "say": "Read your whole story out loud. After each event, ask: why did that happen?",
    "ask": [{"q": "Can I see my old draft?", "a": "Yes! Tap Before and after in the writing box to see your draft next to your revised story."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, Mig tries job after job at the castle, and every mistake causes something. The author says it herself: every action has a consequence. For example, you leave your bike out in the rain, so the chain gets rusty, so it squeaks when you ride. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. This one has two subjects, so check both verbs. For example: Mom cooks, and the kids help. Mom is one, so cooks gets an s. Kids is more than one, so help has no s. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll build ness words from words that end in y. Remember the rule from a few weeks ago: change the y to i. For example: the state of being silly. Silly ends in y, so it becomes silliness.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four words from Chapter 30 and match them to their meanings. Then you’ll use two of them in sentences about Mig. Here’s a tip: say your sentence out loud first, then write it. For example, if the word is gloomy: The dungeon was dark and gloomy.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. In each sentence, one verb doesn’t match its subject. Read it out loud and find it. For example: The bells rings. Bells is more than one, so it should be ring.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll sort eight phrases: owner, or more than one? Look for the apostrophe, and ask if it makes sense. For example, the teacher’s desk. The desk belongs to the teacher, so that one shows who owns it.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapter 30. Read the Pause and Think question first. It’s near the end, when Cook says there’s only one place left for Mig. Stop there and say your answer out loud. Then read to the end, and watch Mig go down the stairs.",
      "Read the question first. Then read Chapter 30 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud two jobs Mig tries, and what goes wrong. Then answer the two questions in full sentences. When you make a prediction, give a reason from the book. For example: I think the dog will dig up the garden, because he dug a hole yesterday.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today, you’ll put all your revisions together and read your whole story out loud. As you read, ask after each event: why did that happen? Does my reader know? For example, if you read, Pebble swam across the pond, ask: why? Because his friend called for help. Then make sure that’s in the story. Watch Clara read hers.",
      "Tap Opti: today’s goal and listen. Then find Revise on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 11, 4, sorted(glob.glob(PR + 'lesson-11-[1-4]-*.html')))
    write('lesson-11-4.json', D)
