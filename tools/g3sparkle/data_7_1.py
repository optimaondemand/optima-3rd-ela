#!/usr/bin/env python3
"""Lesson 7.1 DATA (Refresh 1, week 7 Day 1): Text Features Help Readers + plan the travel guide. The article is
written for the course (r_7_1.py). Clara's place, Lakeside Park, is the page's own example (a park near her house).
Scripts follow the five writing rules; examples are never answers on the page or in the word game. Week 7 glossary,
notes and helper live here (Days 2-4 copy them)."""
import sys, os, io, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W6 = day1(6)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "travel",
 "carryLids": [],
 "connector": "Last week you read about maps and mail, and you wrote a friendly letter. This week you’ll read about text features and places to visit, and you’ll write a travel guide.",
 "transcripts": {"welcome": "Welcome to week 7! Last week you wrote a friendly letter. This week you’ll write a travel guide, a short guide that helps people visit a place you know. Today’s article is about text features, the tools in a nonfiction book that help you find things fast. Here’s something to think about: when you open a new book, what do you look at first?"},
 "glossary": [
  {"w": "article", "m": "a short piece of writing that gives true facts about a topic"},
  {"w": "text feature", "m": "a tool in nonfiction that helps you find or understand information, like a heading or a caption"},
  {"w": "central idea", "m": "the one big point a whole article is about"},
  {"w": "suffix", "m": "a word part added to the end of a word, like ful in helpful"},
  {"w": "base word", "m": "the word you start with before you add an ending"},
  {"w": "short vowel", "m": "a vowel that says its short sound, like the a in cat"},
  {"w": "travel guide", "m": "writing that helps people visit a place: what it’s like, what to do there and helpful tips"}],
 "sayWords": ["heading", "caption", "glossary", "diagram"],
 "notes": {
  "wgrd": "Good readers use text features on purpose. Before reading, they look at the headings. During reading, they read the captions.",
  "vocab": [["heading", "a title for one part of an article"], ["caption", "a sentence under a picture that tells what you are looking at"],
            ["glossary", "a list at the back of a book that tells what important words mean"], ["diagram", "a drawing with labels that shows how something works"]],
  "wordParts": "The suffix ful means full of. joy + ful = joyful, full of joy. Ful has just one l.",
  "grammar": "In a date, a comma goes between the day and the year: June 5, 2026. In a place, a comma goes between the city and the state: Orlando, Florida.",
  "spelling": "One short vowel, then one consonant at the end? Double the consonant before ed, ing, er or est: hum, humming. Two consonants, two vowels or an x? Just add the ending."},
 "dol": {
  "a": {"raw": "we moved to denver colorado on may 2 2025",
        "fixed": "<strong>W</strong>e moved to <strong>D</strong>enver<strong>,</strong> <strong>C</strong>olorado<strong>,</strong> on <strong>M</strong>ay 2<strong>,</strong> 2025<strong>.</strong>",
        "why": "We starts the sentence. Denver, Colorado and May are names, so they get capitals. A comma goes between the city and the state, after the state in the middle of a sentence, and between the day and the year."},
  "b": {"raw": "my aunt visited miami florida",
        "fixed": "<strong>M</strong>y aunt visited <strong>M</strong>iami<strong>,</strong> <strong>F</strong>lorida<strong>.</strong>",
        "why": "My starts the sentence. Miami and Florida are names. A comma goes between the city and the state, and a period ends the sentence."}},
 "hints": {
  "fill1": {"h1": "Put ful on the end of thank. Ful has one l.", "why": "thank + ful = thankful, full of thanks."},
  "fill2": {"h1": "Put ful on the end of color. Ful has one l.", "why": "color + ful = colorful, full of color."},
  "fill3": {"h1": "Put ful on the end of play. Ful has one l.", "why": "play + ful = playful, full of play."},
  "fill4": {"h1": "Use ends with a silent e. Keep the e, and put ful on the end.", "why": "use + ful = useful, full of use. Ful starts with a consonant, so the e stays."}},
 "flags": {"journal-q2": {"quote": False, "count": 1}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell where you would find each one on a page.", "journal-q3": "… and tell which feature you use the most."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "A girl reads the caption out loud to her little brother, who can’t read yet.", "ok": True, "why": "Helping someone understand is kind."},
   {"t": "A boy puts the library book back on the shelf where he found it.", "ok": True, "why": "Taking care of shared things helps the next reader find them."},
   {"t": "A boy tears a map out of a library book to keep.", "ok": False, "why": "That book belongs to everyone. Now the next reader can’t see the map."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "Next time, you’ll read how people sent messages long ago. What was one of the fastest ways, long, long ago?",
  "opts": ["Signal fires", "Text messages", "Email"]},
 "wordgame": dict(W6["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>hopeful</b>?", "opts": ["hopef", "hope"], "a": 1, "why": "hope + ful. Hopeful means full of hope.", "miss": {"0": "Hopef isn’t a word. Cover the ful. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>tearful</b> mean?", "opts": ["full of tears", "no tears at all"], "a": 0, "why": "tear + ful. Ful means full of.", "miss": {"1": "Ful means full, not none. Look at the ending again."}},
   {"title": "Pick the word", "q": "Which word means <b>full of doubt</b>?", "opts": ["doubting", "doubtful"], "a": 1, "why": "doubt + ful. Ful means full of.", "miss": {"0": "Doubting ends with ing, which tells it’s going on. Which ending means full of?"}},
   {"title": "Find the base word", "q": "What is the base word in <b>wishful</b>?", "opts": ["wish", "wishf"], "a": 0, "why": "wish + ful. Wishful means full of wishes.", "miss": {"1": "Wishf isn’t a word. Cover the ful. What real word is left?"}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["stoping", "stopping"], "a": 1, "why": "Stop has a short o and ends with one p, so double the p: stopping.", "miss": {"0": "Stop has a short o and one last consonant. Double the p before you add ing."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["drummer", "drumer"], "a": 0, "why": "Drum has a short u and ends with one m, so double the m: drummer.", "miss": {"1": "Drum has a short u and one last consonant. Double the m before you add er."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["jumpped", "jumped"], "a": 1, "why": "Jump ends with two consonants, m and p, so just add ed: jumped.", "miss": {"0": "Jump ends with two consonants. Only one last consonant gets doubled. Just add ed."}},
   {"title": "Spell it", "q": "Which spelling is right?", "opts": ["hotter", "hoter"], "a": 0, "why": "Hot has a short o and ends with one t, so double the t: hotter.", "miss": {"1": "Hot has a short o and one last consonant. Double the t before you add er."}}])),
 "miss": {"match": VOCAB_MISS_W7A,
  "spot": {"July, 4 1776": "The comma moved to the wrong spot. It goes after the day, before the year.", "July 4 1776": "There’s no comma. A comma goes between the day and the year.",
           "Dallas Texas": "There’s no comma. A comma goes between the city and the state.", "Dallas, texas": "The comma is right, but Texas is a name. It needs a capital T.",
           "May, 1, 2027": "That has one comma too many. No comma goes after the month, only between the day and the year.", "May 1 2027": "There’s no comma. A comma goes between the day and the year.",
           "Tampa Florida,": "The comma is at the end. It goes between the city and the state.", "tampa, Florida": "The comma is right, but Tampa is a name. It needs a capital T."},
  "sort": {"skipped": "Find the base word: skip. Count the p’s in skipped.", "patted": "Find the base word: pat. Count the t’s in patted.",
           "trimmed": "Find the base word: trim. Count the m’s in trimmed.", "fattest": "Find the base word: fat. Count the t’s in fattest.",
           "melted": "Find the base word: melt. It ends with two consonants, l and t. Did a letter double?", "boxing": "Find the base word: box. An x never doubles.",
           "painted": "Find the base word: paint. It has two vowels and ends with two consonants. Did a letter double?", "spelling": "Find the base word: spell. It already ends with two l’s. Did anything get added before ing?"}},
 "guess": [
  {"id": "morph", "reveal": "#morphNotice", "q": "Look at joyful, painful and boastful. What does ful mean?", "opts": [
   {"t": "full of", "ok": True, "why": "Yes! Joyful is full of joy. Painful is full of pain. Boastful is full of boasting."},
   {"t": "not", "ok": False, "why": "Cover the ful in joyful. Joy is left. Does joyful mean not joy, or full of joy?"},
   {"t": "again", "ok": False, "why": "Re means again, and it goes at the front. Ful goes at the end. Is joyful full of joy?"}]},
  {"id": "gram", "reveal": "#gramNotice", "q": "Which date is written the right way?", "opts": [
   {"t": "March 3, 2027", "ok": True, "why": "Yes! The comma goes between the day, 3, and the year, 2027."},
   {"t": "March, 3 2027", "ok": False, "why": "The comma went after the month. It goes after the day, before the year."},
   {"t": "March 3 2027", "ok": False, "why": "Look between the 3 and the 2027. Something is missing there."}]},
  {"id": "spell", "reveal": "#spellNotice", "q": "Slip has a short i and ends with one p. How do you spell slip + ed?", "opts": [
   {"t": "slipped", "ok": True, "why": "Yes! Short vowel, one last consonant, so the p doubles: s, l, i, p, p, e, d."},
   {"t": "sliped", "ok": False, "why": "With one p, it would look like a long i, like in wiped. Double the p."},
   {"t": "slipt", "ok": False, "why": "The ending is spelled e, d, even when it sounds like t. Double the p, then add ed."}]},
  {"id": "ww", "q": "Clara’s note says: Bring bug spray. Which section does it go in?", "opts": [
   {"t": "Helpful Tips", "ok": True, "why": "Yes! Bug spray is something to bring. That’s a helpful tip."},
   {"t": "About the Place", "ok": False, "why": "About the Place tells where it is and what it’s like. Bug spray is something you bring. Which section is for advice?"},
   {"t": "Things to Do", "ok": False, "why": "Things to Do is for fun activities, like feeding ducks. Bug spray is something you bring. Which section is for advice?"}]}],
 "demos": [
  {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "helpful", "end": "Now try one with me.", "moves": [
   {"who": "opti", "act": "none", "say": "Here’s a word: helpful. Let’s look at the very end of it."},
   {"who": "opti", "act": "highlight", "find": "ful", "say": "See the f, the u and the l at the end? Cover them with your finger. Help is left, and help is a real word."},
   {"who": "opti", "act": "replace", "find": "helpful", "text": "help + ful", "say": "So the word has two parts: the base word help, plus the suffix ful."},
   {"who": "opti", "act": "type", "find": "help + ful", "text": "\n= full of help", "say": "Ful means full of. So helpful means full of help. A helpful friend is full of help. And look: the suffix ful has just one l, even though the word full has two."}]},
  {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
   "doc": "A heading is a title for one part of the text. It tells what that part is about.",
   "end": "Here’s the trick. When an article says a word is something, the words right after it often tell what it means. Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "heading", "say": "Here’s a word from today’s article: heading. Let’s see what the article tells us."},
   {"who": "opti", "act": "highlight", "find": "is a title for one part of the text", "say": "Look right after the word: is a title for one part of the text. When an article says a word is something, it’s telling you what it means."},
   {"who": "opti", "act": "highlight", "find": "It tells what that part is about.", "say": "And the next sentence tells its job. It tells what that part is about."},
   {"who": "opti", "act": "type", "find": "is about.", "text": "\nheading = a title for one part of an article", "say": "So a heading is a title for one part of an article. In a cookbook, the heading Cookies tells you every recipe under it is a cookie."}]},
  {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "orlando florida\njune 5 2026",
   "end": "A comma goes between a city and its state, and between the day and the year.", "moves": [
   {"who": "clara", "act": "none", "say": "I’m writing a postcard. I wrote where I am and the date at the top. Does it look right?"},
   {"who": "opti", "act": "replace", "find": "orlando florida", "text": "Orlando, Florida", "say": "Orlando and Florida are names, so they get capitals. And a comma goes between the city and the state."},
   {"who": "clara", "act": "replace", "find": "june 5 2026", "text": "June 5, 2026", "say": "June is a month, so it gets a capital. Then I put a comma between the day and the year."},
   {"who": "opti", "act": "highlight", "find": "5, 2026", "say": "Right. The comma keeps the two numbers apart. Without it, five and twenty twenty six would run together."}]},
  {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "hum\nred\njump",
   "end": "Look at the end of the word. One short vowel, then one consonant? Double it. Anything else? Just add the ending.", "moves": [
   {"who": "opti", "act": "replace", "find": "hum", "text": "hum → humming", "say": "Hum has one short vowel, the short u, and one last consonant, the m. So I double the m: humming."},
   {"who": "opti", "act": "replace", "find": "red", "text": "red → redder", "say": "Red has a short e and ends with one d. Double the d, then add er: redder. It works with er and est, too."},
   {"who": "opti", "act": "replace", "find": "jump", "text": "jump → jumping", "say": "Jump ends with two consonants, m and p. That’s not one consonant, so nothing doubles. I just add ing: jumping."}]}],
 "clues": {
  "caption": {"lead": "The article is telling the text features you see on a page.", "clue": [
    {"t": "a sentence under a picture", "ok": True, "why": "Yes! The article says a caption is a sentence under a picture."},
    {"t": "looking", "ok": False, "why": "Looking tells what you do. Which words tell what a caption is and where it goes?"}],
   "mean": [
    {"t": "A sentence under a picture that tells what you are looking at.", "ok": True, "why": "Yes! Check the card."},
    {"t": "A title for one part of an article.", "ok": False, "why": "That’s a heading. Your clue says the caption goes under a picture."},
    {"t": "A list of words at the back of a book.", "ok": False, "why": "That’s a glossary. Your clue says the caption goes under a picture."}]},
  "glossary": {"lead": "The article is telling the text features that help you find your way around a book.", "clue": [
    {"t": "tells what the important words mean", "ok": True, "why": "Yes! A glossary tells what words mean."},
    {"t": "at the back of a book", "ok": False, "why": "That tells where it is. Which words tell what a glossary does?"}],
   "mean": [
    {"t": "A list at the back of a book that tells what important words mean.", "ok": True, "why": "Yes! Check the card."},
    {"t": "A list of chapters and page numbers.", "ok": False, "why": "That’s a table of contents. Your clue says a glossary tells what words mean."},
    {"t": "A box of extra facts.", "ok": False, "why": "That’s a sidebar. Your clue says a glossary tells what words mean."}]},
  "diagram": {"lead": "The article is telling the text features you see on a page.", "clue": [
    {"t": "labels and arrows", "ok": True, "why": "Yes! A diagram uses labels and arrows."},
    {"t": "something", "ok": False, "why": "Something could be anything. Which words tell what a diagram uses?"}],
   "mean": [
    {"t": "A drawing with labels that shows how something works.", "ok": True, "why": "Yes! Check the card."},
    {"t": "A sentence under a picture.", "ok": False, "why": "That’s a caption. Your clue is labels and arrows."},
    {"t": "A title for one part of an article.", "ok": False, "why": "That’s a heading. Your clue is labels and arrows."}]}},
 "rules": {
  "morph": {"rule": "The suffix ful means full of.", "ex": "help → helpful, full of help"},
  "vocab": {"rule": "When an article says a word is something, the words right after it tell what it means.", "ex": "A heading is a title for one part."},
  "gram": {"rule": "A comma goes between the day and the year, and between a city and its state.", "ex": "Orlando, Florida · June 5, 2026"},
  "spell": {"rule": "One short vowel, then one consonant? Double it before the ending. Anything else? Just add it.", "ex": "humming, redder, jumping"}},
 "demo": {"title": "Clara plans her guide", "doc": "My place: my neighborhood", "moves": [
   {"who": "clara", "act": "none", "say": "I want to write a travel guide about my neighborhood!"},
   {"who": "opti", "act": "highlight", "find": "my neighborhood", "say": "A neighborhood has lots of places in it. A travel guide works best for one place you know really well."},
   {"who": "clara", "act": "replace", "find": "my neighborhood", "text": "Lakeside Park", "say": "Then I’ll pick Lakeside Park. I go there almost every weekend."},
   {"who": "clara", "act": "type", "find": "Lakeside Park", "text": "\nAbout the Place: near my house, a big lake, lots of trees", "say": "First, notes about the place: where it is and what it’s like."},
   {"who": "clara", "act": "type", "find": "lots of trees", "text": "\nThings to Do: feed the ducks, ride a paddleboat, have a picnic", "say": "Next, the fun things to do there."},
   {"who": "clara", "act": "type", "find": "have a picnic", "text": "\nHelpful Tips: go in the morning, bring bug spray", "say": "Last, tips. Things I wish someone had told me before my first visit."},
   {"who": "opti", "act": "highlight", "find": "Helpful Tips", "say": "Three sections, just like a real travel guide. About the Place, Things to Do and Helpful Tips."}],
  "end": "Now plan yours. Pick one place you know well, and write a few notes for each section.",
  "ask": {"who": "clara", "q": "What place will you write about?", "opts": [
   {"t": "A park or playground", "reply": "Great. You probably know the best spots already."},
   {"t": "A library or museum", "reply": "Nice. Think about what a first-time visitor should see."},
   {"t": "A town I visited", "reply": "Fun! Pick the parts of the town you remember best."},
   {"t": "I’m not sure yet", "reply": "Think of a place you go a lot. You’re already the expert on it."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My travel guide plan", "glasses": [], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My travel guide plan", "min": 20, "items": [
   "I picked one place I know well.", "I wrote notes for About the Place.", "I wrote notes for Things to Do and Helpful Tips."],
  "next": "Next time, you’ll write the first section: About the Place."},
 "helper": {"idle": W6["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "Look at the headings first. They tell what each part is about."},
   {"find": "Daily Oral", "say": "Look for a city and a state, and a date. Each one needs a comma."},
   {"find": "Copywork", "say": "Copy one word at a time. Look back after each word to check it."},
   {"find": "Morphology", "say": "Say the word with ful on the end. Does it mean full of?",
    "ask": [{"q": "Is it ful or full?", "a": "As a suffix, it’s ful, with one l."}]},
   {"find": "Vocabulary", "say": "Read the What’s happening line first. Then look for the clue in the sentence."},
   {"find": "Grammar", "say": "Find the day and the year, or the city and the state. The comma goes between them."},
   {"find": "Spelling", "say": "Cover the ending. Look at the base word. One short vowel and one consonant at the end? Then it doubled."},
   {"find": "Send the Letter", "say": "Read both choices out loud. You can scroll up to look at today’s rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about what people had long ago, before electricity."},
   {"find": "Manners Watch", "say": "Think about how each person treats someone else, or someone else’s things."},
   {"find": "Article Thinking", "say": "Look back at the bold words in the article. Each one is a text feature."},
   {"find": "Writer", "say": "Pick a place you’ve been many times. You know it better than a visitor does.",
    "ask": [{"q": "Do I write the whole guide today?", "a": "Not yet. Today you plan. You’ll write one section at a time this week."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] This week’s first article is about text features. Those are the tools in a nonfiction book that help you find things fast. Good readers use them on purpose. For example, in a book about animals, the heading Snakes tells you that whole part is about snakes. If you only want to read about snakes, you can skip right to it. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. This week, watch for commas in dates and places. A comma goes between the day and the year, like December 25, 2026. And a comma goes between a city and its state, like Chicago, Illinois. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll learn the suffix ful. Ful means full of. For example, a joyful puppy is full of joy. It’s so happy! And here’s a spelling tip: as a suffix, ful has just one l. Watch me take one apart. Then you’ll build some.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll learn four text feature words from today’s article. Here’s a detective tool. When an article says a word is something, the words right after it tell you what it means. For example: a fawn is a baby deer. Right after is, you find the meaning. Watch me try heading.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll put commas in dates and places. In a date, the comma goes between the day and the year, like April 2, 2027. In a place, it goes between the city and the state, like Provo, Utah. The comma keeps the two parts from running together. Watch Clara and me fix her postcard.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll learn when to double the last letter. Look at a short word. If it has one short vowel and then one consonant at the end, double that consonant before you add an ending. For example, tap becomes tapping, with two p’s. With one p, it would say taping, like tape! Watch me try three words.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read a true article called Text Features Help Readers. Read the Pause and Think question first. It’s about finding what a hard word means. Stop after the part about the table of contents and the glossary, and say your answer out loud. Then read to the end.",
      "Read the question first. Then read the article."),
  mod("chq", "Article Thinking", "Now show what you understood. First, say out loud what the whole article is about. Then answer the two questions in full sentences. To tell a difference, use but. For example: A title names the whole book, but a heading names just one part.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] This week, you’ll write a travel guide. A travel guide helps someone visit a place. It has three sections: About the Place, Things to Do and Helpful Tips. Today you’ll pick one place you know really well and plan. For example, if you pick your library, a tip might be: get there early for story time. Watch Clara plan hers.",
      "Tap Opti: today’s goal and listen. Then find Plan Your Guide on the path below. That’s your step today.", "Opti: today’s goal")]}
}
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-7-1-teach-" + m["id"]

def _check_clues():
    import re, html as H
    pg = io.open(PR + 'lesson-7-1-nonfiction-text-features.html', encoding='utf-8').read()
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
    check_mail(D, 7, 1, sorted(glob.glob(PR + 'lesson-7-[1-4]-*.html')))
    write('lesson-7-1.json', D)
