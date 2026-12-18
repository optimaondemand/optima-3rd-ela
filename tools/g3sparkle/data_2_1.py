#!/usr/bin/env python3
"""Lesson 2.1 DATA (Refresh 1, week 2 Day 1): all of Chapter 1. Book details checked in
Planning docs/flat_stanley_text.txt, Chapter 1 only (lines 45-81). Scripts follow the five writing rules; examples are
never answers on the page or in Mail Stanley. Week 2 glossary, notes and helper live here (Days 2-4 copy them)."""
import sys, os, io, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W1 = day1(1)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "plan",
 "carryLids": ["1.2", "1.3", "1.4"],
 "connector": "Last week you met Stanley, the boy who woke up flat. This week you’ll read Chapter 1 again and then Chapter 2, and you’ll look for the characters, the setting and the problem.",
 "transcripts": {"welcome": "Welcome to week 2! Last week, a bulletin board fell on Stanley, and he woke up flat. This week you’ll be a story detective. You’ll look for three things in every story: who is in it, where it happens, and what goes wrong. Today you’ll read all of Chapter 1 again with those three things in mind."},
 "glossary": [
  {"w": "character", "m": "a person or animal in a story"},
  {"w": "setting", "m": "where and when a story happens"},
  {"w": "problem", "m": "what goes wrong in a story"},
  {"w": "prefix", "m": "a word part added to the front of a word, like re in redo"},
  {"w": "noun", "m": "a word that names a person, place or thing"},
  {"w": "verb", "m": "a word that shows what happened"},
  {"w": "story map", "m": "a plan that shows a story’s beginning, middle and end"},
  {"w": "tailor", "m": "a person who sews clothes and makes them fit"}],
 "sayWords": ["cheerfully", "politeness", "measurements", "altered"],
 "notes": {
  "wgrd": "Good readers find the characters (who is in the story), the setting (where and when it happens) and the problem (what goes wrong).",
  "vocab": [["cheerfully", "in a happy, bright way"], ["politeness", "good manners: speaking and acting kindly"],
            ["measurements", "how tall, wide or thick something is"], ["altered", "changed so it fits or is different"]],
  "wordParts": "The prefix re means again. Put it on the front of a word: re + tell = retell, tell again.",
  "grammar": "A noun names a person, place or thing (girl, park, kite). A verb shows what happened (ran, laughed, flew).",
  "spelling": "CVC words have a short vowel (hop). CVCe words have a silent e that makes the vowel say its name (hope). An open syllable ends with the vowel, so it says its name (go)."},
 "dol": {
  "a": {"raw": "arthur shouted for his parents and they hurried to the bedroom",
        "fixed": "<strong>A</strong>rthur shouted for his parents<strong>,</strong> and they hurried to the bedroom<strong>.</strong>",
        "why": "Arthur is a name, so it gets a capital. Two whole sentences are joined with and, so a comma goes before and. The sentence ends with a period."},
  "b": {"raw": "the doctor checked stanley and the nurse measured him",
        "fixed": "<strong>T</strong>he doctor checked <strong>S</strong>tanley<strong>,</strong> and the nurse measured him<strong>.</strong>",
        "why": "A sentence starts with a capital, and so does the name Stanley. Two whole sentences are joined with and, so a comma goes before and."}},
 "hints": {
  "fill1": {"h1": "Put re on the front of build. Say the new word out loud.", "why": "re + build = rebuild. It means build again."},
  "fill2": {"h1": "Put re on the front of fill. Say the new word out loud.", "why": "re + fill = refill. It means fill again."},
  "fill3": {"h1": "Put re on the front of tell. Say the new word out loud.", "why": "re + tell = retell. It means tell again."},
  "fill4": {"h1": "Put re on the front of write. Keep the w, even though you don’t hear it.", "why": "re + write = rewrite. It means write again."}},
 "flags": {"journal-q2": {"quote": False, "count": 1}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and tell what Mr. Lambchop says to Arthur that shows it.", "journal-q3": "… and tell what you would have asked Dr. Dan."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Arthur says “Excuse me” after his dad reminds him about careful words.", "ok": True, "why": "He fixes his words right away and says them politely."},
   {"t": "Stanley answers Dr. Dan’s questions and tells him how he feels.", "ok": True, "why": "He listens to the doctor and answers clearly."},
   {"t": "Arthur shouts “Hey! Come and look! Hey!” from the bedroom.", "ok": False, "why": "Shouting hey isn’t careful speech. That’s why his dad says hay is for horses."}]},
 "wordgame": dict(W1["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>rerun</b>?", "opts": ["run", "rer"], "a": 0, "why": "re + run. Rerun means run again.", "miss": {"1": "Rer is not a word. Cover the re at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>rejoin</b> mean?", "opts": ["not join", "join again"], "a": 1, "why": "re + join. Re means again, so rejoin means join again.", "miss": {"0": "Un means not. Re means something else. Think of redo: do it again."}},
   {"title": "Pick the word", "q": "Which word means <b>wash again</b>?", "opts": ["rewash", "unwash"], "a": 0, "why": "re + wash. Re means again.", "miss": {"1": "Un means not. Which prefix means again?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>spell</b>?", "opts": ["spill", "respell"], "a": 1, "why": "re + spell. Respell means spell again.", "miss": {"0": "Spill looks a little like spell, but it’s a different word. Which one has spell inside it?"}},
   {"title": "Short or long?", "q": "Which word has a long o that says its name?", "opts": ["rod", "rode"], "a": 1, "why": "Rode has a silent e, so the o says its name.", "miss": {"0": "In rod, the d closes in the o, so it’s short. Which word ends with a silent e?"}},
   {"title": "CVC or CVCe?", "q": "Which word is CVC, with a short vowel?", "opts": ["fine", "fin"], "a": 1, "why": "F, i, n: consonant, vowel, consonant. The i is short.", "miss": {"0": "Fine has a silent e, so the i says its name. That’s CVCe."}},
   {"title": "Open syllable", "q": "Which word ends with the vowel, so the vowel says its name?", "opts": ["she", "shed"], "a": 0, "why": "She ends with e, so the e says its name. That’s an open syllable.", "miss": {"1": "Shed ends with d. The d closes in the e, so it’s short."}},
   {"title": "What did the e do?", "q": "<b>mad</b> becomes <b>made</b>. What did the silent e do?", "opts": ["It made the a short.", "It made the a say its name."], "a": 1, "why": "Mad has a short a. Add a silent e, and made says its name: a.", "miss": {"0": "Say mad. The a is already short. Now say made. Does the a sound change?"}}])),
 "miss": {"match": VOCAB_MISS_W2A,
  "sort": {"board": "Can you put the in front of it? The board. Board names a thing, so it’s a noun.",
           "nurse": "Nurse names a person. Can you say the nurse? Then it’s a noun.",
           "breakfast": "Breakfast names a thing you eat. That makes it a noun.",
           "tailor": "A tailor is a person who sews clothes. A word that names a person is a noun.",
           "pointed": "Arthur pointed to the bed. Pointed tells what Arthur did, so it’s a verb.",
           "hurried": "Mr. and Mrs. Lambchop hurried to lift the board. Hurried tells what they did, so it’s a verb.",
           "examined": "Dr. Dan examined Stanley. Examined tells what the doctor did, so it’s a verb.",
           "wrote": "Mrs. Lambchop wrote down the measurements. Wrote tells what she did, so it’s a verb.",
           "flat": "Say flat. The t closes in the a, so the a is short. No silent e. That’s CVC.",
           "bed": "Say bed. The d closes in the e, so it’s short. No silent e at the end.",
           "cup": "Say cup. The p closes in the u, so it’s short. No silent e at the end.",
           "hot": "Say hot. The t closes in the o, so it’s short. No silent e at the end.",
           "tape": "Look at the end of tape. A silent e makes the a say its name. That’s CVCe.",
           "ride": "Look at the end of ride. A silent e makes the i say its name. That’s CVCe.",
           "bone": "Look at the end of bone. A silent e makes the o say its name. That’s CVCe.",
           "mule": "Look at the end of mule. A silent e makes the u say its name. That’s CVCe."}},
 "guess": [
  {"id": "morph", "reveal": "#morphNotice", "q": "Look at replay, redo and reread. What does re mean?", "opts": [
   {"t": "again", "ok": True, "why": "Yes! Replay means play again. Redo means do again. Reread means read again."},
   {"t": "not", "ok": False, "why": "Un means not. Cover the re in replay. Play is left. Replay means play… again, or not?"},
   {"t": "before", "ok": False, "why": "Cover the re in redo. Do is left. If you redo your work, you do it again."}]},
  {"id": "gram", "reveal": "#gramNotice", "q": "The cat chased the ball. Which word shows what happened?", "opts": [
   {"t": "chased", "ok": True, "why": "Yes! Chased tells what the cat did. It’s the verb."},
   {"t": "cat", "ok": False, "why": "Cat names an animal. That makes it a noun. Which word tells what the cat did?"},
   {"t": "ball", "ok": False, "why": "Ball names a thing. That makes it a noun. Which word tells what happened to it?"}]},
  {"id": "spell", "reveal": "#spellNotice", "q": "Say cub. Now say cube. What did the silent e do?", "opts": [
   {"t": "The u says its name now.", "ok": True, "why": "Yes! Cub has a short u. Cube has a silent e, so the u says its name: you."},
   {"t": "The u got short.", "ok": False, "why": "Say cub. That u is already short. Now say cube. Does the u say its name?"},
   {"t": "Nothing changed.", "ok": False, "why": "Say them one after the other: cub, cube. Listen to the u. Did it change?"}]},
  {"id": "ww", "kind": "pick", "q": "Clara’s story, mixed up",
   "choices": ["Beginning", "Middle", "End"],
   "items": [
    {"t": "I ran inside and called my mom.", "a": 1, "why": "Middle. Clara already found the bird. Now she gets help.",
     "miss": {"0": "Clara already found the bird before she ran in. The beginning is where she first finds it.", "2": "The story isn’t over yet. The bird still needs help. Where does it go at the end?"}},
    {"t": "I pushed open the screen door.", "a": 0, "why": "Beginning. This is the very first thing Clara does.",
     "miss": {"1": "Nothing has happened yet when she opens the door. That’s how the story starts.", "2": "This is the very first thing Clara does. Is that the start, or the end?"}},
    {"t": "We drove the bird to the wildlife center.", "a": 2, "why": "End. This is where Clara’s story wraps up.",
     "miss": {"0": "Clara hasn’t even found the bird at the beginning. This comes much later.", "1": "After this, the bird is safe and the story is over. So where does it go?"}},
    {"t": "Mom got a shoebox, and we put soft grass inside.", "a": 1, "why": "Middle. Clara and her mom are helping the bird.",
     "miss": {"0": "Mom isn’t there yet at the beginning. Clara has to call her first.", "2": "They still have to take the bird somewhere. That’s the end."}},
    {"t": "A tiny brown bird was shaking on the welcome mat.", "a": 0, "why": "Beginning. This is how the story starts: Clara finds the bird.",
     "miss": {"1": "This is when Clara first sees the bird. That’s how the story starts.", "2": "The bird is still on the porch. Is that where the story ends?"}},
    {"t": "I said goodbye and felt proud and a little sad.", "a": 2, "why": "End. Saying goodbye is how the story wraps up.",
     "miss": {"0": "Clara can’t say goodbye before she finds the bird. This comes last.", "1": "After goodbye, nothing else happens. That makes it the end."}}],
   "done": "That’s Clara’s map: two parts in each box."}],
 "demos": [
  {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "repaint", "end": "Now try one with me.", "moves": [
   {"who": "opti", "act": "none", "say": "Here’s a word: repaint. Let’s look at the very front of it."},
   {"who": "opti", "act": "highlight", "find": "re", "say": "See the r and the e at the front? Cover them with your finger. Paint is left, and paint is a real word."},
   {"who": "opti", "act": "replace", "find": "repaint", "text": "re + paint", "say": "So the word has two parts: re, plus the base word paint. A part on the front of a word is called a prefix."},
   {"who": "opti", "act": "type", "find": "re + paint", "text": "\n= paint again", "say": "Re means again. So repaint means paint again. If rain washes the paint off a sign, you repaint it."}]},
  {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
   "doc": "“‘What’s going on here?’ he called out cheerfully from beneath the enormous board.”\nWhat happened: the board fell on Stanley, but he was not hurt.",
   "end": "Here’s the trick. Look at what’s happening in the story, and look for a smaller word inside. Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "cheerfully", "say": "Here’s a new word: cheerfully. Let’s use two detective tools."},
   {"who": "opti", "act": "highlight", "find": "he was not hurt", "say": "Tool one: what’s happening? A big board fell on Stanley, but he was not hurt. He isn’t crying or yelling for help."},
   {"who": "opti", "act": "highlight", "find": "What’s going on here?", "say": "He just asks, what’s going on here? So he sounds calm, and maybe even happy."},
   {"who": "opti", "act": "type", "find": "he was not hurt.", "text": "\ncheer + ful + ly = in a happy, bright way", "say": "Tool two: look inside the word. I see cheer. Cheer is a happy feeling. Ful means full of. So cheerfully means in a way that’s full of cheer: happy and bright."}]},
  {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "My cat jumped on the table.",
   "end": "A noun names a person, place or thing. A verb shows what happened. Most sentences need both.", "moves": [
   {"who": "clara", "act": "none", "say": "I wrote a sentence about my cat. My cat jumped on the table."},
   {"who": "opti", "act": "highlight", "find": "cat", "say": "Cat names an animal. Table names a thing. Words that name are called nouns."},
   {"who": "opti", "act": "highlight", "find": "jumped", "say": "Jumped tells what the cat did. A word that shows what happened is called a verb."},
   {"who": "clara", "act": "replace", "find": "jumped on", "text": "slept on", "say": "What if I change jumped to slept? My cat slept on the table."},
   {"who": "opti", "act": "highlight", "find": "slept", "say": "Now the cat does something different, because you changed the verb. The nouns stayed the same."}]},
  {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "hop\nhope\ngo",
   "end": "When you sort, say each word out loud. Then look at the end. A silent e means the vowel says its name.", "moves": [
   {"who": "opti", "act": "highlight", "find": "hop", "say": "Say hop. H, o, p: consonant, vowel, consonant. The p closes the o in, like a door, so the o is short."},
   {"who": "opti", "act": "type", "find": "hop", "text": "  → CVC, short o", "say": "That’s a CVC word, with a short vowel."},
   {"who": "opti", "act": "highlight", "find": "hope", "say": "Now add a silent e: hope. The e makes no sound, but it makes the o say its name: oh."},
   {"who": "opti", "act": "type", "find": "hope", "text": "  → CVCe, long o", "say": "That’s a CVCe word, with a long vowel."},
   {"who": "opti", "act": "type", "find": "go", "text": "  → open, long o", "say": "Last, say go. Nothing comes after the o, so it’s open. An open vowel says its name too."}]}],
 "clues": {
  "politeness": {"lead": "Arthur has just shouted “Hey!” to get his parents.", "clue": [
    {"t": "careful speech", "ok": True, "why": "Yes! Politeness goes together with careful speech: choosing your words with care."},
    {"t": "Mr. and Mrs. Lambchop", "ok": False, "why": "That tells who likes it, not what it is. Look at the words right after politeness."},
    {"t": "very much", "ok": False, "why": "That tells how much they like it. Look at the words that go with politeness."}],
   "mean": [
    {"t": "Good manners: speaking and acting kindly", "ok": True, "why": "Yes! Check the card."},
    {"t": "Being loud and silly", "ok": False, "why": "Look at your clue: careful speech. Is loud and silly careful?"},
    {"t": "Being very tall", "ok": False, "why": "Look at your clue again. Careful speech is about how you talk, not how big you are."}]},
  "measurements": {"lead": "Dr. Dan has finished checking Stanley.", "clue": [
    {"t": "four feet tall", "ok": True, "why": "Yes! Four feet tall, a foot wide, half an inch thick. Those are all sizes."},
    {"t": "his nurse", "ok": False, "why": "That tells who took them, not what they are. Read the second sentence."},
    {"t": "Dr. Dan", "ok": False, "why": "That tells who asked for them. Read what the nurse found out."}],
   "mean": [
    {"t": "How tall, wide or thick something is", "ok": True, "why": "Yes! Check the card."},
    {"t": "How someone feels", "ok": False, "why": "Look at your clue: four feet tall. Is that a feeling, or a size?"},
    {"t": "A kind of medicine", "ok": False, "why": "Look at your clue again: four feet tall. Is that a medicine, or a size?"}]},
  "altered": {"lead": "Stanley is flat now, and his clothes were made for a boy who wasn’t flat.", "clue": [
    {"t": "by the tailor", "ok": True, "why": "Yes! A tailor sews clothes and makes them fit. So the clothes will be changed."},
    {"t": "Mrs. Lambchop said", "ok": False, "why": "That tells who is talking. Look for who will work on the clothes."},
    {"t": "now", "ok": False, "why": "That tells when. Look for who will work on the clothes."}],
   "mean": [
    {"t": "Changed so they fit", "ok": True, "why": "Yes! Check the card."},
    {"t": "Washed and dried", "ok": False, "why": "Washing won’t make them fit a flat boy. Look at your clue: a tailor sews."},
    {"t": "Thrown away", "ok": False, "why": "The clothes go to the tailor, so they’re kept. What does a tailor do?"}]}},
 "rules": {
  "morph": {"rule": "The prefix re means again. Put it on the front of a word to make a new word.", "ex": "paint → repaint (paint again)"},
  "vocab": {"rule": "Use two tools on a new word: what’s happening in the story, and the smaller word inside it.", "ex": "cheer + ful + ly = in a happy, bright way"},
  "gram": {"rule": "A noun names a person, place or thing. A verb shows what happened.", "ex": "My cat (noun) jumped (verb) on the table (noun)."},
  "spell": {"rule": "CVC: short vowel. CVCe: the silent e makes the vowel say its name. Open: the vowel ends the syllable and says its name.", "ex": "hop, hope, go"}},
 "demo": {"title": "Clara maps her story", "doc": "My story map\nBeginning:\nMiddle:\nEnd:", "moves": [
   {"who": "opti", "act": "none", "say": "Clara, last week you told your bird story out loud. Now let’s put it on a map. What goes in the beginning?"},
   {"who": "clara", "act": "type", "find": "Beginning:", "text": " I push open the screen door and find a tiny bird.", "say": "The beginning is where it starts. I push open the screen door, and there’s a tiny bird on the mat."},
   {"who": "opti", "act": "none", "say": "So your reader meets the problem right away: a scared little bird. What happens next?"},
   {"who": "clara", "act": "type", "find": "Middle:", "text": " I call Mom. She gets a shoebox.", "say": "In the middle, I run in and call my mom. She gets a shoebox, and we put the bird inside."},
   {"who": "clara", "act": "type", "find": "End:", "text": " We drive to the wildlife center.", "say": "And the end is when we drive the bird to the wildlife center."},
   {"who": "opti", "act": "highlight", "find": "End:", "say": "Look at Clara’s map. The beginning starts the story. The middle is where things happen. The end is how it wraps up. Each box gets just one line, so it’s quick to write."}],
  "end": "Now it’s your turn. Make your own map. Write one line for the beginning, one for the middle and one for the end.",
  "ask": {"who": "clara", "q": "Which box do you think will be the hardest to fill in?", "opts": [
   {"t": "Beginning", "reply": "Think about the very first second. Where were you standing?"},
   {"t": "Middle", "reply": "Me too! Ask yourself, what did I do next? Then what?"},
   {"t": "End", "reply": "Think about how it stopped. Where were you when it was over?"},
   {"t": "I’m not sure yet", "reply": "That’s okay. Read your work from last week. It’s all up there."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My story map", "glasses": [], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My story map", "min": 20, "items": [
   "My map has a beginning, a middle and an end.", "Each box has one line.", "My map is about my small moment."],
  "next": "Next time, you’ll put your events in order with words like first, next and then."},
 "helper": {"idle": W1["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "Characters are the people in the story. The setting is where it happens. The problem is what goes wrong.",
    "ask": [{"q": "Is Dr. Dan a character?", "a": "Yes. Anyone who is in the story is a character, even if they’re only in one part."}]},
   {"find": "Daily Oral", "say": "Look at the correct sentence. Find the comma before but. Then find the joining word in your sentence and put a comma before it.",
    "ask": [{"q": "When do I need a comma before and?", "a": "When and joins two whole sentences. For example: I ran, and my dog ran too."}]},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Say the word with re in front. Then ask: does it mean do it again?",
    "ask": [{"q": "Is re a word by itself?", "a": "No. Re is a prefix. It only means something when it’s on the front of a word."}]},
   {"find": "Vocabulary", "say": "Read the What’s happening line first. Then read the sentence. Which words help you most?"},
   {"find": "Grammar", "say": "Try putting the in front of the word. The nurse works, so nurse is a noun. Then ask: can someone do it? Pointed works, so it’s a verb."},
   {"find": "Spelling", "say": "Say the word out loud. Then look at the very end. Is there a silent e?"},
   {"find": "Mail Stanley", "say": "Read both choices out loud. Which one sounds right? You can scroll up to look at today’s rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop."},
   {"find": "Manners Watch", "say": "Think about what the Lambchops say about careful speech. Did the person speak or act politely?"},
   {"find": "Chapter Thinking", "say": "Start your answer with words from the question. For example: Mr. and Mrs. Lambchop care about…"},
   {"find": "Writer", "say": "Read your work from last week. What happened first? That goes in the beginning box.",
    "ask": [{"q": "How much do I write in each box?", "a": "Just one line. It’s a plan, so short is fine. You’ll write full sentences when you draft."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] This week, you’re a story detective. Every story has three parts to find. The characters are the people in it, like Stanley and Arthur. The setting is where it happens, like the Lambchops’ house. The problem is what goes wrong, like a board falling on Stanley. Pick one of the two lenses below. Then write the names of three characters in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, two whole sentences are joined by the word but. Stanley was as flat as a pancake. He felt fine. When but joins them, a comma goes right before but. And Stanley is a name, so it starts with a capital letter. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll learn your first prefix. A prefix is a small part on the front of a word, and it changes what the word means. Re is a prefix, and it means again. For example, re plus paint is repaint, and repaint means paint again. Watch me take one apart. Then you’ll build some.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll learn four words from Chapter 1, and you’ll use two detective tools. Tool one: what’s happening in the story? Tool two: is there a smaller word inside? For example, thankful has thank inside it, so it has something to do with saying thank you. Watch me try cheerfully.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll learn two jobs that words do. A noun names a person, place or thing, like girl, park or kite. A verb shows what happened, like ran or laughed. For example: The girl ran to the park. Girl and park are nouns. Ran is the verb. Watch Clara and me find them.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll hear the difference between short and long vowels. In can, the n closes in the a, so it’s short. Add a silent e, and you get cane. Now the a says its name. That’s because the silent e changes the vowel. Watch me try three words. Then you’ll sort some.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read all of Chapter 1 again. This time, read like a detective. Look for the characters, the setting and the problem. Read the Pause and Think question first. It’s the part where Mrs. Lambchop says she’ll take Stanley to see Dr. Dan. Stop there and say your answer out loud. Then read to the end of the chapter.",
      "Read the question first. Then read all of Chapter 1 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say the characters’ names out loud. There are more than four, so don’t forget the people Stanley meets. Then answer the two questions in full sentences. A detail from the book sounds like this: Mrs. Lambchop wrote down the measurements. Put a detail like that in each answer.",
      "Say the characters’ names out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] This week, you’ll plan your true story. A plan is like a map. It shows where your story starts, where it goes and where it ends. Every story has three parts: a beginning, a middle and an end. For example, a story about losing a tooth starts when it feels wiggly, the middle is when it falls out, and the end is when you put it under your pillow. Today you’ll make your own map, with one line in each box. Let’s see how Clara does it.",
      "Tap Opti: today’s goal and listen. Then find Plan on the path below. That’s your step today.", "Opti: today’s goal")]}
}
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-2-1-teach-" + m["id"]

def _check_clues():
    """Every clue choice must be words the student can see in that card's sentence (Bethany, Dec 17)."""
    import re, html as H
    pg = io.open(PR + 'lesson-2-1-stanley-ch1.html', encoding='utf-8').read()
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
    check_mail(D, 2, 1, sorted(glob.glob(PR + 'lesson-2-[1-4]-*.html')))
    write('lesson-2-1.json', D)
