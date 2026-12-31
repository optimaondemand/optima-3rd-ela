#!/usr/bin/env python3
"""Lesson 14.4 DATA (Refresh 1): The Tale of Despereaux, the Coda (and the end of Chapter 52). Book details checked in
Planning docs/despereaux_ocr.txt (lines 5375-5420). Scripts follow the five writing rules; examples are never answers
on the page or in the word game. Writer's Workshop: publish day (proudest sentence + a recording of the whole story,
kept with its own recorder key so it doesn't mix with the fluency recordings)."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W14 = day1(14)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "mic": 1, "wsprog": 1, "writingFocus": "publish",
 "carryLids": ["14.3"], "carryTitle": "Your final copy",
 "record": {"key": "story-wk14", "title": "Record your published story", "host": ".g3-record-host",
            "sub": "Your recordings stay on this computer.",
            "todo": "Tap Record. Read your title, then your whole story, out loud. Tap Stop when you finish. Then tap Play to hear yourself."},
 "connector": "Last time, Despereaux saved the princess, and you wrote your final copy. Today you read the author’s goodbye, and you publish your story.",
 "transcripts": {"welcome": "Welcome back! You finished the story of Despereaux last time. Today, you’ll read the Coda, the author’s goodbye to you. And it’s publish day for your own story! Here’s something to think about: what’s the one sentence in your story you’re proudest of?"},
 "glossary": W14["glossary"] + [{"w": "coda", "m": "a short ending part after the main story"},
                                 {"w": "author", "m": "the person who wrote a story; that’s you, too!"}],
 "sayWords": ["cupped", "adoring", "banquet", "light"],
 "notes": dict(W14["notes"], vocab=[["cupped", "held in a hand curved like a cup"], ["adoring", "loving someone very much"],
                                    ["banquet", "a big, fancy meal for many people"], ["light", "in this book, something that brings hope and goodness, like a story"]]),
 "dol": {
  "a": {"raw": "ben ana and i built a fort",
        "fixed": "<strong>B</strong>en<strong>,</strong> <strong>A</strong>na<strong>,</strong> and <strong>I</strong> built a fort<strong>.</strong>",
        "why": "Ben and Ana are names, so they need capitals. I is always a capital. Ben, Ana and I are a list of three, so put a comma after Ben and after Ana. The sentence ends with a period."},
  "b": {"raw": "mom dad and my sister went camping",
        "fixed": "<strong>M</strong>om<strong>,</strong> <strong>D</strong>ad<strong>,</strong> and my sister went camping<strong>.</strong>",
        "why": "Mom and Dad are used as names, so they need capitals. Mom, Dad and my sister are a list of three, so put a comma after Mom and after Dad. The sentence ends with a period."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell who first said it, and where.", "journal-q3": "… and tell what the princess calls him in Chapter 51."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Mig’s father treats her like a princess for the rest of his days.", "ok": True, "why": "He’s making up for what he did, by treating her kindly every day."},
   {"t": "Roscuro tells the princess about the prisoner, and the prisoner is set free.", "ok": True, "why": "The rat uses what he knows to help someone."},
   {"t": "Long ago, Mig’s father traded her away.", "ok": False, "why": "That hurt her terribly. It’s why his kindness at the end matters so much."}]},
 "since": {"reveal": {"14.3": "She says goodbye to you. She says she’s like a mouse telling you a story, and hopes you found some light."}},
 "wordgame": dict(W14["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>overboil</b>?", "opts": ["overb", "boil"], "a": 1, "why": "over + boil. If soup overboils, it boils too much and spills.", "miss": {"0": "Overb isn’t a word. Cover the over. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>overdo</b> mean?", "opts": ["to do too much", "to do nothing"], "a": 0, "why": "over + do. If you overdo it at practice, you do too much and get worn out.", "miss": {"1": "Over means too much. Does overdo sound like nothing, or too much?"}},
   {"title": "Pick the word", "q": "Which word means <b>cooked too long</b>?", "opts": ["undone", "overdone"], "a": 1, "why": "over + done = overdone, like burnt toast.", "miss": {"0": "Undone means not done. Which one starts with over, meaning too much?"}},
   {"title": "Too much or not?", "q": "Does over mean too much in <b>overalls</b>?", "opts": ["Yes, it means too much of all", "No, it’s a kind of clothes"], "a": 1, "why": "Overalls are clothes you wear over your shirt. Here over isn’t too much.", "miss": {"0": "Are overalls too much of all? Or clothes you wear?"}},
   {"title": "Where does it split?", "q": "How do you split <b>donut</b> into syllables?", "opts": ["do · nut", "don · ut"], "a": 0, "why": "Do ends with the vowel, so the o is long: do · nut.", "miss": {"1": "Say it. Is the o long, like in go? Then split right after it."}},
   {"title": "Open or not?", "q": "Which word starts with an open syllable?", "opts": ["copper", "cozy"], "a": 1, "why": "Co ends with the vowel, so the o is long: co · zy.", "miss": {"0": "Cop ends in p, so the o is short. Which one has a long o?"}},
   {"title": "Where does it split?", "q": "How do you split <b>fever</b> into syllables?", "opts": ["fe · ver", "fev · er"], "a": 0, "why": "Fe ends with the vowel, so the e is long: fe · ver.", "miss": {"1": "Say it. Is the e long, like in me? Then split right after it."}},
   {"title": "Long vowel?", "q": "Which word has a long vowel in its first syllable?", "opts": ["tunnel", "tuna"], "a": 1, "why": "Tu ends the syllable, so the u says its name: tu · na.", "miss": {"0": "Tun ends in n, so the u is short. Which one says its name?"}}])),
 "miss": {"match": VOCAB_MISS_W14D,
  "spot": {"mspot1": "Eaten tells that something was already eaten. Which word has over, meaning too much?",
           "mspot2": "Tiresome means boring. Which word has over, meaning too much?",
           "mspot3": "A crowd is a group of people. Which word has over, meaning too much?",
           "mspot4": "A heater makes things warm. Which word has over, meaning too much?",
           "gspot1": "That part is fine. Look for a comma that doesn’t belong, right after and.",
           "gspot2": "That part is fine. Count the actions: ran, jumped, swam. Which one is missing its comma?",
           "gspot3": "That part is fine. Count who ate soup: the king, the queen, the Pea. Which one is missing its comma?",
           "gspot4": "That part is fine. Saw isn’t one of the animals. Does it need a comma?"},
  "sort": {"navy": "Split it: na · vy. Na ends with the vowel, so the a is long.",
           "minus": "Split it: mi · nus. Mi ends with the vowel, so the i is long.",
           "humid": "Split it: hu · mid. Hu ends with the vowel, so the u is long.",
           "label": "Split it: la · bel. La ends with the vowel, so the a is long.",
           "rocket": "Split it: rock · et. Rock ends in k, so the o is short.",
           "pencil": "Split it: pen · cil. Pen ends in n, so the e is short.",
           "button": "Split it: but · ton. But ends in t, so the u is short.",
           "absent": "Split it: ab · sent. Ab ends in b, so the a is short."}},
 "guess": [
  {"id": "ww", "q": "Which part of Clara’s story did you like best?", "opts": [
   {"t": "Wren hearing the tomato plants", "ok": True, "why": "Clara says: Thanks! That’s my favorite idea, too."},
   {"t": "The bulldozer’s long shadow", "ok": True, "why": "Clara says: Thanks! I worked hard to make that part feel scary."},
   {"t": "Wren standing up to the bulldozer", "ok": True, "why": "Clara says: Thanks! She was scared, but she did it anyway."}]}],
 "demo": {"title": "Clara reads hers out loud", "doc": "The Girl Who Heard the Tomatoes\nWren went to the garden behind the school, where tomato vines climbed the fence and the dirt smelled like rain.", "moves": [
   {"who": "clara", "act": "none", "say": "It’s publish day! Here’s the start of my story. I’ll read it slowly, like an author at a bookstore."},
   {"who": "clara", "act": "highlight", "find": "The Girl Who Heard the Tomatoes", "say": "The Girl Who Heard the Tomatoes. Title first."},
   {"who": "clara", "act": "highlight", "find": "Wren went to the garden behind the school, where tomato vines climbed the fence and the dirt smelled like rain.", "say": "Wren went to the garden behind the school, where tomato vines climbed the fence and the dirt smelled like rain."},
   {"who": "opti", "act": "none", "say": "I can see that garden. You started with a draft in week ten, and look at it now."},
   {"who": "clara", "act": "none", "say": "My proudest sentence is the one with the bulldozer’s long shadow. I changed it three times to make it feel scary."}],
  "end": "Now it’s your turn. Copy the sentence you’re proudest of and tell why. Then record yourself reading your whole story.",
  "ask": {"who": "clara", "q": "Who will you read your story to?", "opts": [
   {"t": "Someone at home", "reply": "Great. Ask them which part they liked best."},
   {"t": "A pet or a stuffed animal", "reply": "Perfect. They’re great listeners."},
   {"t": "Just me, out loud", "reply": "That counts, too. Then play your recording, and listen like a reader."},
   {"t": "I’m not sure yet", "reply": "Start with the recording. You can share it later."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "The sentence I’m proudest of", "glasses": W14["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "The sentence I’m proudest of", "min": 15, "items": [
   "I copied the sentence I’m proudest of.", "I told why I’m proud of it.", "I recorded myself reading my whole story."],
  "next": "Next week, you’ll write about how Despereaux changed."},
 "helper": {"idle": W14["helper"]["idle"], "spots": [s for s in W14["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Into the Dark", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Think about Despereaux on the first page, and on the last page. What changed?"},
   {"find": "Poetry", "say": "Finish the sentence: A book is a … Pick something that carries you somewhere."},
   {"find": "Morphology", "say": "Read the meaning. Which word has over, meaning too much?"},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Check every comma. Is one missing? Is one where it doesn’t belong?"},
   {"find": "Spelling", "say": "Say the word. Does the first vowel say its name? Then the first syllable is open."},
   {"find": "Read:", "say": "The Coda is only one page. Read the Pause and Think question first."},
   {"find": "Chapter Thinking", "say": "Look back at the whole book. Find one thing from the beginning and one from the end."},
   {"find": "Writer", "say": "Pick the one sentence you love most. Then read your whole story out loud, title first.",
    "ask": [{"q": "Where does my recording go?", "a": "It stays on this computer. Tap Save this recording to keep a copy, or play it for someone at home."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] You finished the whole book! Today, look back at how Despereaux changed from the first page to the last. For example, a girl who was afraid of the water in the first chapter might be swimming across the lake in the last one. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. A list can be people, too, and names need capitals. For example: Liam, Rosa, and Dev played tag. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Read each meaning, and pick the word that matches. Only one has the prefix over. For example: to fill too much. Filling? No. Overfill, because over means too much.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four words from the end of the book and match them to their meanings. Then you’ll use two of them in sentences. Here’s a tip: say your sentence out loud first, then write it. For example, if the word is snug: The kitten was snug in its basket.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Each sentence has one comma mistake. A comma is missing, or one is where it doesn’t belong. Tap the word with the mistake. For example: I like red, blue, and, green. That comma after and doesn’t belong.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll sort long words into open and closed. Say the word, and listen to the first vowel. Does it say its name, like ba in bacon? That’s open. Is it short, like hap in happen? That’s closed.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read the Coda. A coda is a short ending, and this one is only one page. It’s the author’s goodbye to you. Read the Pause and Think question first. Stop there and say your answer out loud. Then read to the end.",
      "Read the question first. Then read the Coda in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud who the author says she is like. Then answer the two questions in full sentences. When you tell how a character changed, give one example from the beginning and one from the end. For example: At first, Rosa was afraid of dogs. At the end, she walked her neighbor’s dog every day.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] It’s publish day! Publishing means sharing your writing with readers. Today, you’ll pick the sentence you’re proudest of and tell why. Then you’ll record yourself reading your whole story, title first. Read it slowly, like an author at a bookstore. Watch Clara read hers.",
      "Tap Opti: today’s goal and listen. Then find Publish on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 14, 4, sorted(glob.glob(PR + 'lesson-14-[1-4]-*.html')))
    write('lesson-14-4.json', D)
