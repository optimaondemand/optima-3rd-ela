#!/usr/bin/env python3
"""Lesson 14.3 DATA (Refresh 1): The Tale of Despereaux, Chapters 50-52 (the rescue, the soup offer, happily ever
after). Book details checked in Planning docs/despereaux_ocr.txt, Chapters 50-52 only (lines 5183-5404). Mig's knife
and Roscuro's tail are told once, plainly. Scripts follow the five writing rules; examples are never answers on the
page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W14 = day1(14)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "publish",
 "carryLids": ["14.1", "14.2"], "carryTitle": "Your edits this week",
 "connector": "Last time, Mig finally said what she wanted, and you fixed the talking in your story. Today Despereaux reaches the princess, and you write your final copy.",
 "transcripts": {"welcome": "Welcome back! Last time, the princess asked Mig what she wanted, and Mig refused to chain her up. Today, Despereaux arrives. Here’s something to watch for: three characters make choices nobody expected. Who forgives whom?"},
 "glossary": W14["glossary"] + [{"w": "title", "m": "the name of a story, written at the top"},
                                 {"w": "final copy", "m": "the last, neatest version of your writing, ready for readers"}],
 "sayWords": ["fragile", "torment", "mend", "atone"],
 "notes": dict(W14["notes"], vocab=[["fragile", "easy to break or hurt"], ["torment", "to make someone suffer on purpose"],
                                    ["mend", "to fix something that was broken"], ["atone", "to make up for something wrong you did"]]),
 "dol": {
  "a": {"raw": "on saturday we swam hiked and fished",
        "fixed": "<strong>O</strong>n <strong>S</strong>aturday we swam<strong>,</strong> hiked<strong>,</strong> and fished<strong>.</strong>",
        "why": "The sentence starts with a capital. Saturday is a day of the week, so it needs a capital. Swam, hiked and fished are a list of three, so put a comma after swam and after hiked. The sentence ends with a period."},
  "b": {"raw": "my sister likes to sing dance and paint",
        "fixed": "<strong>M</strong>y sister likes to sing<strong>,</strong> dance<strong>,</strong> and paint<strong>.</strong>",
        "why": "The sentence starts with a capital. Sing, dance and paint are a list of three, so put a comma after sing and after dance. The sentence ends with a period."}},
 "hints": {
  "mfill1": {"h1": "Crowded is the base word. Put over in front.", "why": "over + crowded = overcrowded, too crowded."},
  "mfill2": {"h1": "Load is the base word. Put over in front.", "why": "over + load = overload, to put too much on."},
  "mfill3": {"h1": "Priced is the base word. Put over in front.", "why": "over + priced = overpriced, costing too much."},
  "mfill4": {"h1": "Excited is the base word. Put over in front.", "why": "over + excited = overexcited, too excited."},
  "sfill1": {"h1": "Say student. The u says its name. Split right after it, and type the first part: s, t, u.", "why": "stu · dent. Stu ends with the vowel, so the u is long."},
  "sfill2": {"h1": "Say final. The i says its name. Split right after it, and type the first part.", "why": "fi · nal. Fi ends with the vowel, so the i is long."},
  "sfill3": {"h1": "Say bonus. The o says its name. Split right after it, and type the first part.", "why": "bo · nus. Bo ends with the vowel, so the o is long."},
  "sfill4": {"h1": "Say siren. The i says its name. Split right after it, and type the first part.", "why": "si · ren. Si ends with the vowel, so the i is long."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what smell reaches Roscuro’s nose.", "journal-q3": "… and tell who brings Mig’s father up from the dungeon."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "The princess asks Roscuro, “Would you like some soup?”", "ok": True, "why": "She doesn’t like the rat, but she chooses to be kind to him anyway."},
   {"t": "Despereaux lowers his needle.", "ok": True, "why": "He could hurt Roscuro, but he chooses not to."},
   {"t": "Botticelli shouts at Despereaux to hurt Roscuro.", "ok": False, "why": "He wants someone to get hurt. That’s the opposite of kind."}]},
 "since": {"reveal": {"14.2": "He blocks the way, baring his teeth. Then Mig swings the kitchen knife and cuts off his tail by mistake."}},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "The book has one more short part, called the Coda. What do you think the author will do in it?",
  "opts": ["Say goodbye to the reader", "Start a new adventure", "Tell who Despereaux marries"]},
 "wordgame": dict(W14["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>overstuffed</b>?", "opts": ["overst", "stuffed"], "a": 1, "why": "over + stuffed. An overstuffed backpack has too much stuffed in it.", "miss": {"0": "Overst isn’t a word. Cover the over. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>overdress</b> mean?", "opts": ["to dress too fancy", "to dress for bed"], "a": 0, "why": "over + dress. Wearing a fancy suit to the beach is overdressing.", "miss": {"1": "Over means too much. Does overdress sound like pajamas, or too fancy?"}},
   {"title": "Pick the word", "q": "Which word means <b>to charge too much money</b>?", "opts": ["charger", "overcharge"], "a": 1, "why": "over + charge = overcharge.", "miss": {"0": "A charger is a thing that charges. Which one starts with over, meaning too much?"}},
   {"title": "Too much or not?", "q": "Does over mean too much in <b>overpass</b>?", "opts": ["No, it’s a bridge that goes over a road", "Yes, it means passing too much"], "a": 0, "why": "An overpass is a bridge over a road. Here over tells where, not too much.", "miss": {"1": "Is an overpass too much passing? Or a bridge that goes over a road?"}},
   {"title": "Where does it split?", "q": "How do you split <b>meter</b> into syllables?", "opts": ["met · er", "me · ter"], "a": 1, "why": "Me ends with the vowel, so the e is long: me · ter.", "miss": {"0": "Say it. Is the e long, like in me? Then split right after it."}},
   {"title": "Open or not?", "q": "Which word starts with an open syllable?", "opts": ["zebra", "zipper"], "a": 0, "why": "Ze ends with the vowel, so the e is long: ze · bra.", "miss": {"1": "Zip ends in p, so the i is short. Which one has a long vowel?"}},
   {"title": "Where does it split?", "q": "How do you split <b>duty</b> into syllables?", "opts": ["du · ty", "dut · y"], "a": 0, "why": "Du ends with the vowel, so the u is long: du · ty.", "miss": {"1": "Say it. Is the u long, like in June? Then split right after it."}},
   {"title": "Long vowel?", "q": "Which word has a long vowel in its first syllable?", "opts": ["pollen", "polar"], "a": 1, "why": "Po ends the syllable, so the o says its name: po · lar.", "miss": {"0": "Pol ends in l, so the o is short. Which one says its name?"}}])),
 "miss": {"match": VOCAB_MISS_W14C,
  "spot": {"gspot1": "Look after paper. Each thing in the list needs a comma, except the last.",
           "gspot2": "Look after ate. Ate isn’t part of the list. Does it need a comma?",
           "gspot3": "Count the names: Max, Eva, Kim. Where are the commas?",
           "gspot4": "Look right after and. Does a comma belong there?"}},
 "guess": [
  {"id": "ww", "q": "Which title would make you want to read the story?", "opts": [
   {"t": "My Story", "ok": False, "why": "That could be any story. Does it make you curious?"},
   {"t": "The Night the Moon Got Lost", "ok": True, "why": "Yes! Now you want to know how the moon got lost."},
   {"t": "A Story About a Boy", "ok": False, "why": "That tells a little, but does it make you curious? Which one makes you ask a question?"}]}],
 "demo": {"title": "Clara picks a title", "doc": "Title: My Story", "moves": [
   {"who": "clara", "act": "none", "say": "My story is edited. Now I need a title, and I’ll write my final copy."},
   {"who": "opti", "act": "highlight", "find": "My Story", "say": "My Story could be the name of any story. A good title makes readers curious. It makes them ask a question."},
   {"who": "clara", "act": "none", "say": "What’s the most surprising thing in my story? Wren can hear what the tomato plants are feeling."},
   {"who": "clara", "act": "replace", "find": "My Story", "text": "The Girl Who Heard the Tomatoes", "say": "The Girl Who Heard the Tomatoes."},
   {"who": "opti", "act": "highlight", "find": "The Girl Who Heard the Tomatoes", "say": "Now I want to know: how can she hear tomatoes? That’s a title that makes me open the book."}],
  "end": "Now it’s your turn. Pick a title that makes readers curious. Then write your final copy, neatly, with all your fixes.",
  "ask": {"who": "clara", "q": "What will your title be about?", "opts": [
   {"t": "My main character", "reply": "Good. What’s the most surprising thing about them?"},
   {"t": "The problem", "reply": "Nice. Try making the problem sound like a question readers want answered."},
   {"t": "The place", "reply": "Ooh. A special place can make a great title."},
   {"t": "I’m not sure yet", "reply": "Find the most surprising thing in your story. Try putting it in your title."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My final copy", "glasses": W14["studio"]["glasses"], "stronger": False, "compareNb": ["10.1", "10.2", "10.3", "10.4"]},
 "wwcheck": {"box": "journal-writing", "title": "My final copy", "min": 100, "items": [
   "My title is on the first line.", "I wrote my whole story with all my fixes.", "I wrote it neatly, so a reader can read it."],
  "next": "Next time, you’ll publish: read your story out loud and celebrate."},
 "helper": {"idle": W14["helper"]["idle"], "spots": [s for s in W14["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Into the Dark", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Pick Despereaux, the princess or Roscuro. What do they choose to do?"},
   {"find": "Morphology", "say": "Read the meaning. Find the base word. Then put over in front."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Read both sentences. Check: a comma after each thing, one before and, none after and."},
   {"find": "Spelling", "say": "Say the word. If the first vowel says its name, the first syllable ends right there."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s in Chapter 51."},
   {"find": "What will happen next", "say": "There’s no wrong guess. A coda is a short ending."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 50 to 52. Find what the princess offers, and what happens to Mig."},
   {"find": "Writer", "say": "Title first. Then your whole story, neatly, with all your fixes.",
    "ask": [{"q": "Can I see how my story started?", "a": "Yes! Tap Before and after in the writing box to see your first draft next to your final copy."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, more than one character changes. Watch the choices Despereaux, the princess and even Roscuro make. For example, two kids who argued all year might end up sharing a lunch table, because one of them says sorry. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. A list can be actions, too. For example: We ran, jumped, and played. Put a comma after each action, except the last. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll build over words yourself. Read what the word means, find the base word, then put over in front. For example: to fill too much. Fill is the base word. Over plus fill is overfill.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four words from Chapters 51 and 52. Read each sentence, flip the card, and then match each word to its meaning. Here’s a tip: say the word in your own sentence. For example, if the word is gentle: I was gentle with the baby bird.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll pick the sentence with commas in the right places. Check three things: a comma after each thing in the list, one before and, and none after and. For example: pens, pencils, and markers.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll find the first syllable in long words. Say the word. If the first vowel says its name, split right after it. For example, robot: ro, bot. The first syllable is ro. Then you’ll explain open syllables in your own words.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 50 to 52. That’s the end of the story! Read the Pause and Think question first. It’s in Chapter 51, when Despereaux holds his needle. Stop there and say your answer out loud. Then read to the end of Chapter 52.",
      "Read the question first. Then read Chapters 50 to 52 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what the princess offers Roscuro. Then answer the two questions in full sentences. When you explain why a character chooses something, use because. For example: Nina gave her brother the last cookie because he was sad.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today, you’ll write your final copy. First, pick a title that makes readers curious. For example, instead of, The Frog, try, The Frog Who Couldn’t Jump. Now readers want to know why. Then write your whole story, neatly, with all your fixes. Watch Clara pick her title.",
      "Tap Opti: today’s goal and listen. Then find Publish on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 14, 3, sorted(glob.glob(PR + 'lesson-14-[1-4]-*.html')))
    write('lesson-14-3.json', D)
