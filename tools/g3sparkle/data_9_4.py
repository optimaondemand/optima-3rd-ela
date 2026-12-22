#!/usr/bin/env python3
"""Lesson 9.4 DATA (Refresh 1): The Tale of Despereaux, Chapters 14-15 (end of Book the First). Book details checked in
Planning docs/despereaux_ocr.txt, Chapters 14-15 only (lines 1393-1585). Gregory's description of the rats is not
quoted or retold. Scripts follow the five writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W9 = day1(9)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "develop",
 "carryLids": ["9.1", "9.2", "9.3"], "carryTitle": "Your story so far",
 "connector": "Last time, Despereaux fell down the dungeon stairs, and you planned your character’s worst moment. Today Despereaux meets Gregory, and you put your whole story plan together.",
 "transcripts": {"welcome": "Welcome back! Last time, Despereaux was pushed down the stairs into the dungeon. Today he is alone in the dark, and then he meets someone new. Here’s something to watch for: what does this new character want from Despereaux?"},
 "glossary": W9["glossary"] + [{"w": "jailer", "m": "a person whose job is to guard a jail or dungeon"}, {"w": "free verse", "m": "a poem with no rhyme"}],
 "sayWords": ["farewell", "unbearable", "perfidy", "trembling"],
 "notes": dict(W9["notes"], vocab=[["farewell", "goodbye, often for a long time"], ["unbearable", "too hard or sad to stand"],
                                   ["perfidy", "turning against someone who trusted you"], ["trembling", "shaking because you are scared or cold"]]),
 "dol": {
  "a": {"raw": "the kings castle had a tall tower",
        "fixed": "<strong>T</strong>he king<strong>’s</strong> castle had a tall tower<strong>.</strong>",
        "why": "The sentence starts with a capital. The castle belongs to the king, so it’s king’s, with an apostrophe and s. The sentence ends with a period."},
  "b": {"raw": "carlos read his uncles letter two times",
        "fixed": "<strong>C</strong>arlos read his uncle<strong>’s</strong> letter two times<strong>.</strong>",
        "why": "Carlos is a name, so it needs a capital. The letter belongs to his uncle, so it’s uncle’s. The sentence ends with a period."}},
 "hints": {
  "fill1": {"h1": "To not approve. Put dis on the front of approve.", "why": "dis + approve = disapprove."},
  "fill2": {"h1": "To not believe. Put dis on the front of believe.", "why": "dis + believe = disbelieve."},
  "fill3": {"h1": "To mount a horse is to get on it. Put dis on the front of mount.", "why": "dis + mount = dismount, to get off a horse."},
  "fill4": {"h1": "Not satisfied. Put dis on the front of satisfied. Keep both s’s!", "why": "dis + satisfied = dissatisfied. One s from dis, one from satisfied."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Gregory has tied around his ankle, and why.", "journal-q3": "… and tell one thing about Despereaux that has stayed the same."},
 "virtue": {"name": "courage", "title": "Courage Watch: Was it brave?", "items": [
   {"t": "Despereaux decides to be brave like a knight, for the Princess Pea.", "ok": True, "why": "He is alone in the dark, and he chooses to be brave anyway."},
   {"t": "Despereaux lets go of his tail and says “Once upon a time” out loud to the dark.", "ok": True, "why": "He uses the words that give him strength, even though he is scared."},
   {"t": "Gregory tells a tiny mouse scary things about the rats.", "ok": False, "why": "Scaring someone smaller than you isn’t brave."}]},
 "since": {"reveal": {"9.3": "It’s Gregory the jailer, a man who has watched over the dungeon for a very long time."}},
 "wordgame": dict(W9["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>disgrace</b>?", "opts": ["grace", "sgrace"], "a": 0, "why": "dis + grace. A disgrace is something that brings shame.", "miss": {"1": "Sgrace isn’t a word. Cover just the d, i, s at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>disagreeable</b> mean?", "opts": ["not nice to be around", "very friendly"], "a": 0, "why": "dis + agreeable. Agreeable means pleasant, so disagreeable means not pleasant.", "miss": {"1": "Agreeable means pleasant and easy to get along with. Dis means the opposite. Which choice is the opposite?"}},
   {"title": "Pick the word", "q": "Which word means <b>to show something is not true</b>?", "opts": ["prove", "disprove"], "a": 1, "why": "dis + prove. To prove is to show it’s true, so disprove is the opposite.", "miss": {"0": "To prove something is to show it is true. Which word has the prefix that means the opposite?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>advantage</b>?", "opts": ["disadvantage", "adventure"], "a": 0, "why": "dis + advantage. An advantage helps you win, and a disadvantage makes it harder.", "miss": {"1": "Adventure starts with some of the same letters, but advantage isn’t hiding inside it."}},
   {"title": "Change y to i?", "q": "<b>apply</b> + ed. Which spelling is right?", "opts": ["applyed", "applied"], "a": 1, "why": "The letter before the y is l, a consonant. So the y changes to i: applied.", "miss": {"0": "Look at the letter before the y. It’s l, a consonant. What happens to the y?"}},
   {"title": "Change y to i?", "q": "<b>dirty</b> + er. Which spelling is right?", "opts": ["dirtier", "dirtyer"], "a": 0, "why": "The letter before the y is t, a consonant. So the y changes to i: dirtier.", "miss": {"1": "The letter before the y is t, a consonant. The y changes to i."}},
   {"title": "Change y to i?", "q": "<b>lucky</b> + ly. Which spelling is right?", "opts": ["luckyly", "luckily"], "a": 1, "why": "The letter before the y is k, a consonant. So the y changes to i: luckily.", "miss": {"0": "The letter before the y is k, a consonant. Does the y stay or change?"}},
   {"title": "Keep the y?", "q": "<b>worry</b> + ing. Which spelling is right?", "opts": ["worrying", "worriing"], "a": 0, "why": "The ending is ing, so the y stays: worrying.", "miss": {"1": "Look: two i’s in a row. Before ing, the y stays."}}])),
 "miss": {"match": VOCAB_MISS_W9C,
  "spot": {"gspot1": "That word doesn’t own anything. Look for the name that owns the rope.",
           "gspot2": "That word doesn’t own anything. Whose hand is it? That word needs the apostrophe.",
           "gspot3": "That word doesn’t own anything. Whose radio is it? That word needs the apostrophe.",
           "gspot4": "That word doesn’t own anything. Whose crown is it? That word needs the apostrophe."},
  "sort": {"replied": "The base word is reply. The letter before the y is l, a consonant, so the y changed to i.",
           "angrily": "The base word is angry. The letter before the y is r, a consonant, so the y changed to i.",
           "prettiest": "The base word is pretty. The letter before the y is t, a consonant, so the y changed to i.",
           "dried": "The base word is dry. The letter before the y is r, a consonant, so the y changed to i.",
           "obeyed": "The base word is obey. The letter before the y is e, a vowel, so the y stayed.",
           "annoyed": "The base word is annoy. The letter before the y is o, a vowel, so the y stayed.",
           "trying": "The base word is try, and the ending is ing. The y always stays before ing.",
           "buying": "The base word is buy, and the ending is ing. The y stays."}},
 "guess": [
  {"id": "ww", "kind": "yesno", "q": "Is each one true about Clara’s plan? Tap Yes or Not yet.", "items": [
   {"t": "Clara’s plan has a beginning that tells who Wren is and what she loves.", "ok": True, "why": "Yes. Wren can hear plants, and she loves the school garden."},
   {"t": "Clara’s plan has a middle where the problem gets worse.", "ok": True, "why": "Yes. Mason tears down the posters, and the bulldozer comes early."},
   {"t": "Clara’s plan has an ending where Wren solves the problem herself.", "ok": True, "why": "Yes. Wren talks to the driver, using what makes her special."},
   {"t": "Clara’s plan tells what Wren ate for breakfast.", "ok": False, "why": "It doesn’t, and it doesn’t need to. A plan only has the big parts of the story."}]}],
 "demo": {"title": "Clara finishes her plan",
  "doc": "Beginning: Wren can hear what plants feel, and she loves the school garden.\nMiddle: The school plans to pave it over. Grandpa Joe helps, but Mason tears down her posters. Then the bulldozer comes a day early.\nEnd:", "moves": [
   {"who": "clara", "act": "none", "say": "Here’s my plan so far. I have a beginning and a middle, but no end yet."},
   {"who": "opti", "act": "highlight", "find": "End:", "say": "How does Wren solve the problem? It’s best when she does it herself. Despereaux saves himself by telling Gregory a story."},
   {"who": "clara", "act": "type", "find": "End:", "text": " Wren tells the driver what the tomato plants are saying. Kids run out to help, even Mason.", "say": "Wren tells the driver what the tomato plants are saying. Kids run out to help, even Mason."},
   {"who": "opti", "act": "none", "say": "And then what happens to the garden?"},
   {"who": "clara", "act": "type", "find": "even Mason.", "text": " Principal Ortiz decides the garden can stay.", "say": "Principal Ortiz decides the garden can stay."},
   {"who": "opti", "act": "highlight", "find": "Wren tells the driver", "say": "Wren solves the problem herself, using the thing that makes her different. That’s a strong ending."}],
  "end": "Now it’s your turn. Write your story plan: a beginning, a middle, and an end where your character solves the problem.",
  "ask": {"who": "clara", "q": "How will your character solve the problem?", "opts": [
   {"t": "Using what makes them different", "reply": "Like Wren hearing the plants! That makes a great ending."},
   {"t": "With a helper", "reply": "Good. Just make sure your character does the most important part."},
   {"t": "By being brave", "reply": "Like Despereaux telling a story in the dark."},
   {"t": "I’m not sure yet", "reply": "Ask: what can my character do that nobody else can?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My story plan", "glasses": ["capital", "endmark", "i", "repeat"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My story plan", "min": 70, "items": [
   "My beginning tells who my character is and what they want.", "My middle tells how the problem gets worse.", "My end tells how my character solves the problem."],
  "next": "Next week, you’ll start writing your story!"},
 "helper": {"idle": W9["helper"]["idle"], "spots": [s for s in W9["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Stories Are Light", "My Word Study Week", "Courage Watch")] + [
   {"find": "What Good Readers", "say": "Gregory wants something, and Despereaux wants something. How does their deal help both of them?"},
   {"find": "Poetry", "say": "Pause a tiny bit at the end of every line. The short lines make the fog feel slow."},
   {"find": "Morphology", "say": "Read what it means. Then put dis on the front of the word that’s being turned around."},
   {"find": "Vocabulary", "say": "Pick two words you know well. Write a sentence about Despereaux with each one."},
   {"find": "Grammar", "say": "Find the word that owns the next thing. That’s the one that needs the apostrophe."},
   {"find": "Spelling", "say": "Find the base word first. Then check the letter before the y, and the ending."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s at the very end of Chapter 14."},
   {"find": "Chapter Thinking", "say": "Think back to Chapter 1. What was Despereaux like then? What is he like now?"},
   {"find": "Writer", "say": "Read your notebook pages from this week. Then put them in order: beginning, middle, end.",
    "ask": [{"q": "Can I change my ending later?", "a": "Yes! Writers change plans all the time. This plan just helps you start next week."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today you meet Gregory the jailer. He wants something from Despereaux, and Despereaux wants something from him. When two characters each want something, they can make a deal. For example, you trade your apple for your friend’s cookie, and you each get what you want. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Look for a word that should show who owns something. Add an apostrophe and s to the owner. For example, the cape that belongs to the queen is the queen’s cape. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll build dis words yourself. Read what each word means, then put dis on the front. For example: to not like. Dis plus like is dislike.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll match this week’s words to their meanings. Then you’ll use two of them in sentences about Despereaux. Here’s a tip: say your sentence out loud first, then write it. For example, if the word is gloomy: The dungeon was dark and gloomy.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. In each sentence, one word should show who owns something, but its apostrophe is missing. Find it. Ask: does this word own the next thing? For example: My sisters bike is blue. The bike belongs to my sister, so it should be sister’s.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll sort eight words: did the y change to i, or did it stay? Find the base word first. For example, denied. Take off the ed, and you get deny. The letter before the y is n, a consonant, so the y changed.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 14 and 15, the end of Book the First. Read the Pause and Think question first. It’s at the very end of Chapter 14, when a loud voice speaks in the dark. Stop there and say your answer out loud. Then read Chapter 15 and meet Gregory.",
      "Read the question first. Then read Chapters 14 and 15 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what Despereaux does to be brave in the dark. Then answer the two questions in full sentences. When you tell how a character changed, tell what they were like before, and what they’re like now. For example: At first, Sam was afraid of the pool. Now he jumps off the diving board.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll put your whole story plan together: a beginning, a middle and an end. The end is where your character solves the problem. In the dungeon, Despereaux saves himself by telling Gregory a story. For example, the turtle who is scared of water might finally paddle across the pond to reach his friend. Watch Clara decide how Wren’s story ends.",
      "Tap Opti: today’s goal and listen. Then find Develop on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 9, 4, sorted(glob.glob(PR + 'lesson-9-[1-4]-*.html')))
    write('lesson-9-4.json', D)
