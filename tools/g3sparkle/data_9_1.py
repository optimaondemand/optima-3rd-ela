#!/usr/bin/env python3
"""Lesson 9.1 DATA (Refresh 1, week 9 Day 1): The Tale of Despereaux, Chapters 8-9. Book details checked in
Planning docs/despereaux_ocr.txt, Chapters 8-9 only (lines 753-906). Scripts follow the five writing rules; examples are
never answers on the page or in the word game. Week 9 glossary, notes, word game and helper live here (Days 2-4 copy
them). Writer's Workshop: Develop, the made-up story's problem (Wren from week 8)."""
import sys, os, io, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
W8 = day1(8)
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "develop",
 "carryLids": ["8.4"], "carryTitle": "Your character card",
 "connector": "Last week you met Despereaux and made your own character. This week the Mouse Council decides what to do with Despereaux, and you give your character a problem.",
 "transcripts": {"welcome": "Welcome back! Last week, Despereaux fell in love with the Princess Pea, and his father called the Mouse Council. This week, the Council decides what to do with him. Here’s something to watch for: every character wants something. What does each one want?"},
 "glossary": [
  {"w": "want", "m": "what a character is trying to get or do"},
  {"w": "problem", "m": "what a character wants, plus something in the way"},
  {"w": "prefix", "m": "a word part added to the front of a word, like dis in disagree"},
  {"w": "possessive", "m": "a noun that shows who owns something: Sam’s bike"},
  {"w": "apostrophe", "m": "the mark ’ that shows who owns something"},
  {"w": "council", "m": "a group that meets to make decisions"},
  {"w": "vote", "m": "to choose, with everyone in a group choosing together"},
  {"w": "dungeon", "m": "a dark prison room, usually under a castle"}],
 "sayWords": ["commanding", "endangers", "assurance", "drooping"],
 "notes": {
  "wgrd": "Good readers ask what every character wants, and what is in the way.",
  "vocab": [["commanding", "giving an order that must be followed"], ["endangers", "puts someone in danger"],
            ["assurance", "a promise that something will be okay"], ["drooping", "hanging down low"]],
  "wordParts": "The prefix dis means not, or the opposite: dis + honest = dishonest, not honest.",
  "grammar": "A possessive noun shows who owns something. Add an apostrophe and s to the owner: the cat’s toy, Mom’s hat.",
  "spelling": "Consonant + y? Change the y to i before an ending (hurry, hurried). Keep the y before ing (hurrying) and after a vowel (play, played)."},
 "dol": {
  "a": {"raw": "jacks dog chewed his sisters shoe",
        "fixed": "<strong>J</strong>ack<strong>’s</strong> dog chewed his sister<strong>’s</strong> shoe<strong>.</strong>",
        "why": "Jack is a name, so it needs a capital. The dog belongs to Jack and the shoe belongs to his sister, so both get an apostrophe and s. The sentence ends with a period."},
  "b": {"raw": "the teachers desk was covered with emmas drawings",
        "fixed": "<strong>T</strong>he teacher<strong>’s</strong> desk was covered with <strong>E</strong>mma<strong>’s</strong> drawings<strong>.</strong>",
        "why": "The sentence starts with a capital, and so does Emma, a name. The desk belongs to the teacher and the drawings belong to Emma, so both get an apostrophe and s. The sentence ends with a period."}},
 "hints": {
  "fill1": {"h1": "Cover the dis at the front of distrust. Type the word that’s left.", "why": "dis + trust = distrust. It means to not trust."},
  "fill2": {"h1": "Cover the dis at the front of disloyal. Type the word that’s left.", "why": "dis + loyal = disloyal. It means not loyal."},
  "fill3": {"h1": "Cover the dis at the front of disconnect. Type the word that’s left.", "why": "dis + connect = disconnect. It means to take apart, the opposite of connect."},
  "fill4": {"h1": "Cover the dis at the front of disorder. Type the word that’s left.", "why": "dis + order = disorder. It means a mess, the opposite of order."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what you would want your father to do.", "journal-q3": "… and tell what Despereaux whispers before he goes."},
 "virtue": {"name": "courage", "title": "Courage Watch: Was it brave?", "items": [
   {"t": "Lester cries, but he doesn’t say one word to stand up for his son.", "ok": False, "why": "Speaking up would have taken courage. He stays quiet instead."},
   {"t": "Despereaux tells Furlough that somebody loves him, even though Furlough thinks it’s silly.", "ok": True, "why": "He says what he feels, even when his brother doesn’t understand."},
   {"t": "Despereaux follows Furlough to face the Mouse Council.", "ok": True, "why": "He is shaking, but he goes anyway."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 10, the Head Mouse tells Despereaux to say he is sorry. What do you think Despereaux will do?",
  "opts": ["Say he is sorry", "Say no", "Run away"]},
 "wordgame": dict(W8["wordgame"], title="Stories Are Light",
  sub="Despereaux is headed down into the dark. Every right answer lights a step.",
  look="This is a castle tower at night. Tiny stairs zig-zag up the stone wall. You light 8 steps each day this week. On Day 4 you reach the glowing window at the top.",
  winWeek="You reached the glowing window at the top. Stories are light!",
  items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>disown</b>?", "opts": ["own", "disow"], "a": 0, "why": "dis + own. To disown something is to say it’s not yours anymore.", "miss": {"1": "Disow isn’t a word. Cover the dis at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>disarm</b> mean?", "opts": ["to take away someone’s weapons", "to give someone a hug"], "a": 0, "why": "dis + arm. Arms can mean weapons, and dis means the opposite, so disarm means to take weapons away.", "miss": {"1": "Dis means not, or the opposite. Arms here means weapons. What’s the opposite of having weapons?"}},
   {"title": "Pick the word", "q": "Which word means <b>not liking the taste of something</b>?", "opts": ["tasty", "distaste"], "a": 1, "why": "dis + taste. Distaste is the opposite of liking it.", "miss": {"0": "Tasty means it tastes good. Which word has the prefix that means not?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>allow</b>?", "opts": ["disallow", "dislike"], "a": 0, "why": "dis + allow. To disallow is to not allow something.", "miss": {"1": "Cover the dis in dislike. Like is left, not allow."}},
   {"title": "Change y to i?", "q": "<b>tidy</b> + ed. Which spelling is right?", "opts": ["tidyed", "tidied"], "a": 1, "why": "The letter before the y is d, a consonant. So the y changes to i: tidied.", "miss": {"0": "Look at the letter before the y. It’s d, a consonant. What happens to the y?"}},
   {"title": "Change y to i?", "q": "<b>lazy</b> + est. Which spelling is right?", "opts": ["laziest", "lazyest"], "a": 0, "why": "The letter before the y is z, a consonant. So the y changes to i: laziest.", "miss": {"1": "The letter before the y is z, a consonant. The y changes to i."}},
   {"title": "Change y to i?", "q": "<b>marry</b> + ed. Which spelling is right?", "opts": ["marryed", "married"], "a": 1, "why": "The letter before the y is r, a consonant. So the y changes to i: married.", "miss": {"0": "The letter before the y is r, a consonant. Does the y stay or change?"}},
   {"title": "Keep the y?", "q": "<b>delay</b> + ed. Which spelling is right?", "opts": ["delaied", "delayed"], "a": 1, "why": "The letter before the y is a, a vowel. So the y stays: delayed.", "miss": {"0": "The letter before the y is a. That’s a vowel. When a vowel comes before the y, the y stays."}}])),
 "miss": {"match": VOCAB_MISS_W9A,
  "sort": {"Pea’s room": "See the apostrophe and s? The room belongs to Pea. That shows who owns it.",
           "Lester’s drum": "See the apostrophe and s? The drum belongs to Lester. That shows who owns it.",
           "the mouse’s tail": "See the apostrophe and s? The tail belongs to the mouse. That shows who owns it.",
           "Gregory’s rope": "See the apostrophe and s? The rope belongs to Gregory. That shows who owns it.",
           "two spools": "There’s no apostrophe. Two spools just means more than one spool.",
           "the rats": "There’s no apostrophe. The rats just means more than one rat.",
           "many stairs": "There’s no apostrophe. Stairs just means more than one stair.",
           "three hoods": "There’s no apostrophe. Three hoods just means more than one hood.",
           "worried": "The base word is worry. The letter before the y is r, a consonant, so the y changed to i.",
           "carried": "The base word is carry. The letter before the y is r, a consonant, so the y changed to i.",
           "happier": "The base word is happy. The letter before the y is p, a consonant, so the y changed to i.",
           "tiniest": "The base word is tiny. The letter before the y is n, a consonant, so the y changed to i.",
           "played": "The base word is play. The letter before the y is a, a vowel, so the y stayed.",
           "enjoyed": "The base word is enjoy. The letter before the y is o, a vowel, so the y stayed.",
           "crying": "The base word is cry, and the ending is ing. The y always stays before ing.",
           "stayed": "The base word is stay. The letter before the y is a, a vowel, so the y stayed."}},
 "guess": [
  {"id": "morph", "reveal": "#morphNotice", "q": "Look at disagree, disappear and dislike. What does dis mean?", "opts": [
   {"t": "not, or the opposite", "ok": True, "why": "Yes! Disagree means not agree. Disappear is the opposite of appear. Dislike means not like."},
   {"t": "again", "ok": False, "why": "Re means again. Does disappear mean appear again, or the opposite?"},
   {"t": "without", "ok": False, "why": "Less at the end means without. Dis is at the front. Does dislike mean without like, or not like?"}]},
  {"id": "gram", "reveal": "#gramNotice", "q": "The bone belongs to the dog. Which one shows that?", "opts": [
   {"t": "the dog’s bone", "ok": True, "why": "Yes! The apostrophe and s show the bone belongs to the dog."},
   {"t": "the dogs bone", "ok": False, "why": "Dogs with no apostrophe means more than one dog. What shows who owns the bone?"},
   {"t": "the dog bone", "ok": False, "why": "That could mean a bone shaped like a dog. What shows the bone belongs to the dog?"}]},
  {"id": "spell", "reveal": "#spellNotice", "q": "cry + ed. Which one is right?", "opts": [
   {"t": "cried", "ok": True, "why": "Yes! The letter before the y is r, a consonant, so the y changes to i."},
   {"t": "cryed", "ok": False, "why": "Look at the letter before the y. It’s r, a consonant. What happens to the y?"},
   {"t": "cride", "ok": False, "why": "Cry doesn’t end in a silent e. Change the y to i, then add ed."}]},
  {"id": "ww", "q": "Which one is a story problem?", "opts": [
   {"t": "Wren likes plants.", "ok": False, "why": "That’s true about Wren, but nothing is in her way. A problem needs a want and something stopping it."},
   {"t": "Wren wants to save the garden, but the school will pave it over.", "ok": True, "why": "Yes! She wants something, and something is in the way."},
   {"t": "Wren goes to Lakeview School.", "ok": False, "why": "That tells where she goes. What does she want, and what stops her?"}]}],
 "demos": [
  {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "dishonest", "end": "Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "dis", "say": "Here’s a word: dishonest. Look at the front. See the d, i, s? Cover it with your finger. Honest is left, and honest is a real word."},
   {"who": "opti", "act": "replace", "find": "dishonest", "text": "dis + honest", "say": "So the word has two parts: the prefix dis, plus the base word honest."},
   {"who": "opti", "act": "type", "find": "dis + honest", "text": "\n= not honest", "say": "Dis means not, or the opposite. Someone who is dishonest is not honest. They don’t tell the truth."}]},
  {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
   "doc": "“The Mouse Council isn’t asking. They’re telling. They’re commanding.”\nWhat’s happening: Furlough has come to take Despereaux to the Council.",
   "end": "Here’s the trick. Sometimes an author tells you what a word is not, and then what it is. Put those clues together. Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "commanding", "say": "Here’s a new word: commanding. Furlough says it about the Mouse Council."},
   {"who": "opti", "act": "highlight", "find": "isn’t asking", "say": "First, Furlough says the Council isn’t asking. So commanding is not asking."},
   {"who": "opti", "act": "highlight", "find": "They’re telling.", "say": "Then he says they’re telling. Telling someone what they must do is giving an order."},
   {"who": "opti", "act": "type", "find": "to the Council.", "text": "\ncommanding = giving an order that must be followed", "say": "So commanding means giving an order that must be followed."}]},
  {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "Wrens garden has Grandpa Joes bean plants.",
   "end": "A possessive noun shows who owns something. Add an apostrophe and s to the owner.", "moves": [
   {"who": "clara", "act": "none", "say": "I wrote about Wren’s garden. Here’s my sentence."},
   {"who": "opti", "act": "highlight", "find": "Wrens garden", "say": "Who owns the garden? Wren does. To show that, put an apostrophe before the s."},
   {"who": "clara", "act": "replace", "find": "Wrens garden", "text": "Wren’s garden", "say": "Wren’s garden. The apostrophe shows the garden is hers."},
   {"who": "opti", "act": "highlight", "find": "Grandpa Joes", "say": "Whose bean plants are they? Grandpa Joe’s. He owns them."},
   {"who": "clara", "act": "replace", "find": "Grandpa Joes", "text": "Grandpa Joe’s", "say": "Grandpa Joe’s bean plants. Now you can tell who owns what."}]},
  {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "hurry + ed =\nhurry + ing =",
   "end": "Consonant and y? Change the y to i. But keep the y before ing, and keep it when a vowel comes before it.", "moves": [
   {"who": "opti", "act": "highlight", "find": "hurry + ed =", "say": "Here’s hurry. It ends in y, and the letter before the y is r. That’s a consonant."},
   {"who": "opti", "act": "replace", "find": "hurry + ed =", "text": "hurry + ed = hurried", "say": "So the y changes to i, then add ed: hurried."},
   {"who": "opti", "act": "highlight", "find": "hurry + ing =", "say": "Now hurry plus ing."},
   {"who": "opti", "act": "replace", "find": "hurry + ing =", "text": "hurry + ing = hurrying", "say": "Ing starts with i. Two i’s in a row would look strange, so the y stays: hurrying."}]}],
 "clues": {
  "endangers": {"lead": "The Head Mouse is talking about what Despereaux did.", "clue": [
    {"t": "Humans cannot be trusted", "ok": True, "why": "Yes! If humans can’t be trusted, a mouse who goes near them is putting the other mice in danger."},
    {"t": "us all", "ok": False, "why": "That tells who is in trouble. Look for why it’s dangerous."},
    {"t": "His behavior", "ok": False, "why": "That tells what is causing the trouble. Look for the words that tell why it’s risky."}],
   "mean": [
    {"t": "Puts someone in danger", "ok": True, "why": "Yes! Check the card."},
    {"t": "Makes someone happy", "ok": False, "why": "Look at your clue: humans can’t be trusted. Does that sound happy?"},
    {"t": "Keeps someone safe", "ok": False, "why": "That’s the opposite. Look for the word danger hiding inside endangers."}]},
  "assurance": {"lead": "Despereaux is reading the knight’s story out loud in the library.", "clue": [
    {"t": "would come to a good end", "ok": True, "why": "Yes! He wants to know his love will end happily. That’s an assurance."},
    {"t": "this feeling", "ok": False, "why": "That tells what he’s worried about. Look for what he hopes will happen."},
    {"t": "Princess Pea", "ok": False, "why": "That tells who he loves. Look for what he wants to be sure of."}],
   "mean": [
    {"t": "A promise that something will be okay", "ok": True, "why": "Yes! Check the card."},
    {"t": "A scary feeling", "ok": False, "why": "Look at your clue: a good end. Does that sound scary?"},
    {"t": "A kind of book", "ok": False, "why": "He’s reading a book, but the word is about what he needs from it. Look at your clue."}]},
  "drooping": {"lead": "Lester is telling the Mouse Council what Despereaux did.", "clue": [
    {"t": "ears flat against their heads", "ok": True, "why": "Yes! Their ears are flat, and their whiskers hang down too."},
    {"t": "They listened", "ok": False, "why": "That tells what the mice did. Look for how their ears look."},
    {"t": "whiskers", "ok": False, "why": "That tells what was drooping. Look at what the ears are doing, right after."}],
   "mean": [
    {"t": "Hanging down low", "ok": True, "why": "Yes! Check the card."},
    {"t": "Standing straight up", "ok": False, "why": "Look at your clue: ears flat against their heads. Are they standing up?"},
    {"t": "Wiggling fast", "ok": False, "why": "The mice are upset and still. Look at your clue again."}]}},
 "rules": {
  "morph": {"rule": "The prefix dis means not, or the opposite.", "ex": "honest → dishonest"},
  "vocab": {"rule": "When an author tells you what a word is not, then what it is, use both clues.", "ex": "commanding → isn’t asking, they’re telling"},
  "gram": {"rule": "A possessive noun shows who owns something. Add an apostrophe and s to the owner.", "ex": "Wren’s garden"},
  "spell": {"rule": "Consonant + y: change the y to i before an ending. Keep the y before ing, and after a vowel.", "ex": "hurried, hurrying"}},
 "demo": {"title": "Clara finds Wren’s problem", "doc": "Wren wants to save the school garden.", "moves": [
   {"who": "clara", "act": "none", "say": "Wren loves the school garden. So I wrote: Wren wants to save the school garden."},
   {"who": "opti", "act": "highlight", "find": "save the school garden", "say": "Save it from what? Something has to be in the way. Despereaux wants to be with the princess, but the Mouse Council is in the way."},
   {"who": "clara", "act": "type", "find": "school garden.", "text": "\nBut the school is going to pave it over for a parking lot.", "say": "But the school is going to pave it over for a parking lot!"},
   {"who": "opti", "act": "none", "say": "That’s a real problem. Is there a person who could stop it?"},
   {"who": "clara", "act": "type", "find": "parking lot.", "text": "\nAnd Principal Ortiz doesn’t believe plants can feel anything.", "say": "And Principal Ortiz doesn’t believe plants can feel anything."},
   {"who": "opti", "act": "highlight", "find": "Principal Ortiz", "say": "Now Wren wants something, and two things are in her way. That’s a story problem."}],
  "end": "Now it’s your turn. Write what your character wants. Then write what stands in the way.",
  "ask": {"who": "clara", "q": "What will stand in your character’s way?", "opts": [
   {"t": "A person", "reply": "Good. Who is it, and why do they say no?"},
   {"t": "A rule", "reply": "Like the Mouse Council’s rules! What rule gets in the way?"},
   {"t": "Something scary", "reply": "Ooh. What is your character afraid of?"},
   {"t": "I’m not sure yet", "reply": "Ask: what would make it really hard for my character to get what they want?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My character’s problem", "glasses": ["capital", "endmark", "i", "repeat"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My character’s problem", "min": 40, "items": [
   "I wrote what my character wants.", "I wrote what stands in the way.", "I used but to connect the want and what’s in the way."],
  "next": "Next time, you’ll decide who helps your character and who makes it harder."},
 "helper": {"idle": W8["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "For each character, ask two questions: what do they want, and what is in the way?",
    "ask": [{"q": "Does every character want something?", "a": "Yes! Even the Mouse Council wants something. They want every mouse to follow the rules."}]},
   {"find": "Daily Oral", "say": "Look for a word that shows who owns something. Does it have an apostrophe and s?"},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Cover the dis at the front. Is the word that’s left a real word?",
    "ask": [{"q": "Does every word that starts with dis have the prefix?", "a": "No! In dish, if you cover dis, only h is left. That’s not a word, so dis isn’t a prefix there."}]},
   {"find": "Vocabulary", "say": "Read the What’s happening line first. Then read the sentence. Which words help you most?"},
   {"find": "Grammar", "say": "Ask: does it show who owns something? Look for the apostrophe."},
   {"find": "Spelling", "say": "Find the base word. Look at the letter right before the y. Is it a vowel or a consonant?"},
   {"find": "Stories Are Light", "say": "Read both choices out loud. You can scroll up to look at today’s rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about how much Despereaux loves the princess."},
   {"find": "Courage Watch", "say": "Being brave doesn’t mean not being scared. It means doing the hard thing anyway."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 8 and 9. Use a detail from the book in each answer."},
   {"find": "Writer", "say": "Start with what your character loves. Then ask: what could put it in danger?",
    "ask": [{"q": "Can the thing in the way be a person?", "a": "Yes! It can be a person, a rule, or something your character is scared of."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] This week, ask one question about every character: what do they want? Then ask: what’s in the way? For example, a puppy wants the cookie on the table, but the table is too high. That’s a want, and something in the way. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. This week, watch for words that show who owns something. Add an apostrophe and s to the owner. For example, the bike that belongs to Sam is Sam’s bike. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll learn a new prefix: dis. Dis goes at the front of a word, and it means not, or the opposite. For example, dishonest means not honest. Watch me take one apart. Then you’ll find some base words.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll learn four words from Chapters 8 and 9. Here’s a detective trick: sometimes an author tells you what a word is not, and then what it is. For example: The water wasn’t warm. It was frigid. It’s not warm, so frigid means very cold. Watch me try commanding.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll learn possessive nouns. A possessive noun shows who owns something. You add an apostrophe and s to the owner. For example, the hat that belongs to Mom is Mom’s hat. Watch Clara and me fix her sentence.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll learn when a y changes to i. Look at the letter before the y. For example, fry. The letter before the y is r, a consonant, so fry plus ed is fried. Watch me add two endings.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 8 and 9. Read the Pause and Think question first. It’s in Chapter 8, when the Mouse Council votes. Stop there and say your answer out loud. Then read Chapter 9, where Furlough comes to get his brother.",
      "Read the question first. Then read Chapters 8 and 9 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud where the Mouse Council meets, and what they decide. Then answer the two questions in full sentences. When you tell what a character wants, tell what’s in the way too. For example: The cat wants the fish, but the bowl is too high.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last week you made a character. This week, you’ll give your character a problem. A problem is something your character wants, plus something in the way. Despereaux wants to be with the princess, but the Mouse Council wants him in the dungeon. For example, a turtle who is scared of water wants to visit his friend, but his friend lives across the pond. Let’s see how Clara finds Wren’s problem.",
      "Tap Opti: today’s goal and listen. Then find Develop on the path below. That’s your step today.", "Opti: today’s goal")]}
}
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-9-1-teach-" + m["id"]

def _check_clues():
    import re, html as H
    pg = io.open(PR + 'lesson-9-1-despereaux.html', encoding='utf-8').read()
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
    check_mail(D, 9, 1, sorted(glob.glob(PR + 'lesson-9-[1-4]-*.html')))
    write('lesson-9-1.json', D)
