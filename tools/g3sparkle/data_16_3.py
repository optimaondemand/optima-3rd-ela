#!/usr/bin/env python3
"""Lesson 16.3 DATA (Refresh 1): The Tale of Despereaux, compare week: reread Chapter 52 (two endings). Book details
checked in Planning docs/despereaux_ocr.txt (Ch. 22 = lines 2247-2305, Ch. 40 = 4064-4195, Ch. 52 = 5332-5404).
Scripts follow the five writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W16 = day1(16)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "response",
 "carryLids": ["16.2"], "carryTitle": "Your comparison draft",
 "connector": "Last time, you compared the choices Despereaux and Roscuro made. Today you reread how each one’s story ends, and you give your paragraph a strong last sentence.",
 "transcripts": {"welcome": "Welcome back! Last time, you saw that Despereaux forgave and Roscuro wanted revenge. Today, you’ll reread the very last chapter. The author asks: did they live happily ever after? Here’s something to watch for: her answer is yes, and no."},
 "glossary": W16["glossary"],
 "sayWords": ["access", "belonged", "adventures", "glowing"],
 "notes": dict(W16["notes"], vocab=[["access", "permission to go into a place"], ["belonged", "fit in and felt at home"],
                                    ["adventures", "exciting trips or events"], ["glowing", "shining with a soft, warm light"]]),
 "dol": {
  "a": {"raw": "i found a feather a shell and a rock said ana",
        "fixed": "<strong>&ldquo;I</strong> found a feather<strong>,</strong> a shell<strong>,</strong> and a rock<strong>,&rdquo;</strong> said <strong>A</strong>na<strong>.</strong>",
        "why": "Put quotation marks around Ana’s exact words, and I is always a capital. A feather, a shell and a rock are a list, so put a comma after feather and after shell. A comma goes inside the closing marks. Ana is a name, so it gets a capital."},
  "b": {"raw": "we saw ducks geese and swans said max",
        "fixed": "<strong>&ldquo;W</strong>e saw ducks<strong>,</strong> geese<strong>,</strong> and swans<strong>,&rdquo;</strong> said <strong>M</strong>ax<strong>.</strong>",
        "why": "Put quotation marks around Max’s exact words, starting with a capital W. Ducks, geese and swans are a list, so put a comma after ducks and after geese. A comma goes inside the closing marks. Max is a name, so it gets a capital."}},
 "hints": {
  "mfill1": {"h1": "Bright means shining. Add est to the end.", "why": "bright + est = brightest, the most bright."},
  "mfill2": {"h1": "Sweet describes a taste. Add est to the end.", "why": "sweet + est = sweetest, the most sweet."},
  "mfill3": {"h1": "Deep describes water. Add est to the end.", "why": "deep + est = deepest, the most deep."},
  "mfill4": {"h1": "Cool describes a temperature. Add est to the end.", "why": "cool + est = coolest, the most cool."},
  "sfill1": {"h1": "Clap pancake: pan, cake. Type the first clap.", "why": "pan · cake. Pan is closed, so the a is short."},
  "sfill2": {"h1": "Clap label: la, bel. The a says its name. Type the first clap.", "why": "la · bel. La is open, so the a says its name."},
  "sfill3": {"h1": "Clap sunrise: sun, rise. Type the first clap.", "why": "sun · rise. Sun is closed, so the u is short."},
  "sfill4": {"h1": "Clap lifeboat: life, boat. The first part has a quiet e. Type it, e and all.", "why": "life · boat. Life has a quiet e, so the i says its name."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell which ending feels happier to you, and why.", "journal-q3": "… and connect it to what the author says about hearts that mend crooked."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "The princess lets Roscuro go upstairs whenever he wants.", "ok": True, "why": "She lets the rat come into the light he loves."},
   {"t": "Roscuro leads Mig’s father up out of the dungeon to his daughter.", "ok": True, "why": "He helps bring a father and daughter back together."},
   {"t": "Mig’s father treats her like a princess for the rest of his days.", "ok": True, "why": "He’s sorry for what he did, and he makes it up to her."}]},
 "wordgame": dict(W16["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>latest</b>?", "opts": ["lat", "late"], "a": 1, "why": "late + est = latest. The e at the end of late and the e in est share.", "miss": {"0": "Lat isn’t a word. Put the e back on. What’s the real word?"}},
   {"title": "What does it mean?", "q": "What does <b>busiest</b> mean?", "opts": ["the most busy", "more busy"], "a": 0, "why": "busy + est = busiest. The y changes to i, and it means the most busy.", "miss": {"1": "More busy would be busier, with er. What does est mean?"}},
   {"title": "Pick the word", "q": "Which word means <b>the most sad</b>?", "opts": ["saddest", "sadder"], "a": 0, "why": "sad + est = saddest. The d doubles, and it means the most sad.", "miss": {"1": "Sadder has er. It compares just two. Which word means the most?"}},
   {"title": "Fill the blank", "q": "We climbed three hills. The last one was the ___.", "opts": ["steeper", "steepest"], "a": 1, "why": "Three hills is more than two, so it’s steepest.", "miss": {"0": "Steeper compares just two. There are three hills. Which word picks the top one?"}},
   {"title": "What kind?", "q": "What kind of syllable is the first syllable of <b>bedtime</b>?", "opts": ["closed, so the e is short", "open, so the e says its name"], "a": 0, "why": "Bed ends with d, a consonant, so it’s closed and the e is short.", "miss": {"1": "Say bed. Is the e long, like in me? Look at how bed ends."}},
   {"title": "Where does it split?", "q": "How do you split <b>robot</b> into syllables?", "opts": ["ro · bot", "rob · ot"], "a": 0, "why": "Ro ends with the vowel, so the o says its name: ro · bot.", "miss": {"1": "Say it. Is the first o long, like in go? Then split right after it."}},
   {"title": "Silent e", "q": "Which word starts with a silent e syllable?", "opts": ["useful", "under"], "a": 0, "why": "Use ends with s and a quiet e, so the u says its name: use · ful.", "miss": {"1": "Un ends with n, so the u is short. There’s no quiet e."}},
   {"title": "Closed or not?", "q": "Which word starts with a closed syllable?", "opts": ["wiper", "winter"], "a": 1, "why": "Win ends with n, a consonant, so the i is short: win · ter.", "miss": {"0": "Wi ends with the vowel, so the i in wiper says its name. Which one is short?"}}])),
 "miss": {"match": VOCAB_MISS_W16C,
  "spot": {"gspot1": "The talking comes first: Soup is good. What goes right after good, inside the marks?",
           "gspot2": "Look right after made. Made isn’t part of the list. Does it need a comma?",
           "gspot3": "Asked comes first. What mark goes after asked, before the talking starts?",
           "gspot4": "Look after hats. Each thing in the list needs a comma, except the last."}},
 "guess": [
  {"id": "ww", "q": "Which last sentence is stronger?", "opts": [
   {"t": "So they are different.", "ok": False, "why": "The reader already knows that. What does the difference show?"},
   {"t": "So the book shows that what you do with a hurting heart matters.", "ok": True, "why": "Yes! It tells what the whole comparison means."}]}],
 "demo": {"title": "Clara revises her last sentence", "doc": "…When Despereaux is hurt, he forgives his father. When Roscuro is hurt, he wants revenge. So they are different.", "moves": [
   {"who": "clara", "act": "none", "say": "I read my paragraph out loud. My last sentence just says they’re different. That feels weak."},
   {"who": "opti", "act": "highlight", "find": "So they are different.", "say": "Your reader already knows they’re different. Ask yourself: so what? What does it show?"},
   {"who": "clara", "act": "none", "say": "Despereaux forgives, and he ends up friends with the princess. Roscuro wants revenge, and he never belongs anywhere."},
   {"who": "clara", "act": "replace", "find": "So they are different.", "text": "So the book shows that what you do with a hurting heart matters.", "say": "So the book shows that what you do with a hurting heart matters."},
   {"who": "opti", "act": "highlight", "find": "what you do with a hurting heart matters", "say": "Now your last sentence tells the reader why the comparison is important."}],
  "end": "Now it’s your turn. Read your draft out loud. Then write a last sentence that starts with So and tells what the comparison shows.",
  "ask": {"who": "clara", "q": "What does your comparison show?", "opts": [
   {"t": "Choices matter", "reply": "Good. Say which choice, and where it led."},
   {"t": "Forgiveness helps", "reply": "Nice. Say how forgiving helped Despereaux."},
   {"t": "Being hurt changes you", "reply": "Ooh. Say how it changed each of them."},
   {"t": "I’m not sure yet", "reply": "Look at how each one’s story ends. What’s the big difference?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My revised comparison", "glasses": W16["studio"]["glasses"], "stronger": False, "compareNb": ["16.2"]},
 "wwcheck": {"box": "journal-writing", "title": "My revised comparison", "min": 70, "items": [
   "I told how they’re alike and how they’re different.", "My last sentence starts with So.", "My last sentence tells what the comparison shows."],
  "next": "Next time, you’ll publish your comparison and celebrate."},
 "helper": {"idle": W16["helper"]["idle"], "spots": [s for s in W16["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Light and Dark", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Compare the endings. Where does each one end up? Does he belong there?"},
   {"find": "Morphology", "say": "Read the base word and est out loud. Push them together."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Read both sentences out loud. Check the talking and the list."},
   {"find": "Spelling", "say": "Clap the word. Type only the first clap."},
   {"find": "Read:", "say": "Read the Pause and Think question first. Stop after the part about Roscuro."},
   {"find": "Chapter Thinking", "say": "Look back at Chapter 52. Find what happens to Roscuro, and what happens to Despereaux."},
   {"find": "Writer", "say": "Read your last sentence. Does it just say they’re different, or does it tell what that shows?",
    "ask": [{"q": "What is a so-what sentence?", "a": "It tells why your comparison matters. For example: So the race shows that slow and steady can win."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, compare how two stories end. Ask: where does each character end up? Is he happy? Does he belong? For example, two lost puppies: one finds a home, and one keeps wandering. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. This one has talking and a list. Put the commas in the list, then a comma after the talking, inside the marks. For example: I want pie, cake, and tea, said Gran. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll build e, s, t words. Read the base word and the meaning. Then put them together. For example: fresh plus e, s, t is freshest, the most fresh.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four words from Chapter 52. Read each sentence, flip the card, and then match each word to its meaning. Here’s a tip: think about where the word is in the story. For example, a word at the very end might tell how things turned out.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll pick the sentence with the commas in the right places. Check the talking, then check the list. For example: Ed said, I see a hen, a cow, and a pig. That one has all its commas.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll find the first syllable in long words. Clap the word, and type the first clap. For example, cactus: cac, tus. The first syllable is cac, and it’s closed. Then you’ll explain all three kinds of syllables in your own words.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll reread Chapter 52, the last chapter. The author tells how things end for Roscuro, for Mig, and for Despereaux. Read the Pause and Think question first. Stop after the part about Roscuro, and say your answer out loud.",
      "Read the question first. Then reread Chapter 52 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what Roscuro does for Mig. Then answer the two questions in full sentences. When you compare endings, tell where each one ends up. For example: One bird flew south, but the other stayed home all year.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you drafted. Today, you revise your last sentence. Start it with So, and tell what your comparison shows. For example: So the twins show that two kids can grow up together and still like different things. Watch Clara revise hers.",
      "Tap Opti: today’s goal and listen. Then find Revise on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 16, 3, sorted(glob.glob(PR + 'lesson-16-[1-4]-*.html')))
    write('lesson-16-3.json', D)
