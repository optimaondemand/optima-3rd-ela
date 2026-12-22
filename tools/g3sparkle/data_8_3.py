#!/usr/bin/env python3
"""Lesson 8.3 DATA (Refresh 1): The Tale of Despereaux, Chapters 5-7. Book details checked in
Planning docs/despereaux_ocr.txt, Chapters 5-7 only (lines 495-752). The king's "have you killed" line is never quoted or
paraphrased, and nothing from later chapters (the queen, the rats) is told. Scripts follow the five writing rules;
examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W8 = day1(8)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "seed",
 "carryLids": ["8.1", "8.2"], "carryTitle": "Your character so far",
 "connector": "Last time, Despereaux found the music, and you gave your character a name and a look. Today the princess meets Despereaux, and you’ll show how others treat your character.",
 "transcripts": {"welcome": "Welcome back! Last time, Despereaux followed the music all the way to the king’s feet. Today the Princess Pea gets a close look at him, and so does his brother Furlough. Here’s something to watch for: each character treats Despereaux differently. Who is kind to him, and who isn’t?"},
 "glossary": W8["glossary"] + [{"w": "council", "m": "a group that meets to make decisions"}, {"w": "knight", "m": "a soldier long ago who served a king or queen"}],
 "sayWords": ["adoringly", "council", "velvet", "honor"],
 "notes": dict(W8["notes"], vocab=[["adoringly", "in a way that shows great love"], ["council", "a group that meets to make decisions"],
                                   ["velvet", "a very soft, smooth cloth"], ["honor", "to show someone great respect"]]),
 "dol": {
  "a": {"raw": "our class read four storys about brave knights",
        "fixed": "<strong>O</strong>ur class read four <strong>stories</strong> about brave knights<strong>.</strong>",
        "why": "Our starts the sentence, so it needs a capital. Story ends in a consonant and y, so the y changes to i and adds es: stories. The sentence ends with a period."},
  "b": {"raw": "ava picked six cherrys from the tree",
        "fixed": "<strong>A</strong>va picked six <strong>cherries</strong> from the tree<strong>.</strong>",
        "why": "Ava is a name, so it needs a capital. Cherry ends in a consonant and y, so the y changes to i and adds es: cherries. The sentence ends with a period."}},
 "hints": {
  "gfill1": {"h1": "Wish ends in sh. What do words that end in sh add?", "why": "wish + es = wishes."},
  "gfill2": {"h1": "Berry ends in a consonant and y. Change the y to i, then add es.", "why": "berry → berries."},
  "gfill3": {"h1": "Child doesn’t add s. It changes. Think: one child, a room full of ...", "why": "one child, two children."},
  "gfill4": {"h1": "Tooth changes in the middle, like foot and feet.", "why": "one tooth, two teeth."},
  "sfill1": {"h1": "Ing starts with a vowel. Drop the silent e from dance first.", "why": "dance + ing = dancing."},
  "sfill2": {"h1": "Ly starts with a consonant. Does the e in love stay or go?", "why": "love + ly = lovely. The e stays."},
  "sfill3": {"h1": "Ed starts with a vowel. Drop the silent e from rake first.", "why": "rake + ed = raked."},
  "sfill4": {"h1": "Est starts with a vowel. Drop the silent e from nice first.", "why": "nice + est = nicest."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what the princess says about his ears.", "journal-q3": "… and tell what Despereaux says as he runs to the hole in the wall."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "The Pea tells Despereaux his ears are like small pieces of velvet.", "ok": True, "why": "Other mice made fun of his big ears. She says something nice about them."},
   {"t": "Despereaux holds out his handkerchief when the princess cries.", "ok": True, "why": "He sees she’s sad, and he tries to help, even though it’s dangerous for him."},
   {"t": "The king stamps his foot and shouts “Scat!” at Despereaux.", "ok": False, "why": "He scares a tiny mouse who only wanted to listen to the music."}]},
 "since": {"reveal": {"8.2": "She’s kind to him! She smiles at him and touches the top of his head."}},
 "wordgame": dict(W8["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>hatless</b>?", "opts": ["hat", "hatl"], "a": 0, "why": "hat + less. Hatless means without a hat.", "miss": {"1": "Hatl isn’t a word. Cover the less at the end. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>starless</b> mean?", "opts": ["full of stars", "without stars"], "a": 1, "why": "star + less. A starless night has no stars.", "miss": {"0": "Ful means full of. Less means something else. Think of sleepless: without sleep."}},
   {"title": "Pick the word", "q": "Which word means <b>without sleeves</b>?", "opts": ["sleeveless", "sleevey"], "a": 0, "why": "sleeve + less. A sleeveless shirt has no sleeves.", "miss": {"1": "That one doesn’t end in less. Which one has the ending that means without?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>friend</b>?", "opts": ["fried", "friendless"], "a": 1, "why": "friend + less. Friendless means without any friends.", "miss": {"0": "Fried has some of the same letters, but friend isn’t hiding inside it."}},
   {"title": "Drop the e?", "q": "<b>write</b> + ing. Which spelling is right?", "opts": ["writeing", "writing"], "a": 1, "why": "Ing starts with a vowel, so the silent e drops: writing.", "miss": {"0": "Ing starts with i, a vowel. What happens to the silent e before a vowel ending?"}},
   {"title": "Drop the e?", "q": "<b>save</b> + ed. Which spelling is right?", "opts": ["saved", "saveed"], "a": 0, "why": "Ed starts with a vowel, so the silent e drops: saved.", "miss": {"1": "Ed starts with e, a vowel. The silent e drops, so there’s only one e."}},
   {"title": "Drop the e?", "q": "<b>safe</b> + er. Which spelling is right?", "opts": ["safeer", "safer"], "a": 1, "why": "Er starts with a vowel, so the silent e drops: safer.", "miss": {"0": "Er starts with e, a vowel. Drop the silent e first."}},
   {"title": "Keep the e?", "q": "<b>move</b> + ment. Which spelling is right?", "opts": ["movement", "movment"], "a": 0, "why": "Ment starts with a consonant, so the e stays: movement.", "miss": {"1": "Ment starts with m. That’s a consonant. Does the e drop or stay?"}}])),
 "miss": {"match": VOCAB_MISS_W8C,
  "spot": {"mspot1": "Ful means full of. Less means without. Which one means without rest?",
           "mspot2": "Ful means full of. Less means without. Which one means without power?",
           "mspot3": "Ful means full of. Less means without. Which one means without thinking of others?",
           "mspot4": "Ful means full of. Less means without. Which one means without any taste?"}},
 "guess": [
  {"id": "ww", "q": "Which sentence shows how Mason feels about Wren?", "opts": [
   {"t": "Mason doesn’t like Wren.", "ok": False, "why": "That tells you, but it doesn’t show you. What would Mason say or do?"},
   {"t": "Mason rolled his eyes and walked away.", "ok": True, "why": "Yes! You can see what he does, so you can figure out how he feels."},
   {"t": "Mason is in Wren’s class.", "ok": False, "why": "That tells where he is, not how he feels about her. Which one shows what he does?"}]}],
 "demo": {"title": "Clara shows how others treat Wren", "doc": "The other kids think Wren is weird.", "moves": [
   {"who": "clara", "act": "none", "say": "I wrote how other kids treat Wren. The other kids think Wren is weird."},
   {"who": "opti", "act": "highlight", "find": "The other kids think Wren is weird.", "say": "That tells me, but it doesn’t show me. In the book, Furlough yells, “He’s nuts!” and runs off. What does one kid say or do to Wren?"},
   {"who": "clara", "act": "replace", "find": "The other kids think Wren is weird.", "text": "Mason rolled his eyes. “She talks to weeds,” he said.", "say": "Mason rolled his eyes. She talks to weeds, he said."},
   {"who": "opti", "act": "none", "say": "Now I can see it. Is anyone kind to Wren, like the Princess Pea was kind to Despereaux?"},
   {"who": "clara", "act": "type", "find": "he said.", "text": "\nBut Grandpa Joe handed her a watering can. “What are the beans saying today?” he asked.", "say": "But Grandpa Joe handed her a watering can. What are the beans saying today? he asked."},
   {"who": "opti", "act": "highlight", "find": "But Grandpa Joe", "say": "One unkind, one kind. Each one shows what the person says or does, so your reader figures out how they feel."}],
  "end": "Now it’s your turn. Show how two characters treat yours: one who is unkind, and one who is kind.",
  "ask": {"who": "clara", "q": "Who will be kind to your character?", "opts": [
   {"t": "A friend", "reply": "Nice. What does your friend do that shows they care?"},
   {"t": "Someone in their family", "reply": "Great. Someone in a family can be kind, even when others aren’t."},
   {"t": "Someone unexpected", "reply": "Ooh, I love that. The princess was a surprise for Despereaux too."},
   {"t": "I’m not sure yet", "reply": "Think about who might understand your character. Start with them."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "How others treat my character", "glasses": ["capital", "endmark", "i", "repeat"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "How others treat my character", "min": 50, "items": [
   "I showed one character who is unkind to mine.", "I showed one character who is kind to mine.", "I showed what each one says or does."],
  "next": "Next time, you’ll put your whole character card together."},
 "helper": {"idle": W8["helper"]["idle"], "spots": [s for s in W8["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Up to the Music", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Watch each character who sees Despereaux. What do they say? What do they do?"},
   {"find": "Morphology", "say": "Ful means full of. Less means without. Read both words, then tap the without word."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Check the end of the word. Does it end in sh or y? Or is it one that changes in the middle?"},
   {"find": "Spelling", "say": "Look at the first letter of the ending. A vowel? Drop the e. A consonant? Keep it."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s when Furlough sees his brother."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 5 to 7. Tell what each character says or does."},
   {"find": "Writer", "say": "Show, don’t tell. Write what a character says or does, not just how they feel.",
    "ask": [{"q": "Do I need quotation marks?", "a": "If someone talks, yes. Put their exact words inside quotation marks, like you learned in week 4."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Good readers notice how other characters treat a character. It tells you about both of them. For example, if one kid shares her snack with the new kid, and another kid laughs at him, you learn something about all three. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Look for a noun that ends in y. When a word ends in a consonant and y, change the y to i and add es. For example, one fly, two flies. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, ful means full of, and less means without. Today you’ll pick the word that means without. For example, joyful means full of joy, and joyless means without any joy. Read both words. Then tap the less word.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four new words from Chapters 5, 6 and 7. First, read each sentence and flip its card. Then match each word to its meaning. If you get stuck, think about who is talking. For example, if a coach says, Great hustle! you know hustle is something good to do on a team.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll write plural nouns yourself. Check the end of each word first. Words that end in sh add es. Words that end in a consonant and y change the y to i, then add es. For example: one puppy, two puppies. And a few change in the middle.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll add endings yourself, and then explain the rule. Look at the first letter of each ending. For example, fine plus est. Est starts with a vowel, so the e drops: finest. Then tell when the e drops and when it stays.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 5, 6 and 7. Read the Pause and Think question first. It’s the part where Furlough sees Despereaux with the princess. Stop there and say your answer out loud. Then keep reading, and watch how each character treats Despereaux.",
      "Read the question first. Then read Chapters 5, 6 and 7 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud who sees Despereaux at the king’s feet, and what that mouse does. Then answer the two questions in full sentences. When you compare two characters, use but. For example: My cat loves the bath, but my dog runs away from it.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll show how other characters treat yours. In this book, the princess is kind to Despereaux, and his own brother runs off to tell on him. Show it, don’t just tell it. For example, instead of, Her sister was mean, try, Her sister grabbed the last cookie and laughed. Now your reader can see it. Watch how Clara does it.",
      "Tap Opti: today’s goal and listen. Then find Seed Ideas on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 8, 3, sorted(glob.glob(PR + 'lesson-8-[1-4]-*.html')))
    write('lesson-8-3.json', D)
