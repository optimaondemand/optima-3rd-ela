#!/usr/bin/env python3
"""Lesson 13.4 DATA (Refresh 1): The Tale of Despereaux, Chapter 45 (Cook shares her soup and opens the dungeon door).
Book details checked in Planning docs/despereaux_ocr.txt, Chapter 45 only (lines 4638-4743). Scripts follow the five
writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W13 = day1(13)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "revise",
 "carryLids": ["13.3"], "carryTitle": "Your draft",
 "connector": "Last time, Cook found Despereaux in her kitchen, and you drafted your paragraph. Today Cook makes a surprising choice, and you revise your literary response.",
 "transcripts": {"welcome": "Welcome back! Last time, Cook caught Despereaux in her kitchen, and she laughed instead of hurting him. Today, the two of them are alone with a pot of secret soup. Here’s something to watch for: soup has been in this story since the very beginning. What is it doing now?"},
 "glossary": W13["glossary"] + [{"w": "simile", "m": "comparing two things using like or as: fast as lightning"},
                                 {"w": "metaphor", "m": "calling one thing another thing, with no like or as: hope is a bird"}],
 "sayWords": ["wafted", "anxiously", "opportunity", "indicator"],
 "notes": dict(W13["notes"], vocab=[["wafted", "floated gently through the air"], ["anxiously", "in a worried, nervous way"],
                                    ["opportunity", "a good chance to do something"], ["indicator", "a sign that shows something"]]),
 "dol": {
  "a": {"raw": "that was the funnier movie of all",
        "fixed": "<strong>T</strong>hat was the <strong>funniest</strong> movie of all<strong>.</strong>",
        "why": "The sentence starts with a capital. Of all means more than two, so use est. Funny ends in y, so change the y to i: funniest. The sentence ends with a period."},
  "b": {"raw": "my backpack is heavyer than yours",
        "fixed": "<strong>M</strong>y backpack is <strong>heavier</strong> than yours<strong>.</strong>",
        "why": "The sentence starts with a capital. It compares two backpacks, so use er. Heavy ends in y, so change the y to i: heavier. The sentence ends with a period."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Cook says soup needs.", "journal-q3": "… and tell what Cook says to Despereaux at the dungeon door."},
 "virtue": {"name": "courage", "title": "Courage Watch: Was it brave?", "items": [
   {"t": "Cook shares her soup with a mouse, even though soup is against the law.", "ok": True, "why": "She could get in trouble, but she shares anyway."},
   {"t": "Despereaux tells Cook, “I’m on my way to the dungeon to save the princess.”", "ok": True, "why": "He says it out loud to the woman who once told Mig to get rid of him."},
   {"t": "Cook laughs at the idea of a mouse saving the princess.", "ok": False, "why": "Laughing at someone’s quest doesn’t take courage."}]},
 "since": {"reveal": {"13.3": "She shares her soup with him! Then she holds the dungeon door open."}},
 "wordgame": dict(W13["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>nonworking</b>?", "opts": ["working", "nonw"], "a": 0, "why": "non + working. A nonworking clock is not working.", "miss": {"1": "Nonw isn’t a word. Cover the non. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>nonreturnable</b> mean?", "opts": ["can’t be taken back", "can be taken back"], "a": 0, "why": "non + returnable. Non means not, so you can’t return it to the store.", "miss": {"1": "Non means not. Does nonreturnable mean you can, or can’t, take it back?"}},
   {"title": "Which prefix?", "q": "Which is the real word for <b>not kind</b>?", "opts": ["unkind", "nonkind"], "a": 0, "why": "Some words use un for not. Unkind is the real word.", "miss": {"1": "Say it out loud. Have you ever heard nonkind? Some words use a different prefix for not."}},
   {"title": "Which prefix?", "q": "Which is the real word for <b>not honest</b>?", "opts": ["nonhonest", "dishonest"], "a": 1, "why": "Some words use dis for not. Dishonest is the real word.", "miss": {"0": "Say it out loud. Have you ever heard nonhonest? Some words use a different prefix for not."}},
   {"title": "Where does it split?", "q": "How do you split <b>attic</b> into syllables?", "opts": ["at · tic", "a · ttic"], "a": 0, "why": "Two t’s in the middle. Split between them: at · tic.", "miss": {"1": "Find the two consonants in the middle. Split between them, not before them."}},
   {"title": "Closed or not?", "q": "Which word starts with a closed syllable?", "opts": ["cozy", "cotton"], "a": 1, "why": "Cot ends in t, so the o is shut in and short.", "miss": {"0": "Say co. It ends with the vowel, so the o is long. Which one ends its first syllable with a consonant?"}},
   {"title": "Where does it split?", "q": "How do you split <b>splendid</b> into syllables?", "opts": ["splen · did", "sple · ndid"], "a": 0, "why": "Two consonants in the middle, n and d. Split between them: splen · did.", "miss": {"1": "Find the two consonants in the middle. Split between them, not before them."}},
   {"title": "Short vowel?", "q": "Which word has a short vowel in its first syllable?", "opts": ["happen", "hotel"], "a": 0, "why": "Hap ends in p, so the a is shut in and short.", "miss": {"1": "Say ho. It ends with the vowel, so the o is long. Which one has a short vowel?"}}])),
 "miss": {"match": VOCAB_MISS_W13D,
  "spot": {"mspot1": "Fatty means full of fat. Which word has non, meaning not?",
           "mspot2": "Sensible means making good sense. Which word has non, meaning not?",
           "mspot3": "Stopping means coming to a stop. Which word has non, meaning not?",
           "mspot4": "Lively means full of energy. Which word has non, meaning not?",
           "gspot1": "Use more or er, but never both. Which one has just one?",
           "gspot2": "Good is special: good, better, best. Is bestest a word?",
           "gspot3": "The whole kingdom is more than two places. Which one ends in est?",
           "gspot4": "Two mice are being compared. Which one ends in er?"},
  "sort": {"tennis": "Find the two consonants in the middle: n and n. Split between them: ten · nis.",
           "plastic": "Find the two consonants in the middle: s and t. Split between them: plas · tic.",
           "goblin": "Find the two consonants in the middle: b and l. Split between them: gob · lin.",
           "velvet": "Find the two consonants in the middle: l and v. Split between them: vel · vet.",
           "paper": "Only one consonant in the middle. Say pa. The a is long, so split after the vowel: pa · per.",
           "pilot": "Only one consonant in the middle. Say pi. The i is long, so split after the vowel: pi · lot.",
           "open": "Only one consonant in the middle. Say o. It’s long, so split after the vowel: o · pen.",
           "zero": "Only one consonant in the middle. Say ze. The e is long, so split after the vowel: ze · ro."}},
 "guess": [
  {"id": "ww", "kind": "yesno", "q": "Is each one true about Clara’s paragraph? Tap Yes or Not yet.", "items": [
   {"t": "Clara’s theme is a whole sentence.", "ok": True, "why": "Yes. Being brave means doing the right thing, even when you’re scared."},
   {"t": "Clara’s evidence says which chapter it’s from.", "ok": True, "why": "Yes. She says Chapter 41."},
   {"t": "Her evidence shows that Despereaux was scared.", "ok": False, "why": "Not yet! Clara found this gap when she read it out loud. She adds that he was terrified."},
   {"t": "Clara explains her evidence with This shows.", "ok": True, "why": "Yes. Her last sentence starts with This shows."}]}],
 "demo": {"title": "Clara revises her paragraph", "doc": "…For example, in Chapter 41, Despereaux speaks up to the king. This shows that a brave person can feel scared and still do what’s right.", "moves": [
   {"who": "clara", "act": "none", "say": "I’m reading my paragraph out loud. Here’s my evidence and my last sentence."},
   {"who": "opti", "act": "none", "say": "Good. Now ask: does my evidence really prove my theme? Your theme says scared. Does your evidence show he was scared?"},
   {"who": "clara", "act": "highlight", "find": "Despereaux speaks up to the king.", "say": "Oops. I left out the scary part. Without it, it just sounds like he’s talking."},
   {"who": "clara", "act": "replace", "find": "Despereaux speaks up to the king.", "text": "Despereaux is terrified of the crying king, but he speaks up anyway, even when the king covers his ears.", "say": "Despereaux is terrified of the crying king, but he speaks up anyway, even when the king covers his ears."},
   {"who": "opti", "act": "none", "say": "Now the evidence matches the theme. One exact detail from the book makes your proof much stronger."}],
  "end": "Now it’s your turn. Write your whole paragraph with your changes. Add one exact detail from the book. Then read it out loud.",
  "ask": {"who": "clara", "q": "What did you change when you read your paragraph out loud?", "opts": [
   {"t": "I added an exact detail", "reply": "Great. Exact details are what make proof strong."},
   {"t": "I fixed my This shows sentence", "reply": "Nice. Make sure it ties back to your theme."},
   {"t": "It already sounded right", "reply": "Good. Read it one more time to someone at home."},
   {"t": "I’m not sure yet", "reply": "Read your evidence. Ask: does it show the exact thing my theme says?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My revised literary response", "glasses": W13["studio"]["glasses"], "stronger": False, "compareNb": ["13.3"]},
 "wwcheck": {"box": "journal-writing", "title": "My revised literary response", "min": 50, "items": [
   "I wrote my whole paragraph with my changes.", "I added one exact detail from the book.", "I read it out loud, from beginning to end."],
  "next": "Next week, you’ll go back to your made-up story and publish it."},
 "helper": {"idle": W13["helper"]["idle"], "spots": [s for s in W13["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "The Red Thread", "My Word Study Week", "Courage Watch")] + [
   {"find": "What Good Readers", "say": "Soup was in Chapter 1, too. What does it do for Despereaux now?"},
   {"find": "Poetry", "say": "Look for the word like. That’s the sign of a simile."},
   {"find": "Morphology", "say": "Read the meaning. Which word has non, meaning not?"},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Count how many things are compared. Two? er. Three or more? est. And never more with er."},
   {"find": "Spelling", "say": "Two consonants in the middle? Split between them. Just one? Listen to the vowel."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s near the end of Chapter 45."},
   {"find": "Chapter Thinking", "say": "Look back at Chapter 45. Find what Cook says about soup."},
   {"find": "Writer", "say": "Read your paragraph out loud. Does your evidence show the exact thing your theme says?",
    "ask": [{"q": "Can I see my draft?", "a": "Yes! Tap Before and after in the writing box to see your draft next to your revision."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, watch for something that comes back. When an author keeps bringing something back, it’s a theme clue. For example, in a story where a grandma’s quilt shows up again and again, the quilt might stand for family. Soup has been in this book since Chapter 1. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. When a word ends in y, change the y to i before you add er or est. For example: happy, happier, happiest. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Read each meaning, and pick the word that matches. Only one has the prefix non. For example: a pan that food doesn’t stick to. Sticky? No. Nonstick, because non means not.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four words from Chapter 45 and match them to their meanings. Then you’ll use two of them in sentences about Cook or Despereaux. Here’s a tip: say your sentence out loud first, then write it. For example, if the word is grumpy: Cook was grumpy before she tasted the soup.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Pick the right comparing word in each sentence. Count how many things are compared. Two? Use er. Three or more? Use est. And never use more with er. For example: My cat is louder than my dog. Not more louder.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll sort long words by where they split. Two consonants in the middle? Split between them, like but, ton. Just one consonant, and a long vowel? Split after the vowel, like ba, by.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapter 45. Read the Pause and Think question first. It’s near the end, when Cook laughs and asks if a mouse is going to save the princess. Stop there and say your answer out loud. Then read to the end of the chapter.",
      "Read the question first. Then read Chapter 45 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what soup Cook gives Despereaux. Then answer the two questions in full sentences. When you tell how a character changes, say what they did before and what they do now. For example: Before, Leo was afraid of the dog. Now he feeds it every day.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today, you’ll revise your literary response and read it out loud. Ask: does my evidence prove the exact thing my theme says? If not, add one exact detail from the book. For example, instead of, The wolf came to the brick house, try, The wolf huffed and puffed, but the brick house didn’t move. Watch Clara revise hers.",
      "Tap Opti: today’s goal and listen. Then find Revise on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 13, 4, sorted(glob.glob(PR + 'lesson-13-[1-4]-*.html')))
    write('lesson-13-4.json', D)
