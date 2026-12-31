#!/usr/bin/env python3
"""Lesson 14.2 DATA (Refresh 1): The Tale of Despereaux, Chapters 48-49 (through the dungeon; Mig says what she wants).
Book details checked in Planning docs/despereaux_ocr.txt, Chapters 48-49 only (lines 4945-5182). The skeletons and the
rats' singing aren't described beyond the scope's mentor sentence; Roscuro's insults to Mig aren't quoted. Scripts
follow the five writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W14 = day1(14)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "publish",
 "carryLids": ["14.1"], "carryTitle": "Your edited story",
 "connector": "Last time, Despereaux went down into the dungeon, and you edited your story. Today Mig finally says what she wants, and you fix the talking in your story.",
 "transcripts": {"welcome": "Welcome back! Last time, Despereaux took hold of a rat’s tail and followed him into the dark. Today, the story goes back in time to Mig, the princess and Roscuro. Here’s something to watch for: someone finally asks Mig what she wants. What does she say?"},
 "glossary": W14["glossary"] + [{"w": "metaphor", "m": "calling one thing another thing, with no like or as: life is a bird"}],
 "sayWords": ["unpleasant", "vengeful", "contemplate", "sentiment"],
 "notes": dict(W14["notes"], vocab=[["unpleasant", "not nice; not enjoyable"], ["vengeful", "wanting to get back at someone"],
                                    ["contemplate", "to think about something for a long time"], ["sentiment", "a feeling or idea that someone says"]]),
 "dol": {
  "a": {"raw": "my favorite colors are red blue and green",
        "fixed": "<strong>M</strong>y favorite colors are red<strong>,</strong> blue<strong>,</strong> and green<strong>.</strong>",
        "why": "The sentence starts with a capital. Red, blue and green are a list of three, so put a comma after red and after blue. The sentence ends with a period."},
  "b": {"raw": "grandpa grows beans corn and squash",
        "fixed": "<strong>G</strong>randpa grows beans<strong>,</strong> corn<strong>,</strong> and squash<strong>.</strong>",
        "why": "Grandpa is used as a name, so it starts with a capital. Beans, corn and squash are a list of three, so put a comma after beans and after corn. The sentence ends with a period."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what the princess says she wants, too.", "journal-q3": "… and tell what Mig puts on her head."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "The princess asks, “What do you want, Mig?”", "ok": True, "why": "Nobody ever asked Mig what she wanted. The princess does."},
   {"t": "Roscuro tells Mig that she will never look like a princess.", "ok": False, "why": "He says it to hurt her feelings."},
   {"t": "The princess holds Mig’s hand and says she misses her mother, too.", "ok": True, "why": "She shows Mig she understands how she feels."}]},
 "since": {"reveal": {"14.1": "He takes him to the princess. Despereaux sees light!"}},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 50, Despereaux finally finds the princess. What do you think Roscuro will do?",
  "opts": ["Block his way", "Run away", "Say he’s sorry"]},
 "wordgame": dict(W14["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>overgrown</b>?", "opts": ["grown", "overg"], "a": 0, "why": "over + grown. An overgrown yard has grass that grew too much.", "miss": {"1": "Overg isn’t a word. Cover the over. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>overpay</b> mean?", "opts": ["to pay too little", "to pay too much"], "a": 1, "why": "over + pay. Over means too much, so you pay more than you should.", "miss": {"0": "Over means too much. Does overpay sound like too little, or too much?"}},
   {"title": "Pick the word", "q": "Which word means <b>to use too much</b>?", "opts": ["overuse", "useful"], "a": 0, "why": "over + use = overuse.", "miss": {"1": "Useful means full of use. Which word starts with over, meaning too much?"}},
   {"title": "Too much or not?", "q": "Does over mean too much in <b>overhead</b>?", "opts": ["Yes, it means too much head", "No, it means up above you"], "a": 1, "why": "An airplane flying overhead is above you. Here over tells where, not too much.", "miss": {"0": "Is overhead too much head? Or something up above you?"}},
   {"title": "Where does it split?", "q": "How do you split <b>solo</b> into syllables?", "opts": ["sol · o", "so · lo"], "a": 1, "why": "So ends with the vowel, so the o is long: so · lo.", "miss": {"0": "Say it. Is the first o long, like in go? Then split right after it."}},
   {"title": "Open or not?", "q": "Which word starts with an open syllable?", "opts": ["crazy", "crackle"], "a": 0, "why": "Cra ends with the vowel, so the a is long: cra · zy.", "miss": {"1": "Crack ends in k, so the a is short. Which one has a long a?"}},
   {"title": "Where does it split?", "q": "How do you split <b>raven</b> into syllables?", "opts": ["ra · ven", "rav · en"], "a": 0, "why": "Ra ends with the vowel, so the a is long: ra · ven.", "miss": {"1": "Say it. Is the a long, like in cake? Then split right after it."}},
   {"title": "Long vowel?", "q": "Which word has a long vowel in its first syllable?", "opts": ["itchy", "item"], "a": 1, "why": "I ends the syllable, so it says its name: i · tem.", "miss": {"0": "Itch ends in ch, so the i is short. Which one says its name?"}}])),
 "miss": {"match": VOCAB_MISS_W14B,
  "morph": {"overheat": "Cover the over. Heat is left. Over means too much. Which meaning is about too hot?",
            "overtired": "Cover the over. Tired is left. Over means too much. Which meaning is about too tired?",
            "overspend": "Cover the over. Spend is left. Over means too much. Which meaning is about spending too much?",
            "overwater": "Cover the over. Water is left. Over means too much. Which meaning is about too much water?"},
  "spot": {"gspot1": "Count the things Despereaux had: a needle, thread, courage. Which one is missing its comma?",
           "gspot2": "Count the things in the soup: garlic, chicken, watercress. Which one is missing its comma?",
           "gspot3": "Count the words about the dungeon: dark, cold, smelly. Which one is missing its comma?",
           "gspot4": "Count the names: Mig, the Pea, Roscuro. Which one is missing its comma?",
           "spell1": "Say baby. Is the first a long, like in cake? Then split right after it.",
           "spell2": "Say moment. Is the o long, like in go? Then split right after it.",
           "spell3": "Say hotel. Is the o long, like in go? Then split right after it.",
           "spell4": "Say total. Is the o long, like in go? Then split right after it."}},
 "guess": [
  {"id": "ww", "q": "Which talking is punctuated right?", "opts": [
   {"t": "“Nobody reads these” said Mason.", "ok": False, "why": "Look between these and the closing marks. Said comes after, so what mark goes there?"},
   {"t": "“Nobody reads these,” said Mason.", "ok": True, "why": "Yes! Quotation marks around his words, and a comma inside."},
   {"t": "Nobody reads these, said Mason.", "ok": False, "why": "Where are the quotation marks? Readers can’t tell where the talking starts."}]}],
 "demo": {"title": "Clara fixes the talking", "doc": "Wren said this garden is alive\nIt’s just dirt said Mason.", "moves": [
   {"who": "clara", "act": "none", "say": "My characters talk a lot in my story. Today I check every line of talking."},
   {"who": "opti", "act": "highlight", "find": "this garden is alive", "say": "What does Wren say, exactly? This garden is alive. Said comes first, so put a comma after said, then the quotation marks, and a capital T."},
   {"who": "clara", "act": "replace", "find": "Wren said this garden is alive", "text": "Wren said, “This garden is alive.”", "say": "Wren said, This garden is alive. With a period inside the marks."},
   {"who": "opti", "act": "highlight", "find": "It’s just dirt said Mason.", "say": "Now Mason. This time, said comes after. So the comma goes inside the closing marks."},
   {"who": "clara", "act": "replace", "find": "It’s just dirt said Mason.", "text": "“It’s just dirt,” said Mason.", "say": "It’s just dirt, said Mason. Now you can tell exactly who says what."}],
  "end": "Now it’s your turn. Find two places where your characters talk. Fix the quotation marks, the capital and the comma.",
  "ask": {"who": "clara", "q": "Who talks the most in your story?", "opts": [
   {"t": "My main character", "reply": "Good. Check every line they say."},
   {"t": "The troublemaker", "reply": "Nice. Troublemakers always have something to say. Check those lines."},
   {"t": "The helper", "reply": "Ooh. Check that each helpful line has its quotation marks."},
   {"t": "Nobody talks yet", "reply": "Add one line of talking now. It makes a story feel alive."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My talking, fixed", "glasses": W14["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My talking, fixed", "min": 20, "items": [
   "I put quotation marks around the exact words.", "The first spoken word starts with a capital.", "A comma or end mark goes inside the closing marks."],
  "next": "Next time, you’ll write your final copy, with a title."},
 "helper": {"idle": W14["helper"]["idle"], "spots": [s for s in W14["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Into the Dark", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Mig wanted to be a princess. What does she say she wants now?"},
   {"find": "Poetry", "say": "Picture a bird that can’t fly. What is the poet calling life?"},
   {"find": "Morphology", "say": "Cover the over. Say the base word. Then add too much."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Count the things in the list. Which one doesn’t have a comma after it?"},
   {"find": "Spelling", "say": "Say the word slowly. If the first vowel says its name, split right after it."},
   {"find": "Read:", "say": "Read the Pause and Think question first. Chapter 48 is scary, and it’s short."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Roscuro doesn’t want anyone to take the princess away."},
   {"find": "Chapter Thinking", "say": "Look back at Chapter 49. Find what Mig says she wants, and what she does next."},
   {"find": "Writer", "say": "Find every line of talking. Check: quotation marks, a capital, and a comma.",
    "ask": [{"q": "What if my story has no talking?", "a": "Add one line! Pick a moment and write what a character says out loud."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, watch Mig. Characters can change when someone finally listens to them. For example, a new boy at school is grumpy, until someone asks him to play, and then he smiles for the first time. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Count the things in the list. Put a comma after each one, except the last. For example: We saw lions, tigers, and bears. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll match each over word to what it means. Cover the over, say the base word, then add too much. For example, overfill. Cover the over, and fill is left. Overfill means fill too much.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four new words from Chapters 48 and 49. First, read each sentence and flip its card. Then match each word to its meaning. Here’s a tip: picture the scene. For example: The milk smelled sour and lumpy. I can picture it, so I know it’s not nice to drink.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Each list is missing one comma. Count the things in the list, then find the one without a comma. For example: I like cats, dogs and fish. Dogs needs a comma after it. Then you’ll explain commas in a list in your own words.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll pick the right way to split long words. Say the word. If the first vowel says its name, split right after it. For example, paper: pa, per. The a is long.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 48 and 49. Chapter 48 is the scariest part of the dungeon, but it’s short. Read the Pause and Think question first. It’s at the end of Chapter 48. Stop there and say your answer out loud. Then read Chapter 49, about Mig and the princess.",
      "Read the question first. Then read Chapters 48 and 49 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what Despereaux sees at the end of Chapter 48. Then answer the two questions in full sentences. When you tell how a character changes, say what they did before and what they do now. For example: At first, Zoe hid at recess. Now she plays tag every day.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you edited capitals, end marks and lists. Today, you’ll fix the talking in your story. Put quotation marks around the exact words, and check the capital and the comma. For example: Let’s go said Pebble becomes: Let’s go, said Pebble, with quotation marks around Let’s go. Watch Clara fix hers.",
      "Tap Opti: today’s goal and listen. Then find Publish on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 14, 2, sorted(glob.glob(PR + 'lesson-14-[1-4]-*.html')))
    write('lesson-14-2.json', D)
