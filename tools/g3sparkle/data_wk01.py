#!/usr/bin/env python3
"""Week 1 DATA (Flat Stanley, Semester Refresh 1 pilot). Writes data/lesson-1-1.json.
Every book detail is checked against Planning docs/flat_stanley_text.txt and stops at the
Day 1 reading ("As a pancake," Ch. 1). Opti scripts are written to be read in the browser
voice until Bethany approves the wording; then they are recorded once."""
import io, json, os
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

WRITE_FOLD = [":scope > .callout:not(.g3-journal):not(.g3-sayit)"]
GRAM_FOLD = [":scope > .callout:not(:has(+ .spotter-game)):not(:has(+ .fillin-game)):not(:has(+ .sort-game)):not(:has(+ .dol-check-btn)):not(.g3-journal)"]

D = {
 "connector": "Here’s a question before we open the book: what if you woke up one morning and something very strange had happened to you? Today you’ll meet a boy named Stanley who has the strangest morning of his life. Look for clues before you read, and then find out what happened.",
 "writingFocus": "seed ideas",
 "refresh": 1,
 "plate": {"src": "art/stanley/stanley-office-board.jpg", "alt": "A painting of a wooden board with letters, a newspaper, a photo and a stamped envelope tucked behind ribbons",
           "credit": "Office Board · John F. Peto, 1885 · The Metropolitan Museum of Art · Public domain",
           "look": "A painting of a real board for notes, made more than 140 years ago. Letters, a newspaper, a photo and an envelope with a stamp are tucked behind ribbons. The Lambchops’ bulletin board held pictures, messages and maps, a lot like this one.",
           "lookBtn": "Tap to learn about this bulletin board painting"},
 "dol": {
  "a": {"raw": "stanley said to his mother mrs lambchop i feel fine",
        "fixed": "<strong>S</strong>tanley said to his mother, <strong>M</strong>rs<strong>.</strong> <strong>L</strong>ambchop, <strong>“I</strong> feel fine<strong>.”</strong>",
        "why": "Stanley and Lambchop are names, so they get capitals. Mrs. needs a period. The words Stanley says go inside quotation marks, and the period goes inside the closing mark."},
  "b": {"raw": "arthur said to his father mr lambchop look at stanley",
        "fixed": "<strong>A</strong>rthur said to his father, <strong>M</strong>r<strong>.</strong> <strong>L</strong>ambchop, <strong>“L</strong>ook at Stanley<strong>.”</strong>",
        "why": "Arthur and Lambchop are names, so they get capitals. Mr. needs a period. The words Arthur says go inside quotation marks, and the period goes inside the closing mark."}
 },
 "hints": {
  "fill1": {"h1": "Take off the ending. What word is left?", "why": "jump + ing: the base word means something all by itself."},
  "fill2": {"h1": "Cover the beginning part with your finger. What is left?", "why": "re + do: re means again, so redo means do again."},
  "fill3": {"h1": "Cover the part at the front. Read the word that is left.", "why": "un + happy: un means not, so unhappy means not happy."},
  "fill4": {"h1": "You saw this word in the Hunt box. Take off the ending.", "why": "play + ing: the base word is the word you started with."}
 },
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Stanley says from under the board.", "journal-q3": "… and say which reaction you liked best, and why."},
 "glossary": [
  {"w": "preview", "m": "to look over a book before you read it, to find clues"},
  {"w": "base word", "m": "a word that means something all by itself, like play in replay"},
  {"w": "closed syllable", "m": "a word part that ends with a consonant, so the vowel says its short sound, like cat"},
  {"w": "personal narrative", "m": "a true story from your own life"},
  {"w": "small moment", "m": "one short time in your life: one day, one place, one feeling"},
  {"w": "subject", "m": "who or what a sentence is about"}
 ],
 "sayWords": ["bulletin", "examined", "enormous", "marvel"],
 "notes": {
  "wgrd": "Good readers preview a book before they read it. They look at the cover, the chapter titles and the pictures for clues.",
  "vocab": [["bulletin", "a board where you pin up messages and pictures"], ["examined", "looked at very carefully, especially by a doctor"],
            ["enormous", "very, very big"], ["marvel", "to be amazed or surprised by something"]],
  "wordParts": "A base word means something all by itself. Parts can be added to the front or the end: play, playing, replay.",
  "grammar": "A complete sentence has two parts: who or what (the subject) and what happened. “Stanley felt fine.” is complete.",
  "spelling": "A closed syllable ends with a consonant, so the vowel says its short sound: flat, jump, desk."
 },
 "wordgame": {
  "type": "mail", "title": "Mail Stanley", "sub": "Stanley gets a letter! Every right answer adds a stamp to the envelope.",
  "todo": "Read the question. Tap the answer you think is right. A right answer adds a stamp to Stanley’s envelope.",
  "win": "Today’s 8 stamps are on. Come back next lesson to add more.",
  "winWeek": "The envelope is full of stamps. Stanley’s letter is on its way!",
  "items": [
   {"title": "Find the base word", "q": "What is the base word in <b>helping</b>?", "opts": ["help", "ing"], "a": 0,
    "why": "help + ing. Help means something all by itself.", "miss": {"1": "ing is an ending. It does not mean anything by itself. Try again."}},
   {"title": "Find the base word", "q": "What is the base word in <b>unlock</b>?", "opts": ["un", "lock"], "a": 1,
    "why": "un + lock. Lock is the base word.", "miss": {"0": "un is a part added to the front. Which part is a whole word?"}},
   {"title": "Find the base word", "q": "What is the base word in <b>rested</b>?", "opts": ["rest", "rested"], "a": 0,
    "why": "rest + ed. Take off the ending and rest is left.", "miss": {"1": "That is the whole word. Take off the ending. What is left?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>kind</b>?", "opts": ["unkind", "king"], "a": 0,
    "why": "un + kind. Kind is hiding inside.", "miss": {"1": "King starts with the same letters, but it is a different word. Look for kind with a part added."}},
   {"title": "Closed or not?", "q": "Which word has a short vowel closed in by a consonant?", "opts": ["bed", "be"], "a": 0,
    "why": "In bed, the d closes in the e, so it says its short sound.", "miss": {"1": "In be, nothing comes after the e, so it says its name. Try the other one."}},
   {"title": "Closed or not?", "q": "Which word is a closed syllable?", "opts": ["home", "sock"], "a": 1,
    "why": "Sock ends with a consonant sound, and the o is short.", "miss": {"0": "Home has a silent e, so the o says its name. Try again."}},
   {"title": "Closed or not?", "q": "Which word does <b>not</b> have a closed syllable?", "opts": ["rope", "rock"], "a": 0,
    "why": "Rope has a silent e, so the o says its name. It is not closed.", "miss": {"1": "Rock ends with a consonant and has a short o. It is closed. Try the other one."}},
   {"title": "Put it together", "q": "In <b>fishing</b>, what is the base word, and is it closed?", "opts": ["fish, and it is closed", "fishi, and it is not closed"], "a": 0,
    "why": "fish + ing. Fish ends with a consonant, so the i is short.", "miss": {"1": "Fishi is not a word. Take off the ending first."}}
  ]
 },
 "seed": {
  "rows": 6, "min": 4,
  "sort": [
   {"t": "Summer vacation", "big": True, "why": "Too big. Summer has a hundred moments inside it."},
   {"t": "The morning I found a baby bird on the porch", "big": False, "why": "Just right. One morning, one place, one big feeling."},
   {"t": "My whole school year", "big": True, "why": "Too big. A school year is lots of days."},
   {"t": "When my dog chewed my shoe", "big": False, "why": "Just right. It happened once, and Clara remembers it."}
  ]
 },
 "virtue": {
  "name": "good manners", "title": "Manners Watch: Did they use good manners?",
  "items": [
   {"t": "Arthur runs in shouting “Hey! Come and look! Hey!”", "ok": False, "why": "Mr. Lambchop says hay is for horses. The Lambchops like careful, polite words."},
   {"t": "Arthur says “Excuse me” before he tells his parents to look.", "ok": True, "why": "He fixes his words and says them politely."},
   {"t": "Mr. and Mrs. Lambchop hurry to lift the heavy board off Stanley.", "ok": True, "why": "Helping someone right away is kind and good manners."}
  ]
 },
 "transcripts": {
  "welcome": "Hi, I’m Opti, and I love a good story. This year we’ll walk through four books together, one week at a time. Our first book is Flat Stanley. Here’s something to wonder about: what would you do if something very strange happened to you one morning? Let’s find out what happens to Stanley."
 },
 "teach": {"dropTurnNotes": True, "mods": [
  {"id": "wgrd", "find": "What Good Readers", "fold": [":scope > p:not(.g3-do)", ":scope > .key-concept", ":scope > .socratic-box"],
   "todo": "Listen to Opti. Then tap the lens you will use today.",
   "script": "[warmly] Before you read a book, peek inside it. The cover and the chapter titles are full of clues. For example, this cover shows a boy who’s as flat as a piece of paper. So you can guess that something strange happens to him. Below, you’ll see two lenses. A lens is a question to read with. Pick one. Then write your guess about the book in your journal."},
  {"id": "dol", "find": "Daily Oral", "fold": [],
   "todo": "Tap the yellow parts. Then pick Sentence A or B and type it the right way.",
   "script": "Let’s fix a sentence. First, look at the correct one. Mrs. Lambchop is talking, so her exact words go inside quotation marks. Mrs. is a short way to write a title, so it ends with a period. And a name, like Opti, starts with a capital letter. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way."},
  {"id": "morph", "find": "Morphology", "fold": [":scope > .callout:not(:has(+ .fillin-game))"],
   "todo": "Tap See what was hiding. Type the base word in each box. Then answer the question in the box.",
   "script": "[curious] Some words have a smaller word hiding inside. Look at the word replay. Cover the front part, and what's left? Play! Play means something all by itself. That's a base word. Tap See what was hiding. Then find the base word in each word, and type it in the box."},
  {"id": "vocab", "find": "Vocabulary", "fold": [":scope > .g3-model-h", ":scope > .decode-steps"],
   "todo": "Read each sentence and guess the meaning. Tap the card to check. Then play the matching game.",
   "script": "Here's a word detective trick. When a word is new, read the whole sentence around it. Enormous. The board was so enormous it covered Stanley's whole bed. So enormous must mean very, very big. Now guess each word from its sentence, and tap the card to check."},
  {"id": "gram", "find": "Grammar", "fold": GRAM_FOLD,
   "todo": "Tap Now check your thinking. Then sort the eight word groups.",
   "script": "A sentence needs two parts. Who or what, and what happened. Stanley felt fine. Who? Stanley. What happened? He felt fine. That's complete. But, the enormous bulletin board. What about it? We're left waiting! Sort each word group: a whole sentence, or not a sentence yet."},
  {"id": "spell", "find": "Spelling", "fold": [], "foldText": ["^\\s*👂", "The Rule:"],
   "todo": "Say each word out loud. Then sort the words: closed or not closed.",
   "script": "Say this word with me. Flat. Hear the short a? The t comes right after it and closes it in, like a door. That's a closed syllable. Now say name. The a says its own name, because of the silent e. Say each word out loud, then tap it, and tap closed or not closed."},
  {"id": "read", "find": "^\\s*\\S*\\s*Read:", "fold": [],
   "todo": "Read the question first. Then read the start of Chapter 1 in your book.",
   "script": "Time to open Flat Stanley. Read the Pause and Think question first, so you know where to stop. Then read the start of Chapter 1. Something has fallen on Stanley's bed during the night. Read to find out what, and what happened to Stanley. Stop when his family lifts it off."},
  {"id": "chq", "find": "Chapter Thinking", "fold": [],
   "todo": "Say the family's names out loud. Then answer the two questions in full sentences.",
   "script": "Now show what you understood. A good answer is a full sentence with a detail from the book. A detail is something the book tells you, like a name, a place or what someone did. So don’t just write, he got flat. Tell how it happened. First, say the names of the Lambchop family out loud. Then answer the two questions. If you want a harder question, pick Scholar."},
  {"id": "write", "find": "Writer.s Workshop", "fold": [],
   "label": "Opti: today’s goal",
   "todo": "Tap Opti: today’s goal and listen. Then find Seed Ideas on the path below. That’s your step today.",
   "script": "[warmly] Today you start something big: your very own true story! A true story about you is called a personal narrative. Over five weeks, you’ll plan it, write it, fix it up, and turn it into a book. Every story starts with an idea, so today you’ll list small moments and pick one. A small moment is one time, one place, one feeling. For example, your whole summer is too big. The time you got lost in a store is just right. Let’s see how Clara did it."}
 ]}
}

# ── v3 (Dec 16 2026): Pin It Up, a tap prediction, My Word Study Week, Opti the helper ──
# Every event and the prediction stop at the Day 1 reading ("As a pancake", Ch. 1), checked in flat_stanley_text.txt.
for k, it in enumerate(D["wordgame"]["items"]):
    it["s"] = "morph" if k < 4 else "spell"
D["pinup"] = {
 "title": "Pin It Up", "sub": "Put what happened in Chapter 1 on the Lambchops’ bulletin board, in order.",
 "todo": "Tap the event that happened first. Then tap the next one. Pin all five on the board in order.",
 "events": [
  "Breakfast is ready, and Mrs. Lambchop says she will wake the boys.",
  "Arthur calls from the bedroom, “Hey! Come and look!”",
  "Mr. Lambchop reminds Arthur to speak politely.",
  "Arthur points to the bulletin board lying across Stanley’s bed.",
  "Mr. and Mrs. Lambchop lift the board and see that Stanley is flat."
 ],
 "hints": [
  "Start at the very beginning of the chapter. What was ready?",
  "Who was the first one to call out from the bedroom?",
  "What did Mr. Lambchop say about the word Hey?",
  "Arthur says “Excuse me” and then shows them something. What?",
  "What did the family see when they lifted the board?"
 ],
 "done": "All five are pinned up in order. That’s the start of Chapter 1!"
}
D["predict"] = {
 "title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
 "q": "Stanley is flat! What do you think the Lambchops will do next?",
 "opts": ["Take Stanley to see a doctor", "Hang the bulletin board back up", "Send Stanley back to bed"]
}
D["wsprog"] = 1
D["helper"] = {"idle": "Scroll to any activity, then tap me. I’ll give you a hint about that part.", "spots": [
 {"find": "What Good Readers", "say": "Look at the cover picture of your book. What is strange about the boy? That’s a clue about the whole story.",
  "ask": [{"q": "What’s a lens?", "a": "A lens is one thing to look for while you read. Pick the one you want to try today."}]},
 {"find": "Daily Oral", "say": "Look at the correct sentence first. Then find the same spots in your sentence: names, Mrs., and the words someone says.",
  "ask": [{"q": "Where do quotation marks go?", "a": "Around the exact words a person says, like a little hug around them."}]},
 {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
 {"find": "Morphology", "say": "Cover the ending or the beginning with your finger. What word is left? That’s the base word.",
  "ask": [{"q": "Is an ending like -ing a base word?", "a": "No. An ending can’t stand alone. A base word means something all by itself."}]},
 {"find": "Vocabulary", "say": "Read the whole sentence the word sits in. What is happening around it? That’s your clue."},
 {"find": "Grammar", "say": "Ask two questions about each word group: Who or what? What happened? If it answers both, it’s a sentence."},
 {"find": "Spelling", "say": "Say the word slowly. Does the vowel say its name, or a short, quick sound? Is there a consonant right after it?"},
 {"find": "Mail Stanley", "say": "Read both choices out loud. Which one sounds right? You can scroll up to look at today’s rules again."},
 {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
 {"find": "Read:", "say": "Read the Pause and Think question first. Then read until the family lifts the board off Stanley’s bed."},
 {"find": "Manners Watch", "say": "Think about what the Lambchops say about polite words. Did the person speak or act politely?"},
 {"find": "Pin It Up", "say": "Start at the very beginning of the chapter. What was happening before anyone came into the bedroom?"},
 {"find": "What will happen next", "say": "There’s no wrong guess. Think about what a family would do if this happened to their child."},
 {"find": "Chapter Thinking", "say": "Look back at the pages you read. Put one detail from the book in each answer."},
 {"find": "Writer", "say": "Think small: one day, one place, one feeling. A time you laughed, got hurt or got a surprise all work."}
]}

# ── Writer's Workshop, rebuilt to the approved arc map routine (Dec 16 2026) ──
D["demo"] = {
 "title": "Clara shares her list", "who": "Clara is a 3rd grader writing her first true story", "face": "clara", "voice": "opti",

 "doc": "My small moments\n1. Summer vacation",
 "moves": [
  {"who": "opti", "act": "none", "say": "Clara, you made a list of ideas. Can you tell us about it?"},
  {"who": "clara", "act": "highlight", "find": "Summer vacation", "say": "Okay! So first I wrote summer vacation."},
  {"who": "clara", "act": "cross", "find": "Summer vacation", "say": "But then I thought, that’s like a hundred days. Which part? So I crossed it out."},
  {"who": "opti", "act": "none", "say": "Good thinking. A whole summer is too big for one story, so crossing it out was smart. What did you write next?"},
  {"who": "clara", "act": "type", "text": "\n2. My birthday\n3. When my dog chewed my shoe\n4. The morning I found a baby bird on our porch", "say": "My birthday. When my dog chewed my shoe. And the morning I found a baby bird on our porch."},
  {"who": "opti", "act": "none", "say": "Which one did you pick?"},
  {"who": "clara", "act": "type", "find": "4. ", "text": "⭐ ", "say": "This one! I still remember my heart jumping. That’s why I starred it."}
 ],
 "end": "Did you hear that? Clara picked the moment with the biggest feeling. A big feeling helps you remember the details. Now it’s your turn. List four small moments. Then star the one you remember best.", "endWho": "opti",
 "ask": {"who": "clara", "q": "What’s a moment you remember like that? It can be really small.",
  "opts": [
   {"t": "A time I was surprised", "reply": "Ooh, surprises make great stories! Put it on your list."},
   {"t": "A time I was scared", "reply": "Me too. Scary moments are easy to remember. Put it on your list."},
   {"t": "A time I was proud", "reply": "That’s the best feeling! Put it on your list."},
   {"t": "I’m not sure yet", "reply": "That’s okay. I wasn’t sure at first either. Start with anything, and you can cross it out later."}
  ]}
}
D["seed"]["claraList"] = ["~Summer vacation", "My birthday", "When my dog chewed my shoe", "*The morning I found a baby bird on our porch"]
D["seed"]["pageTitle"] = "My small moments (seed list)"
D["seed"]["next"] = "Next time, you’ll tell your small moment out loud, like a storyteller."
D["seed"]["doneLine"] = "Your seed idea is picked."
for sp in D["helper"]["spots"]:
    if sp["find"] == "Writer":
        sp["say"] = "Do the steps in order. Stuck on your list? Think of a time you were surprised, scared or proud. That’s a small moment."
        sp["ask"] = [{"q": "What’s a small moment?", "a": "One time, in one place, with one feeling. Not a whole trip or a whole year."},
                     {"q": "Can I talk instead of type?", "a": "On the list, type a few words for each idea. It doesn’t need to be a full sentence."}]

# Every wrong tap says why (Bethany, Dec 17 2026)
from dbase import VOCAB_MISS_W1
D["miss"] = {"match": VOCAB_MISS_W1, "sort": {
 "Stanley was flat.": "It has who (Stanley) and what happened (was flat). It’s a whole sentence.",
 "The board fell.": "It has what (the board) and what happened (fell). It’s a whole sentence, even though it’s short.",
 "Arthur laughed.": "It has who (Arthur) and what happened (laughed). It’s a whole sentence.",
 "Mrs. Lambchop waited.": "It has who (Mrs. Lambchop) and what happened (waited). It’s a whole sentence.",
 "Under the door.": "It tells where, but not who or what happened. It’s not a sentence yet.",
 "A boy as flat as paper.": "It tells who, but not what happened. It’s not a sentence yet.",
 "Rolled up his sleeves.": "It tells what happened, but not who did it. It’s not a sentence yet.",
 "Because of the board.": "Because of the board… what? It leaves you waiting. It’s not a sentence yet.",
 "flat": "Say it: flat. The t comes right after the a and closes it in, so the a is short. It’s closed.",
 "jump": "Say it: jump. The m and p close in the u, so the u is short. It’s closed.",
 "stamp": "Say it: stamp. The m and p close in the a, so the a is short. It’s closed.",
 "desk": "Say it: desk. The s and k close in the e, so the e is short. It’s closed.",
 "name": "Name ends with a silent e, so the a says its name. It’s not closed.",
 "kite": "Kite ends with a silent e, so the i says its name. It’s not closed.",
 "hope": "Hope ends with a silent e, so the o says its name. It’s not closed.",
 "cute": "Cute ends with a silent e, so the u says its name. It’s not closed."}}

# ── Word Study routine (Bethany, Dec 17 2026): goal → watch → try together → your turn → keep the rule ──
GOALS = {
 "morph": "Here’s your goal. You’ll learn what a base word is. A base word is a small word that makes sense all by itself. For example, fair is hiding inside unfair. Take off the un, and fair is still a word. So fair is the base word. Watch me find one. Then you’ll hunt for some.",
 "vocab": "Here’s your goal. You’ll learn a word detective trick. When you don’t know a word, look at the words around it. For example: The soup was scalding, so I waited for it to cool. Waited for it to cool tells me scalding means very, very hot. Watch me try it with enormous. Then you’ll be the detective.",
 "gram":  "Here’s your goal. You’ll learn what makes a whole sentence. Every sentence needs two parts: who or what, and what happened. For example: The dog barked. The dog is who. Barked is what happened. Watch Clara fix a sentence that’s missing a part. Then you’ll sort some.",
 "spell": "Here’s your goal. You’ll learn about closed syllables. The trick is to listen to the vowel. In cat, the a is short and quick, because the t comes right after it and closes it in. Watch me try two more words. Then you’ll sort some.",
}
for m in D["teach"]["mods"]:
    if m.get("id") in GOALS:
        m["script"] = GOALS[m["id"]]
        m["label"] = "Opti: today’s goal"
        m["todo"] = "Tap Opti: today’s goal and listen."
O = "opti"; C = "clara"
D["demos"] = [
 {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
  "doc": "unpacking", "end": "Now try one with me.", "moves": [
  {"who": O, "act": "none", "say": "Here’s a long word: unpacking. Let’s look for a smaller word hiding inside it."},
  {"who": O, "act": "highlight", "find": "pack", "say": "There it is: pack. Pack means something all by itself, like when you pack a bag."},
  {"who": O, "act": "replace", "find": "unpacking", "text": "un + pack + ing", "say": "Now let’s pull the word apart. Un goes on the front. Ing goes on the end. Both of them hook on to pack."},
  {"who": O, "act": "highlight", "find": "pack", "say": "Here’s how I check. Take off un, and take off ing. Pack is still there, and it’s still a real word. That’s how I know pack is the base word."}]},
 {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
  "doc": "“Across it lay the enormous bulletin board…”\nWhat happened: the board fell on Stanley and flattened him.",
  "end": "Here’s the trick. Look at the words around a new word, and think about what’s happening in the story. Now you hunt for clues.", "moves": [
  {"who": O, "act": "highlight", "find": "enormous", "say": "Here’s a new word: enormous. Let’s be word detectives and look for clues."},
  {"who": O, "act": "none", "say": "This sentence says the enormous bulletin board lay across Stanley’s bed. That doesn’t tell me much about enormous. So I think about what happened next in the story."},
  {"who": O, "act": "highlight", "find": "flattened him", "say": "The board fell on Stanley in the night and flattened him. That’s a clue!"},
  {"who": O, "act": "type", "find": "flattened him.", "text": "\nSo enormous = very, very big", "say": "A board that can flatten a whole boy must be really big. So I guess enormous means very, very big."}]},
 {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.",
  "doc": "My little brother.", "end": "A whole sentence tells who or what, and what happened. If one part is missing, you’re left waiting.", "moves": [
  {"who": C, "act": "none", "say": "I started a sentence about my little brother."},
  {"who": O, "act": "highlight", "find": "My little brother.", "say": "My little brother… what? What did he do? I’m left waiting."},
  {"who": C, "act": "replace", "find": "brother.", "text": "brother lost his tooth.", "say": "Oh! It doesn’t say what happened. Let me add that."},
  {"who": O, "act": "highlight", "find": "lost his tooth", "say": "Now it has both parts. Who? My little brother. What happened? He lost his tooth."}]},
 {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
  "doc": "pond\nrobe", "end": "When you sort, say each word out loud. If the vowel is short and a consonant closes it in, it’s closed.", "moves": [
  {"who": O, "act": "highlight", "find": "pond", "say": "Say this word with me: pond. Hear the o? It’s short and quick, like the o in hot."},
  {"who": O, "act": "type", "find": "pond", "text": "  → closed", "say": "Look what comes right after the o: the letter n. N is a consonant. It closes the o in, like a door, so the o stays short. That’s a closed syllable."},
  {"who": O, "act": "highlight", "find": "robe", "say": "Now say robe. This o says its own name: oh. That’s because of the silent e at the end. The silent e makes the o say its name."},
  {"who": O, "act": "type", "find": "robe", "text": "  → not closed", "say": "So robe is not a closed syllable, and pond is."}]},
]
D["guess"] = [
 {"id": "morph", "reveal": "#morphNotice", "q": "Which small word is hiding in play, playing and replay?", "opts": [
  {"t": "play", "ok": True, "why": "Yes! Play is in all three. It means something all by itself, so it’s the base word."},
  {"t": "ing", "ok": False, "why": "Ing is only an ending. It can’t stand alone as a word."},
  {"t": "re", "ok": False, "why": "Re is only a beginning. It can’t stand alone as a word."}]},
 {"id": "gram", "reveal": "#gramNotice", "q": "Which one is a whole sentence?", "opts": [
  {"t": "Stanley felt fine.", "ok": True, "why": "Yes! It tells who (Stanley) and what happened (felt fine)."},
  {"t": "The enormous bulletin board.", "ok": False, "why": "It tells what, but not what happened. We’re left waiting."}]},
 {"id": "spell", "reveal": "#spellNotice", "q": "Say web. What does the e sound like?", "opts": [
  {"t": "A short, quick sound, like in pet", "ok": True, "why": "Yes! The b closes the e in, so it’s short. Web is a closed syllable."},
  {"t": "It says its own name, like in me", "ok": False, "why": "Say it slowly: w-e-b. The e is quick, not long."}]},
]
D["clues"] = {
 "bulletin": {"lead": "Arthur points to Stanley’s bed.", "clue": [
   {"t": "board", "ok": True, "why": "Yes! Bulletin comes right before board. A bulletin board is a kind of board."},
   {"t": "Mr. Lambchop", "ok": False, "why": "That tells who gave it to the boys, not what it is."},
   {"t": "the boys", "ok": False, "why": "That tells who it was for, not what it is."}],
  "mean": [
   {"t": "A board where you pin up notes and pictures", "ok": True, "why": "Yes! Check the card."},
   {"t": "A kind of bed", "ok": False, "why": "The board fell on the bed, but it isn’t a bed. Look at your clue: board."},
   {"t": "A big box", "ok": False, "why": "Look at your clue again. It’s a kind of board."}]},
 "examined": {"lead": "Mrs. Lambchop takes Stanley to see Dr. Dan.", "clue": [
   {"t": "Dr. Dan", "ok": True, "why": "Yes! Dr. Dan is a doctor. Think about what a doctor does to a patient."},
   {"t": "Stanley", "ok": False, "why": "Stanley is the one being checked. Who is doing the checking?"}],
  "mean": [
   {"t": "Looked at very carefully", "ok": True, "why": "Yes! Doctors look you over very carefully. Check the card."},
   {"t": "Laughed at", "ok": False, "why": "Would a doctor laugh at a patient? Think about what doctors do."},
   {"t": "Sent a letter to", "ok": False, "why": "Look at your clue again. What does a doctor do with a patient?"}]},
 "enormous": {"lead": "Arthur points to Stanley’s bed.", "clue": [
   {"t": "Across it lay", "ok": True, "why": "Yes! “It” is Stanley’s bed. The board lay across the whole bed. Think about how big that is."},
   {"t": "bulletin board", "ok": False, "why": "That tells what kind of board it is, not how big it is."}],
  "mean": [
   {"t": "Very, very big", "ok": True, "why": "Yes! Big enough to cover a bed. Check the card."},
   {"t": "Very old", "ok": False, "why": "Look at your clue. It lay across the whole bed. Is that about age, or size?"},
   {"t": "Very loud", "ok": False, "why": "Look at your clue. It lay across the whole bed. Is that about sound, or size?"}]},
 "marvel": {"lead": "Dr. Dan has just finished checking flat Stanley.", "clue": [
   {"t": "how little we really know", "ok": True, "why": "Yes! The doctor knows a lot, but he can’t explain a flat boy. He’s surprised."},
   {"t": "years of training", "ok": False, "why": "That tells about the doctors. Read the end of the sentence. What can they only do?"}],
  "mean": [
   {"t": "To be amazed or surprised", "ok": True, "why": "Yes! Dr. Dan is amazed by a flat boy. Check the card."},
   {"t": "To be angry", "ok": False, "why": "Look at your clue. Is the doctor upset, or surprised?"},
   {"t": "To fall asleep", "ok": False, "why": "Look at your clue again. How does the doctor feel about what he doesn’t know?"}]},
}
# Every clue choice must be words the student can see in that card's sentence, and anything a clue depends on
# (who "it" or "he" is) must be in the sentence or the card's "What's happening" line (Bethany, Dec 17 2026).
def _check_clues():
    import re, html as H
    pg = io.open(os.path.expanduser('~/g3w01/pristine/lesson-1-1-launch-intro.html'), encoding='utf-8').read()
    for m in re.finditer(r'<div class="decode-sentence"[^>]*>(.*?)</div>', pg, re.S):
        w = re.search(r'<strong>(.*?)</strong>', m.group(1))
        if not w or w.group(1).lower() not in D["clues"]: continue
        txt = H.unescape(re.sub(r'<[^>]+>', '', m.group(1)))
        for o in D["clues"][w.group(1).lower()]["clue"]:
            assert o["t"] in txt, 'clue choice "%s" is not in the %s sentence: %s' % (o["t"], w.group(1), txt)
_check_clues()

D["rules"] = {
 "morph": {"rule": "A base word means something all by itself. You can add parts to the front or the end.", "ex": "pack → unpack, packing"},
 "vocab": {"rule": "When a word is new, look for clues in the sentence and in what is happening in the story.", "ex": "The board flattened Stanley, so enormous means very, very big."},
 "gram":  {"rule": "A whole sentence tells who or what, and what happened.", "ex": "Stanley (who) felt fine (what happened)."},
 "spell": {"rule": "A closed syllable ends with a consonant, so the vowel makes its short sound.", "ex": "pond, web, cat"},
}

# Word Study films (same as Q3/Q4, skill 8h): each film is built from that day's teach clip once it's recorded.
# Until the .mp4 exists, the layer keeps Opti's button, so nothing is missing on the page.
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-1-1-teach-" + m["id"]

if __name__ == '__main__':
    p = os.path.join(REPO, 'data', 'lesson-1-1.json')
    io.open(p, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, indent=1))
    clips = {'welcome': D['transcripts']['welcome']}
    clips.update({m['id']: m['script'] for m in D['teach']['mods']})
    used = sum(len(t) for t in clips.values())
    for k, t in clips.items(): print('%-10s %5d' % (k, len(t)))
    print('this page: %d credits' % used)
    print('wrote', p)
