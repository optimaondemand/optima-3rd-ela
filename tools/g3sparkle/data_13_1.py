#!/usr/bin/env python3
"""Lesson 13.1 DATA (Refresh 1, week 13 Day 1): The Tale of Despereaux, Chapters 39-40 (Despereaux forgives his
father). Book details checked in Planning docs/despereaux_ocr.txt, Chapters 39-40 only (lines 3986-4195). Gregory's
death and the lost tail are told plainly and once. Scripts follow the five writing rules; examples are never answers
on the page or in the word game. Week 13 glossary, notes, word game and helper live here (Days 2-4 copy them).
Writer's Workshop: literary response (a break from the made-up story, which is published in week 14)."""
import sys, os, io, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
W12 = day1(12)
GL = ["capital", "endmark", "i", "andthen"]
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "theme",
 "connector": "Last week, the princess was taken down to the dungeon, and you revised your story’s setting. This week, Despereaux sets out to save her, and you take a break from your story to write about the book.",
 "transcripts": {"welcome": "Welcome back! Last week, Mig and Roscuro took the princess down into the dungeon, while Despereaux slept. This week, he wakes up. Here’s something to watch for: Despereaux has to make some big choices. What do his choices teach you?"},
 "glossary": [
  {"w": "theme", "m": "a lesson the whole story teaches, like never give up"},
  {"w": "evidence", "m": "something that happens in the book that proves your idea"},
  {"w": "literary response", "m": "writing about a book: what it teaches, and proof from the book"},
  {"w": "adjective", "m": "a word that describes a noun, like small in a small mouse"},
  {"w": "compare", "m": "to tell how two or more things are alike or different: bigger, biggest"},
  {"w": "prefix", "m": "a word part added to the front of a word, like non in nonstop"},
  {"w": "closed syllable", "m": "a syllable that ends in a consonant, so the vowel is short: nap in napkin"},
  {"w": "council", "m": "a group that meets to make decisions"}],
 "sayWords": ["despair", "comfort", "forgiveness", "repent"],
 "notes": {
  "wgrd": "Good readers look for theme clues: what characters choose and learn, and what the author keeps coming back to.",
  "vocab": [["despair", "a feeling of having no hope"], ["comfort", "to help someone feel better when they are sad"],
            ["forgiveness", "choosing to stop being angry at someone who hurt you"], ["repent", "to be truly sorry for something wrong you did"]],
  "wordParts": "The prefix non means not. Cover it, and a real word is left: non + stick = nonstick.",
  "grammar": "An adjective describes a noun. Add er to compare two things (smaller). Add est to compare three or more (smallest).",
  "spelling": "A closed syllable ends in a consonant, so its vowel is short. Split between two middle consonants: nap · kin."},
 "dol": {
  "a": {"raw": "my brother is tallest than my sister",
        "fixed": "<strong>M</strong>y brother is <strong>taller</strong> than my sister<strong>.</strong>",
        "why": "The sentence starts with a capital. It compares two people, my brother and my sister, so it needs er: taller. The sentence ends with a period."},
  "b": {"raw": "the sun is hottest than the moon",
        "fixed": "<strong>T</strong>he sun is <strong>hotter</strong> than the moon<strong>.</strong>",
        "why": "The sentence starts with a capital. It compares two things, the sun and the moon, so it needs er. Hot has a short vowel, so double the t: hotter. The sentence ends with a period."}},
 "hints": {
  "mfill1": {"h1": "Cover the non at the front of nonliving. Type the word that’s left.", "why": "non + living = nonliving, not living."},
  "mfill2": {"h1": "Cover the non at the front of nonfiction. Type the word that’s left.", "why": "non + fiction = nonfiction, writing that is not made up."},
  "mfill3": {"h1": "Cover the non at the front of nonsense. Type the word that’s left.", "why": "non + sense = nonsense, words that don’t make sense."},
  "mfill4": {"h1": "Cover the non at the front of nonstop. Type the word that’s left.", "why": "non + stop = nonstop, without stopping."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Lester did to the drum.", "journal-q3": "… and tell what the Council votes to do after he leaves."},
 "virtue": {"name": "courage", "title": "Courage Watch: Was it brave?", "items": [
   {"t": "Despereaux tells the whole Mouse Council, “You were wrong.”", "ok": True, "why": "He stands up to the same mice who sent him to the dungeon."},
   {"t": "In front of the Council, Lester tells his son, “What I did was wrong.”", "ok": True, "why": "It takes courage to say out loud that you made a terrible mistake."},
   {"t": "After Despereaux leaves, the Council votes to say his visit never happened.", "ok": False, "why": "They hide from the truth instead of facing it."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 41, Despereaux finds the king and tells him where the princess is. What do you think the king will do?",
  "opts": ["Send his men to the dungeon", "Refuse to listen", "Thank the mouse"]},
 "wordgame": dict(W12["wordgame"], title="The Red Thread",
  sub="Despereaux pushes his spool of red thread toward the dungeon. Every right answer rolls it closer.",
  winWeek="You rolled the thread all the way to the dungeon door!",
  items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>nonfood</b>?", "opts": ["nonf", "food"], "a": 1, "why": "non + food. Nonfood means not food, like the toys at a grocery store.", "miss": {"0": "Nonf isn’t a word. Cover the non. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>nonswimmer</b> mean?", "opts": ["someone who can’t swim", "a very fast swimmer"], "a": 0, "why": "non + swimmer. Non means not, so a nonswimmer is not a swimmer.", "miss": {"1": "Non means not. Does nonswimmer sound like a fast swimmer, or not a swimmer?"}},
   {"title": "Pick the word", "q": "Which word means <b>not a reader</b>?", "opts": ["reader", "nonreader"], "a": 1, "why": "non + reader = nonreader.", "miss": {"0": "A reader is someone who reads. Which word has non, meaning not?"}},
   {"title": "Prefix or just letters?", "q": "Is non a prefix in <b>none</b>?", "opts": ["No, it’s just letters", "Yes, it means not"], "a": 0, "why": "Cover the n, o, n in none. Only e is left, and that isn’t a word. So it’s just letters.", "miss": {"1": "Cover the non at the front. Is the part that’s left a real word?"}},
   {"title": "Where does it split?", "q": "How do you split <b>muffin</b> into syllables?", "opts": ["muf · fin", "mu · ffin"], "a": 0, "why": "Two consonants in the middle, f and f. Split between them: muf · fin.", "miss": {"1": "Find the two consonants in the middle. Split between them, not before them."}},
   {"title": "Closed or not?", "q": "Which word starts with a closed syllable?", "opts": ["picnic", "pony"], "a": 0, "why": "Pic ends in c, so the i is shut in and short.", "miss": {"1": "Say po. It ends with the vowel, so the o is long. Which one ends its first syllable with a consonant?"}},
   {"title": "Where does it split?", "q": "How do you split <b>magnet</b> into syllables?", "opts": ["ma · gnet", "mag · net"], "a": 1, "why": "Two consonants in the middle, g and n. Split between them: mag · net.", "miss": {"0": "Find the two consonants in the middle. Split between them, not before them."}},
   {"title": "Short vowel?", "q": "Which word has a short vowel in its first syllable?", "opts": ["lesson", "lazy"], "a": 0, "why": "les ends in s, so the e is shut in and short.", "miss": {"1": "Say la. It ends with the vowel, so the a is long. Which one has a short vowel?"}}])),
 "miss": {"match": VOCAB_MISS_W13A,
  "sort": {"small": "Ask: does it describe a noun? A small mouse. Small tells what kind.",
           "gray": "Ask: does it describe a noun? A gray mouse. Gray tells what color.",
           "brave": "Ask: does it describe a noun? A brave knight. Brave tells what kind.",
           "dark": "Ask: does it describe a noun? A dark dungeon. Dark tells what kind.",
           "mouse": "Can you put a or the in front of it? A mouse. That’s a thing, a noun.",
           "thread": "Can you put a or the in front of it? A thread. That’s a thing, a noun.",
           "kitchen": "Can you put a or the in front of it? The kitchen. That’s a place, a noun.",
           "king": "Can you put a or the in front of it? The king. That’s a person, a noun.",
           "rabbit": "Split it: rab · bit. Rab ends in b, so the a is short and shut in.",
           "basket": "Split it: bas · ket. Bas ends in s, so the a is short and shut in.",
           "kitten": "Split it: kit · ten. Kit ends in t, so the i is short and shut in.",
           "helmet": "Split it: hel · met. Hel ends in l, so the e is short and shut in.",
           "tiger": "Split it: ti · ger. Ti ends with the vowel, so the i is long.",
           "bacon": "Split it: ba · con. Ba ends with the vowel, so the a is long.",
           "music": "Split it: mu · sic. Mu ends with the vowel, so the u is long.",
           "robot": "Split it: ro · bot. Ro ends with the vowel, so the o is long."}},
 "guess": [
  {"id": "morph", "reveal": "#morphNotice", "q": "The nonplayers sat on the bench and cheered. What does non mean?", "opts": [
   {"t": "not", "ok": True, "why": "Yes! The nonplayers are not players. They just watch."},
   {"t": "again", "ok": False, "why": "That’s what re means. Are the nonplayers playing again?"},
   {"t": "very", "ok": False, "why": "Are they very good players? They’re sitting on the bench. Look again."}]},
  {"id": "gram", "reveal": "#gramNotice", "q": "Which word is the adjective? The brave knight rode away.", "opts": [
   {"t": "brave", "ok": True, "why": "Yes! Brave describes the knight. It tells what kind of knight."},
   {"t": "knight", "ok": False, "why": "Knight is a noun, a person. Which word describes him?"},
   {"t": "rode", "ok": False, "why": "Rode is a verb, an action. Which word describes the knight?"}]},
  {"id": "spell", "reveal": "#spellNotice", "q": "How do you split mitten?", "opts": [
   {"t": "mit · ten", "ok": True, "why": "Yes! Two t’s in the middle. Split between them. Mit is closed, so the i is short."},
   {"t": "mi · tten", "ok": False, "why": "Find the two consonants in the middle. Split between them, not before them."},
   {"t": "mitt · en", "ok": False, "why": "That keeps both t’s together. Split between the two consonants."}]},
  {"id": "ww", "q": "Which one is a theme?", "opts": [
   {"t": "Hope.", "ok": False, "why": "That’s a topic, just one word. A theme says something about it in a whole sentence."},
   {"t": "Hope can help you keep going, even when things look bad.", "ok": True, "why": "Yes! It’s a whole sentence, and it’s a lesson about people."},
   {"t": "The princess is taken to the dungeon.", "ok": False, "why": "That’s something that happens. A theme is the lesson behind it."}]}],
 "demos": [
  {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "nonstick", "end": "Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "non", "say": "Here’s a word: nonstick. Look at the front. See the n, o, n? Cover it with your finger. Stick is left, and stick is a real word."},
   {"who": "opti", "act": "replace", "find": "nonstick", "text": "non + stick", "say": "So the word has two parts: the prefix non, plus the base word stick."},
   {"who": "opti", "act": "type", "find": "non + stick", "text": "\n= not sticky: food does not stick to it", "say": "Non means not. A nonstick pan is a pan that food does not stick to. Your pancakes slide right off."}]},
  {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
   "doc": "Despereaux made a small noise of despair. He had slept too long. The rat had already acted.\nWhat’s happening: Despereaux hears that the princess is gone.",
   "end": "Here’s the trick. Ask what just happened. A feeling word usually matches it. Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "despair", "say": "Here’s a new word: despair. It’s a feeling Despereaux has."},
   {"who": "opti", "act": "highlight", "find": "He had slept too long.", "say": "What just happened? He slept too long. He was supposed to save the princess, and now he’s too late."},
   {"who": "opti", "act": "highlight", "find": "The rat had already acted.", "say": "The rat already took her. When you’re too late and it feels like nothing can fix it, you lose hope."},
   {"who": "opti", "act": "type", "find": "the princess is gone.", "text": "\ndespair = a feeling of having no hope", "say": "So despair means a feeling of having no hope."}]},
  {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "Wren found a plant.\nThis plant looked sad than the others.",
   "end": "An adjective tells what kind. To compare two things, add er. To compare three or more, add est.", "moves": [
   {"who": "clara", "act": "none", "say": "Here are two sentences from my notes. They feel kind of plain."},
   {"who": "opti", "act": "highlight", "find": "a plant", "say": "Plant is a noun. What kind of plant? Add a word that describes it. That’s an adjective."},
   {"who": "clara", "act": "replace", "find": "Wren found a plant.", "text": "Wren found a tiny, droopy plant.", "say": "Wren found a tiny, droopy plant. Tiny and droopy tell what kind."},
   {"who": "opti", "act": "highlight", "find": "sad than the others", "say": "Now this one compares. This plant, and the other plants. When you compare, the adjective changes. Sad becomes sadder."},
   {"who": "clara", "act": "replace", "find": "This plant looked sad than the others.", "text": "This plant looked sadder than the others.", "say": "This plant looked sadder than the others. Sad has a short a, so I double the d before er."}]},
  {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "napkin",
   "end": "Two consonants between two vowels? Split between them. Then spell one short syllable at a time.", "moves": [
   {"who": "opti", "act": "highlight", "find": "pk", "say": "Here’s a long word: napkin. Look in the middle. There are two consonants, p and k, between two vowels."},
   {"who": "opti", "act": "replace", "find": "napkin", "text": "nap · kin", "say": "So I split between them: nap, kin."},
   {"who": "opti", "act": "type", "find": "nap · kin", "text": "\nnap: ends in p, short a\nkin: ends in n, short i", "say": "Nap ends in p. The p shuts the a in, so it’s short. Kin ends in n, so the i is short too. Two closed syllables make napkin."}]}],
 "clues": {
  "comfort": {"lead": "So many sad things have happened in the castle, and Cook is upset.", "clue": [
    {"t": "Cook started to cry", "ok": True, "why": "Yes! Cook is so sad she cries. Soup used to make her feel better, but now even soup is against the law."},
    {"t": "Miss Louise", "ok": False, "why": "That tells who Cook is talking to. Look for how Cook feels."},
    {"t": "right under our noses", "ok": False, "why": "That tells how the princess was taken. Look for how Cook feels."}],
   "mean": [
    {"t": "To help someone feel better when they are sad", "ok": True, "why": "Yes! Check the card."},
    {"t": "To make someone angry", "ok": False, "why": "Cook wishes soup could help her. Would it make her angry? Look at your clue."},
    {"t": "To cook a big dinner", "ok": False, "why": "Soup is food, but the word is about how it makes you feel. Look at your clue."}]},
  "forgiveness": {"lead": "Lester did something terrible to his son, and now he is sorry.", "clue": [
    {"t": "Forgive me", "ok": True, "why": "Yes! Lester asks his son to forgive him, to stop being angry about what he did."},
    {"t": "said Lester again", "ok": False, "why": "That tells who is talking. Look for what Lester asks for."},
    {"t": "reader", "ok": False, "why": "That’s the author talking to you. Look for what Lester asks for."}],
   "mean": [
    {"t": "Choosing to stop being angry at someone who hurt you", "ok": True, "why": "Yes! Check the card."},
    {"t": "Forgetting everything that happened", "ok": False, "why": "Despereaux doesn’t forget the dungeon. Look at your clue."},
    {"t": "Getting back at someone", "ok": False, "why": "That’s revenge, the opposite. Look at your clue."}]},
  "repent": {"lead": "The Council sent Despereaux to the dungeon. Now he tells them they were wrong.", "clue": [
    {"t": "You wronged me", "ok": True, "why": "Yes! They did wrong to him. He wants them to be truly sorry."},
    {"t": "You asked me", "ok": False, "why": "That tells what they asked him. Look for what they did to him."},
    {"t": "I ask you", "ok": False, "why": "That tells he’s asking something. Look for what they did to him."}],
   "mean": [
    {"t": "To be truly sorry for something wrong you did", "ok": True, "why": "Yes! Check the card."},
    {"t": "To say thank you", "ok": False, "why": "Despereaux isn’t thanking them. Look at your clue."},
    {"t": "To run away", "ok": False, "why": "The word is about how they should feel. Look at your clue."}]}},
 "rules": {
  "morph": {"rule": "The prefix non means not. Cover it, and a real word is left.", "ex": "non + stick = nonstick"},
  "vocab": {"rule": "Ask what just happened. A feeling word usually matches it.", "ex": "despair → he was too late"},
  "gram": {"rule": "An adjective describes a noun. Add er to compare two. Add est to compare three or more.", "ex": "sad, sadder, saddest"},
  "spell": {"rule": "Two consonants between two vowels? Split between them. A closed syllable has a short vowel.", "ex": "nap · kin"}},
 "demo": {"title": "Clara thinks about a theme", "doc": "My theme idea: courage", "moves": [
   {"who": "clara", "act": "none", "say": "This week we’re writing about the book. Here’s my idea for a theme: courage."},
   {"who": "opti", "act": "highlight", "find": "courage", "say": "Courage is a topic. It’s one word. A theme says something true about it, in a whole sentence. For example, about friends: A true friend sticks with you on a bad day."},
   {"who": "clara", "act": "none", "say": "So what does the book say about courage? Despereaux is scared a lot, but he keeps going anyway."},
   {"who": "clara", "act": "replace", "find": "courage", "text": "Being brave means doing the right thing, even when you’re scared.", "say": "Being brave means doing the right thing, even when you’re scared."},
   {"who": "opti", "act": "highlight", "find": "even when you’re scared", "say": "Now that’s a theme. It’s a lesson about people, not just about one mouse."}],
  "end": "Now it’s your turn. Write two theme ideas, each as a whole sentence. Then star the one you could prove best.",
  "ask": {"who": "clara", "q": "Which big idea will your theme be about?", "opts": [
   {"t": "Courage", "reply": "Good. What does the book say about being brave?"},
   {"t": "Forgiveness", "reply": "Nice. What does the book say about forgiving someone?"},
   {"t": "Hope or light", "reply": "Ooh. What does the book say about hope, or light in the dark?"},
   {"t": "I’m not sure yet", "reply": "Think about a choice a character made. What lesson does it teach?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My theme ideas", "glasses": GL, "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My theme ideas", "min": 20, "items": [
   "I wrote two theme ideas.", "Each idea is a whole sentence, not just one word.", "I put a star by the one I picked."],
  "next": "Next time, you’ll find proof in the book for your theme."},
 "helper": {"idle": W12["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "Watch what Despereaux chooses. A big choice is often a clue to the theme.",
    "ask": [{"q": "What’s a theme?", "a": "It’s a lesson the whole story teaches, said as a sentence. For example: Being kind to others comes back to you."}]},
   {"find": "Daily Oral", "say": "Count how many things are being compared. Two? Use er. Three or more? Use est."},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Cover the non at the front. Is the word that’s left a real word?",
    "ask": [{"q": "Does every word that starts with n, o, n have the prefix?", "a": "No! In none, if you cover non, only e is left. That’s not a word."}]},
   {"find": "Vocabulary", "say": "Read the What’s happening line first. Then look for a clue in the sentence."},
   {"find": "Grammar", "say": "Ask: does this word describe a noun? Then it’s an adjective."},
   {"find": "Spelling", "say": "Say the word slowly. Does the first part end with a consonant? Then the vowel is short."},
   {"find": "The Red Thread", "say": "Read both choices out loud. You can scroll up to look at today’s rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first. Some news in Chapter 39 is sad."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about how the king feels about rats."},
   {"find": "Courage Watch", "say": "Ask: did this take courage, or was someone hiding from something hard?"},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 39 and 40. Use a detail from the book in each answer."},
   {"find": "Writer", "say": "A theme is a whole sentence about people. Try starting with: Being brave means…, or Forgiving someone can…",
    "ask": [{"q": "Do I write about my own story this week?", "a": "Not this week! This week you write about The Tale of Despereaux. Next week you go back to your story."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] This week, look for theme clues. A theme is a lesson the whole story teaches. For example, in The Tortoise and the Hare, the slow tortoise wins, so the lesson is: slow and steady wins the race. Watch what Despereaux chooses this week. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. This week, the sentences compare things. Count how many you’re comparing. For example: A cat is bigger than a mouse. That’s two, so add er. An elephant is the biggest of all. That’s more than two, so add est. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll learn the prefix non. It goes at the front of a word, and it means not. For example, nonstick. A nonstick pan is a pan that food does not stick to. Watch me take it apart. Then you’ll find some base words.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll learn four words from Chapters 39 and 40. Here’s a detective trick: ask what just happened. A feeling word usually matches it. For example: Mia’s kite blew away, and she felt glum. Losing a kite is sad, so glum must be a sad word. Watch me try despair.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll learn about adjectives. An adjective describes a noun. For example: a fluffy dog. Fluffy tells what kind of dog. And adjectives can compare: a dog can be fluffier than a cat. Watch Clara and me add some to her sentences.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll split long words into closed syllables. A closed syllable ends in a consonant, so its vowel is short. For example, napkin splits into nap and kin. Both are short. Watch me try it.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 39 and 40. Some of the news in Chapter 39 is sad. Read the Pause and Think question first. It’s in Chapter 39, when Despereaux slips out of the pantry. Stop there and say your answer out loud. Then read Chapter 40, when he faces his father.",
      "Read the question first. Then read Chapters 39 and 40 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what bad news Despereaux hears in the kitchen. Then answer the two questions in full sentences. When you explain why a character does something, use because. For example: Sam shared his lunch because his friend forgot hers.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] This week, you’ll take a break from your story and write about a book. That’s called a literary response. First you pick a theme, a lesson the book teaches. Then you prove it with things that happen in the book. For example, in The Three Little Pigs, the lesson is: hard work pays off. The proof: the brick house is the only one that stands. Today, pick your theme. Watch Clara try it.",
      "Tap Opti: today’s goal and listen. Then find Pick a Theme on the path below. That’s your step today.", "Opti: today’s goal")]}
}
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-13-1-teach-" + m["id"]

def _check_clues():
    import re, html as H
    pg = io.open(PR + 'lesson-13-1-despereaux.html', encoding='utf-8').read()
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
    check_mail(D, 13, 1, sorted(glob.glob(PR + 'lesson-13-[1-4]-*.html')))
    write('lesson-13-1.json', D)
