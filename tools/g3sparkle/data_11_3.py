#!/usr/bin/env python3
"""Lesson 11.3 DATA (Refresh 1): The Tale of Despereaux, Chapters 28-29. Book details checked in
Planning docs/despereaux_ocr.txt, Chapters 28-29 only (lines 2714-2993). Scripts follow the five writing rules;
examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W11 = day1(11)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "revise",
 "carryLids": ["11.1", "11.2"], "carryTitle": "Your revisions so far",
 "connector": "Last time, Mig saw the royal family and felt hope for the first time, and you linked two events in your story. Today Mig goes to the castle, and you add cause-and-effect words.",
 "transcripts": {"welcome": "Welcome back! Last time, Mig saw the royal family glittering in the field, and she began to hope. Today a soldier knocks on Uncle’s door, and Mig’s life changes. Here’s something to watch for: a chain of causes, all the way back to a bowl of soup."},
 "glossary": W11["glossary"] + [{"w": "curtsy", "m": "a little bow, bending the knees, to show respect"},
                                 {"w": "tapestry", "m": "a big cloth with pictures sewn into it"}],
 "sayWords": ["innumerable", "possessions", "dour", "sympathy"],
 "notes": dict(W11["notes"], vocab=[["innumerable", "too many to count"], ["possessions", "things that belong to someone"],
                                    ["dour", "serious and gloomy; never smiling"], ["sympathy", "feeling sorry for someone who is sad or hurt"]]),
 "dol": {
  "a": {"raw": "my cousins visits us every summer",
        "fixed": "<strong>M</strong>y cousins <strong>visit</strong> us every summer<strong>.</strong>",
        "why": "The sentence starts with a capital. Cousins is more than one, so the verb has no s: visit. The sentence ends with a period."},
  "b": {"raw": "jake and his dad fixes the bike",
        "fixed": "<strong>J</strong>ake and his dad <strong>fix</strong> the bike<strong>.</strong>",
        "why": "Jake is a name, so it needs a capital. Jake and his dad are two people, so the verb has no s: fix. The sentence ends with a period."}},
 "hints": {
  "mfill1": {"h1": "Calm is the base word. Add ness to the end.", "why": "calm + ness = calmness."},
  "mfill2": {"h1": "Thick is the base word. Add ness to the end.", "why": "thick + ness = thickness."},
  "mfill3": {"h1": "Cold is the base word. Add ness to the end.", "why": "cold + ness = coldness."},
  "mfill4": {"h1": "Sore is the base word. Keep the e, and add ness.", "why": "sore + ness = soreness. Ness starts with a consonant, so the e stays."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Uncle has to give the soldier besides Mig.", "journal-q3": "… and tell what the Pea is making."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "The soldier tells Mig that wanting to be a princess is a fine dream.", "ok": True, "why": "He doesn’t laugh at her wish, the way Uncle did."},
   {"t": "When Mig falls, the Pea says, “It’s the spirit of the thing that counts.”", "ok": True, "why": "She helps Mig feel better instead of making fun of her."},
   {"t": "Louise hits Mig on the ear for taking too long.", "ok": False, "why": "Mig was trying her best on her first day."}]},
 "since": {"reveal": {"11.2": "He comes to take the kettle, spoons and bowls, because soup is against the law. And he takes Mig, too!"}},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 30, Mig tries lots of jobs at the castle. How do you think it will go?",
  "opts": ["She’s great at every job", "She makes a lot of mistakes", "She quits"]},
 "wordgame": dict(W11["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>dampness</b>?", "opts": ["damp", "dampn"], "a": 0, "why": "damp + ness. Dampness is the state of being a little wet.", "miss": {"1": "Dampn isn’t a word. Cover the ness. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>sharpness</b> mean?", "opts": ["how dull something is", "how sharp something is"], "a": 1, "why": "sharp + ness. Sharpness is how sharp something is.", "miss": {"0": "Cover the ness. Sharp is left. Is that dull, or sharp?"}},
   {"title": "Pick the word", "q": "Which word means <b>the state of being shy</b>?", "opts": ["shyness", "shyly"], "a": 0, "why": "shy + ness = shyness.", "miss": {"1": "Shyly ends in ly. That tells how someone does something. Which one ends in ness?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>firm</b>?", "opts": ["firmness", "firework"], "a": 0, "why": "firm + ness. Firmness is how firm, or solid, something is.", "miss": {"1": "Firework starts with f, i, r, but firm isn’t hiding inside it."}},
   {"title": "Owner or more than one?", "q": "The garden belongs to the <b>farmer</b>. Which is right?", "opts": ["the farmers garden", "the farmer’s garden"], "a": 1, "why": "The farmer owns the garden, so add an apostrophe and s.", "miss": {"0": "Who owns the garden? The farmer. An owner needs an apostrophe."}},
   {"title": "Owner or more than one?", "q": "There are five of them. Which is right for more than one <b>marble</b>?", "opts": ["five marbles", "five marble’s"], "a": 0, "why": "Five marbles just means more than one. No apostrophe.", "miss": {"1": "The marbles don’t own anything. A plural has no apostrophe."}},
   {"title": "Owner or more than one?", "q": "The whistle belongs to the <b>referee</b>. Which is right?", "opts": ["the referee’s whistle", "the referees whistle"], "a": 0, "why": "The referee owns the whistle, so add an apostrophe and s.", "miss": {"1": "Who owns the whistle? The referee. An owner needs an apostrophe."}},
   {"title": "Owner or more than one?", "q": "There are some of them. Which is right for more than one <b>pillow</b>?", "opts": ["some pillow’s", "some pillows"], "a": 1, "why": "Some pillows just means more than one. No apostrophe.", "miss": {"0": "The pillows don’t own anything. A plural has no apostrophe."}}])),
 "miss": {"match": VOCAB_MISS_W11C,
  "spot": {"gspot1": "Read it out loud. The soldier is one person. Does the verb need an s?",
           "gspot2": "Read it out loud. Kettles is more than one. Does the verb need an s?",
           "gspot3": "Read it out loud. Mig is one girl. Does the verb need an s?",
           "gspot4": "Mig and the Pea are two girls. Two is more than one. Which verb goes with more than one?",
           "spell1": "Look for a word with an apostrophe that doesn’t own anything. Does the soldier own something in this sentence?",
           "spell2": "Look for a word that owns something but has no apostrophe. Whose wagon is it?",
           "spell3": "Look at the last word. Do her parents own something, or does it just mean more than one?",
           "spell4": "Look for a word with an apostrophe that doesn’t own anything. Do the jobs own something?"}},
 "guess": [
  {"id": "ww", "q": "Wren heard the bulldozer rumble, ___ she ran outside. Which word fits best?", "opts": [
   {"t": "so", "ok": True, "why": "Yes! So joins the cause, hearing the bulldozer, to the effect, running outside."},
   {"t": "but", "ok": False, "why": "But shows something different or surprising. Is running outside a surprise after hearing the bulldozer?"},
   {"t": "or", "ok": False, "why": "Or gives a choice. Does she hear it or run? No, she does both. Which word shows one caused the other?"}]}],
 "demo": {"title": "Clara picks the right linking word", "doc": "The kids heard Wren. They ran out to help.\nPrincipal Ortiz saw the kids. She let the garden stay.", "moves": [
   {"who": "clara", "act": "none", "say": "Here are four sentences from my ending. They’re fine, but they sound choppy."},
   {"who": "opti", "act": "highlight", "find": "The kids heard Wren. They ran out to help.", "say": "Hearing Wren is the cause. Running out is the effect. Join them with a linking word, like so, or because. The author does it all the time. Mig couldn’t hear, so she made mistakes."},
   {"who": "clara", "act": "replace", "find": "The kids heard Wren. They ran out to help.", "text": "The kids heard Wren, so they ran out to help.", "say": "The kids heard Wren, so they ran out to help."},
   {"who": "opti", "act": "highlight", "find": "Principal Ortiz saw the kids. She let the garden stay.", "say": "Now try because. It goes before the cause."},
   {"who": "clara", "act": "replace", "find": "Principal Ortiz saw the kids. She let the garden stay.", "text": "Principal Ortiz let the garden stay because she saw how many kids cared.", "say": "Principal Ortiz let the garden stay because she saw how many kids cared."},
   {"who": "opti", "act": "none", "say": "So comes before the effect. Because comes before the cause. Now your reader can follow every step."}],
  "end": "Now it’s your turn. Find two or three places where one thing causes another. Join them with because, so, or that’s why.",
  "ask": {"who": "clara", "q": "Which linking word will you use most?", "opts": [
   {"t": "so", "reply": "Good. Put so right before the effect."},
   {"t": "because", "reply": "Nice. Put because right before the cause."},
   {"t": "that’s why", "reply": "Ooh. That’s why sounds like you’re talking to your reader."},
   {"t": "I’m not sure yet", "reply": "Try both! Read your sentence with so, then with because. Pick the one that sounds best."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My sentences with linking words", "glasses": W11["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My sentences with linking words", "min": 40, "items": [
   "I joined a cause and an effect with so.", "I joined a cause and an effect with because or that’s why.", "I read each sentence out loud to check it."],
  "next": "Next time, you’ll read your whole story and check every cause."},
 "helper": {"idle": W11["helper"]["idle"], "spots": [s for s in W11["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Mig’s Wish", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Start with the soup law. What did it cause? Then what did that cause?"},
   {"find": "Morphology", "say": "Find the describing word in the meaning. Then add ness to the end."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Read both sentences out loud. Your ear will help you hear the one that matches."},
   {"find": "Spelling", "say": "For each word with an s, ask: does it own something? Only owners get an apostrophe."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s in Chapter 28, with the soldier."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about Mig’s ears and how hard it is for her to hear."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 28 and 29. Follow the chain from the soup law to the castle."},
   {"find": "Writer", "say": "Put so before the effect. Put because before the cause.",
    "ask": [{"q": "Can I start a sentence with because?", "a": "Yes! Because the posters were gone, nobody knew. Just make sure the sentence has both parts."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, follow a chain of causes and effects, like dominoes. One falls and knocks over the next. For example, the dog chased a squirrel, so it knocked over the trash, so we had to clean up the yard. Today’s chain starts with the queen’s soup and ends with Mig. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Check the subject. If two people are joined by and, that’s more than one, so the verb has no s. For example: Ana and Lee play tag. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll build ness words yourself. Read what each word means, find the describing word, then add ness to the end. For example: the state of being quiet. Quiet plus ness is quietness.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four new words from Chapters 28 and 29. First, read each sentence and flip its card. Then match each word to its meaning. If you get stuck, think about what the person in the sentence is doing or feeling.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Each row has two sentences. Read both out loud, and tap the one where the verb matches the subject. For example: The frogs jumps, or the frogs jump? Frogs is more than one, so jump is right.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. In each sentence, one word is spelled wrong. It needs an apostrophe, or it has one it shouldn’t. For example: The two kitten’s slept. The kittens don’t own anything, so there’s no apostrophe: kittens. Then you’ll explain the rule.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 28 and 29. Read the Pause and Think question first. It’s in Chapter 28, when Mig climbs into the soldier’s wagon. Stop there and say your answer out loud. Then read Chapter 29, when Mig meets the princess up close.",
      "Read the question first. Then read Chapters 28 and 29 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud why the soldier comes to Uncle’s hut. Then answer the two questions in full sentences. When you explain a chain of events, use first, so, and that is why. For example: First, I forgot my lunch. So I was hungry. That is why I was grumpy.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today, you’ll add linking words that join a cause and its effect: because, so, and that’s why. They help your reader follow the story. So goes before the effect. Because goes before the cause. For example: The water was cold, so Pebble shivered. Pebble shivered because the water was cold. Watch Clara add some.",
      "Tap Opti: today’s goal and listen. Then find Revise on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 11, 3, sorted(glob.glob(PR + 'lesson-11-[1-4]-*.html')))
    write('lesson-11-3.json', D)
