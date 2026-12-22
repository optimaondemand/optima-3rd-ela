#!/usr/bin/env python3
"""Lesson 5.1 DATA (Refresh 1, week 5 Day 1): whole-book summary. Book details checked in
Planning docs/flat_stanley_text.txt (whole book). Scripts follow the five writing rules; examples are never answers on
the page or in Mail Stanley. Week 5 glossary, notes and helper live here (Days 2-4 copy them)."""
import sys, os, io, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W4 = day1(4)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
GLASSES = ["capital", "endmark", "i", "andthen", "repeat"]   # arc map, week 5: all week 1-5 rules (there's no past-tense rule in the glasses yet)
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "publish",
 "carryLids": ["4.4"],
 "connector": "Last week you read true articles and revised your story. This week you’ll look back at all of Flat Stanley, and you’ll edit and publish your true story.",
 "transcripts": {"welcome": "Welcome to week 5, the last week of Flat Stanley! This week you’ll publish your true story, so other people can read it. Today you’ll look back at the whole book. Here’s something to think about: if you could only tell a friend three things about Flat Stanley, what would they be?"},
 "glossary": [
  {"w": "summary", "m": "a short retelling of only the most important events, in order"},
  {"w": "suffix", "m": "a word part added to the end of a word, like ed in jumped"},
  {"w": "past tense", "m": "a way of writing a verb that tells it already happened, like walked"},
  {"w": "edit", "m": "to fix capitals, end marks and spelling so your writing is ready to share"},
  {"w": "publish", "m": "to share your finished writing with readers"},
  {"w": "final copy", "m": "the clean, finished version of your writing"}],
 "sayWords": ["marvel", "measurements", "jealous", "expensive"],
 "notes": {
  "wgrd": "Good readers summarize when they finish a story. A summary tells only the most important events, in order.",
  "vocab": [["marvel", "to be amazed or surprised by something"], ["measurements", "how tall, wide or thick something is"],
            ["jealous", "wanting what someone else has"], ["expensive", "costing a lot of money"]],
  "wordParts": "The ending ed means it already happened: jump + ed = jumped.",
  "grammar": "A past-tense verb tells about something that already happened. Most end with ed: I jump (now), I jumped (yesterday).",
  "spelling": "The ending ed has three sounds: t (jumped), d (called), or an extra beat, ed, after a t or d (want-ed)."},
 "dol": {
  "a": {"raw": "arthur blew up stanley with a pump",
        "fixed": "<strong>A</strong>rthur blew up <strong>S</strong>tanley with a pump<strong>.</strong>",
        "why": "Arthur starts the sentence and is a name, so it gets a capital. Stanley is a name too. Pump isn’t a name, so it stays small."},
  "b": {"raw": "mrs lambchop made hot chocolate for everyone",
        "fixed": "<strong>M</strong>rs<strong>.</strong> <strong>L</strong>ambchop made hot chocolate for everyone<strong>.</strong>",
        "why": "Mrs. Lambchop is a name, so both parts get capitals, and Mrs. needs a period. The sentence ends with a period too."}},
 "hints": {
  "fill1": {"h1": "Put ed on the end of walk. Say the new word out loud.", "why": "walk + ed = walked. It already happened."},
  "fill2": {"h1": "Put ed on the end of call. Say the new word out loud.", "why": "call + ed = called. It already happened."},
  "fill3": {"h1": "Put ed on the end of help. Say the new word out loud.", "why": "help + ed = helped. It already happened."},
  "fill4": {"h1": "Put ed on the end of look. Say the new word out loud.", "why": "look + ed = looked. It already happened."}},
 "flags": {"journal-q2": {"quote": False, "count": 3}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and tell which event you think matters most, and why.", "journal-q3": "… and tell a small detail from another chapter you could leave out too."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Mrs. Lambchop says, “Shame on them,” when kids make fun of Stanley.", "ok": True, "why": "She stands up for her son, and she teaches that teasing is wrong."},
   {"t": "Stanley says, “Thank you, Arthur. Thank you very much.”", "ok": True, "why": "He thanks his brother, and he means it."},
   {"t": "Arthur says, “Phooey!” when his dad brags about Stanley.", "ok": False, "why": "That was rude. His dad made him apologize."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "Next time, you’ll fix the verbs in Clara’s story. Which one tells about something that already happened?",
  "opts": ["I run inside.", "I ran inside.", "I am running inside."]},
 "wordgame": dict(W4["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>yelled</b>?", "opts": ["yell", "yelle"], "a": 0, "why": "yell + ed. The base word is yell.", "miss": {"1": "Yelle isn’t a word. Cover the ed at the end. What’s left?"}},
   {"title": "When did it happen?", "q": "<b>Hugged</b> tells you the hug…", "opts": ["already happened", "will happen tomorrow"], "a": 0, "why": "The ed ending means it already happened.", "miss": {"1": "Look at the end of hugged. What does ed tell you?"}},
   {"title": "Pick the word", "q": "Which word means it already happened?", "opts": ["rests", "rested"], "a": 1, "why": "rest + ed. The ed tells you it already happened.", "miss": {"0": "Rests is happening now. Which word ends with ed?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>climb</b>?", "opts": ["climbed", "clam"], "a": 0, "why": "climb + ed = climbed.", "miss": {"1": "Clam has some of the same letters, but climb isn’t hiding inside it."}},
   {"title": "Listen to ed", "q": "Say <b>hopped</b> slowly. Which one sounds like it?", "opts": ["hopt", "hopd"], "a": 0, "why": "Hopped sounds like hopt. The ed says t.", "miss": {"1": "Say it slowly and listen to the very last sound. Is it t or d?"}},
   {"title": "Listen to ed", "q": "Say <b>rained</b> slowly. Which one sounds like it?", "opts": ["raind", "raint"], "a": 0, "why": "Rained sounds like raind. The ed says d.", "miss": {"1": "Say it slowly and listen to the very last sound. Is it d or t?"}},
   {"title": "Extra beat", "q": "Which word ends with a whole extra beat?", "opts": ["planted", "planned"], "a": 0, "why": "Plant-ed. After a t, ed adds a whole extra beat.", "miss": {"1": "Clap the beats: planned. One clap! Now try planted: plant-ed."}},
   {"title": "Listen to ed", "q": "Say <b>kissed</b> slowly. Which one sounds like it?", "opts": ["kissd", "kisst"], "a": 1, "why": "Kissed sounds like kisst. The ed says t.", "miss": {"0": "Say it slowly and listen to the very last sound. Is it t or d?"}}])),
 "miss": {"match": VOCAB_MISS_W5,
  "sort": {"kicked": "Kicked ends with ed. Ed tells you it already happened.", "painted": "Painted ends with ed. Ed tells you it already happened.",
           "opened": "Opened ends with ed. Ed tells you it already happened.", "cleaned": "Cleaned ends with ed. Ed tells you it already happened.",
           "kicks": "Kicks ends with s, not ed. It’s happening now.", "paints": "Paints ends with s, not ed. It’s happening now.",
           "opens": "Opens ends with s, not ed. It’s happening now.", "cleans": "Cleans ends with s, not ed. It’s happening now.",
           "walked": "Say walked. Listen to the very end: walkt. It sounds like t.", "jumped": "Say jumped. Listen to the very end: jumpt. It sounds like t.",
           "helped": "Say helped. Listen to the very end: helpt. It sounds like t.",
           "called": "Say called. Listen to the very end: calld. It sounds like d.", "mailed": "Say mailed. Listen to the very end: maild. It sounds like d.",
           "played": "Say played. Listen to the very end: playd. It sounds like d.",
           "wanted": "Say wanted. Clap it: want-ed. Two beats, so ed is an extra beat.", "landed": "Say landed. Clap it: land-ed. Two beats, so ed is an extra beat."}},
 "guess": [
  {"id": "morph", "reveal": "#morphNotice", "q": "Look at rained, boiled and smiled. What does ed at the end tell you?", "opts": [
   {"t": "It already happened.", "ok": True, "why": "Yes! Rained means the rain already came. Boiled means the water is done boiling."},
   {"t": "It’s happening right now.", "ok": False, "why": "Rains or is raining is happening now. What does the ed in rained tell you?"},
   {"t": "It will happen tomorrow.", "ok": False, "why": "Tomorrow would be will rain. What does ed tell you about when?"}]},
  {"id": "gram", "reveal": "#gramNotice", "q": "Last week we bake cookies. Which word should change?", "opts": [
   {"t": "bake", "ok": True, "why": "Yes! It happened last week, so bake becomes baked."},
   {"t": "cookies", "ok": False, "why": "Cookies is a thing. It doesn’t change with time. Which word tells what we did?"},
   {"t": "we", "ok": False, "why": "We tells who. It stays the same. Which word tells what we did?"}]},
  {"id": "spell", "reveal": "#spellNotice", "q": "Say needed. Clap the beats. What does the ed do?", "opts": [
   {"t": "It adds a whole extra beat: need-ed.", "ok": True, "why": "Yes! Need ends with d, so ed adds an extra beat."},
   {"t": "It sounds like t: needt.", "ok": False, "why": "Say needt. That isn’t right. Clap it: need-ed. How many beats?"}]},
  {"id": "ww", "q": "Which line has every capital and end mark right?", "opts": [
   {"t": "On Saturday, I found a bird on our porch.", "ok": True, "why": "Yes! On starts the sentence, Saturday is a day’s name, I is a capital, and it ends with a period."},
   {"t": "on Saturday, I found a bird on our porch.", "ok": False, "why": "Look at the very first word. A sentence always starts with a capital."},
   {"t": "On Saturday, i found a bird on our porch.", "ok": False, "why": "Look at the word I. When you write about yourself, I is always a capital."}]}],
 "demos": [
  {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "cooked", "end": "Now try one with me.", "moves": [
   {"who": "opti", "act": "none", "say": "Here’s a word: cooked. This time, look at the very end."},
   {"who": "opti", "act": "highlight", "find": "ed", "say": "See the e and the d at the end? Cover them with your finger. Cook is left, and cook is a real word."},
   {"who": "opti", "act": "replace", "find": "cooked", "text": "cook + ed", "say": "So the word has two parts: the base word cook, plus the ending ed. An ending like that is called a suffix."},
   {"who": "opti", "act": "type", "find": "cook + ed", "text": "\n= it already happened", "say": "Ed tells you it already happened. I cook means now. I cooked means it’s done. Dinner is on the table."}]},
  {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
   "doc": "“…can only marvel at how little we really know.”\nWhat’s happening: Dr. Dan has just checked flat Stanley.",
   "end": "Here’s the trick. When you meet an old word, think back to where it happened in the story. Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "marvel", "say": "Here’s a word from week 1: marvel. Do you remember it?"},
   {"who": "opti", "act": "highlight", "find": "Dr. Dan has just checked flat Stanley", "say": "I think back to the story. Dr. Dan has never seen a flat boy before. Not in all his years of being a doctor."},
   {"who": "opti", "act": "none", "say": "So how does he feel? He can’t believe it. He’s amazed."},
   {"who": "opti", "act": "type", "find": "flat Stanley.", "text": "\nmarvel = to be amazed or surprised by something", "say": "So marvel means to be amazed by something."}]},
  {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "Yesterday I walk my dog to the park. He chase a squirrel.",
   "end": "A past-tense verb tells about something that already happened. Most of them end with ed.", "moves": [
   {"who": "clara", "act": "none", "say": "I wrote about my dog. But something sounds funny."},
   {"who": "opti", "act": "highlight", "find": "Yesterday", "say": "Look at the first word: yesterday. That means it already happened. So the verbs have to tell about the past."},
   {"who": "opti", "act": "replace", "find": "I walk", "text": "I walked", "say": "Walk becomes walked. The ed tells you it already happened."},
   {"who": "clara", "act": "replace", "find": "He chase", "text": "He chased", "say": "And chase becomes chased! Chase already ends with e, so I just add a d."},
   {"who": "opti", "act": "highlight", "find": "chased", "say": "Now the whole story happened yesterday. Your verbs match the time."}]},
  {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "fixed\nfilled\nmelted",
   "end": "When you sort, say each word out loud, and listen to the very end. Your ears decide, not your eyes.", "moves": [
   {"who": "opti", "act": "highlight", "find": "fixed", "say": "Say fixed. Listen to the end: fixt. The ed sounds like t."},
   {"who": "opti", "act": "highlight", "find": "filled", "say": "Say filled. Listen to the end: filld. This time the ed sounds like d."},
   {"who": "opti", "act": "highlight", "find": "melted", "say": "Say melted. Clap it: melt-ed. Two beats! Melt ends with t, so ed adds a whole extra beat."},
   {"who": "opti", "act": "none", "say": "All three end with the same two letters, e and d. But they make three different sounds."}]}],
 "clues": {
  "measurements": {"lead": "Stanley is at Dr. Dan’s office, and he’s just been checked.", "clue": [
    {"t": "wrote them down", "ok": True, "why": "Yes! You write down numbers, like how tall and wide Stanley is."},
    {"t": "nurse", "ok": False, "why": "That tells who took them. What did Mrs. Lambchop do with them?"},
    {"t": "Stanley’s", "ok": False, "why": "That tells whose they are. What did Mrs. Lambchop do with them?"}],
   "mean": [
    {"t": "How tall, wide or thick something is", "ok": True, "why": "Yes! Check the card."},
    {"t": "Pills from the doctor", "ok": False, "why": "Look at your clue: she wrote them down. Do you write down pills?"},
    {"t": "Kind words", "ok": False, "why": "The nurse took them, and Mrs. Lambchop wrote them down. They’re numbers about Stanley."}]},
  "jealous": {"lead": "This is a sentence about a sister’s new bike.", "clue": [
    {"t": "I wanted one too", "ok": True, "why": "Yes! Wanting what someone else has is what jealous means."},
    {"t": "a new bike", "ok": False, "why": "That tells what the sister got. How did the writer feel about it?"},
    {"t": "my sister", "ok": False, "why": "That tells who got the bike. How did the writer feel about it?"}],
   "mean": [
    {"t": "Wanting what someone else has", "ok": True, "why": "Yes! Check the card."},
    {"t": "Happy for someone", "ok": False, "why": "Look at your clue: I wanted one too. Is that happy for her, or wishing for it?"},
    {"t": "Very tired", "ok": False, "why": "Look at your clue: I wanted one too. Is that about being tired?"}]},
  "expensive": {"lead": "Mr. Lambchop is thinking about how to get Stanley to California.", "clue": [
    {"t": "ticket", "ok": True, "why": "Yes! You buy a ticket with money, so expensive is about money."},
    {"t": "California", "ok": False, "why": "That tells where he’s going. Which word is something you pay for?"},
    {"t": "he said", "ok": False, "why": "That tells who’s talking. Which word is something you pay for?"}],
   "mean": [
    {"t": "Costing a lot of money", "ok": True, "why": "Yes! Check the card."},
    {"t": "Very fast", "ok": False, "why": "Look at your clue: ticket. What do you do with a ticket?"},
    {"t": "Far away", "ok": False, "why": "California is far away, but the word describes the ticket. What’s a ticket like?"}]}},
 "rules": {
  "morph": {"rule": "The ending ed means it already happened.", "ex": "cook → cooked"},
  "vocab": {"rule": "When you meet an old word, think back to where it happened in the story.", "ex": "marvel → Dr. Dan is amazed"},
  "gram": {"rule": "A past-tense verb tells about something that already happened. Most end with ed.", "ex": "Yesterday I walked my dog."},
  "spell": {"rule": "Ed sounds like t, like d, or adds an extra beat after a t or d.", "ex": "fixed, filled, melted"}},
 "demo": {"title": "Clara edits her story", "doc": "i ran inside to get Mom. we put the bird in an old shoebox", "moves": [
   {"who": "clara", "act": "none", "say": "My story is revised! Now it has to be ready for other people to read."},
   {"who": "opti", "act": "glasses", "find": "i ran", "q": "Is I a capital?", "say": "Let’s put on my glasses. Look at the very first word. When you write about yourself, I is always a capital."},
   {"who": "clara", "act": "replace", "find": "i ran", "text": "I ran", "say": "Oops. I ran inside."},
   {"who": "opti", "act": "highlight", "find": "Mom", "say": "You gave Mom a capital. That’s right, because here Mom is like her name. If you wrote my mom, it would stay small."},
   {"who": "clara", "act": "replace", "find": "we put", "text": "We put", "say": "We starts a new sentence, so it gets a capital."},
   {"who": "clara", "act": "type", "find": "old shoebox", "text": ".", "say": "And my last sentence needs an end mark. A period!"},
   {"who": "opti", "act": "highlight", "find": "We put", "say": "That’s editing: small fixes, no new ideas. Every sentence starts with a capital and ends with an end mark."}],
  "end": "Now it’s your turn. Type your story, and check every sentence: a capital at the start, capitals on names and on I, and an end mark.",
  "ask": {"who": "clara", "q": "Which fix do you think you’ll find most?", "opts": [
   {"t": "Capitals at the start", "reply": "Look at the first letter after every period."},
   {"t": "The word I", "reply": "Good one. Search for every I in your story."},
   {"t": "End marks", "reply": "Read each sentence out loud. Where your voice stops, put an end mark."},
   {"t": "Names", "reply": "Look for people, pets, places and days. Each one gets a capital."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My edited story", "glasses": GLASSES, "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My edited story", "min": 50, "items": [
   "Every sentence starts with a capital letter.", "Every name, and the word I, has a capital.", "Every sentence ends with an end mark."],
  "next": "Next time, you’ll check your verbs, so your whole story stays in the past."},
 "helper": {"idle": W4["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "Ask: if I left this out, would the story still make sense? If yes, it’s a small detail."},
   {"find": "Daily Oral", "say": "Look for names and the first word. Each one gets a capital."},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Put ed on the end. Say the new word. Did it already happen?",
    "ask": [{"q": "Is ed a word by itself?", "a": "No. Ed is a suffix. It only means something on the end of a word."}]},
   {"find": "Vocabulary", "say": "Read the What’s happening line. Then look for the clue in the sentence."},
   {"find": "Grammar", "say": "Ask: did this already happen? If yes, the verb usually ends with ed."},
   {"find": "Spelling", "say": "Say the word out loud. Listen to the very end. Clap it if you need to."},
   {"find": "Mail Stanley", "say": "Read both choices out loud. You can scroll up to look at today’s rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Look Back", "say": "Flip back through your book. You don’t need to read every page again."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Which one sounds like yesterday?"},
   {"find": "Manners Watch", "say": "Think about how each person treats someone else."},
   {"find": "Book Thinking", "say": "Start with who it’s about. Then tell the problem, the big events and the ending."},
   {"find": "Writer", "say": "Read one sentence at a time. Check the first letter, every name, every I and the end mark.",
    "ask": [{"q": "Do I change my words?", "a": "No. Editing is small fixes, like capitals and periods. Your words stay the same."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] You finished Flat Stanley, so now you can summarize it. A summary tells only the biggest events, in order. For example, a summary of your birthday might be: we had a party, I opened presents and we ate cake. You wouldn’t say what color the napkins were. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, Stanley is a name, and Chief of Police is the title of one special person, so they get capitals. For example, Doctor Lee gets capitals, but a doctor doesn’t. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll learn an ending: ed. An ending like this is called a suffix. Ed tells you something already happened. For example, I bake is now, and I baked is yesterday. Watch me take one apart. Then you’ll build some.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four old friends: one word from each week. When you see an old word, think back to where it was in the story. For example, the bulletin board was enormous. I remember it squashed Stanley flat, so enormous means very, very big. Watch me try marvel.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll learn about past-tense verbs. A past-tense verb tells about something that already happened. For example, I color is now, and I colored is done. Most past-tense verbs end with ed. Watch Clara and me fix her verbs.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll hear the three sounds of ed. It’s always spelled e d, but your ears hear three things. For example, in boxed, it sounds like t. In buzzed, it sounds like d. In added, it’s a whole extra beat. Watch me listen.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*(Read|Look Back)", "There’s no new chapter today. You’ll look back at the whole book. Read the Pause and Think question first. Flip to Chapter 3, where Stanley is the kite, and say your answer out loud. Then flip through the rest of the book, and find the biggest events.",
      "Read the question first. Then flip back through your book."),
  mod("chq", "Book Thinking", "Now show what you understood. First, say the three most important events out loud. Then answer the two questions in full sentences. A summary goes in order, with words like first, then and in the end. For example: First, the egg cracked. Then the chick came out. In the end, it ran to its mom.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] This week, you’ll publish your true story. Before other people read it, you edit it. Editing means small fixes, so it’s easy to read. Today you’ll fix capitals and end marks. For example, i went home becomes I went home, with a period at the end. Watch Clara edit hers.",
      "Tap Opti: today’s goal and listen. Then find Publish on the path below. That’s your step today.", "Opti: today’s goal")]}
}
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-5-1-teach-" + m["id"]

def _check_clues():
    import re, html as H
    pg = io.open(PR + 'lesson-5-1-review-summary.html', encoding='utf-8').read()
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
    check_mail(D, 5, 1, sorted(glob.glob(PR + 'lesson-5-[1-4]-*.html')))
    write('lesson-5-1.json', D)
