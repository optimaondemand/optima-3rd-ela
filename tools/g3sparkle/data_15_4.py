#!/usr/bin/env python3
"""Lesson 15.4 DATA (Refresh 1): The Tale of Despereaux, performance task (look back across the book; final copy of
how Despereaux changes). Book details checked in Planning docs/despereaux_ocr.txt (Ch. 1 = lines 128-222, Ch. 11 =
1072-1182, Ch. 15 = 1453-1622, Ch. 40 = 4064-4195, Ch. 42 = 4324-4463, Ch. 51 = 5209-5331). Scripts follow the five
writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W15 = day1(15)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "response",
 "carryLids": ["15.3"], "carryTitle": "Your revised explanation",
 "connector": "Last time, you performed a scene and revised your explanation. Today you look back across the whole book, and you write your final copy.",
 "transcripts": {"welcome": "Welcome back! Last time, you read a scene out loud like an actor. Today, you finish your explanation of how Despereaux changes. Here’s something to think about: if baby Despereaux from Chapter 1 could meet the Despereaux from the end, what would he notice?"},
 "glossary": W15["glossary"] + [{"w": "metaphor", "m": "calling one thing another thing; sometimes it stands for something bigger"}],
 "sayWords": ["determined", "bravery", "forgiveness", "knight"],
 "notes": dict(W15["notes"], vocab=[["determined", "not giving up, even when something is hard"], ["bravery", "doing something scary because it matters"],
                                    ["forgiveness", "choosing to stop being angry at someone who hurt you"], ["knight", "a brave fighter who protects a king, a queen or a princess"]]),
 "dol": {
  "a": {"raw": "the girl sang loud at the show",
        "fixed": "<strong>T</strong>he girl sang <strong>loudly</strong> at the show<strong>.</strong>",
        "why": "The sentence starts with a capital. The word tells how she sang, so it needs to be an adverb: loudly. The sentence ends with a period."},
  "b": {"raw": "the turtle crossed the road slow",
        "fixed": "<strong>T</strong>he turtle crossed the road <strong>slowly</strong><strong>.</strong>",
        "why": "The sentence starts with a capital. The word tells how the turtle crossed, so it needs to be an adverb: slowly. The sentence ends with a period."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Despereaux does after that moment that he couldn’t do before.", "journal-q3": "… and name one place light shows up near the end."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Gregory hides Despereaux in a napkin, so the rats can’t get him.", "ok": True, "why": "Gregory saves the little mouse, and asks only for a story."},
   {"t": "Hovis the threadmaster gives Despereaux a spool of red thread.", "ok": True, "why": "He helps Despereaux go back down to save the princess."},
   {"t": "The Mouse Council votes to say Despereaux’s visit never happened.", "ok": False, "why": "They won’t admit they were wrong, so they pretend he never came."}]},
 "wordgame": dict(W15["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>hiker</b>?", "opts": ["hike", "hik"], "a": 0, "why": "hike + er. The e at the end of hike and the e in er share: hiker, one who hikes.", "miss": {"1": "Hik isn’t a word. Add an e back on. What’s the real word?"}},
   {"title": "Pick the word", "q": "Which word means <b>more slow</b>?", "opts": ["slowly", "slower"], "a": 1, "why": "slow + er = slower, more slow. Slowly tells how.", "miss": {"0": "Slowly ends in ly. It tells how you do something. Which word means more?"}},
   {"title": "Pick the word", "q": "Which word means <b>one who drives</b>?", "opts": ["driver", "driving"], "a": 0, "why": "drive + er = driver, one who drives.", "miss": {"1": "Driving is the action. Which word has er, meaning one who?"}},
   {"title": "What does it mean?", "q": "What does <b>thicker</b> mean?", "opts": ["one who is thick", "more thick"], "a": 1, "why": "Thick is a describing word, so er means more: more thick.", "miss": {"0": "Thick describes something. After a describing word, er means more."}},
   {"title": "Where does it split?", "q": "How do you split <b>party</b> into syllables?", "opts": ["par · ty", "pa · rty"], "a": 0, "why": "Keep the a and the r together: par · ty.", "miss": {"1": "The r changes the a, so they stay together. Where does ar end?"}},
   {"title": "Hear the r", "q": "Which word has the or sound, like in corn?", "opts": ["notch", "north"], "a": 1, "why": "The r comes right after the o, so it says /or/: north.", "miss": {"0": "Notch has a short o, with no r. Listen for /or/."}},
   {"title": "Hear the r", "q": "Which word has the er sound, spelled er?", "opts": ["germ", "gem"], "a": 0, "why": "In germ, the r right after the e makes the er sound.", "miss": {"1": "Gem has a short e, with no r. Which word has er?"}},
   {"title": "Where does it split?", "q": "How do you split <b>turnip</b> into syllables?", "opts": ["tu · rnip", "tur · nip"], "a": 1, "why": "Keep the u and the r together: tur · nip.", "miss": {"0": "The r changes the u, so they stay together. Where does ur end?"}}])),
 "miss": {"match": VOCAB_MISS_W15D,
  "sort": {"artist": "Say artist slowly. The a and the r together say /ar/, like car.",
           "partner": "Say partner slowly. The first a and r say /ar/, like car.",
           "marble": "Say marble slowly. The a and the r together say /ar/, like car.",
           "forty": "Say forty slowly. The o and the r together say /or/, like corn.",
           "order": "Say order slowly. The o and the r together say /or/, like corn.",
           "normal": "Say normal slowly. The o and the r together say /or/, like corn.",
           "thirsty": "Say thirsty slowly. The i and the r say the same sound as her.",
           "turtle": "Say turtle slowly. The u and the r say the same sound as her.",
           "perfect": "Say perfect slowly. The e and the r say the same sound as her."},
  "spot": {"mspot1": "Farming is the action. Which word has er, meaning one who?",
           "mspot2": "Fastest means the most fast of all. Which word has er, meaning more?",
           "mspot3": "Swimming is the action. Which word has er, meaning one who?",
           "mspot4": "Brightly ends in ly. It tells how. Which word has er, meaning more?",
           "gspot1": "Find the action: walked. How did he walk? The word that tells how needs ly.",
           "gspot2": "Find the action: laughed. How did the rats laugh? The word that tells how needs ly.",
           "gspot3": "Look closely at each word. Happy ends in y. What happens to the y before ly?",
           "gspot4": "Find the action: cried. How did the king cry? The word that tells how needs ly."}},
 "guess": [
  {"id": "ww", "q": "Which last sentence is stronger?", "opts": [
   {"t": "So he changes a lot.", "ok": False, "why": "Changes from what, to what? A reader can’t tell."},
   {"t": "So Despereaux changes from a mouse his family gave up on to a knight the princess trusts.", "ok": True, "why": "Yes! It says who he was and who he became."}]}],
 "demo": {"title": "Clara writes her final copy", "doc": "My Story\n…\nSo Despereaux changes.", "moves": [
   {"who": "clara", "act": "none", "say": "This is my final copy. I just need a title and a strong last sentence."},
   {"who": "opti", "act": "highlight", "find": "My Story", "say": "My Story could be the name of anything. What is your explanation about?"},
   {"who": "clara", "act": "replace", "find": "My Story", "text": "The Mouse Who Became a Knight", "say": "The Mouse Who Became a Knight. That tells the whole change in one title."},
   {"who": "opti", "act": "highlight", "find": "So Despereaux changes.", "say": "Now the last sentence. Changes from what, to what? Say both."},
   {"who": "clara", "act": "replace", "find": "So Despereaux changes.", "text": "So Despereaux changes from a mouse nobody believed in to a brave knight.", "say": "So Despereaux changes from a mouse nobody believed in to a brave knight."}],
  "end": "Now it’s your turn. Add a title. Write your final copy neatly, and make your last sentence say from what, to what.",
  "ask": {"who": "clara", "q": "Who will you read your final copy to?", "opts": [
   {"t": "Someone at home", "reply": "Great. Ask them if they’ve read the book. If not, you just told them the whole story!"},
   {"t": "A friend", "reply": "Perfect. Ask them which part surprised them."},
   {"t": "My pet", "reply": "That counts! Pets are great listeners."},
   {"t": "Just myself", "reply": "That works. Read it out loud, and listen like a reader."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My final copy", "glasses": W15["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My final copy", "min": 100, "items": [
   "My title is on the first line.", "Every part names a real scene from the book.", "My last sentence says how Despereaux changes, from what to what."],
  "next": "Next week, you’ll compare Despereaux and Roscuro."},
 "helper": {"idle": W15["helper"]["idle"], "spots": [s for s in W15["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Back to the Beginning", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Think of Despereaux in Chapter 1, then at the end. What’s the biggest difference?"},
   {"find": "Poetry", "say": "Where does the song land at the end of the poem? Can a song really land there?"},
   {"find": "Morphology", "say": "Read the meaning. Does it say one who, or more? Pick the word with er."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Read each sentence out loud. Find the word that tells how. Is it written the right way?"},
   {"find": "Spelling", "say": "Say the word slowly. Listen to the first vowel and the r together."},
   {"find": "Read:", "say": "Open to the chapters in your plan. Reread each scene. Does your explanation match the book?"},
   {"find": "Chapter Thinking", "say": "Think about the moment that changed him most. What could he do after it that he couldn’t do before?"},
   {"find": "Writer", "say": "Add a title. Then write your whole explanation neatly, with every fix.",
    "ask": [{"q": "How do I pick a title?", "a": "Think about the whole change in a few words. For example, The Shy Kitten Who Learned to Roar."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] You know this whole book now. Today, look across it, from the first page to the last. For example, if you looked at your baby pictures and then a picture of you today, you’d see how much you changed. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Find the word that tells how. Does it need l, y? For example: The wind blew softly. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Read each meaning, and pick the word that matches. If it says one who, look for e, r after an action. If it says more, look for e, r after a describing word. For example: one who skates is a skater.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four words about how a character changes. Match each word to its meaning. Then you’ll use two of them in sentences about Despereaux. Here’s a tip: say your sentence out loud first, then write it. For example, if the word is loyal: My dog is loyal. He waits for me every day.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Each sentence has one adverb mistake. Find the action, then ask how it happened. If the word that tells how is missing its l, y, or is spelled wrong, tap it. For example: She smiled warm. Warm should be warmly.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll sort long words by their r sound. Say the first syllable. Is it ar, like car? Or, like corn? Or the er sound, like her? For example, garlic starts with gar, so it goes with car.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll look back across the whole book. Open your book to the chapters in your plan, and reread each scene. Read the Pause and Think question first. Stop after your middle scene, and say your answer out loud.",
      "Read the question first. Then reread the three scenes in your plan."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what Despereaux’s family thinks of him in Chapter 1. Then answer the two questions in full sentences. When something stands for a bigger idea, tell what it stands for and why. For example: In my favorite movie, the lighthouse stands for home, because it always shows the way back.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today, you write your final copy. First, add a title that tells the change. Then write your whole explanation neatly, with all your fixes. Your last sentence should say from what, to what. For example: Sam changed from a kid who hated reading to a kid who reads every night. Watch Clara finish hers.",
      "Tap Opti: today’s goal and listen. Then find Final Copy on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 15, 4, sorted(glob.glob(PR + 'lesson-15-[1-4]-*.html')))
    write('lesson-15-4.json', D)
