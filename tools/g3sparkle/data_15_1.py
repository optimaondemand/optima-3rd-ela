#!/usr/bin/env python3
"""Lesson 15.1 DATA (Refresh 1, week 15 Day 1): The Tale of Despereaux, reread Chapters 1 and 16 (two beginnings).
Book details checked in Planning docs/despereaux_ocr.txt (Ch. 1 = lines 128-222, Ch. 11 = 1072-1182, Ch. 16 =
1623-1776, Ch. 51 = 5209-5331). Gregory's "black-souled" and "filthy rat" aren't repeated. Scripts follow the five
writing rules; examples are never answers on the page or in the word game. Week 15 glossary, notes, word game and
helper live here (Days 2-4 copy them). Writer's Workshop: Synthesis, explain how Despereaux changes (plan)."""
import sys, os, io, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
W14 = day1(14)
GL = ["capital", "endmark", "i", "andthen"]
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "response",
 "carryLids": ["13.4"], "carryTitle": "Your theme paragraph",
 "connector": "Last week, you finished the book and published your own story. This week, you go back to the best parts of the book, and you explain how Despereaux changes.",
 "transcripts": {"welcome": "Welcome back! You finished the whole book last week. This week, you get to read the best parts again. Here’s a secret: a book is different the second time, because now you know the ending. Watch for something you missed the first time."},
 "glossary": [
  {"w": "reread", "m": "to read a part of a book again, to notice more"},
  {"w": "turning point", "m": "a moment that changes where the whole story goes"},
  {"w": "character change", "m": "how a character is different at the end of a story than at the beginning"},
  {"w": "evidence", "m": "a detail from the book that proves what you say"},
  {"w": "suffix", "m": "a word part added to the end of a word, like er in singer"},
  {"w": "adverb", "m": "a word that tells how or when an action happens, like slowly or soon"},
  {"w": "r-controlled", "m": "a vowel followed by r, so the r changes its sound: ar, or, er, ir, ur"},
  {"w": "Reader’s Theater", "m": "reading a story out loud with feeling, giving each character a voice"}],
 "sayWords": ["exhausted", "proclaimed", "released", "apologize"],
 "notes": {
  "wgrd": "Good readers reread important parts of a book, and notice more the second time.",
  "vocab": [["exhausted", "very, very tired"], ["proclaimed", "said loudly, so everyone would hear"],
            ["released", "let go of"], ["apologize", "to say you are sorry"]],
  "wordParts": "The suffix er has two jobs. After an action, it means one who does it: singer. After a describing word, it means more: colder.",
  "grammar": "An adverb tells how or when an action happens. Many adverbs that tell how end in ly: slowly.",
  "spelling": "When r comes right after a vowel, it changes the vowel’s sound: ar in car, or in corn, er, ir and ur in her."},
 "dol": {
  "a": {"raw": "the bird sang happyly in the tree",
        "fixed": "<strong>T</strong>he bird sang <strong>happily</strong> in the tree<strong>.</strong>",
        "why": "The sentence starts with a capital. Happy ends in y, so the y changes to i before ly: happily. The sentence ends with a period."},
  "b": {"raw": "we waited quiet for the bus",
        "fixed": "<strong>W</strong>e waited <strong>quietly</strong> for the bus<strong>.</strong>",
        "why": "The sentence starts with a capital. The word tells how we waited, so it needs to be an adverb: quietly. The sentence ends with a period."}},
 "hints": {
  "mfill1": {"h1": "Cover the er at the end of builder. Type the word that’s left.", "why": "build + er = builder, one who builds."},
  "mfill2": {"h1": "Cover the er at the end of faster. Type the word that’s left.", "why": "fast + er = faster, more fast."},
  "mfill3": {"h1": "Cover the er at the end of reader. Type the word that’s left.", "why": "read + er = reader, one who reads. That’s you!"},
  "mfill4": {"h1": "Cover the er at the end of darker. Type the word that’s left.", "why": "dark + er = darker, more dark."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what each of them does right after he sees the light.", "journal-q3": "… and tell what happens later in the book that makes this detail matter."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Despereaux’s brothers and sisters step back, away from the new little mouse.", "ok": False, "why": "They move away because he looks different, instead of welcoming him."},
   {"t": "The father puts baby Despereaux down on a bed made of blanket scraps.", "ok": True, "why": "He gives the baby a soft place to rest, even though he thinks the baby won’t live."},
   {"t": "Gregory holds a lit match right in front of Roscuro’s face.", "ok": False, "why": "It scares the young rat and burns off his whiskers."}]},
 "wordgame": dict(W14["wordgame"], title="Back to the Beginning",
  sub="Despereaux’s story, one more time. Every right answer lights a candle in the castle.",
  winWeek="You lit every candle, from the first page to the last!",
  items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>jogger</b>?", "opts": ["jog", "jogg"], "a": 0, "why": "jog + er. The g doubles, so it’s jogger: one who jogs.", "miss": {"1": "Jogg isn’t a word. The g doubled when er was added. What’s the real word?"}},
   {"title": "What does it mean?", "q": "What does <b>kinder</b> mean?", "opts": ["more kind", "one who is kind"], "a": 0, "why": "Kind is a describing word, so er means more: more kind.", "miss": {"1": "Kind describes someone. After a describing word, er means more."}},
   {"title": "Pick the word", "q": "Which word means <b>one who waits on tables</b>?", "opts": ["waiting", "waiter"], "a": 1, "why": "wait + er = waiter, one who waits on tables.", "miss": {"0": "Waiting is the action. Which word has er, meaning one who?"}},
   {"title": "Pick the word", "q": "Which word means <b>more small</b>?", "opts": ["smaller", "smallest"], "a": 0, "why": "small + er = smaller, more small. A mouse is smaller than a rat.", "miss": {"1": "Est means the most of all. Which word has er, meaning more?"}},
   {"title": "Hear the r", "q": "Which word has the ar sound, like in car?", "opts": ["shack", "shark"], "a": 1, "why": "The r comes right after the a, so it says /ar/: shark.", "miss": {"0": "Shack has a short a, with no r. Listen for /ar/."}},
   {"title": "Where does it split?", "q": "How do you split <b>corner</b> into syllables?", "opts": ["co · rner", "cor · ner"], "a": 1, "why": "Keep the o and the r together: cor · ner.", "miss": {"0": "The r changes the o, so they stay together. Where does or end?"}},
   {"title": "Hear the r", "q": "Which word has the er sound, spelled ir?", "opts": ["shirt", "sheet"], "a": 0, "why": "In shirt, the r right after the i makes the er sound.", "miss": {"1": "Sheet has a long e and no r. Which word has ir?"}},
   {"title": "Is it r-controlled?", "q": "Which word has an r-controlled vowel?", "opts": ["stay", "star"], "a": 1, "why": "In star, the r comes right after the a and changes its sound.", "miss": {"0": "Stay has no r at all. Which word has a vowel with an r right after it?"}}])),
 "miss": {"match": VOCAB_MISS_W15A,
  "sort": {"quickly": "Quickly ends in ly. Does it tell how something happens, or when?",
           "gently": "Gently ends in ly. Does it tell how you pet a kitten, or when?",
           "carefully": "Carefully ends in ly. Does it tell how you carry a cup, or when?",
           "loudly": "Loudly ends in ly. Does it tell how a dog barks, or when?",
           "yesterday": "Yesterday is a day. Does it tell how, or when?",
           "today": "Today is a day. Does it tell how, or when?",
           "soon": "We will eat soon. Does soon tell how we eat, or when?",
           "later": "I’ll play later. Does later tell how I play, or when?",
           "barn": "Say barn slowly. The a and the r together say /ar/, like car.",
           "park": "Say park slowly. The a and the r together say /ar/, like car.",
           "cart": "Say cart slowly. The a and the r together say /ar/, like car.",
           "fork": "Say fork slowly. The o and the r together say /or/, like corn.",
           "horse": "Say horse slowly. The o and the r together say /or/, like corn.",
           "storm": "Say storm slowly. The o and the r together say /or/, like corn.",
           "fern": "Say fern slowly. The e and the r say the same sound as her.",
           "girl": "Say girl slowly. The i and the r say the same sound as her.",
           "burn": "Say burn slowly. The u and the r say the same sound as her."}},
 "guess": [
  {"id": "morph", "reveal": "#morphNotice", "q": "Gregory is a storyteller. What does er mean in storyteller?", "opts": [
   {"t": "one who does it", "ok": True, "why": "Yes! A storyteller is one who tells stories."},
   {"t": "more", "ok": False, "why": "Tell is an action, not a describing word. Is Gregory more tell?"},
   {"t": "not", "ok": False, "why": "That’s what non and un mean. Gregory does tell stories!"}]},
  {"id": "gram", "reveal": "#gramNotice", "q": "The owl hooted softly. Which word tells how the owl hooted?", "opts": [
   {"t": "owl", "ok": False, "why": "Owl names who did it. Look for the word that tells how."},
   {"t": "hooted", "ok": False, "why": "Hooted is the action. Look for the word that tells how it hooted."},
   {"t": "softly", "ok": True, "why": "Yes! Softly tells how the owl hooted. It’s an adverb."}]},
  {"id": "spell", "reveal": "#spellNotice", "q": "Which word has an r-controlled vowel?", "opts": [
   {"t": "bid", "ok": False, "why": "Bid has a short i and no r. Look for a vowel with r right after it."},
   {"t": "bird", "ok": True, "why": "Yes! The r comes right after the i, and it changes the sound."},
   {"t": "bride", "ok": False, "why": "The r in bride comes before the i, not after. The i is long."}]},
  {"id": "ww", "q": "Clara’s scene: Despereaux’s family thinks something is wrong with him. Which part of the book is that?", "opts": [
   {"t": "The beginning", "ok": True, "why": "Yes! That’s Chapter 1, the day he’s born."},
   {"t": "The middle", "ok": False, "why": "Look back at Chapter 1. When does his family say it?"},
   {"t": "The end", "ok": False, "why": "At the end, the princess calls him her knight. When does his family give up on him?"}]}],
 "demos": [
  {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "singer     colder", "end": "Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "singer", "say": "Here’s a word: singer. Cover the er at the end. Sing is left. Sing is an action, so singer means one who sings."},
   {"who": "opti", "act": "highlight", "find": "colder", "say": "Here’s another: colder. Cover the er. Cold is left. Cold isn’t an action. It describes something. So colder means more cold."},
   {"who": "opti", "act": "type", "find": "colder", "text": "\nsing + er = one who sings\ncold + er = more cold", "say": "So er has two jobs. Look at the base word. An action? Er means one who. A describing word? Er means more."}]},
  {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
   "doc": "“Where are my babies?” said the exhausted mother when the ordeal was through.\nWhat’s happening: Despereaux’s mother has just had her babies.",
   "end": "Here’s the trick. Ask what just happened to the character. Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "exhausted", "say": "Here’s a new word: exhausted. It tells about Despereaux’s mother."},
   {"who": "opti", "act": "highlight", "find": "when the ordeal was through", "say": "An ordeal is something long and hard. She just worked very hard to have her babies, and now it’s over."},
   {"who": "opti", "act": "type", "find": "just had her babies.", "text": "\nexhausted = very, very tired", "say": "After something long and hard, you’d feel very, very tired. So exhausted means very, very tired."}]},
  {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "Wren whispered to the tomatoes.",
   "end": "An adverb tells more about the action. Ask: how, or when?", "moves": [
   {"who": "clara", "act": "none", "say": "Here’s a sentence from my story. It’s fine, but I can’t hear how she whispered."},
   {"who": "opti", "act": "highlight", "find": "whispered", "say": "Whispered is the action. Ask: how did Wren whisper?"},
   {"who": "clara", "act": "replace", "find": "whispered to", "text": "whispered calmly to", "say": "Calmly! Wren whispered calmly to the tomatoes."},
   {"who": "opti", "act": "highlight", "find": "calmly", "say": "Calmly tells how she whispered. A word that tells how or when an action happens is an adverb."}]},
  {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "harbor",
   "end": "A vowel with r right after it? Keep them together. The r changes the sound.", "moves": [
   {"who": "opti", "act": "highlight", "find": "har", "say": "Here’s a long word: harbor. Look at the a. Right after it comes an r."},
   {"who": "opti", "act": "replace", "find": "harbor", "text": "har · bor", "say": "The r changes the a. It isn’t short, like in hat. It isn’t long, like in hay. It says ar, like in car. So I keep the a and the r together: har, bor."},
   {"who": "opti", "act": "type", "find": "har · bor", "text": "\nar says /ar/, like car\nor says /or/, like corn", "say": "Bor has an r right after the o, too. It says or, like in corn. Two r-controlled syllables in one word."}]}],
 "clues": {
  "proclaimed": {"lead": "Despereaux’s mother doesn’t want any more babies, and she wants everyone to know.", "clue": [
    {"t": "I will have no more mice babies", "ok": True, "why": "Yes! She announces it, like big news for the whole family to hear."},
    {"t": "from her bed", "ok": False, "why": "That tells where she is. Look for what she says and how big it sounds."},
    {"t": "Antoinette", "ok": False, "why": "That tells who said it. Look for what she says."}],
   "mean": [
    {"t": "Said loudly, so everyone would hear", "ok": True, "why": "Yes! Check the card."},
    {"t": "Whispered a secret", "ok": False, "why": "Does it sound like a secret? Look at your clue."},
    {"t": "Asked a question", "ok": False, "why": "There’s no question mark. Look at your clue."}]},
  "released": {"lead": "Gregory has been holding young Roscuro upside down by his tail.", "clue": [
    {"t": "He flung him back into the darkness", "ok": True, "why": "Yes! Gregory throws him away, so he must have let go."},
    {"t": "the match went out", "ok": False, "why": "That tells when it happened. Look for what happens to Roscuro."},
    {"t": "Roscuro’s tail", "ok": False, "why": "That tells what Gregory was holding. Look for what happens next."}],
   "mean": [
    {"t": "Let go of", "ok": True, "why": "Yes! Check the card."},
    {"t": "Held tighter", "ok": False, "why": "Could he fling Roscuro away if he held on tighter? Look at your clue."},
    {"t": "Pulled hard", "ok": False, "why": "Look at your clue. Where does Roscuro end up?"}]},
  "apologize": {"lead": "Roscuro has been chewing on Gregory’s rope.", "clue": [
    {"t": "I will not", "ok": True, "why": "Yes! Gregory wants Roscuro to say something, and Roscuro refuses."},
    {"t": "chewing on Gregory’s rope", "ok": False, "why": "That’s what Roscuro did wrong. Look for how Roscuro answers."},
    {"t": "said Roscuro", "ok": False, "why": "That tells who is talking. Look for what he says."}],
   "mean": [
    {"t": "To say you are sorry", "ok": True, "why": "Yes! Check the card."},
    {"t": "To say thank you", "ok": False, "why": "Would Gregory want a thank-you for chewing his rope? Look at your clue."},
    {"t": "To run away", "ok": False, "why": "Gregory is asking Roscuro to say something. Look at your clue."}]}},
 "rules": {
  "morph": {"rule": "Er after an action means one who does it. Er after a describing word means more.", "ex": "singer, colder"},
  "vocab": {"rule": "Ask what just happened to the character. It can tell you how they feel.", "ex": "exhausted → after something long and hard"},
  "gram": {"rule": "An adverb tells how or when an action happens. Many adverbs that tell how end in ly.", "ex": "whispered calmly"},
  "spell": {"rule": "When r comes right after a vowel, keep them together. The r changes the vowel’s sound.", "ex": "har · bor"}},
 "demo": {"title": "Clara plans her explanation", "doc": "Beginning:\nMiddle:\nEnd:", "moves": [
   {"who": "clara", "act": "none", "say": "This week, I’m explaining how Despereaux changes. First, I pick one scene for the beginning, one for the middle, and one for the end."},
   {"who": "opti", "act": "highlight", "find": "Beginning:", "say": "Start at the very beginning. What’s Despereaux’s life like in Chapter 1?"},
   {"who": "clara", "act": "type", "find": "Beginning:", "text": " His family thinks something is wrong with him. (Chapter 1)", "say": "His family thinks something is wrong with him. That’s Chapter 1."},
   {"who": "clara", "act": "type", "find": "Middle:", "text": " He tells the Mouse Council no. (Chapter 11)", "say": "In the middle, he tells the whole Mouse Council no. That’s Chapter 11."},
   {"who": "clara", "act": "type", "find": "End:", "text": " The princess calls him her knight. (Chapter 51)", "say": "At the end, the princess calls him her knight. That’s Chapter 51."},
   {"who": "opti", "act": "highlight", "find": "(Chapter 51)", "say": "And you wrote the chapter for each one, so you can find it again. That’s your proof."}],
  "end": "Now it’s your turn. Pick one scene for the beginning, the middle and the end. Write the chapter for each one.",
  "ask": {"who": "clara", "q": "Which part will be easiest to find?", "opts": [
   {"t": "The beginning", "reply": "Good. Chapter 1 is a great place to start."},
   {"t": "The middle", "reply": "Nice. Look for a moment when he does something brave."},
   {"t": "The end", "reply": "Ooh. Think about what he does in the dungeon."},
   {"t": "I’m not sure yet", "reply": "Flip through your book and look at the chapter titles. They help you remember."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My plan", "glasses": GL, "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My plan", "min": 50, "items": [
   "I picked one scene for the beginning, the middle and the end.", "I wrote the chapter for each scene.", "I wrote how Despereaux changes, from what to what."],
  "next": "Next time, you’ll turn your plan into sentences."},
 "helper": {"idle": W14["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "You know the ending now. Look for a small detail that means more this time.",
    "ask": [{"q": "Why read it again?", "a": "The second time, you know what happens later. So small details, like the light Despereaux smiles at, mean more."}]},
   {"find": "Daily Oral", "say": "Find the action word. Then ask: does the word that tells how end in ly?"},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Cover the er at the end. Is the word that’s left a real word?",
    "ask": [{"q": "How do I know which job er does?", "a": "Look at the base word. If it’s an action, like sing, er means one who. If it describes, like cold, er means more."}]},
   {"find": "Vocabulary", "say": "Read the What’s happening line first. Then look for a clue in the sentence."},
   {"find": "Grammar", "say": "Find the action word first. Then ask: does this word tell how, or when?"},
   {"find": "Spelling", "say": "Say the word slowly. Is there an r right after the vowel? Then the r changes the sound."},
   {"find": "Back to the Beginning", "say": "Read both choices out loud. You can scroll up to look at today’s rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It comes at the end of Chapter 1."},
   {"find": "Kindness Watch", "say": "Ask: is this really kind, or does it only look kind?"},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 1 and 16. Use a detail from the book in each answer."},
   {"find": "Writer", "say": "Pick one scene for each part. Write the chapter next to it, so you can find it again.",
    "ask": [{"q": "What if I can’t remember the chapter?", "a": "Flip through your book. The chapter titles at the top help you find the scene fast."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] This week, you get to reread! When you read a book again, you notice more, because you know the ending. For example, the second time you watch a mystery movie, you spot the clues you missed. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. This week, the sentences have adverbs, words that tell how or when. Many of them end in l, y. For example: The snail moved sleepily. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll learn the suffix e, r. It goes at the end of a word, and it has two jobs. For example, a teacher is one who teaches. And taller means more tall. Watch me take apart two words. Then you’ll find some base words.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll learn four words from Chapters 1 and 16. Here’s a detective trick: ask what just happened to the character. For example: After the long race, Sam flopped on the grass. Something long and hard just happened, so Sam is very tired. Watch me try exhausted.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll learn adverbs. An adverb tells how or when an action happens. For example: The dog ate hungrily. Hungrily tells how the dog ate. Watch Clara add an adverb to her story.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll read r-controlled syllables. When r comes right after a vowel, the r changes the vowel’s sound. For example, in cat the a is short, but in car the r makes it say ar. Watch me try a long word.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll reread Chapters 1 and 16. These are two beginnings: Despereaux is born upstairs, and Roscuro is born down in the dungeon. Read the Pause and Think question first. It’s at the end of Chapter 1. Stop there and say your answer out loud. Then read Chapter 16.",
      "Read the question first. Then reread Chapters 1 and 16 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you noticed. First, say out loud what baby Despereaux smiles at. Then answer the two questions in full sentences. When you compare two characters, tell one way they’re the same and one way they’re different. For example: Both dogs love bones, but one buries them and one chews them right away.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] This week, you’ll explain how Despereaux changes from the beginning of the book to the end. Today, you plan. Pick one scene for the beginning, one for the middle, and one for the end. For example, a story about a puppy might begin with it chewing shoes and end with it fetching the paper. Watch Clara plan hers.",
      "Tap Opti: today’s goal and listen. Then find Plan on the path below. That’s your step today.", "Opti: today’s goal")]}
}
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-15-1-teach-" + m["id"]

def _check_clues():
    import re, html as H
    pg = io.open(PR + 'lesson-15-1-despereaux.html', encoding='utf-8').read()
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
    check_mail(D, 15, 1, sorted(glob.glob(PR + 'lesson-15-[1-4]-*.html')))
    write('lesson-15-1.json', D)
