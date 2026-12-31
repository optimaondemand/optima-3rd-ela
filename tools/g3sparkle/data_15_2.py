#!/usr/bin/env python3
"""Lesson 15.2 DATA (Refresh 1): The Tale of Despereaux, reread Chapters 20 and 51 (two turning points). Book details
checked in Planning docs/despereaux_ocr.txt (Ch. 20 = lines 2073-2166, Ch. 21 = 2167-2246, Ch. 51 = 5209-5331).
The threats in Chapter 51 aren't repeated. Scripts follow the five writing rules; examples are never answers on the
page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W15 = day1(15)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "response",
 "carryLids": ["15.1"], "carryTitle": "Your plan",
 "connector": "Last time, you reread two beginnings and planned how Despereaux changes. Today you reread two turning points, and you turn your plan into sentences.",
 "transcripts": {"welcome": "Welcome back! Last time, you reread how Despereaux and Roscuro began. Today, you’ll reread two moments that changed everything. Both of them have soup in them. Here’s something to watch for: how is the soup different the second time?"},
 "glossary": W15["glossary"] + [{"w": "metaphor", "m": "calling one thing another thing; sometimes it stands for something bigger"}],
 "sayWords": ["beckoning", "discovered", "insult", "enemy"],
 "notes": dict(W15["notes"], vocab=[["beckoning", "waving or calling someone to come closer"], ["discovered", "found or seen by someone"],
                                    ["insult", "something said to hurt someone’s feelings"], ["enemy", "someone who is against you"]]),
 "dol": {
  "a": {"raw": "my sister read the story slow",
        "fixed": "<strong>M</strong>y sister read the story <strong>slowly</strong><strong>.</strong>",
        "why": "The sentence starts with a capital. The word tells how she read, so it needs to be an adverb: slowly. The sentence ends with a period."},
  "b": {"raw": "the kitten purred sweet on my lap",
        "fixed": "<strong>T</strong>he kitten purred <strong>sweetly</strong> on my lap<strong>.</strong>",
        "why": "The sentence starts with a capital. The word tells how the kitten purred, so it needs to be an adverb: sweetly. The sentence ends with a period."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell which of those things leads to the princess being taken to the dungeon.", "journal-q3": "… and tell who gets to eat soup at the very end."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "The Pea shouts, “A rat!” when she sees Roscuro on the chandelier.", "ok": False, "why": "She’s surprised and doesn’t know it, but the word rat hurts Roscuro’s feelings."},
   {"t": "Despereaux lowers his needle when the princess says no.", "ok": True, "why": "He listens to her and chooses not to hurt anyone."},
   {"t": "The princess offers Roscuro soup in the banquet hall.", "ok": True, "why": "She doesn’t like him, but she chooses to be kind anyway."}]},
 "wordgame": dict(W15["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>runner</b>?", "opts": ["runn", "run"], "a": 1, "why": "run + er. The n doubles, so it’s runner: one who runs.", "miss": {"0": "Runn isn’t a word. The n doubled when er was added. What’s the real word?"}},
   {"title": "What does it mean?", "q": "What does <b>louder</b> mean?", "opts": ["one who is loud", "more loud"], "a": 1, "why": "Loud is a describing word, so er means more: more loud.", "miss": {"0": "Loud describes a sound. After a describing word, er means more."}},
   {"title": "Pick the word", "q": "Which word means <b>one who bakes</b>?", "opts": ["baker", "baking"], "a": 0, "why": "bake + er = baker. The e at the end of bake and the e in er share: baker.", "miss": {"1": "Baking is the action. Which word has er, meaning one who?"}},
   {"title": "What does it mean?", "q": "What does <b>writer</b> mean?", "opts": ["more write", "one who writes"], "a": 1, "why": "Write is an action, so er means one who: one who writes. Kate DiCamillo is a writer.", "miss": {"0": "Write is an action, not a describing word. After an action, er means one who."}},
   {"title": "Where does it split?", "q": "How do you split <b>carpet</b> into syllables?", "opts": ["car · pet", "ca · rpet"], "a": 0, "why": "Keep the a and the r together: car · pet.", "miss": {"1": "The r changes the a, so they stay together. Where does ar end?"}},
   {"title": "Hear the r", "q": "Which word has the or sound, like in corn?", "opts": ["spot", "sport"], "a": 1, "why": "The r comes right after the o, so it says /or/: sport.", "miss": {"0": "Spot has a short o, with no r. Listen for /or/."}},
   {"title": "Spell it", "q": "Which is the right spelling?", "opts": ["nurse", "nerse"], "a": 0, "why": "The er sound in nurse is spelled ur.", "miss": {"1": "Er, ir and ur all sound the same. In this word, it’s the u."}},
   {"title": "Where does it split?", "q": "How do you split <b>dirty</b> into syllables?", "opts": ["di · rty", "dir · ty"], "a": 1, "why": "Keep the i and the r together: dir · ty.", "miss": {"0": "The r changes the i, so they stay together. Where does ir end?"}}])),
 "miss": {"match": VOCAB_MISS_W15B,
  "morph": {"player": "Cover the er. Play is left. Play is an action, so er means one who. Which meaning is about playing?",
            "softer": "Cover the er. Soft is left. Soft describes, so er means more. Which meaning is about soft?",
            "helper": "Cover the er. Help is left. Help is an action, so er means one who. Which meaning is about helping?",
            "older": "Cover the er. Old is left. Old describes, so er means more. Which meaning is about old?"},
  "spot": {"gspot1": "Find the action: stirred. Which word tells how Cook stirred?",
           "gspot2": "Find the action: smiled. Which word tells how the princess smiled?",
           "gspot3": "Find the action: went out. Which word tells when the candle went out?",
           "gspot4": "Find the action: held. Which word tells how Despereaux held his needle?",
           "spell1": "Say market. The a has an r right after it. Keep them together.",
           "spell2": "Say turkey. The u has an r right after it. Keep them together.",
           "spell3": "Say thirteen. The i has an r right after it. Keep them together.",
           "spell4": "Say surprise. The u has an r right after it. Keep them together."}},
 "guess": [
  {"id": "ww", "q": "Which sentence gives proof from the book?", "opts": [
   {"t": "Despereaux grows up a lot.", "ok": False, "why": "That’s true, but where’s the proof? Which scene shows it?"},
   {"t": "Despereaux’s brothers and sisters step back, away from him.", "ok": True, "why": "Yes! That’s a real moment from Chapter 1. A reader can find it."},
   {"t": "Despereaux is a mouse.", "ok": False, "why": "That’s true, but it doesn’t show how he changes. Look for a real moment."}]}],
 "demo": {"title": "Clara drafts her explanation", "doc": "Beginning: His family thinks something is wrong with him. (Chapter 1)\nMiddle: He tells the Mouse Council no. (Chapter 11)\nEnd: The princess calls him her knight. (Chapter 51)", "moves": [
   {"who": "clara", "act": "none", "say": "Today I turn my plan into sentences. I start each part with a time word."},
   {"who": "clara", "act": "replace", "find": "Beginning: His family thinks something is wrong with him. (Chapter 1)", "text": "At the beginning, Despereaux’s family thinks something is wrong with him. His eyes are open, and his ears are too big.", "say": "At the beginning, his family thinks something is wrong with him. Then I added what they notice: his eyes are open, and his ears are too big. That’s proof from Chapter 1."},
   {"who": "opti", "act": "highlight", "find": "At the beginning", "say": "See her time words? At the beginning tells the reader exactly where we are in the book."},
   {"who": "clara", "act": "replace", "find": "Middle: He tells the Mouse Council no. (Chapter 11)", "text": "In the middle, he is brave.", "say": "In the middle, he is brave."},
   {"who": "clara", "act": "replace", "find": "End: The princess calls him her knight. (Chapter 51)", "text": "At the end, he finds the princess in the dungeon, and she calls him her knight. So Despereaux changes from a mouse nobody believes in to a real knight.", "say": "At the end, he finds the princess, and she calls him her knight. And my last sentence says how he changes, from what to what."}],
  "end": "Now it’s your turn. Write two or three sentences for each part. Start each part with a time word.",
  "ask": {"who": "clara", "q": "Which part will you write first?", "opts": [
   {"t": "The beginning", "reply": "Good. Start with At the beginning, and add one thing that happens."},
   {"t": "The middle", "reply": "Nice. Start with In the middle, and tell what he does."},
   {"t": "The end", "reply": "Ooh. Start with At the end, and say how he’s different now."},
   {"t": "I’m not sure yet", "reply": "Start at the beginning. Look at your plan, and turn the first line into a sentence."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My draft", "glasses": W15["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My draft", "min": 80, "items": [
   "I wrote about the beginning, the middle and the end.", "Each part starts with a time word.", "My last sentence says how Despereaux changes, from what to what."],
  "next": "Next time, you’ll read your draft out loud and make it clearer."},
 "helper": {"idle": W15["helper"]["idle"], "spots": [s for s in W15["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Back to the Beginning", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "A turning point changes where the story goes. Ask: what happened because of it?"},
   {"find": "Poetry", "say": "Picture the arrow flying away. Can the poet see where it lands?"},
   {"find": "Morphology", "say": "Cover the er. Is the word that’s left an action or a describing word?"},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Find the action word first. Then find the word that tells how or when it happened."},
   {"find": "Spelling", "say": "Find the vowel with the r right after it. Keep them together in one syllable."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It comes at the end of Chapter 20."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 20 and 51. Find the soup in each one."},
   {"find": "Writer", "say": "Look at your plan. Turn each line into two or three sentences.",
    "ask": [{"q": "How long should it be?", "a": "Two or three sentences for each part is plenty. That’s about six to nine sentences in all."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, reread two turning points. A turning point changes where the whole story goes. For example, in a soccer game, one missed kick can change who wins. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Find the action word. Then ask: does the word that tells how need l, y on the end? For example: The bee buzzed busily. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll match each e, r word to what it means. Cover the e, r, and look at the base word. An action? It means one who. A describing word? It means more. For example, a skater is one who skates.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four words from Chapters 20 and 51. First, read each sentence and flip its card. Then match each word to its meaning. Here’s a tip: say the word in a sentence about you. For example, if the word is enemy: My cat thinks the vacuum is her enemy.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll find the adverb in each sentence. Find the action word first. Then find the word that tells how or when. For example: The baby giggled cheerfully. Giggled is the action. Cheerfully tells how. Then you’ll explain adverbs in your own words.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll pick the right way to split long words. Find the vowel with an r right after it, and keep them together. For example, garden: gar, den.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll reread Chapters 20 and 51. Both have Roscuro, the princess, and soup. Read the Pause and Think question first. It’s at the end of Chapter 20, when Roscuro falls. Stop there and say your answer out loud. Then read Chapter 51.",
      "Read the question first. Then reread Chapters 20 and 51 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what the princess offers Roscuro. Then answer the two questions in full sentences. When you tell what something caused, use because. For example: Because the dog chased the cat, the vase fell and broke.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you planned. Today, you turn your plan into sentences. Start each part with a time word: at the beginning, in the middle, at the end. For example: At the beginning, the puppy chewed everything. Watch Clara draft hers.",
      "Tap Opti: today’s goal and listen. Then find Draft on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 15, 2, sorted(glob.glob(PR + 'lesson-15-[1-4]-*.html')))
    write('lesson-15-2.json', D)
