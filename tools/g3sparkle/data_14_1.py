#!/usr/bin/env python3
"""Lesson 14.1 DATA (Refresh 1, week 14 Day 1): The Tale of Despereaux, Chapters 46-47 (into the dungeon; Botticelli's
offer). Book details checked in Planning docs/despereaux_ocr.txt, Chapters 46-47 only (lines 4744-4944). Botticelli's
"mouse blood" lines aren't repeated. Scripts follow the five writing rules; examples are never answers on the page or
in the word game. Week 14 glossary, notes, word game and helper live here (Days 2-4 copy them). Writer's Workshop:
Publish the made-up story (Wren, from weeks 8-12)."""
import sys, os, io, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
W13 = day1(13)
GL = ["capital", "endmark", "i", "andthen"]
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "publish",
 "carryLids": ["12.4"], "carryTitle": "Your revised story",
 "connector": "Last week, Despereaux set out on his quest, and you wrote about the book. This week, he goes down into the dungeon, and you go back to your own story to publish it.",
 "transcripts": {"welcome": "Welcome back! Last week, Cook held the dungeon door open, and Despereaux rolled his thread through it. This week, you’ll finish the whole book. Here’s something to watch for: Despereaux has changed a lot since the beginning. How can you tell?"},
 "glossary": [
  {"w": "character change", "m": "how a character is different at the end of a story than at the beginning"},
  {"w": "publish", "m": "to make your writing ready to share with readers"},
  {"w": "edit", "m": "to fix capitals, punctuation and spelling"},
  {"w": "series", "m": "a list of three or more things, like eggs, milk, and bread"},
  {"w": "prefix", "m": "a word part added to the front of a word, like over in overfill"},
  {"w": "open syllable", "m": "a syllable that ends with a vowel, so the vowel is long: ti in tiger"},
  {"w": "quest", "m": "a long, hard trip to do something important"},
  {"w": "dungeon", "m": "a dark prison under a castle"}],
 "sayWords": ["accustomed", "gusto", "dire", "assistance"],
 "notes": {
  "wgrd": "Good readers notice how characters change from the beginning of a story to the end.",
  "vocab": [["accustomed", "used to something, so it doesn’t seem strange anymore"], ["gusto", "lots of energy and excitement"],
            ["dire", "very bad and dangerous"], ["assistance", "help"]],
  "wordParts": "The prefix over can mean too much. Cover it, and a real word is left: over + fill = overfill.",
  "grammar": "In a list of three or more things, put a comma after each thing except the last, and one before and: a hat, a scarf, and gloves.",
  "spelling": "An open syllable ends with a vowel, so the vowel is long. Try splitting before a single middle consonant: si · lent."},
 "dol": {
  "a": {"raw": "we packed sandwiches chips and juice",
        "fixed": "<strong>W</strong>e packed sandwiches<strong>,</strong> chips<strong>,</strong> and juice<strong>.</strong>",
        "why": "The sentence starts with a capital. Sandwiches, chips and juice are a list of three, so put a comma after sandwiches and after chips. The sentence ends with a period."},
  "b": {"raw": "my cat likes yarn boxes and naps",
        "fixed": "<strong>M</strong>y cat likes yarn<strong>,</strong> boxes<strong>,</strong> and naps<strong>.</strong>",
        "why": "The sentence starts with a capital. Yarn, boxes and naps are a list of three, so put a comma after yarn and after boxes. The sentence ends with a period."}},
 "hints": {
  "mfill1": {"h1": "Cover the over at the front of overeat. Type the word that’s left.", "why": "over + eat = overeat, to eat too much."},
  "mfill2": {"h1": "Cover the over at the front of overflow. Type the word that’s left.", "why": "over + flow = overflow, to flow over the top."},
  "mfill3": {"h1": "Cover the over at the front of overcook. Type the word that’s left.", "why": "over + cook = overcook, to cook too long."},
  "mfill4": {"h1": "Cover the over at the front of oversleep. Type the word that’s left.", "why": "over + sleep = oversleep, to sleep too long."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Botticelli swings back and forth.", "journal-q3": "… and tell what his heart beats out to him."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Despereaux tells Botticelli, “I don’t want to hurt you.”", "ok": True, "why": "Even facing a rat, he doesn’t want to hurt anyone. He just wants to get by."},
   {"t": "Botticelli pretends to help, but he plans to make the mouse suffer.", "ok": False, "why": "He acts friendly, but it’s a trick to hurt Despereaux."},
   {"t": "Botticelli throws up his paws and laughs, “I surrender!”", "ok": False, "why": "He’s making fun of the little mouse and his needle."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 48, Botticelli leads Despereaux through the dungeon. Where do you think he takes him?",
  "opts": ["To the princess", "Back to the stairs", "Into a trap"]},
 "wordgame": dict(W13["wordgame"], title="Into the Dark",
  sub="Despereaux heads down into the dungeon. Every right answer lights a candle along the way.",
  winWeek="You lit the whole dungeon, all the way to the princess!",
  items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>overfeed</b>?", "opts": ["overf", "feed"], "a": 1, "why": "over + feed. To overfeed a fish is to feed it too much.", "miss": {"0": "Overf isn’t a word. Cover the over. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>overreact</b> mean?", "opts": ["to react too strongly", "to stay calm"], "a": 0, "why": "over + react. Over means too much, so you react too strongly, like screaming over a tiny bug.", "miss": {"1": "Over means too much. Does overreact sound calm, or too much?"}},
   {"title": "Pick the word", "q": "Which word means <b>to bake too long</b>?", "opts": ["baker", "overbake"], "a": 1, "why": "over + bake = overbake.", "miss": {"0": "A baker is someone who bakes. Which word has over, meaning too much?"}},
   {"title": "Too much or not?", "q": "Does over mean too much in <b>overcoat</b>?", "opts": ["No, it’s a coat you wear over your clothes", "Yes, it means too much coat"], "a": 0, "why": "An overcoat goes over your other clothes. Here over tells where, not too much.", "miss": {"1": "Is an overcoat too much coat? Or a coat that goes over your clothes?"}},
   {"title": "Where does it split?", "q": "How do you split <b>pony</b> into syllables?", "opts": ["po · ny", "pon · y"], "a": 0, "why": "Po ends with the vowel, so the o is long: po · ny.", "miss": {"1": "Say it. Is the o long, like in go? Then split right after it."}},
   {"title": "Open or not?", "q": "Which word starts with an open syllable?", "opts": ["lazy", "lasso"], "a": 0, "why": "La ends with the vowel, so the a is long: la · zy.", "miss": {"1": "Las ends in s, so the a is short. Which one has a long a?"}},
   {"title": "Where does it split?", "q": "How do you split <b>cider</b> into syllables?", "opts": ["cid · er", "ci · der"], "a": 1, "why": "Ci ends with the vowel, so the i is long: ci · der.", "miss": {"0": "Say it. Is the i long, like in kite? Then split right after it."}},
   {"title": "Long vowel?", "q": "Which word has a long vowel in its first syllable?", "opts": ["under", "unit"], "a": 1, "why": "U ends the syllable, so it says its name: u · nit.", "miss": {"0": "Un ends in n, so the u is short. Which one says its name?"}}])),
 "miss": {"match": VOCAB_MISS_W14A,
  "sort": {"We need eggs, milk, and bread.": "Check it: a comma after eggs, a comma after milk, and none after and. Is anything wrong?",
           "I saw a fox, a deer, and an owl.": "Check it: a comma after each thing except the last. Is anything wrong?",
           "Red, blue, and green are colors.": "Check it: a comma after red and after blue. Is anything wrong?",
           "Sam, Ana, and Leo ran.": "Check it: a comma after Sam and after Ana. Is anything wrong?",
           "We need eggs milk and bread.": "Count the things in the list. Three! Where are the commas?",
           "I saw a fox a deer, and an owl.": "Look after a fox. Each thing in the list needs a comma after it, except the last.",
           "Red, blue, and, green are colors.": "Look right after and. Does a comma belong there?",
           "Sam Ana and Leo ran.": "Count the names. Three! Where are the commas?",
           "lady": "Split it: la · dy. La ends with the vowel, so the a is long.",
           "spider": "Split it: spi · der. Spi ends with the vowel, so the i is long.",
           "frozen": "Split it: fro · zen. Fro ends with the vowel, so the o is long.",
           "tulip": "Split it: tu · lip. Tu ends with the vowel, so the u is long.",
           "cactus": "Split it: cac · tus. Cac ends in c, so the a is short.",
           "window": "Split it: win · dow. Win ends in n, so the i is short.",
           "pumpkin": "Split it: pump · kin. Pump ends in p, so the u is short.",
           "mascot": "Split it: mas · cot. Mas ends in s, so the a is short."}},
 "guess": [
  {"id": "morph", "reveal": "#morphNotice", "q": "Mia overpacked her suitcase, and it wouldn’t close. What does over mean?", "opts": [
   {"t": "too much", "ok": True, "why": "Yes! She packed too much, so the suitcase wouldn’t close."},
   {"t": "not", "ok": False, "why": "That’s what non means. Did she not pack? It’s stuffed full!"},
   {"t": "again", "ok": False, "why": "That’s what re means. Did she pack again? Look at why it wouldn’t close."}]},
  {"id": "gram", "reveal": "#gramNotice", "q": "Which sentence has the commas right?", "opts": [
   {"t": "I ate toast, eggs, and jam.", "ok": True, "why": "Yes! A comma after toast and after eggs, and none after and."},
   {"t": "I ate toast eggs, and jam.", "ok": False, "why": "Look after toast. Each thing in the list needs a comma, except the last."},
   {"t": "I ate, toast, eggs, and jam.", "ok": False, "why": "Look after ate. Ate isn’t part of the list. Does it need a comma?"}]},
  {"id": "spell", "reveal": "#spellNotice", "q": "How do you split photo?", "opts": [
   {"t": "pho · to", "ok": True, "why": "Yes! Pho ends with the vowel, so the o is long."},
   {"t": "phot · o", "ok": False, "why": "Say it. Is the first o long, like in go? Then split right after it."},
   {"t": "ph · oto", "ok": False, "why": "Every syllable needs a vowel. Ph has none."}]},
  {"id": "ww", "q": "Which sentence is ready to publish?", "opts": [
   {"t": "mason tore down the posters", "ok": False, "why": "Look at the first letter and the very end. What’s missing?"},
   {"t": "Mason tore down the posters.", "ok": True, "why": "Yes! A capital at the start and a period at the end."},
   {"t": "Mason tore, down the posters.", "ok": False, "why": "There’s no list here. Does it need a comma?"}]}],
 "demos": [
  {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "overfill", "end": "Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "over", "say": "Here’s a word: overfill. Look at the front. See o, v, e, r? Cover it with your finger. Fill is left, and fill is a real word."},
   {"who": "opti", "act": "replace", "find": "overfill", "text": "over + fill", "say": "So the word has two parts: the prefix over, plus the base word fill."},
   {"who": "opti", "act": "type", "find": "over + fill", "text": "\n= to fill too much", "say": "Over can mean too much. If you overfill a glass, it’s too full, and the milk spills over the top."}]},
  {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
   "doc": "His eyes became accustomed to the gloom, and he moved down the stairs more quickly, more surely.\nWhat’s happening: Despereaux walks down the dark dungeon stairs.",
   "end": "Here’s the trick. Look at what a character can do now that he couldn’t do before. Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "accustomed", "say": "Here’s a new word: accustomed. It’s about Despereaux’s eyes."},
   {"who": "opti", "act": "highlight", "find": "the gloom", "say": "Gloom means dark. At first, he can hardly see anything on the dark stairs."},
   {"who": "opti", "act": "highlight", "find": "more quickly, more surely", "say": "But then he moves more quickly and more surely. His eyes got used to the dark, so now he can see better."},
   {"who": "opti", "act": "type", "find": "dark dungeon stairs.", "text": "\naccustomed = used to something, so it doesn’t seem strange anymore", "say": "So accustomed means used to something, so it doesn’t seem strange anymore."}]},
  {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "Wren grabbed a watering can a trowel and seeds.",
   "end": "A list of three or more? Put a comma after each thing, and one before and.", "moves": [
   {"who": "clara", "act": "none", "say": "Here’s a sentence from my story. It feels like it runs together."},
   {"who": "opti", "act": "highlight", "find": "a watering can a trowel and seeds", "say": "Count the things Wren grabs: a watering can, a trowel, seeds. Three things. That’s a list, called a series."},
   {"who": "clara", "act": "replace", "find": "a watering can a trowel and seeds", "text": "a watering can, a trowel, and seeds", "say": "So I put a comma after watering can, and after trowel."},
   {"who": "opti", "act": "highlight", "find": ", and seeds", "say": "Yes. And see the comma right before and? That one helps the reader pause before the last thing."}]},
  {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "silent",
   "end": "One consonant between two vowels? Try splitting before it. If the first vowel says its name, it’s an open syllable.", "moves": [
   {"who": "opti", "act": "highlight", "find": "l", "say": "Here’s a long word: silent. Look in the middle. Just one consonant, l, between two vowels."},
   {"who": "opti", "act": "replace", "find": "silent", "text": "si · lent", "say": "So I try splitting before the l: si, lent."},
   {"who": "opti", "act": "type", "find": "si · lent", "text": "\nsi: ends with i, so the i is long\nlent: ends in t, so the e is short", "say": "Si ends with the vowel. Nothing shuts it in, so the i says its name. That’s an open syllable. Lent ends in t, so it’s closed and short."}]}],
 "clues": {
  "gusto": {"lead": "Telling himself a story makes Despereaux feel brave and strong.", "clue": [
    {"t": "leapt forward and away from the mouse", "ok": True, "why": "Yes! He pushes so hard that the thread races away. That’s a lot of energy."},
    {"t": "the spool of thread", "ok": False, "why": "That tells what he pushes. Look for what happens because he pushes so hard."},
    {"t": "He pushed", "ok": False, "why": "That tells what he does. Look for how hard he pushed, and what happened."}],
   "mean": [
    {"t": "Lots of energy and excitement", "ok": True, "why": "Yes! Check the card."},
    {"t": "Very slowly", "ok": False, "why": "If he pushed slowly, would the thread leap away? Look at your clue."},
    {"t": "Very quietly", "ok": False, "why": "The word is about how hard he pushes. Look at your clue."}]},
  "dire": {"lead": "The thread has rolled away, and Despereaux is all alone.", "clue": [
    {"t": "alone in a dark, twisting dungeon full of rats", "ok": True, "why": "Yes! A tiny mouse, alone, in the dark, with rats. That’s very bad and very dangerous."},
    {"t": "suddenly", "ok": False, "why": "That tells when he understood. Look for what his situation is."},
    {"t": "quite clear to him", "ok": False, "why": "That tells that he understood. Look for what his situation is."}],
   "mean": [
    {"t": "Very bad and dangerous", "ok": True, "why": "Yes! Check the card."},
    {"t": "Funny", "ok": False, "why": "Is being alone with rats funny? Look at your clue."},
    {"t": "Easy", "ok": False, "why": "Is it easy to be alone in a dungeon full of rats? Look at your clue."}]},
  "assistance": {"lead": "Botticelli offers to take Despereaux to the princess.", "clue": [
    {"t": "assist you", "ok": True, "why": "Yes! Assist means help, and assistance is the help itself."},
    {"t": "tremendous favor", "ok": False, "why": "That’s what Botticelli says Despereaux would do for him. Look for what Botticelli offers."},
    {"t": "allow me", "ok": False, "why": "That’s Botticelli asking. Look for what he offers to do."}],
   "mean": [
    {"t": "Help", "ok": True, "why": "Yes! Check the card."},
    {"t": "A gift of money", "ok": False, "why": "Botticelli offers to lead the way, not money. Look at your clue."},
    {"t": "A song", "ok": False, "why": "The word is about what Botticelli offers to do. Look at your clue."}]}},
 "rules": {
  "morph": {"rule": "The prefix over can mean too much. Cover it, and a real word is left.", "ex": "over + fill = overfill"},
  "vocab": {"rule": "Look at what a character can do now that he couldn’t do before.", "ex": "accustomed → he moves more surely"},
  "gram": {"rule": "In a list of three or more, put a comma after each thing except the last, and one before and.", "ex": "a watering can, a trowel, and seeds"},
  "spell": {"rule": "An open syllable ends with a vowel, so the vowel is long. Try splitting before one middle consonant.", "ex": "si · lent"}},
 "demo": {"title": "Clara edits her story", "doc": "wren grabbed her watering can a trowel and a bag of seeds", "moves": [
   {"who": "clara", "act": "none", "say": "My story is finished! Before I publish it, I edit. That means I fix the capitals, the end marks and the commas."},
   {"who": "opti", "act": "highlight", "find": "wren", "say": "Look at the first word. Wren is a name, and it’s also the first word. It needs a capital."},
   {"who": "clara", "act": "replace", "find": "wren", "text": "Wren", "say": "Wren, with a capital W."},
   {"who": "opti", "act": "highlight", "find": "her watering can a trowel and a bag of seeds", "say": "Now count the things she grabs. Three. That’s a list, so it needs commas. And look at the very end. What’s missing?"},
   {"who": "clara", "act": "replace", "find": "her watering can a trowel and a bag of seeds", "text": "her watering can, a trowel, and a bag of seeds.", "say": "Her watering can, a trowel, and a bag of seeds. And a period at the end."}],
  "end": "Now it’s your turn. Write your story again. Fix every capital, every end mark and every list as you go.",
  "ask": {"who": "clara", "q": "What will you check first?", "opts": [
   {"t": "Capitals", "reply": "Good. Check the first word of every sentence, every name, and I."},
   {"t": "End marks", "reply": "Nice. Every sentence needs a period, a question mark or an exclamation point."},
   {"t": "Commas in lists", "reply": "Ooh. Look for three or more things in a row."},
   {"t": "I’m not sure yet", "reply": "Read your story out loud slowly. Wherever you stop, check for an end mark."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My edited story", "glasses": GL, "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My edited story", "min": 80, "items": [
   "Every sentence starts with a capital.", "Every sentence ends with an end mark.", "My lists have commas in the right places."],
  "next": "Next time, you’ll fix the talking in your story."},
 "helper": {"idle": W13["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "Think back to the start of the book. What was Despereaux like then?",
    "ask": [{"q": "How do I show a character changed?", "a": "Tell what they were like at the beginning, then what they’re like now. For example: At first she was shy. At the end, she sang on stage."}]},
   {"find": "Daily Oral", "say": "Count the things in the list. Put a comma after each one, except the last."},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Cover the over at the front. Is the word that’s left a real word?",
    "ask": [{"q": "Does over always mean too much?", "a": "Not always! In overlook, over doesn’t mean too much. Read the whole word and think about it."}]},
   {"find": "Vocabulary", "say": "Read the What’s happening line first. Then look for a clue in the sentence."},
   {"find": "Grammar", "say": "Count the things in the list. Three or more? Then it needs commas."},
   {"find": "Spelling", "say": "Say the word slowly. Does the first vowel say its name? Then the syllable is open."},
   {"find": "Into the Dark", "say": "Read both choices out loud. You can scroll up to look at today’s rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s in Chapter 46."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Botticelli wants the mouse to see what he loves. What does Despereaux love most?"},
   {"find": "Kindness Watch", "say": "Ask: is this really kind, or does it only look kind?"},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 46 and 47. Use a detail from the book in each answer."},
   {"find": "Writer", "say": "Read one sentence at a time. Check the capital, the end mark, and any list.",
    "ask": [{"q": "Is my story finished?", "a": "Almost! You wrote it and revised it. Now you fix the little things, so readers can enjoy it."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] This week, you finish the book! Watch how Despereaux has changed since the beginning. For example, a shy kitten might hide under the bed at the start of a story, and by the end, sleep right on your pillow. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. This week, the sentences have lists. In a list of three or more, put a comma after each thing except the last. For example: I packed socks, shirts, and shoes. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll learn the prefix over. It goes at the front of a word, and it can mean too much. For example, overfill. If you overfill a glass, it’s too full, and it spills. Watch me take it apart. Then you’ll find some base words.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll learn four words from Chapters 46 and 47. Here’s a detective trick: look at what a character can do now that he couldn’t do before. For example: Leo got familiar with his new school. By Friday, he didn’t get lost anymore. Watch me try accustomed.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll learn commas in a series. A series is a list of three or more things. Put a comma after each thing, and one before and. For example: bread, butter, and jam. Watch Clara and me fix a list in her story.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll split long words into open syllables. An open syllable ends with a vowel, so the vowel says its name. For example, silent splits into si and lent. Watch me try it.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 46 and 47. Despereaux goes down into the dungeon. Read the Pause and Think question first. It’s in Chapter 46, when the spool of thread rolls away. Stop there and say your answer out loud. Then read on.",
      "Read the question first. Then read Chapters 46 and 47 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what happens to the spool of thread. Then answer the two questions in full sentences. When you decide if someone is honest, give proof. For example: I know the dog took the cookie, because there were crumbs on his nose.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] It’s publish week! Your story is written and revised. Now you’ll get it ready for readers. Today, you edit: fix the capitals, the end marks, and the commas in lists. For example, my dog ate a sock a shoe and a hat becomes: My dog ate a sock, a shoe, and a hat. Watch Clara edit hers.",
      "Tap Opti: today’s goal and listen. Then find Publish on the path below. That’s your step today.", "Opti: today’s goal")]}
}
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-14-1-teach-" + m["id"]

def _check_clues():
    import re, html as H
    pg = io.open(PR + 'lesson-14-1-despereaux.html', encoding='utf-8').read()
    found = set()
    for m in re.finditer(r'<div class="decode-sentence"[^>]*>(.*?)</div>', pg, re.S):
        w = re.search(r'<strong>(.*?)</strong>', m.group(1))
        if not w or w.group(1).lower() not in D["clues"]: continue
        txt = H.unescape(re.sub(r'<[^>]+>', '', m.group(1))); found.add(w.group(1).lower())
        for o in D["clues"][w.group(1).lower()]["clue"]:
            assert o["t"] in txt, 'clue choice "%s" is not in the %s sentence: %s' % (o["t"], w.group(1), txt)
    assert found == set(D["clues"]), found

if __name__ == '__main__':
    _check_clues()
    check_mail(D, 14, 1, sorted(glob.glob(PR + 'lesson-14-[1-4]-*.html')))
    write('lesson-14-1.json', D)
