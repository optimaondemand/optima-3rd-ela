#!/usr/bin/env python3
"""Lesson 13.2 DATA (Refresh 1): The Tale of Despereaux, Chapters 41-42 (the king won't listen; Hovis gives Despereaux
the thread and a needle). Book details checked in Planning docs/despereaux_ocr.txt, Chapters 41-42 only (lines
4196-4463); the Chapter 10 evidence in the Writer's Workshop guess is lines 1033-1052. Scripts follow the five writing
rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W13 = day1(13)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "evidence",
 "carryLids": ["13.1"], "carryTitle": "Your theme ideas",
 "connector": "Last time, Despereaux forgave his father, and you picked a theme. Today Despereaux finds the king, and you find proof for your theme in the book.",
 "transcripts": {"welcome": "Welcome back! Last time, Despereaux forgave his father and told the Mouse Council they were wrong. Today, he finds the king. Here’s something to watch for: when nobody else will save the princess, what does Despereaux decide?"},
 "glossary": W13["glossary"] + [{"w": "metaphor", "m": "calling one thing another thing, with no like or as: hope is a bird"},
                                 {"w": "interrupted sentence", "m": "a sentence with an extra part in the middle, held between two commas"}],
 "sayWords": ["extraordinary", "dismay", "quest", "disagreeable"],
 "notes": dict(W13["notes"], vocab=[["extraordinary", "very unusual and special"], ["dismay", "a sinking feeling of worry and disappointment"],
                                    ["quest", "a long, hard trip to do something important"], ["disagreeable", "not pleasant; something nobody wants to do"]]),
 "dol": {
  "a": {"raw": "this is the most biggest pumpkin in the patch",
        "fixed": "<strong>T</strong>his is the <strong>biggest</strong> pumpkin in the patch<strong>.</strong>",
        "why": "The sentence starts with a capital. Use most or est, never both, so most biggest becomes biggest. The sentence ends with a period."},
  "b": {"raw": "my sister is the faster runner on her team",
        "fixed": "<strong>M</strong>y sister is the <strong>fastest</strong> runner on her team<strong>.</strong>",
        "why": "The sentence starts with a capital. A whole team is more than two runners, so use est: fastest. The sentence ends with a period."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell who the king says will find his daughter instead.", "journal-q3": "… and tell what Hovis is eating."},
 "virtue": {"name": "courage", "title": "Courage Watch: Was it brave?", "items": [
   {"t": "Despereaux speaks up to the crying king, even though he is terrified.", "ok": True, "why": "He’s scared, but he speaks up anyway, because the princess needs help."},
   {"t": "The king covers his ears and hums so he won’t hear about rats.", "ok": False, "why": "He hides from the truth instead of listening."},
   {"t": "Despereaux says, “I will be the knight in shining armor.”", "ok": True, "why": "No one else will save the princess, so he decides to do it himself."}]},
 "since": {"reveal": {"13.1": "He refuses to listen! He covers his ears and hums, because he won’t believe a mouse."}},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 43, Despereaux pushes his thread into the castle kitchen at midnight. Who do you think is there?",
  "opts": ["Cook", "The king", "Mig"]},
 "wordgame": dict(W13["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>nonmetal</b>?", "opts": ["metal", "nonme"], "a": 0, "why": "non + metal. A nonmetal is something that is not metal, like wood.", "miss": {"1": "Nonme isn’t a word. Cover the non. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>nonpoisonous</b> mean?", "opts": ["very poisonous", "not poisonous"], "a": 1, "why": "non + poisonous. Non means not, so it won’t hurt you.", "miss": {"0": "Non means not. Does nonpoisonous sound like very poisonous, or not poisonous?"}},
   {"title": "Pick the word", "q": "Which word means <b>not violent</b>?", "opts": ["nonviolent", "violently"], "a": 0, "why": "non + violent = nonviolent.", "miss": {"1": "Violently ends in ly. It tells how something is done. Which one starts with non?"}},
   {"title": "Which prefix?", "q": "Which is the real word for <b>not happy</b>?", "opts": ["nonhappy", "unhappy"], "a": 1, "why": "Some words use un for not. Unhappy is the real word.", "miss": {"0": "Say it out loud. Have you ever heard nonhappy? Some words use a different prefix for not."}},
   {"title": "Where does it split?", "q": "How do you split <b>puppet</b> into syllables?", "opts": ["pup · pet", "pu · ppet"], "a": 0, "why": "Two p’s in the middle. Split between them: pup · pet.", "miss": {"1": "Find the two consonants in the middle. Split between them, not before them."}},
   {"title": "Closed or not?", "q": "Which word starts with a closed syllable?", "opts": ["silent", "sudden"], "a": 1, "why": "Sud ends in d, so the u is shut in and short.", "miss": {"0": "Say si. It ends with the vowel, so the i is long. Which one ends its first syllable with a consonant?"}},
   {"title": "Where does it split?", "q": "How do you split <b>absent</b> into syllables?", "opts": ["ab · sent", "abs · ent"], "a": 0, "why": "Two consonants in the middle, b and s. Split between them: ab · sent.", "miss": {"1": "Find the two consonants in the middle. Split between them, so each part has a vowel."}},
   {"title": "Short vowel?", "q": "Which word has a short vowel in its first syllable?", "opts": ["hero", "hundred"], "a": 1, "why": "Hun ends in n, so the u is shut in and short.", "miss": {"0": "Say he. It ends with the vowel, so the e is long. Which one has a short vowel?"}}])),
 "miss": {"match": VOCAB_MISS_W13B,
  "morph": {"nonfat": "Cover the non. Fat is left. Non means not. Which meaning is about no fat?",
            "nonslip": "Cover the non. Slip is left. Non means not. Which meaning is about not slipping?",
            "nonhuman": "Cover the non. Human is left. Non means not. Which meaning is about not a person?",
            "nonmember": "Cover the non. Member is left. Non means not. Which meaning is about not being part of a group?"},
  "spot": {"gspot1": "Ask: which word describes a noun? What kind of mouse is it?",
           "gspot2": "Ask: which word describes a noun? What kind of soup is it?",
           "gspot3": "Ask: which word describes a noun? What kind of tears are they?",
           "gspot4": "Ask: which word describes a noun? What kind of needle is it?",
           "spell1": "Find the two consonants in the middle, s and t. Split between them.",
           "spell2": "Find the two consonants in the middle, r and d. Split between them.",
           "spell3": "Find the two consonants in the middle, n and t. Split between them.",
           "spell4": "Find the two consonants in the middle, n and n. Split between them."}},
 "guess": [
  {"id": "ww", "q": "Which one is evidence from the book?", "opts": [
   {"t": "Despereaux is the best mouse ever.", "ok": False, "why": "That’s an opinion. Evidence is something that happens in the book that a reader can check."},
   {"t": "In Chapter 10, Despereaux won’t say he’s sorry for loving the princess, even when the Council tells him to.", "ok": True, "why": "Yes! It happens in the book, and you can check it in Chapter 10."},
   {"t": "Being brave is important.", "ok": False, "why": "That sounds like a theme. Evidence is something that happens in the book that proves it."}]}],
 "demo": {"title": "Clara finds her evidence", "doc": "Theme: Being brave means doing the right thing, even when you’re scared.\nEvidence: Despereaux is very brave.", "moves": [
   {"who": "clara", "act": "none", "say": "Here’s my theme, and here’s my evidence."},
   {"who": "opti", "act": "highlight", "find": "Despereaux is very brave.", "say": "Hmm. That says your theme again, in other words. Evidence is something that happens in the book, so a reader can go check it. What does Despereaux do that’s brave, and scary?"},
   {"who": "clara", "act": "none", "say": "In Chapter 41, he’s terrified of the crying king. But he talks to him anyway."},
   {"who": "clara", "act": "replace", "find": "Despereaux is very brave.", "text": "In Chapter 41, Despereaux is terrified of the crying king, but he speaks up anyway.", "say": "In Chapter 41, Despereaux is terrified of the crying king, but he speaks up anyway."},
   {"who": "opti", "act": "highlight", "find": "terrified of the crying king, but he speaks up anyway", "say": "Now a reader can check it. And it matches your theme: he’s scared, and he still does the right thing."}],
  "end": "Now it’s your turn. Write your theme. Then write two things that happen in the book that prove it, and say which chapter.",
  "ask": {"who": "clara", "q": "Where will you look for your evidence?", "opts": [
   {"t": "This week’s chapters", "reply": "Good. Lots happens this week. Look at Chapters 39 to 42."},
   {"t": "Earlier chapters", "reply": "Nice. Look back at a big moment, like the Mouse Council or the dungeon."},
   {"t": "Both", "reply": "Great. One from earlier and one from this week makes strong proof."},
   {"t": "I’m not sure yet", "reply": "Think of a time a character made a big choice. Does it match your theme?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My theme and evidence", "glasses": W13["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My theme and evidence", "min": 30, "items": [
   "I wrote my theme as a whole sentence.", "I wrote two things that happen in the book.", "I said which chapter each one is from."],
  "next": "Next time, you’ll put it all together in a paragraph."},
 "helper": {"idle": W13["helper"]["idle"], "spots": [s for s in W13["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "The Red Thread", "My Word Study Week", "Courage Watch")] + [
   {"find": "What Good Readers", "say": "Find the choice Despereaux makes when the king won’t help."},
   {"find": "Poetry", "say": "Picture a little bird inside you, singing. What is the poet really talking about?"},
   {"find": "Morphology", "say": "Cover the non. Say the base word. Then add not in front of it."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Find the noun first. Then find the word that tells what kind."},
   {"find": "Spelling", "say": "Find the two consonants in the middle. The split goes between them."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s in Chapter 41."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Who works in the kitchen, even late at night?"},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 41 and 42. Find what the king does, and what Hovis gives."},
   {"find": "Writer", "say": "Evidence is something that happens in the book. Can a reader go check it?",
    "ask": [{"q": "Can my evidence be from an earlier chapter?", "a": "Yes! Any chapter you’ve read is fine. Just say which one."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, watch the choices. A big choice is often a theme clue. For example, a girl finds a wallet full of money and gives it back. Her choice teaches a lesson about honesty. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Use most or est to compare, but never both. For example: That’s the tallest tree in the yard. Not the most tallest. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll match each non word to what it means. Here’s the trick: cover the non, say the base word, then put not in front of it. For example, a nonstick pan. Cover the non, and stick is left. Put not in front: food does not stick to it.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four new words from Chapters 41 and 42. First, read each sentence and flip its card. Then match each word to its meaning. Here’s a tip: picture the scene. For example: The giant cupcake had sparkly candles and three layers. I can picture it, so I know it’s special.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll find the adjective in each sentence. Find the noun first. Then ask, what kind? For example: The puppy chewed a muddy shoe. Shoe is the noun. What kind of shoe? Muddy. That’s the adjective. Then you’ll explain adjectives in your own words.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll pick the right way to split long words. Find the two consonants in the middle, and split between them. For example, button: but, ton. The two t’s get split apart.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 41 and 42. Read the Pause and Think question first. It’s in Chapter 41, when the king covers his ears. Stop there and say your answer out loud. Then read Chapter 42, when Despereaux visits Hovis, the threadmaster.",
      "Read the question first. Then read Chapters 41 and 42 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud where Despereaux finds the king. Then answer the two questions in full sentences. When you tell how something will help, say what it will do. For example: The flashlight will help Max, because he can see in the dark cave.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you picked a theme. Today, you’ll find evidence. Evidence is something that happens in the book that proves your theme. For example, if the theme is, hard work pays off, the evidence is: the third pig builds with bricks, and the wolf can’t blow his house down. Watch Clara find hers.",
      "Tap Opti: today’s goal and listen. Then find Find Evidence on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 13, 2, sorted(glob.glob(PR + 'lesson-13-[1-4]-*.html')))
    write('lesson-13-2.json', D)
