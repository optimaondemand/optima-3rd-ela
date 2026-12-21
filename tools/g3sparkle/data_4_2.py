#!/usr/bin/env python3
"""Lesson 4.2 DATA (Refresh 1): Flat Stanley and maps. Book details checked in Planning docs/flat_stanley_text.txt
(Ch. 2 mailing, lines 125-155; Ch. 4 idea, line 272). Scripts follow the five writing rules; examples are never
answers on the page or in Mail Stanley."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W4 = day1(4)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "revise",
 "carryLids": ["3.1", "3.2", "3.3", "3.4", "4.1"],
 "connector": "Last time, you read about how real mail travels, and you added a detail to your story. Today you’ll read about maps, and you’ll add what someone said.",
 "transcripts": {"welcome": "Welcome back! Last time, you learned how a real letter gets from a mailbox to a house. Today you’ll read about maps. Here’s something to think about: the book never tells you how far Stanley went. How could a map help you find out?"},
 "glossary": W4["glossary"] + [{"w": "compass rose", "m": "the part of a map that shows north, south, east and west"},
                               {"w": "map key", "m": "the part of a map that tells what each picture or color means"},
                               {"w": "quotation marks", "m": "the marks “ ” that go around the exact words someone said"}],
 "sayWords": W4["sayWords"], "notes": W4["notes"],
 "dol": {
  "a": {"raw": "stanley lives far from california",
        "fixed": "<strong>S</strong>tanley lives far from <strong>C</strong>alifornia<strong>.</strong>",
        "why": "Stanley is a person’s name, and California is the name of a state, so both get capitals. The sentence ends with a period."},
  "b": {"raw": "thomas sent a letter to stanley",
        "fixed": "<strong>T</strong>homas sent a letter to <strong>S</strong>tanley<strong>.</strong>",
        "why": "Thomas and Stanley are names, so they get capitals. Letter could be any letter, so it stays small."}},
 "flags": {"journal-q2": {"quote": False, "count": 1}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what the ticket would have cost compared to stamps.", "journal-q3": "… and tell which kind of map you would use, and why."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Stanley says, “Oh, boy! I would love to go!” when he’s invited.", "ok": True, "why": "He answers an invitation happily. That makes the person who invited him feel good."},
   {"t": "Mrs. Lambchop asks through the mailbox, “Are you all right?”", "ok": True, "why": "She checks on her son kindly before she leaves."},
   {"t": "Stanley asks to eat his sandwich right away, before the trip even starts.", "ok": False, "why": "That’s not rude, but it isn’t patient either! His mom says, wait an hour."}]},
 "since": {"reveal": {"4.1": "About 2,500 miles! That’s how far it is all the way across the United States."}},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "Next time, you’ll read about real museums. How do you think real museums keep paintings safe?",
  "opts": ["Guards and cameras", "A flat boy in a frame", "Nothing at all"]},
 "wordgame": dict(W4["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>prerecord</b>?", "opts": ["record", "prere"], "a": 0, "why": "pre + record. Prerecord means record before.", "miss": {"1": "Prere isn’t a word. Cover the pre at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>prewarm</b> mean?", "opts": ["warm before", "not warm"], "a": 0, "why": "pre + warm. Pre means before.", "miss": {"1": "Un means not. Pre means before."}},
   {"title": "Pick the word", "q": "Which word means <b>paid before</b>?", "opts": ["repaid", "prepaid"], "a": 1, "why": "pre + paid. Pre means before.", "miss": {"0": "Repaid means paid back. Which prefix means before?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>pack</b>?", "opts": ["prepack", "package"], "a": 0, "why": "pre + pack. Prepack means pack before.", "miss": {"1": "Package has pack in it, but no prefix at the front. Which one starts with pre?"}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["clay", "clai"], "a": 0, "why": "The long a is at the very end, so it uses ay.", "miss": {"1": "Ai goes in the middle of a word. This long a is at the end."}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["nayl", "nail"], "a": 1, "why": "The long a is in the middle, so it uses ai.", "miss": {"0": "Ay goes at the end of a word. This long a is in the middle."}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["loaf", "lowf"], "a": 0, "why": "The long o is in the middle, so it uses oa.", "miss": {"1": "Ow goes at the end of a word. This long o is in the middle."}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["crow", "croa"], "a": 0, "why": "The long o is at the very end, so it uses ow.", "miss": {"1": "Oa goes in the middle of a word. This long o is at the end."}}])),
 "miss": {"match": VOCAB_MISS_W4,
  "morph": {"preview": "Cover the pre in preview. View means look. So what does preview mean?",
            "pregame": "Cover the pre in pregame. Game is left. Pre means before, so pregame is before what?",
            "precut": "Cover the pre in precut. Cut is left. Pre means before, so what does precut mean?",
            "presoak": "Cover the pre in presoak. Soak is left. Pre means before, so what does presoak mean?"},
  "spot": {"gspot1": "That word isn’t a name. Which word names one special person?",
           "gspot2": "That word isn’t a name. Which word names one special place?",
           "gspot3": "That word isn’t a name. Which word names one special place?",
           "gspot4": "That word isn’t a name. Dog could be any dog. Which word is this dog’s name?",
           "chayn": "Ay goes at the end of a word. In chain, the long a is in the middle.",
           "sprai": "Ai goes in the middle of a word. In spray, the long a is at the end.",
           "gowt": "Ow goes at the end of a word. In goat, the long o is in the middle.",
           "snoa": "Oa goes in the middle of a word. In snow, the long o is at the end."}},
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "Grandma took me to the zoo in Miami. Which word is a proper noun?", "opts": [
   {"t": "Miami", "ok": True, "why": "Yes! Miami is the name of one special city, so it has a capital."},
   {"t": "zoo", "ok": False, "why": "Zoo could be any zoo. It isn’t a name. Which word names one special place?"}]},
  {"id": "ww", "q": "Which one has the quotation marks in the right place?", "opts": [
   {"t": "“Get a box, quick!” Mom said.", "ok": True, "why": "Yes! The marks go around Mom’s exact words, and the exclamation point is inside."},
   {"t": "“Get a box, quick! Mom said.”", "ok": False, "why": "Mom said isn’t part of what Mom said. The closing mark goes right after her words."},
   {"t": "Get a box, “quick!” Mom said.", "ok": False, "why": "Mom said all four words, so the marks go around all of them, from Get to quick."}]}],
 "demo": {"title": "Clara adds what Mom said", "doc": "I ran inside to get my mom. She told me to get a box.", "moves": [
   {"who": "opti", "act": "none", "say": "Clara, who talked in this part of your story?"},
   {"who": "clara", "act": "none", "say": "My mom! She told me to get a box. But that sounds kind of boring."},
   {"who": "opti", "act": "highlight", "find": "She told me to get a box.", "say": "What were her exact words? Try to remember how she sounded."},
   {"who": "clara", "act": "replace", "find": "She told me to get a box.", "text": "“Get a box, quick!” Mom said.", "say": "She said, get a box, quick! She was in a hurry."},
   {"who": "opti", "act": "highlight", "find": "“Get a box, quick!”", "say": "Now we can hear her. Her exact words go inside quotation marks. And Mom said goes outside, because those aren’t her words."}],
  "end": "Now it’s your turn. Find a spot where someone talked. Write their exact words inside quotation marks.",
  "ask": {"who": "clara", "q": "Who talks in your story?", "opts": [
   {"t": "Someone in my family", "reply": "Great. What did they say, word for word?"},
   {"t": "A friend", "reply": "Nice. Try to remember how they sounded."},
   {"t": "Me!", "reply": "That works! Put your own words in quotation marks, then write I said."},
   {"t": "Nobody talked", "reply": "Think again. Did anyone shout, laugh or whisper? You can even use what you said to yourself."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My sentence with talking", "glasses": W4["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My sentence with talking", "min": 5, "items": [
   "I wrote someone’s exact words.", "Their words are inside quotation marks.", "I told who said it."],
  "next": "Next time, you’ll swap tired words for strong ones."},
 "helper": {"idle": W4["helper"]["idle"], "spots": [s for s in W4["helper"]["spots"] if s.get("find") in ("Mail Stanley", "My Word Study Week", "Manners Watch", "Story and Article")] + [
   {"find": "What Good Readers", "say": "A story tells you how it felt. A map shows you where it went."},
   {"find": "Daily Oral", "say": "Find the names of people and places. Each one gets a capital letter."},
   {"find": "Poetry", "say": "Read it once to know the words. Then read it again, like you’re telling a friend about a trip."},
   {"find": "Morphology", "say": "Cover the pre with your finger. Say the word that’s left. Then add before."},
   {"find": "Vocabulary", "say": "Say each word in a sentence about mail. Then match it."},
   {"find": "Grammar", "say": "Ask: is this the name of one special person, place or pet?",
    "ask": [{"q": "Is dog a proper noun?", "a": "No. Dog could be any dog. Rusty is a proper noun, because it’s one dog’s name."}]},
   {"find": "Spelling", "say": "Say the word. Is the long sound in the middle or at the end? Middle means ai or oa. End means ay or ow."},
   {"find": "Read:", "say": "Read the Pause and Think question first. Watch for the number of miles."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about what you’ve seen at a museum."},
   {"find": "Writer", "say": "Find a spot where someone talked. Write their exact words, then put quotation marks around them.",
    "ask": [{"q": "Where does the period go?", "a": "If the sentence keeps going with said, use a comma inside the closing mark. For example: “It’s raining,” Dad said."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today the true text is about maps. A story and a map can show the same trip in different ways. For example, a story about a beach trip tells you how the sand felt. A map of that trip tells you which road you took. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Look for names of people and places. Each one is a proper noun, so it starts with a capital letter. For example, Mexico gets a capital, but country doesn’t. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the prefix pre means before. For example, to precook food means to cook it before. Today you’ll match each pre word to what it means. Here’s a trick: cover the pre, say the word that’s left, then add before.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll match our four mail words to their meanings: airmail, insurance, expensive and postcard. If you get stuck, look for a smaller word inside. For example, in airmail, I see air and mail. So it’s mail that goes through the air.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Remember, a proper noun is a name, so it starts with a capital letter. Today you’ll find the name in each sentence. Here’s a trick: ask, is this the name of one special person, place or pet? For example, in, My cat Tiger naps, Tiger is the name.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. Remember, ai and oa go in the middle of a word, and ay and ow go at the end. Today you’ll pick the right spelling. For example, in braid, the long a is in the middle, so it’s a i. Say each word, find the long sound, then tap.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read a true article about maps. Read the Pause and Think question first. It’s the part about 2,500 miles. Stop there and say your answer out loud. Then read to the end, and look at the author’s short sentence below it.",
      "Read the question first. Then read the article."),
  mod("chq", "Story and Article", "Now show what you understood. First, say out loud what a compass rose and a map key help you do. Then answer the two questions in full sentences. When you give a reason, use because. For example: We took the bus because it was raining.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll add what someone said. When you write a person’s exact words, your reader can hear them. Their words go inside quotation marks. For example, instead of, Dad told us to hurry, try, “Hurry up, we’re late!” Dad said. Now it sounds like Dad is right there. Watch Clara add her mom’s words.",
      "Tap Opti: today’s goal and listen. Then find Revise on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 4, 2, sorted(glob.glob(PR + 'lesson-4-[1-4]-*.html')))
    write('lesson-4-2.json', D)
