#!/usr/bin/env python3
"""Lesson 4.4 DATA (Refresh 1): Flat Stanley and the real world, the whole week. Book details checked in
Planning docs/flat_stanley_text.txt (Mrs. Lambchop, line 405). Scripts follow the five writing rules; examples are never
answers on the page or in Mail Stanley."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W4 = day1(4)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
NOT_PREFIX = {
 "pretty": "Cover the pre in pretty. Is tty a word? No, so pre is just letters here.",
 "press": "Cover the pre in press. Is ss a word? No, so pre is just letters here.",
 "prize": "Cover the pr in prize. There isn’t even a whole pre at the front! Which word has pre plus a real word?",
 "pretzel": "Cover the pre in pretzel. Is tzel a word? No, so pre is just letters here.",
 "prey": "Cover the pre in prey. Only y is left, and that isn’t a word. So pre is just letters here.",
 "precious": "Cover the pre in precious. Is cious a word? No, so pre is just letters here.",
 "prefer": "Cover the pre in prefer. Is fer a word? No, so pre is just letters here.",
 "present": "Cover the pre in present. Sent is a word, but a present isn’t something sent before. Here pre is just part of the word."}
SPELL_OK = {
 "bait": "Bait is spelled right: ai in the middle. Look for a vowel team in the wrong spot.",
 "tray": "Tray is spelled right: ay at the end. Look for a vowel team in the wrong spot.",
 "groan": "Groan is spelled right: oa in the middle. Look for a vowel team in the wrong spot.",
 "paid": "Paid is spelled right: ai in the middle. Look for a vowel team in the wrong spot.",
 "main": "Main is spelled right: ai in the middle. Look for a vowel team in the wrong spot.",
 "grow": "Grow is spelled right: ow at the end. Look for a vowel team in the wrong spot.",
 "foam": "Foam is spelled right: oa in the middle. Look for a vowel team in the wrong spot.",
 "sway": "Sway is spelled right: ay at the end. Look for a vowel team in the wrong spot."}
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "revise",
 "carryLids": ["3.1", "3.2", "3.3", "3.4", "4.1", "4.2", "4.3"],
 "connector": "This week you read true articles about mail, maps and museums, and you made your story better three ways. Today you’ll put it all together.",
 "transcripts": {"welcome": "Welcome back! This is the last day of week 4. You read three true articles, and you made your story better three ways: a detail, some talking and strong words. Today you’ll read your whole story out loud. Here’s something to think about: how is your story different from the first draft?"},
 "glossary": W4["glossary"], "sayWords": W4["sayWords"], "notes": W4["notes"],
 "dol": {
  "a": {"raw": "flat stanley was written by jeff brown",
        "fixed": "<strong><em>F</em></strong><em>lat <strong>S</strong>tanley</em> was written by <strong>J</strong>eff <strong>B</strong>rown<strong>.</strong>",
        "why": "Flat Stanley is the title of a book, so its words get capitals. Jeff Brown is a person’s name, so both words get capitals."},
  "b": {"raw": "arthur found a pump on monday",
        "fixed": "<strong>A</strong>rthur found a pump on <strong>M</strong>onday<strong>.</strong>",
        "why": "Arthur is a name, and Monday is the name of a day, so both get capitals. Pump isn’t a name, so it stays small."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and tell which one taught you more, and why.", "journal-q3": "… and tell about a time you used this lesson."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Mrs. Lambchop tells Stanley it’s wrong to dislike people for their shapes.", "ok": True, "why": "She teaches her son to be kind to everyone."},
   {"t": "Some kids make fun of Stanley for being flat.", "ok": False, "why": "Teasing someone for how they look is unkind."},
   {"t": "A museum visitor follows the Please don’t touch sign.", "ok": True, "why": "Following the rules keeps the art safe for everyone."}]},
 "wordgame": dict(W4["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>preseason</b>?", "opts": ["season", "pres"], "a": 0, "why": "pre + season. The preseason is the time before the season starts.", "miss": {"1": "Pres isn’t a word. Cover the pre at the front. What’s left?"}},
   {"title": "Real prefix?", "q": "In which word does <b>pre</b> mean before?", "opts": ["prewash", "prince"], "a": 0, "why": "Cover the pre in prewash. Wash is left, so prewash means wash before.", "miss": {"1": "Prince doesn’t even start with pre. Cover pre in prewash. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>prejudge</b> mean?", "opts": ["judge before you know", "judge again"], "a": 0, "why": "pre + judge. Pre means before.", "miss": {"1": "Re means again. Pre means before."}},
   {"title": "Pick the word", "q": "Which word means <b>before the dawn</b>?", "opts": ["redawn", "predawn"], "a": 1, "why": "pre + dawn. Pre means before.", "miss": {"0": "Re means again. Which prefix means before?"}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["faith", "fayth"], "a": 0, "why": "The long a is in the middle, so it uses ai.", "miss": {"1": "Ay goes at the end of a word. This long a is in the middle."}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["delai", "delay"], "a": 1, "why": "The long a is at the very end, so it uses ay.", "miss": {"0": "Ai goes in the middle of a word. This long a is at the end."}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["toad", "towd"], "a": 0, "why": "The long o is in the middle, so it uses oa.", "miss": {"1": "Ow goes at the end of a word. This long o is in the middle."}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["yelloa", "yellow"], "a": 1, "why": "The long o is at the very end, so it uses ow.", "miss": {"0": "Oa goes in the middle of a word. This long o is at the end."}}])),
 "miss": {"match": VOCAB_MISS_W4,
  "spot": dict(NOT_PREFIX, **SPELL_OK, **{
   "gspot1": "That word isn’t a name. Which word names one special state?",
   "gspot2": "That word isn’t a name. Which word names one special state?",
   "gspot3": "That word isn’t a name. Brother could be anyone’s brother. Which word is his name?",
   "gspot4": "That word isn’t a name. Which word names one special city?"})},
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "We read charlotte’s web in class. Which word needs a capital because it’s part of a name?", "opts": [
   {"t": "charlotte’s", "ok": True, "why": "Yes! Charlotte’s Web is the title of a book. Titles are names, so they get capitals."},
   {"t": "class", "ok": False, "why": "Class could be any class. It isn’t a name. Which word is part of a book’s title?"}]},
  {"id": "ww", "q": "Read each one out loud. Which one sounds wrong?", "opts": [
   {"t": "I ran inside to my mom.", "ok": True, "why": "Yes! Something’s missing. To get my mom? To find my mom? Your ears caught it."},
   {"t": "I ran inside to get my mom.", "ok": False, "why": "Read it out loud. Get my mom sounds right. Which one is missing a word?"},
   {"t": "“Get a box, quick!” Mom said.", "ok": False, "why": "Read it out loud. That one sounds just right. Which one is missing a word?"}]}],
 "demo": {"title": "Clara reads hers out loud", "doc": "I pushed open the screen door and almost stepped on something. A tiny brown bird sat on our welcome mat. I bent down to look closer. I saw that one wing was sticking out funny. I ran inside to my mom.", "moves": [
   {"who": "opti", "act": "none", "say": "Clara, read your story out loud. Not in your head, out loud. Your ears will catch things your eyes miss."},
   {"who": "clara", "act": "highlight", "find": "I pushed open the screen door and almost stepped on something.", "say": "I pushed open the screen door and almost stepped on something. A tiny brown bird sat on our welcome mat."},
   {"who": "clara", "act": "highlight", "find": "I ran inside to my mom.", "say": "I ran inside to my mom. Wait. That sounds wrong!"},
   {"who": "opti", "act": "none", "say": "What did you hear?"},
   {"who": "clara", "act": "replace", "find": "to my mom.", "text": "to get my mom.", "say": "A word is missing. I ran inside to get my mom. My eyes skipped right over it, but my ears heard it."},
   {"who": "opti", "act": "highlight", "find": "to get my mom.", "say": "That’s why writers read out loud. When you hear a bump, stop and fix it."}],
  "end": "Now it’s your turn. Type your whole story with this week’s changes. Read it out loud, and fix what sounds wrong.",
  "ask": {"who": "clara", "q": "How will you hear your story?", "opts": [
   {"t": "Read it out loud myself", "reply": "Great. Go slowly, and point to each word."},
   {"t": "Tap Hear your writing", "reply": "Nice. Listen for any spot that sounds bumpy."},
   {"t": "Read it to someone", "reply": "Ooh, a real audience! Watch their face for the good parts."},
   {"t": "I’m not sure yet", "reply": "Start by reading the first sentence out loud. Then keep going."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My revised story", "glasses": W4["studio"]["glasses"], "stronger": True,
            "compareNb": ["3.1", "3.2", "3.3", "3.4"]},
 "wwcheck": {"box": "journal-writing", "title": "My revised story", "min": 60, "items": [
   "My story has a beginning, a middle, a heart and an ending.", "I read it out loud and fixed what sounded wrong.", "I looked at Before and after to see what I changed."],
  "next": "Next week, you’ll fix capitals and end marks, and then you’ll publish your story."},
 "helper": {"idle": W4["helper"]["idle"], "spots": [s for s in W4["helper"]["spots"] if s.get("find") in ("Mail Stanley", "My Word Study Week", "Manners Watch")] + [
   {"find": "What Good Readers", "say": "Fiction is made up. Informational text gives true facts. Think about one of each."},
   {"find": "Daily Oral", "say": "Book titles and people’s names both get capital letters."},
   {"find": "Poetry", "say": "Read it once to know the words. Then read it again, slowly, on the last line."},
   {"find": "Morphology", "say": "Cover the pre. Is a real word left? If yes, pre means before.",
    "ask": [{"q": "Why isn’t pretty a pre word?", "a": "Cover the pre. Tty isn’t a word. So pre is just the first three letters of pretty."}]},
   {"find": "Vocabulary", "say": "Say each word in a sentence about mail. Then match it."},
   {"find": "Grammar", "say": "Look for the name of a person or place that starts with a small letter."},
   {"find": "Spelling", "say": "Say each word. Middle long sound: ai or oa. End long sound: ay or ow. Which one breaks the rule?"},
   {"find": "Read:", "say": "Read the Pause and Think question first. Think about the story and the articles."},
   {"find": "Story and Articles", "say": "Pick the article you remember best. Then tell one same and one different."},
   {"find": "Writer", "say": "Read your story out loud, slowly. When you hear a bump, stop and fix it.",
    "ask": [{"q": "What is Before and after?", "a": "It shows your draft from last week next to your story now. Green words are new."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] This week you read fiction and true texts. Fiction is made up, like Flat Stanley. Informational text gives true facts, like the article about museums. For example, a story about a dragon can make you feel brave, and an article about lizards can teach you how they eat. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, Stanley and Arthur are names, so they get capitals. City could be any city, so it stays small. Remember, the title of a book is a name too. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the prefix pre means before. But some words start with p r e, and it isn’t a prefix at all. Here’s the test: cover the pre. If a real word is left, pre means before. For example, cover the pre in precook, and cook is left. Today, tap the real pre word in each row.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll match our four mail words one more time. Then pick one word and show what you know. Tell what it means in your own words, and use it in a sentence. For example: My cousin sent me a postcard from the mountains.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Remember, every name gets a capital: people, places, days and book titles. Today, one name in each sentence starts with a small letter. Find it. For example, in, We went to denver, Denver is the name of a city, so it needs a capital.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. Remember, ai and oa go in the middle of a word, and ay and ow go at the end. Today, one word in each row breaks the rule. For example, if you saw s o a k spelled s o w k, the ow is in the middle, so it’s wrong. Find the misspelled word.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read about fiction and informational text. Read the Pause and Think question first. Stop after the part about informational text, and say your answer out loud. Then read to the end, and think about the whole week.",
      "Read the question first. Then read the article."),
  mod("chq", "Story and Articles", "Now show what you understood. First, say out loud what Mrs. Lambchop says about people who look different. Then answer the two questions in full sentences. Tell one same and one different. For example: My bike and my scooter both have wheels, but only my bike has pedals.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] This week, you added a detail, some talking and strong words. Today you’ll put it all together and read your whole story out loud. Your ears catch mistakes your eyes miss. For example, if you hear, I went the store, you notice the missing word to. Then tap Before and after to see how much your story grew. Watch Clara read hers.",
      "Tap Opti: today’s goal and listen. Then find Revise on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 4, 4, sorted(glob.glob(PR + 'lesson-4-[1-4]-*.html')))
    write('lesson-4-4.json', D)
