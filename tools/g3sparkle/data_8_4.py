#!/usr/bin/env python3
"""Lesson 8.4 DATA (Refresh 1): The Tale of Despereaux, Chapters 1-7 review (no new chapter). Book details checked in
Planning docs/despereaux_ocr.txt, Chapters 1-7 (lines 128-752). Scripts follow the five writing rules; examples are
never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W8 = day1(8)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "seed",
 "carryLids": ["8.1", "8.2", "8.3"], "carryTitle": "Your character so far",
 "connector": "Last time, Despereaux fell in love with the Princess Pea, and you showed how others treat your character. Today you’ll look back at Chapters 1 to 7 and put your character card together.",
 "transcripts": {"welcome": "Welcome back! Last time, Despereaux fell in love with the Princess Pea, and his father called the Mouse Council. Today there’s no new chapter. You’ll look back at Chapters 1 to 7. Here’s something to think about: what do you know about Despereaux now that you didn’t know on the first page?"},
 "glossary": W8["glossary"] + [{"w": "council", "m": "a group that meets to make decisions"}],
 "sayWords": ["adoringly", "council", "velvet", "honor"],
 "notes": dict(W8["notes"], vocab=[["adoringly", "in a way that shows great love"], ["council", "a group that meets to make decisions"],
                                   ["velvet", "a very soft, smooth cloth"], ["honor", "to show someone great respect"]]),
 "dol": {
  "a": {"raw": "the childs in tampa fed the geeses at the park",
        "fixed": "<strong>T</strong>he <strong>children</strong> in <strong>T</strong>ampa fed the <strong>geese</strong> at the park<strong>.</strong>",
        "why": "The starts the sentence, and Tampa is the name of a city, so both need capitals. More than one child is children, and more than one goose is geese. The sentence ends with a period."},
  "b": {"raw": "sam saw three wolf pups and two foxs at the zoo",
        "fixed": "<strong>S</strong>am saw three wolf pups and two <strong>foxes</strong> at the zoo<strong>.</strong>",
        "why": "Sam is a name, so it needs a capital. Fox ends in x, so it adds es: foxes. The sentence ends with a period."}},
 "hints": {
  "fill1": {"h1": "Without a name. Put less on the end of name.", "why": "name + less = nameless."},
  "fill2": {"h1": "Without a care. Put less on the end of care. Keep the e!", "why": "care + less = careless. Less starts with a consonant, so the e stays."},
  "fill3": {"h1": "Without shoes. Put less on the end of shoe.", "why": "shoe + less = shoeless."},
  "fill4": {"h1": "Without words. Put less on the end of word.", "why": "word + less = wordless."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and add a third detail from a different chapter.", "journal-q3": "… and tell what Despereaux might do if the Council punishes him."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "The Pea picks up Despereaux’s handkerchief and says his name.", "ok": True, "why": "She keeps his gift and says his name gently. She cares about him."},
   {"t": "Lester says Despereaux must be punished for sitting with the king.", "ok": False, "why": "He doesn’t ask his son what happened. He just wants him punished."},
   {"t": "Despereaux bows to the princess and says, “I honor you.”", "ok": True, "why": "He shows her great respect, like a knight in a story."}]},
 "wordgame": dict(W8["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>ageless</b>?", "opts": ["agel", "age"], "a": 1, "why": "age + less. Ageless means it never seems to get older.", "miss": {"0": "Agel isn’t a word. Cover the less at the end. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>tireless</b> mean?", "opts": ["never getting tired", "very tired"], "a": 0, "why": "tire + less. A tireless helper works without getting tired.", "miss": {"1": "Less means without. Is a tireless helper full of tired, or without it?"}},
   {"title": "Pick the word", "q": "Which word means <b>without bones</b>?", "opts": ["bony", "boneless"], "a": 1, "why": "bone + less. Boneless chicken has no bones.", "miss": {"0": "Bony means full of bones. Which one has the ending that means without?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>flaw</b>? (A flaw is a mistake.)", "opts": ["flawless", "flower"], "a": 0, "why": "flaw + less. Flawless means without any mistakes.", "miss": {"1": "Flower starts with fl, but flaw isn’t hiding inside it."}},
   {"title": "Drop the e?", "q": "<b>shine</b> + ing. Which spelling is right?", "opts": ["shining", "shineing"], "a": 0, "why": "Ing starts with a vowel, so the silent e drops: shining.", "miss": {"1": "Ing starts with i, a vowel. What happens to the silent e before a vowel ending?"}},
   {"title": "Drop the e?", "q": "<b>trade</b> + ed. Which spelling is right?", "opts": ["tradeed", "traded"], "a": 1, "why": "Ed starts with a vowel, so the silent e drops: traded.", "miss": {"0": "Ed starts with e, a vowel. The silent e drops, so there’s only one e."}},
   {"title": "Drop the e?", "q": "<b>large</b> + est. Which spelling is right?", "opts": ["largest", "largeest"], "a": 0, "why": "Est starts with a vowel, so the silent e drops: largest.", "miss": {"1": "Est starts with e, a vowel. Drop the silent e first."}},
   {"title": "Keep the e?", "q": "<b>waste</b> + ful. Which spelling is right?", "opts": ["wastful", "wasteful"], "a": 1, "why": "Ful starts with a consonant, so the e stays: wasteful.", "miss": {"0": "Ful starts with f. That’s a consonant. Does the e drop or stay?"}}])),
 "miss": {"match": VOCAB_MISS_W8C,
  "spot": {"gspot1": "That word is fine. Look for the plural that isn’t spelled the way it should be. More than one mouse is…?",
           "gspot2": "That word is fine. Look for the plural that isn’t spelled the way it should be. More than one tooth is…?",
           "gspot3": "That word is fine. Look for the plural that isn’t spelled the way it should be. Dish ends in sh, so it adds…?",
           "gspot4": "That word is fine. Look for the plural that isn’t spelled the way it should be. Baby ends in a consonant and y."},
  "sort": {"sliding": "Take off the ing. The base word is slide, with a silent e. Ing starts with a vowel, so the e dropped.",
           "shaped": "Take off the ed. The base word is shape, with a silent e. Ed starts with a vowel, so the e dropped.",
           "latest": "Take off the est. The base word is late, with a silent e. Est starts with a vowel, so the e dropped.",
           "framed": "Take off the ed. The base word is frame, with a silent e. Ed starts with a vowel, so the e dropped.",
           "bravely": "Take off the ly. Brave still has its e. Ly starts with a consonant, so the e stayed.",
           "amusement": "Take off the ment. Amuse still has its e. Ment starts with a consonant, so the e stayed.",
           "safety": "Take off the ty. Safe still has its e. Ty starts with a consonant, so the e stayed.",
           "lately": "Take off the ly. Late still has its e. Ly starts with a consonant, so the e stayed."}},
 "guess": [
  {"id": "ww", "kind": "yesno", "q": "Is each one true about Clara’s card? Tap Yes or Not yet.", "items": [
   {"t": "Clara’s card tells who her character is.", "ok": True, "why": "Yes. Her character is Wren."},
   {"t": "Clara’s card tells what makes Wren unusual.", "ok": True, "why": "Yes. Wren can hear what plants are feeling."},
   {"t": "Clara’s card tells what Wren eats for lunch.", "ok": False, "why": "It doesn’t, and it doesn’t need to. A character card tells the big things: who, what’s unusual, how others treat them and what they love."}]}],
 "demo": {"title": "Clara puts her card together",
  "doc": "My character is Wren.\nShe can hear what plants are feeling.\nMason says she talks to weeds, but Grandpa Joe asks what the beans are saying.", "moves": [
   {"who": "clara", "act": "none", "say": "Here’s my character card. It tells who Wren is, what’s unusual about her and how other people treat her."},
   {"who": "opti", "act": "none", "say": "One more piece. What does Wren love most? Despereaux loves music, stories and the Princess Pea."},
   {"who": "clara", "act": "type", "find": "the beans are saying.", "text": "\nMore than anything, Wren loves the school garden.", "say": "More than anything, Wren loves the school garden."},
   {"who": "opti", "act": "highlight", "find": "Wren loves the school garden", "say": "That’s important. Next week, you’ll give Wren a problem. The best problems put the thing a character loves in danger."}],
  "end": "Now it’s your turn. Write your character card in 4 sentences: who, what’s unusual, how others treat them and what they love most.",
  "ask": {"who": "clara", "q": "What does your character love most?", "opts": [
   {"t": "A person", "reply": "Nice. Despereaux loves a person too, the Princess Pea."},
   {"t": "A place", "reply": "Great. Wren loves a place, the school garden."},
   {"t": "Doing something", "reply": "Fun! Despereaux loves listening to music and reading stories."},
   {"t": "I’m not sure yet", "reply": "Ask: what would make your character really sad to lose? That’s what they love."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My character card", "glasses": ["capital", "endmark", "i", "repeat"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My character card", "min": 70, "items": [
   "I wrote who my character is.", "I wrote what makes my character unusual.", "I wrote how other characters treat mine.", "I wrote what my character loves most."],
  "next": "Next week, you’ll give your character a problem."},
 "helper": {"idle": W8["helper"]["idle"], "spots": [s for s in W8["helper"]["spots"] if s.get("find") in ("Daily Oral", "Up to the Music", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Flip back to Chapter 1. What did you know then? Now think about Chapter 7."},
   {"find": "Poetry", "say": "Find the page first. Read it once to yourself, then read it out loud with feeling."},
   {"find": "Morphology", "say": "Read what the word means. Then put less on the end of the thing it’s without."},
   {"find": "Vocabulary", "say": "Pick two words you know well. Write a sentence about Despereaux with each one."},
   {"find": "Grammar", "say": "Read each sentence out loud. Which noun sounds wrong?"},
   {"find": "Spelling", "say": "Take the ending off. Did the base word lose its silent e, or keep it?"},
   {"find": "Read:", "say": "There’s no new chapter today. Use your book to look back."},
   {"find": "Chapter Thinking", "say": "Tell the big things that happened, in order. Use First, Next and Then."},
   {"find": "Writer", "say": "Read your notebook pages from this week. Then put the four parts together.",
    "ask": [{"q": "Can I change my character now?", "a": "Yes, you can still change things. Next week you’ll start building the problem, so this is a good time."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, good readers look back. You’ve read seven chapters, and the author has given you lots of clues about Despereaux. For example, on the first page you learned he was very small. By Chapter 7, you know he’s brave enough to speak to a princess. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Look for nouns that mean more than one, and fix their endings. Remember, some plurals change in the middle. For example, one man, two men. And the name of a city starts with a capital letter. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll build less words yourself. Read what each word means, then put less on the end. For example: without a key. Key plus less is keyless. A keyless door opens without a key.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll match this week’s words to their meanings. Then you’ll use two of them in sentences about Despereaux. Here’s a tip: say the sentence out loud first, then write it. For example, if the word is cozy: My bed is cozy on a cold night.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Each sentence has one plural noun with the wrong ending. Find it. Read each noun and ask: is this how it really looks when there’s more than one? For example, womans isn’t right. It should be women.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll sort eight words: did they drop the silent e, or keep it? Take off the ending first. For example, riding. Take off the ing, and you get ride. Ing starts with a vowel, so the e dropped.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today there’s no new chapter. Read the Pause and Think question first. It sends you back to Chapter 1, where Despereaux gets his name. Find that part and say your answer out loud. Then read the author’s words below it.",
      "Read the question first. Then look back in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, tell what has happened in Chapters 1 to 7, in order, in three sentences. Then answer the two questions in full sentences. When you predict, give a reason. For example: I think it will rain, because the clouds are dark and gray.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll put your character card together. A character card has four parts: who your character is, what makes them unusual, how others treat them, and what they love most. Despereaux loves music, stories and the Princess Pea. For example, a turtle who is scared of water might love his warm, dry rock most of all. Watch Clara add the last piece.",
      "Tap Opti: today’s goal and listen. Then find Seed Ideas on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 8, 4, sorted(glob.glob(PR + 'lesson-8-[1-4]-*.html')))
    write('lesson-8-4.json', D)
