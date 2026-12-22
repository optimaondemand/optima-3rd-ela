#!/usr/bin/env python3
"""Lesson 4.1 DATA (Refresh 1, week 4 Day 1): Flat Stanley and real mail. Book details checked in
Planning docs/flat_stanley_text.txt, Chapter 2's mailing part (lines 125-155). Article facts: facts.usps.com (volume),
USPS News (Supai mule mail). Scripts follow the five writing rules; examples are never answers on the page or in
Mail Stanley. Week 4 glossary, notes and helper live here (Days 2-4 copy them)."""
import sys, os, io, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W3 = day1(3)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
GLASSES = ["capital", "endmark", "andthen", "repeat"]   # arc map, week 4: capital, end mark, "and then", same word 3 times
DRAFT = ["3.1", "3.2", "3.3", "3.4"]
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "revise",
 "carryLids": DRAFT,
 "connector": "Last week you finished Flat Stanley and wrote the whole draft of your true story. This week you’ll read true articles about mail, maps and museums, and you’ll make your story even better.",
 "transcripts": {"welcome": "Welcome to week 4! You finished Flat Stanley. This week you’ll read some true articles about things from the story, like mail, maps and museums. Today it’s mail. Here’s something to think about: Stanley got mailed to California. Could that ever happen to a real person?"},
 "glossary": [
  {"w": "article", "m": "a short piece of writing that gives true facts about a topic"},
  {"w": "informational text", "m": "writing that teaches true facts, like an article"},
  {"w": "fiction", "m": "a made-up story"},
  {"w": "prefix", "m": "a word part added to the front of a word, like pre in preview"},
  {"w": "proper noun", "m": "the name of one special person, place or thing; it starts with a capital letter"},
  {"w": "common noun", "m": "a word for any person, place or thing, like girl or city"},
  {"w": "vowel team", "m": "two letters that make one vowel sound, like ai in rain"},
  {"w": "revise", "m": "to make your writing better by adding, changing or moving words"},
  {"w": "ZIP code", "m": "a number on mail that tells which town and neighborhood it’s going to"}],
 "sayWords": ["airmail", "insurance", "expensive", "postcard"],
 "notes": {
  "wgrd": "Good readers compare a story with a true article about the same topic. They look for what is the same and what is different.",
  "vocab": [["airmail", "mail that travels on an airplane"], ["insurance", "a promise to pay you back if something gets lost or broken"],
            ["expensive", "costing a lot of money"], ["postcard", "a card with a picture that you mail without an envelope"]],
  "wordParts": "The prefix pre means before. Put it on the front of a word: pre + heat = preheat, to heat before.",
  "grammar": "A proper noun is the name of one special person, place or thing, like Maya or Texas. It starts with a capital letter. A common noun, like girl or state, doesn’t.",
  "spelling": "In a vowel team, two letters make one long sound. ai and ay say long a. oa and ow say long o. Use ai and oa in the middle of a word, and ay and ow at the end."},
 "dol": {
  "a": {"raw": "the jeffreys sent stanley home by airmail",
        "fixed": "<strong>T</strong>he <strong>J</strong>effreys sent <strong>S</strong>tanley home by airmail<strong>.</strong>",
        "why": "The starts the sentence, so it needs a capital. Jeffreys and Stanley are names, so they need capitals too. Airmail isn’t a name, so it stays small."},
  "b": {"raw": "mrs lambchop mailed stanley to california",
        "fixed": "<strong>M</strong>rs<strong>.</strong> <strong>L</strong>ambchop mailed <strong>S</strong>tanley to <strong>C</strong>alifornia<strong>.</strong>",
        "why": "Mrs. Lambchop and Stanley are names, and California is the name of a state. Mrs. needs a period, and so does the end of the sentence."}},
 "hints": {
  "fill1": {"h1": "Put pre on the front of test. Say the new word out loud.", "why": "pre + test = pretest. It’s a test you take before you learn something."},
  "fill2": {"h1": "Put pre on the front of school. Say the new word out loud.", "why": "pre + school = preschool. It’s school before kindergarten."},
  "fill3": {"h1": "Put pre on the front of heat. Say the new word out loud.", "why": "pre + heat = preheat. You heat the oven before you bake."},
  "fill4": {"h1": "Put pre on the front of pay. Say the new word out loud.", "why": "pre + pay = prepay. You pay before you get the thing."}},
 "flags": {"journal-q2": {"quote": False, "count": 1}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what would really happen if someone tried to mail a person.", "journal-q3": "… and tell which one you liked reading more, and why."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Thomas Jeffrey invites Stanley to visit in California.", "ok": True, "why": "Inviting a friend to visit is kind and friendly."},
   {"t": "The Jeffreys send Stanley home in an envelope they made themselves, marked Fragile.", "ok": True, "why": "They took extra care to keep their guest safe. That’s thoughtful."},
   {"t": "A mail carrier drops a box marked Fragile on the porch with a bang.", "ok": False, "why": "That’s not careful with someone else’s things. Fragile means handle gently!"}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "Next time, you’ll read about maps. How far do you think it is from one side of the United States to the other?",
  "opts": ["About 25 miles", "About 2,500 miles", "About 250,000 miles"]},
 "wordgame": dict(W3["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>preorder</b>?", "opts": ["order", "preor"], "a": 0, "why": "pre + order. Preorder means order before it comes out.", "miss": {"1": "Preor isn’t a word. Cover the pre at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>premade</b> mean?", "opts": ["made again", "made before"], "a": 1, "why": "pre + made. Pre means before.", "miss": {"0": "Re means again. Pre means something else. Think of preheat: heat before."}},
   {"title": "Pick the word", "q": "Which word means <b>before the show</b>?", "opts": ["preshow", "reshow"], "a": 0, "why": "pre + show. Pre means before.", "miss": {"1": "Re means again. Which prefix means before?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>mix</b>?", "opts": ["mixer", "premix"], "a": 1, "why": "pre + mix. Premix means mix before.", "miss": {"0": "Mixer has mix in it, but no prefix at the front. Which one starts with pre?"}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["snail", "snayl"], "a": 0, "why": "Snail has the long a sound in the middle, so it uses ai.", "miss": {"1": "Ay goes at the end of a word. This long a is in the middle."}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["grai", "gray"], "a": 1, "why": "The long a comes at the very end, so it uses ay.", "miss": {"0": "Ai goes in the middle of a word. This long a is at the end."}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["soap", "sowp"], "a": 0, "why": "The long o is in the middle, so it uses oa.", "miss": {"1": "Ow goes at the end of a word. This long o is in the middle."}},
   {"title": "Vowel team", "q": "Which spelling is right?", "opts": ["bloa", "blow"], "a": 1, "why": "The long o comes at the very end, so it uses ow.", "miss": {"0": "Oa goes in the middle of a word. This long o is at the end."}}])),
 "miss": {"match": VOCAB_MISS_W4,
  "sort": {"California": "California is the name of one special state. Names need a capital letter.",
           "Stanley": "Stanley is a person’s name. Names need a capital letter.",
           "Chicago": "Chicago is the name of one special city. Names need a capital letter.",
           "Arthur": "Arthur is a person’s name. Names need a capital letter.",
           "state": "State could be any state. It isn’t a name, so it doesn’t need a capital.",
           "boy": "Boy could be any boy. It isn’t a name, so it doesn’t need a capital.",
           "city": "City could be any city. It isn’t a name, so it doesn’t need a capital.",
           "brother": "Brother could be anyone’s brother. It isn’t a name, so it doesn’t need a capital.",
           "mail": "Look at the letters in the middle of mail: a, then i.", "train": "Look at the letters in the middle of train: a, then i.", "paid": "Look at the letters in the middle of paid: a, then i.",
           "play": "Look at the last two letters of play: a, then y.", "stay": "Look at the last two letters of stay: a, then y.", "away": "Look at the last two letters of away: a, then y.",
           "boat": "Look at the letters in the middle of boat: o, then a.", "road": "Look at the letters in the middle of road: o, then a.", "coat": "Look at the letters in the middle of coat: o, then a.",
           "grow": "Look at the last two letters of grow: o, then w.", "show": "Look at the last two letters of show: o, then w.", "slow": "Look at the last two letters of slow: o, then w."}},
 "guess": [
  {"id": "morph", "reveal": "#morphNotice", "q": "Look at preplan, prepack and preboard. What does pre mean?", "opts": [
   {"t": "before", "ok": True, "why": "Yes! Preplan means plan before. Prepack means pack before. Preboard means get on the plane before everyone else."},
   {"t": "again", "ok": False, "why": "Re means again. Cover the pre in prepack. Pack is left. Do you pack it again, or before you go?"},
   {"t": "not", "ok": False, "why": "Un means not. Cover the pre in preplan. Plan is left. Does preplan mean not plan?"}]},
  {"id": "gram", "reveal": "#gramNotice", "q": "we drove to florida in the car. Which word needs a capital because it’s a name?", "opts": [
   {"t": "florida", "ok": True, "why": "Yes! Florida is the name of one special state, so it gets a capital: Florida."},
   {"t": "car", "ok": False, "why": "Car could be any car. It isn’t a name. Which word names one special place?"},
   {"t": "drove", "ok": False, "why": "Drove tells what they did. It isn’t a name. Which word names one special place?"}]},
  {"id": "spell", "reveal": "#spellNotice", "q": "Say pay. The long a is at the very end. Which team spells it?", "opts": [
   {"t": "ay", "ok": True, "why": "Yes! At the end of a word, long a is spelled ay: p, a, y."},
   {"t": "ai", "ok": False, "why": "Ai goes in the middle of a word, like in rain. Pay ends with the long a sound."}]},
  {"id": "ww", "q": "Clara wants to add “with its eyes squeezed shut” to this sentence: A tiny brown bird sat on our welcome mat. Where does it fit best?", "opts": [
   {"t": "A tiny brown bird sat on our welcome mat with its eyes squeezed shut.", "ok": True, "why": "Yes! The detail comes right after the bird, so you can picture its face."},
   {"t": "With its eyes squeezed shut, our welcome mat had a tiny brown bird.", "ok": False, "why": "Now it sounds like the mat had its eyes shut! A detail goes next to the thing it tells about."},
   {"t": "A tiny brown bird with its eyes squeezed shut on our welcome mat sat.", "ok": False, "why": "Read it out loud. The words are jumbled, and sat ended up at the end. Where does it sound right?"}]}],
 "demos": [
  {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "prewash", "end": "Now try one with me.", "moves": [
   {"who": "opti", "act": "none", "say": "Here’s a word: prewash. Let’s look at the very front of it."},
   {"who": "opti", "act": "highlight", "find": "pre", "say": "See the p, the r and the e at the front? Cover them with your finger. Wash is left, and wash is a real word."},
   {"who": "opti", "act": "replace", "find": "prewash", "text": "pre + wash", "say": "So the word has two parts: the prefix pre, plus the base word wash."},
   {"who": "opti", "act": "type", "find": "pre + wash", "text": "\n= wash before", "say": "Pre means before. So prewash means wash before. If your soccer shirt is really muddy, you prewash it before it goes in with the other clothes."}]},
  {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
   "doc": "“…stamps on the envelope to pay for both airmail and insurance…”\nWhat’s happening: Mr. and Mrs. Lambchop are mailing Stanley to California.",
   "end": "Here’s the trick. Think about what’s happening in the story, and look for a smaller word inside. Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "insurance", "say": "Here’s a new word: insurance. The Lambchops pay for it when they mail Stanley."},
   {"who": "opti", "act": "highlight", "find": "mailing Stanley to California", "say": "What’s happening? They’re mailing their son across the country. That’s a big trip for a boy in an envelope."},
   {"who": "opti", "act": "none", "say": "Now look inside the word. In-sur-ance. I see sure. When you’re sure, you know it will be okay."},
   {"who": "opti", "act": "type", "find": "to California.", "text": "\ninsurance = a promise to pay you back if something gets lost or broken", "say": "So insurance helps you be sure. If the envelope got lost, the post office would pay them back. That’s what insurance means."}]},
  {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "my friend maya lives on oak street.",
   "end": "A proper noun names one special person, place or thing, so it gets a capital. A common noun doesn’t.", "moves": [
   {"who": "clara", "act": "none", "say": "I wrote a sentence about my friend. But I forgot all the capital letters!"},
   {"who": "opti", "act": "replace", "find": "my friend", "text": "My friend", "say": "Every sentence starts with a capital, so my becomes My."},
   {"who": "opti", "act": "replace", "find": "maya", "text": "Maya", "say": "Maya is your friend’s name. A name is a proper noun, so it gets a capital letter."},
   {"who": "clara", "act": "replace", "find": "oak street", "text": "Oak Street", "say": "Oak Street is the name of a street! So both words get capitals."},
   {"who": "opti", "act": "highlight", "find": "friend", "say": "But friend stays small. Friend could be anybody’s friend. It isn’t a name, so it’s a common noun."}]},
  {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "paint\ntray\ntoast\nthrow",
   "end": "When you sort, say each word, then look for the two letters that make the long sound. Where are they: the middle, or the end?", "moves": [
   {"who": "opti", "act": "highlight", "find": "paint", "say": "Say paint. I hear long a. The a and the i work together as a team to make it. That team is in the middle."},
   {"who": "opti", "act": "highlight", "find": "tray", "say": "Say tray. Long a again! But this time it’s at the very end, so the team is a and y."},
   {"who": "opti", "act": "highlight", "find": "toast", "say": "Say toast. I hear long o, in the middle. The o and the a are a team."},
   {"who": "opti", "act": "highlight", "find": "throw", "say": "Say throw. Long o at the very end. So the team is o and w."}]}],
 "clues": {
  "expensive": {"lead": "Stanley is invited to California. Mr. Lambchop is thinking about how to get him there.", "clue": [
    {"t": "ticket", "ok": True, "why": "Yes! You buy a ticket with money, so expensive is about money."},
    {"t": "California", "ok": False, "why": "That tells where he’s going. Which word is something you pay for?"},
    {"t": "he said", "ok": False, "why": "That tells who’s talking. Which word is something you pay for?"}],
   "mean": [
    {"t": "Costing a lot of money", "ok": True, "why": "Yes! Check the card."},
    {"t": "Very fast", "ok": False, "why": "A ticket isn’t fast or slow. Look at your clue: ticket. What do you do with a ticket?"},
    {"t": "Far away", "ok": False, "why": "California is far away, but the word describes the ticket. What’s a ticket like?"}]},
  "airmail": {"lead": "Grandma lives in Italy, far across the ocean.", "clue": [
    {"t": "flew over the ocean on an airplane", "ok": True, "why": "Yes! The letter flew. And air is right inside the word airmail."},
    {"t": "Grandma’s letter", "ok": False, "why": "That tells whose letter. How did the letter travel?"},
    {"t": "from Italy", "ok": False, "why": "That tells where it came from. How did it get here?"}],
   "mean": [
    {"t": "Mail that travels on an airplane", "ok": True, "why": "Yes! Check the card."},
    {"t": "A letter with no stamp", "ok": False, "why": "Look at your clue: it flew on an airplane. Which meaning is about flying?"},
    {"t": "Mail that is very old", "ok": False, "why": "Look at your clue: it flew on an airplane. Which meaning is about flying?"}]},
  "postcard": {"lead": "Dad went on a trip and wrote home.", "clue": [
    {"t": "a picture of the ocean on the front", "ok": True, "why": "Yes! A card with a picture on the front is a postcard."},
    {"t": "from the beach", "ok": False, "why": "That tells where Dad was. What did the card look like?"},
    {"t": "Dad", "ok": False, "why": "That tells who sent it. What did the card look like?"}],
   "mean": [
    {"t": "A card with a picture that you mail without an envelope", "ok": True, "why": "Yes! Check the card."},
    {"t": "A big brown box", "ok": False, "why": "Look at your clue: a picture on the front. Is that a box?"},
    {"t": "A stamp", "ok": False, "why": "A stamp is tiny. Your clue says the picture was on the front of the card."}]}},
 "rules": {
  "morph": {"rule": "The prefix pre means before.", "ex": "wash → prewash"},
  "vocab": {"rule": "Think about what’s happening in the story, and look for a smaller word inside.", "ex": "insurance → sure"},
  "gram": {"rule": "A proper noun names one special person, place or thing. It starts with a capital letter.", "ex": "my friend Maya lives on Oak Street."},
  "spell": {"rule": "ai and ay say long a. oa and ow say long o. ai and oa go in the middle; ay and ow go at the end.", "ex": "paint, tray, toast, throw"}},
 "demo": {"title": "Clara adds a detail", "doc": "Then Mom and I put the bird in a box.", "moves": [
   {"who": "clara", "act": "none", "say": "Opti, I read my whole draft out loud. This part feels kind of empty."},
   {"who": "clara", "act": "highlight", "find": "in a box", "say": "Then Mom and I put the bird in a box."},
   {"who": "opti", "act": "none", "say": "Close your eyes. What kind of box was it? If I can’t picture it, your reader can’t either."},
   {"who": "clara", "act": "replace", "find": "a box", "text": "an old shoebox", "say": "It was an old shoebox from Mom’s closet."},
   {"who": "clara", "act": "type", "find": "an old shoebox", "text": " lined with a soft dish towel", "say": "And we lined it with a soft dish towel, so the bird would be warm."},
   {"who": "opti", "act": "highlight", "find": "lined with a soft dish towel", "say": "Now I can see it. And it shows you were being careful with the bird. One detail made the whole part better."}],
  "end": "Now it’s your turn. Pick one part of your draft where your reader can’t picture it. Type it again with one new detail.",
  "ask": {"who": "clara", "q": "What kind of detail will you add?", "opts": [
   {"t": "Something I saw", "reply": "Good. A color or a size helps your reader picture it."},
   {"t": "Something I heard", "reply": "Ooh, a sound! Your reader will hear it too."},
   {"t": "Something I felt", "reply": "Nice. Soft, cold, bumpy. Feelings you can touch are great details."},
   {"t": "I’m not sure yet", "reply": "Read your draft out loud. Stop where you can’t picture it. Add a detail right there."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My revised part", "glasses": GLASSES, "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My revised part", "min": 15, "items": [
   "I picked one part of my draft.", "I added a detail I saw, heard or felt.", "My detail sits right next to the thing it tells about."],
  "next": "Next time, you’ll add what someone said, with quotation marks."},
 "helper": {"idle": W3["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "Same means it’s true in both. Different means it only happens in one."},
   {"find": "Daily Oral", "say": "Look for names of people and places. Each one starts with a capital letter."},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Say the word with pre in front. Then ask: does it mean before?",
    "ask": [{"q": "Is pre a word by itself?", "a": "No. Pre is a prefix. It only means something on the front of a word."}]},
   {"find": "Vocabulary", "say": "Read the What’s happening line first. Then look for the clue in the sentence."},
   {"find": "Grammar", "say": "Ask: is this the name of one special person, place or thing? If yes, it gets a capital."},
   {"find": "Spelling", "say": "Say the word. Is the long sound in the middle or at the end? Then look for the two letters that make it."},
   {"find": "Mail Stanley", "say": "Read both choices out loud. You can scroll up to look at today’s rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about how long a car trip across the country might take."},
   {"find": "Manners Watch", "say": "Think about how each person treats someone else, or someone else’s things."},
   {"find": "Story and Article", "say": "Look back at the article. Find the sentence that answers the question."},
   {"find": "Writer", "say": "Read your draft out loud. Stop where you can’t picture it. That’s where your detail goes.",
    "ask": [{"q": "Do I write the whole story again?", "a": "No. Just one part, with your new detail added."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] This week, you’ll read true articles about things from Flat Stanley. Good readers compare a story and an article. They ask, what’s the same, and what’s different? For example, a story might have a talking dog that drives a car. A true article about dogs would tell you what dogs really eat. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. This week, look for names. The name of a person, a place or a thing is called a proper noun, and it always starts with a capital letter. For example, Ohio gets a capital, because it’s the name of one state. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll learn a new prefix: pre. Pre means before. For example, pre plus cook is precook, and precook means cook before. Watch me take one apart. Then you’ll build some.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll learn four words about mail. Two detective tools help. Tool one: what’s happening? Tool two: is there a smaller word inside? For example, in mailbox, I see mail and box, so it’s a box for mail. Watch me try insurance.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll learn which nouns get capital letters. A common noun, like dog, could be any dog. A proper noun is the name of one special one, like Rex. Names get capitals, because they belong to just one. Watch Clara and me fix her sentence.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll meet vowel teams. A vowel team is two letters that work together to make one sound. For example, in seat, the e and the a team up to say long e. This week, the teams are a i, a y, o a and o w. Watch me find them.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read a true article called How Does Mail Really Travel? Read the Pause and Think question first. It’s the part about the mules. Stop there and say your answer out loud. Then read to the end, and think about Stanley’s trip in the envelope.",
      "Read the question first. Then read the article."),
  mod("chq", "Story and Article", "Now show what you understood. First, say out loud what happens to a letter after you drop it in a mailbox. Then answer the two questions in full sentences. To show a difference, use but. For example: In the story, the dog talks, but in real life, dogs bark.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Your draft is done, and this week you’ll make it even better. That’s called revising. Today you’ll add a detail in a spot where your reader can’t picture it. For example, instead of, I ate a snack, try, I ate a crunchy green apple. Now your reader can see it and almost hear it. Watch how Clara finds her spot.",
      "Tap Opti: today’s goal and listen. Then find Revise on the path below. That’s your step today.", "Opti: today’s goal")]}
}
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-4-1-teach-" + m["id"]

def _check_clues():
    import re, html as H
    pg = io.open(PR + 'lesson-4-1-extension-letters.html', encoding='utf-8').read()
    found = set()
    for m in re.finditer(r'<div class="decode-sentence"[^>]*>(.*?)</div>', pg, re.S):
        w = re.search(r'<strong>(.*?)</strong>', m.group(1))
        if not w or w.group(1).lower() not in D["clues"]: continue
        txt = H.unescape(re.sub(r'<[^>]+>', '', m.group(1))).replace('’', '’'); found.add(w.group(1).lower())
        for o in D["clues"][w.group(1).lower()]["clue"]:
            assert o["t"] in txt, 'clue choice "%s" is not in the %s sentence: %s' % (o["t"], w.group(1), txt)
    assert found == set(D["clues"]), found

if __name__ == '__main__':
    _check_clues()
    check_mail(D, 4, 1, sorted(glob.glob(PR + 'lesson-4-[1-4]-*.html')))
    write('lesson-4-1.json', D)
