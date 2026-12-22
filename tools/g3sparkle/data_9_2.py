#!/usr/bin/env python3
"""Lesson 9.2 DATA (Refresh 1): The Tale of Despereaux, Chapters 10-11. Book details checked in
Planning docs/despereaux_ocr.txt, Chapters 10-11 only (lines 910-1179). The "black heart" line and the thread "of death"
are not used. Scripts follow the five writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W9 = day1(9)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "develop",
 "carryLids": ["8.4", "9.1"], "carryTitle": "Your character and their problem",
 "connector": "Last time, the Mouse Council voted to send Despereaux to the dungeon, and you wrote your character’s problem. Today Despereaux stands trial, and you decide who helps your character.",
 "transcripts": {"welcome": "Welcome back! Last time, the Mouse Council voted to send Despereaux to the dungeon. Today he stands in front of every mouse in the castle. Here’s something to watch for: you’ll meet a mouse called the threadmaster. What does he want for Despereaux?"},
 "glossary": W9["glossary"] + [{"w": "trial", "m": "a meeting where a group decides if someone broke a rule"},
                                {"w": "threadmaster", "m": "the mouse whose job is to tie the red thread"},
                                {"w": "free verse", "m": "a poem with no rhyme"}],
 "sayWords": ["renounce", "civilized", "defiance", "appreciate"],
 "notes": dict(W9["notes"], vocab=[["renounce", "to say you give something up, or that you were wrong"], ["civilized", "calm, polite and following the rules"],
                                   ["defiance", "standing up against someone instead of obeying"], ["appreciate", "to be thankful for something"]]),
 "dol": {
  "a": {"raw": "ava borrowed her brothers bike on saturday",
        "fixed": "<strong>A</strong>va borrowed her brother<strong>’s</strong> bike on <strong>S</strong>aturday<strong>.</strong>",
        "why": "Ava is a name and Saturday is a day of the week, so both need capitals. The bike belongs to her brother, so it’s brother’s. The sentence ends with a period."},
  "b": {"raw": "the babys blanket fell on the floor",
        "fixed": "<strong>T</strong>he baby<strong>’s</strong> blanket fell on the floor<strong>.</strong>",
        "why": "The sentence starts with a capital. The blanket belongs to one baby, so it’s baby’s, with an apostrophe and s. The sentence ends with a period."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Despereaux decides after the threadmaster speaks.", "journal-q3": "… and tell what the threadmaster smells like, and why that might matter."},
 "virtue": {"name": "courage", "title": "Courage Watch: Was it brave?", "items": [
   {"t": "Despereaux says no. He will not say he is sorry for loving the princess.", "ok": True, "why": "Every mouse in the castle is against him, and he still tells the truth."},
   {"t": "The crowd of mice shouts “To the dungeon!” all together.", "ok": False, "why": "It’s easy to shout with a crowd. It isn’t brave."},
   {"t": "The threadmaster whispers, “Be brave for the princess.”", "ok": True, "why": "He says something kind, even though the other mice would be angry if they heard."}]},
 "since": {"reveal": {"9.1": "He says no! He won’t say he is sorry, because he loves the princess."}},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 12, Despereaux’s mother gets to say one last word to him. What do you think she will say?",
  "opts": ["“I will go in your place.”", "“Farewell.”", "“Be brave.”"]},
 "wordgame": dict(W9["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>disqualify</b>?", "opts": ["qualify", "squalify"], "a": 0, "why": "dis + qualify. To disqualify someone is to say they can’t be in the game.", "miss": {"1": "Squalify isn’t a word. Cover just the d, i, s at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>disinfect</b> mean?", "opts": ["to get germs on something", "to clean away the germs"], "a": 1, "why": "dis + infect. Infect means to give germs, so disinfect is the opposite.", "miss": {"0": "To infect is to give germs. Dis means the opposite. What’s the opposite of giving germs?"}},
   {"title": "Pick the word", "q": "Which word means <b>to stop doing something</b>?", "opts": ["continue", "discontinue"], "a": 1, "why": "dis + continue. Continue means keep going, so discontinue means stop.", "miss": {"0": "Continue means keep going. Which word has the prefix that means the opposite?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>place</b>?", "opts": ["displace", "display"], "a": 0, "why": "dis + place. To displace something is to move it out of its place.", "miss": {"1": "Cover the dis in display. Play is left, not place."}},
   {"title": "Change y to i?", "q": "<b>bury</b> + ed. Which spelling is right?", "opts": ["buried", "buryed"], "a": 0, "why": "The letter before the y is r, a consonant. So the y changes to i: buried.", "miss": {"1": "Look at the letter before the y. It’s r, a consonant. What happens to the y?"}},
   {"title": "Change y to i?", "q": "<b>easy</b> + er. Which spelling is right?", "opts": ["easyer", "easier"], "a": 1, "why": "The letter before the y is s, a consonant. So the y changes to i: easier.", "miss": {"0": "The letter before the y is s, a consonant. The y changes to i."}},
   {"title": "Change y to i?", "q": "<b>hungry</b> + ly. Which spelling is right?", "opts": ["hungrily", "hungryly"], "a": 0, "why": "The letter before the y is r, a consonant. So the y changes to i: hungrily.", "miss": {"1": "The letter before the y is r, a consonant. Does the y stay or change?"}},
   {"title": "Keep the y?", "q": "<b>fly</b> + ing. Which spelling is right?", "opts": ["fliing", "flying"], "a": 1, "why": "The ending is ing, so the y stays: flying.", "miss": {"0": "Ing starts with i. Two i’s in a row would look strange. What happens to the y before ing?"}}])),
 "miss": {"match": VOCAB_MISS_W9B,
  "morph": {"disobey": "Cover the dis. Obey is left. Obey means do what you’re told. Which meaning is the opposite?",
            "displease": "Cover the dis. Please is left. To please someone makes them happy. Which meaning is the opposite?",
            "discomfort": "Cover the dis. Comfort is left. Which meaning is about not being comfortable?",
            "disable": "Cover the dis. Able is left. Which meaning is about not being able to work?"},
  "spot": {"gspot1": "Look for the word with an apostrophe and s. Whose neck is it?",
           "gspot2": "Look for the word with an apostrophe and s. Whose drum is it?",
           "gspot3": "Look for the word with an apostrophe and s. Whose eyes are they?",
           "gspot4": "Look for the word with an apostrophe and s. Whose voice is it?",
           "spell1": "The base word is copy. The letter before the y is p, a consonant. Should the y change to i?",
           "spell2": "The base word is funny. The letter before the y is n, a consonant. Should the y change to i?",
           "spell3": "The base word is empty. The letter before the y is t, a consonant. Should the y change to i?",
           "spell4": "The base word is spray. The letter before the y is a, a vowel. Should the y change, or stay?"}},
 "guess": [
  {"id": "ww", "q": "Which one makes Wren’s problem harder?", "opts": [
   {"t": "Grandpa Joe gives her a watering can.", "ok": False, "why": "That’s Grandpa Joe helping. Which one gets in her way?"},
   {"t": "Mason tears down her posters.", "ok": True, "why": "Yes! Now fewer people will know about the garden. That makes it harder."},
   {"t": "Wren eats her lunch.", "ok": False, "why": "That doesn’t help or hurt her problem. Which one gets in her way?"}]}],
 "demo": {"title": "Clara adds a helper and a troublemaker", "doc": "Grandpa Joe helps Wren.", "moves": [
   {"who": "clara", "act": "none", "say": "Wren needs help to save the garden. So I wrote: Grandpa Joe helps Wren."},
   {"who": "opti", "act": "highlight", "find": "helps Wren", "say": "How does he help? Show what he does. In the book, the threadmaster helps Despereaux by whispering, be brave for the princess."},
   {"who": "clara", "act": "replace", "find": "Grandpa Joe helps Wren.", "text": "Grandpa Joe helps Wren make posters that say SAVE OUR GARDEN.", "say": "Grandpa Joe helps Wren make posters that say Save Our Garden."},
   {"who": "opti", "act": "none", "say": "Now I can see it. Who makes things harder, the way the crowd of mice did for Despereaux?"},
   {"who": "clara", "act": "type", "find": "SAVE OUR GARDEN.", "text": "\nBut Mason tears the posters down and tells everyone she’s weird.", "say": "But Mason tears the posters down and tells everyone she’s weird."},
   {"who": "opti", "act": "highlight", "find": "Mason tears the posters down", "say": "A helper, and someone who makes it harder. Now the middle of your story has some trouble in it."}],
  "end": "Now it’s your turn. Write who helps your character and what they do. Then write who makes it harder.",
  "ask": {"who": "clara", "q": "Who will make things harder for your character?", "opts": [
   {"t": "A bully", "reply": "Okay. What does the bully do that makes the problem worse?"},
   {"t": "A grown-up", "reply": "Like the Head Mouse! What rule does the grown-up use?"},
   {"t": "Someone they trusted", "reply": "Ooh, like Furlough. That will surprise your reader."},
   {"t": "I’m not sure yet", "reply": "Think about who wants something different from your character. That person can make it harder."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "Who helps and who makes it harder", "glasses": ["capital", "endmark", "i", "repeat"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "Who helps and who makes it harder", "min": 50, "items": [
   "I wrote who helps my character.", "I showed what the helper does.", "I wrote who makes the problem harder, and what they do."],
  "next": "Next time, you’ll plan the moment when everything goes wrong."},
 "helper": {"idle": W9["helper"]["idle"], "spots": [s for s in W9["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Stories Are Light", "My Word Study Week", "Courage Watch")] + [
   {"find": "What Good Readers", "say": "The Head Mouse and the threadmaster want very different things. Listen to what each one says."},
   {"find": "Poetry", "say": "Read it slowly. Look at how short the first line is, and how long the third one is."},
   {"find": "Morphology", "say": "Cover the dis. Say the word that’s left. Then think of its opposite."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Look for the word with an apostrophe and s. Then ask: who owns what?"},
   {"find": "Spelling", "say": "Find the base word. Is the letter before the y a vowel or a consonant?"},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s at the trial."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about how his mother has acted so far."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 10 and 11. Find what Despereaux says, and what the threadmaster whispers."},
   {"find": "Writer", "say": "Show what the helper does, not just that they help.",
    "ask": [{"q": "Can the troublemaker be nice later?", "a": "Yes! Characters can change. For now, just show how they make the problem harder."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today you meet two new characters, the Head Mouse and the threadmaster. Ask what each one wants. They want very different things for Despereaux. For example, at a soccer game, one coach wants her team to win, and the other coach wants his team to win. Same game, different wants. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Look for a word that should show who owns something, and add an apostrophe and s. For example, the backpack that belongs to the girl is the girl’s backpack. And days of the week start with a capital letter. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, dis means not, or the opposite. Today you’ll match each dis word to what it means. Here’s a trick: cover the dis, say the word that’s left, then think of its opposite. For example, disappear. Cover the dis, and you get appear. Disappear is the opposite of appear.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four new words from Chapters 10 and 11. First, read each sentence and flip its card. Then match each word to its meaning. Here’s a tip: look at what happens right before the word. For example: Lily finished the whole puzzle. She felt proud. Finishing the puzzle tells you why she felt proud.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll find the possessive noun in each sentence. Look for the word with an apostrophe and s. Then ask who owns what. For example: The girl’s backpack was red. Girl’s has an apostrophe and s, so the backpack belongs to the girl. Then you’ll explain it in your own words.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll pick the right spelling when an ending goes on a word that ends in y. Find the letter before the y. For example, pity plus ed. The letter before the y is t, a consonant, so the y changes: pitied.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 10 and 11. Read the Pause and Think question first. It’s at the trial, when the Head Mouse tells Despereaux to say he is sorry. Stop there and say your answer out loud. Then read on, and meet the threadmaster.",
      "Read the question first. Then read Chapters 10 and 11 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what the Head Mouse asks Despereaux to do. Then answer the two questions in full sentences. When something surprises you, tell why. For example: It was surprising, because the quiet kid gave the loudest speech.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you gave your character a problem. Today you’ll decide who helps, and who makes it harder. Almost every mouse turns against Despereaux, but the threadmaster whispers, be brave. For example, a turtle who is scared of water might get help from a friendly duck, and get teased by a crab. Watch Clara add a helper and a troublemaker.",
      "Tap Opti: today’s goal and listen. Then find Develop on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 9, 2, sorted(glob.glob(PR + 'lesson-9-[1-4]-*.html')))
    write('lesson-9-2.json', D)
