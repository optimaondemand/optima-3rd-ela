#!/usr/bin/env python3
"""Lesson 3.1 DATA (Refresh 1, week 3 Day 1): Chapter 3, Stanley the Kite. Book details checked in
Planning docs/flat_stanley_text.txt, Chapter 3 only (lines 156-243). Scripts follow the five writing rules; examples are
never answers on the page or in Mail Stanley. Week 3 glossary, notes and helper live here (Days 2-4 copy them)."""
import sys, os, io, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W2 = day1(2)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
GLASSES = ["capital", "endmark", "i"]   # arc map, week 3: capital and end mark (week 1 grammar); I is always a capital
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "draft",
 "carryLids": ["2.1", "2.2", "2.4"],
 "connector": "Last week you planned your true story and read Chapters 1 and 2. This week you’ll finish Flat Stanley and start writing your draft.",
 "transcripts": {"welcome": "Welcome to week 3! This week you’ll finish Flat Stanley. Today Stanley goes to the park with Arthur, and something amazing happens. Here’s something to watch for: when something big happens to a character, how does it change the way they feel?"},
 "glossary": [
  {"w": "event", "m": "something that happens in a story"},
  {"w": "prefix", "m": "a word part added to the front of a word, like un in unhappy"},
  {"w": "subject", "m": "the part of a sentence that tells who or what"},
  {"w": "predicate", "m": "the part of a sentence that tells what the subject did"},
  {"w": "silent e", "m": "an e at the end of a word that you don’t say, but it makes the vowel say its name"},
  {"w": "draft", "m": "the first time you write your story in sentences"},
  {"w": "encyclopedia", "m": "a set of big books full of facts"}],
 "sayWords": ["jealous", "spool", "breeze", "cross"],
 "notes": {
  "wgrd": "Good readers notice how an event (something that happens) changes how a character feels or acts.",
  "vocab": [["jealous", "wanting what someone else has"], ["spool", "a round holder that string or thread winds around"],
            ["breeze", "a gentle wind"], ["cross", "angry or annoyed"]],
  "wordParts": "The prefix un means not. Put it on the front of a word: un + lock = unlock.",
  "grammar": "Every sentence has two parts. The subject tells who or what (My cat). The predicate tells what the subject did (slept in the sun).",
  "spelling": "A silent e at the end makes the vowel say its name (plane). With no silent e, a consonant closes the vowel in, so it’s short (plan)."},
 "dol": {
  "a": {"raw": "please wait for me stanley called arthur",
        "fixed": "<strong>“P</strong>lease wait for me<strong>,</strong> <strong>S</strong>tanley<strong>,”</strong> called <strong>A</strong>rthur<strong>.</strong>",
        "why": "Arthur is talking to Stanley, so a comma comes before Stanley’s name. His words end with a comma inside the closing mark. Please, Stanley and Arthur all need capitals."},
  "b": {"raw": "come back down stanley shouted arthur",
        "fixed": "<strong>“C</strong>ome back down<strong>,</strong> <strong>S</strong>tanley<strong>,”</strong> shouted <strong>A</strong>rthur<strong>.</strong>",
        "why": "Arthur is talking to Stanley, so a comma comes before Stanley’s name. His words end with a comma inside the closing mark. Come, Stanley and Arthur all need capitals."}},
 "hints": {
  "fill1": {"h1": "Put un on the front of lock. Say the new word out loud.", "why": "un + lock = unlock. It means to open the lock."},
  "fill2": {"h1": "Put un on the front of tie. Say the new word out loud.", "why": "un + tie = untie. It means to undo the knot."},
  "fill3": {"h1": "Put un on the front of wrap. Keep the w, even though you don’t hear it.", "why": "un + wrap = unwrap. It means to take the wrapping off."},
  "fill4": {"h1": "Put un on the front of do. Say the new word out loud.", "why": "un + do = undo. It means to reverse what was done."}},
 "flags": {"journal-q2": {"quote": False, "count": 1}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Arthur could have done differently.", "journal-q3": "… and tell what Mr. and Mrs. Lambchop asked Stanley to do for Arthur."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Stanley says, “How do you do?” when he meets Mr. Jones.", "ok": True, "why": "He greets a grown-up politely, even after being called wallpaper!"},
   {"t": "Arthur says “Phooey!” when his dad says Stanley is smart.", "ok": False, "why": "That was rude. His dad made him apologize right away."},
   {"t": "Stanley borrows string so Arthur can fly him like a kite.", "ok": True, "why": "His parents asked him to be nice to Arthur, and he does something kind."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 4, Stanley gets an idea to help catch thieves at a museum. How do you think being flat will help?",
  "opts": ["He hides in an empty picture frame", "He slides under the museum door", "He flies over the museum like a kite"]},
 "wordgame": dict(W2["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>unseen</b>?", "opts": ["seen", "uns"], "a": 0, "why": "un + seen. Unseen means not seen.", "miss": {"1": "Uns isn’t a word. Cover the un at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>unpaid</b> mean?", "opts": ["paid again", "not paid"], "a": 1, "why": "un + paid. Un means not.", "miss": {"0": "Re means again. Un means something else. Think of unhappy: not happy."}},
   {"title": "Pick the word", "q": "Which word means <b>not real</b>?", "opts": ["unreal", "rereal"], "a": 0, "why": "un + real. Un means not.", "miss": {"1": "Re means again. Which prefix means not?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>load</b>?", "opts": ["loud", "unload"], "a": 1, "why": "un + load. Unload means take the load off.", "miss": {"0": "Loud has some of the same letters, but load isn’t hiding inside it."}},
   {"title": "Short or long?", "q": "Which word has a long u that says its name?", "opts": ["us", "use"], "a": 1, "why": "Use has a silent e, so the u says its name: you.", "miss": {"0": "Us has no silent e. The s closes in the u, so it’s short."}},
   {"title": "Closed or silent e?", "q": "Which word is closed, with a short vowel?", "opts": ["rag", "rage"], "a": 0, "why": "R, a, g. The g closes in the a, so it’s short.", "miss": {"1": "Rage has a silent e, so the a says its name."}},
   {"title": "Open syllable", "q": "Which word ends with the vowel, so the vowel says its name?", "opts": ["nod", "no"], "a": 1, "why": "No ends with o, so the o says its name. That’s an open syllable.", "miss": {"0": "Nod ends with d. The d closes in the o, so it’s short."}},
   {"title": "What did the e do?", "q": "<b>past</b> becomes <b>paste</b>. What did the silent e do?", "opts": ["It made the a say its name.", "It made no change."], "a": 0, "why": "Past has a short a. Add a silent e, and paste says its name: ay.", "miss": {"1": "Say past, then paste. Listen to the a. Did it change?"}}])),
 "miss": {"match": VOCAB_MISS_W3A,
  "sort": {"Arthur": "Arthur is who the sentence is about. Who or what goes in the subject.",
           "The wind": "The wind is what the sentence is about. Who or what goes in the subject.",
           "Stanley": "Stanley is who the sentence is about. Who or what goes in the subject.",
           "Three boys": "Three boys tells who. Who or what goes in the subject.",
           "held the spool.": "Held the spool tells what someone did. What they did goes in the predicate.",
           "tangled the string in a tree.": "Tangled the string tells what happened. What happened goes in the predicate.",
           "flew high above the trees.": "Flew high tells what someone did. What they did goes in the predicate.",
           "invited Arthur for a hot dog.": "Invited Arthur tells what someone did. What they did goes in the predicate.",
           "broke": "Look at the end of broke. A silent e makes the o say its name.",
           "slide": "Look at the end of slide. A silent e makes the i say its name.",
           "stone": "Look at the end of stone. A silent e makes the o say its name.",
           "shine": "Look at the end of shine. A silent e makes the i say its name.",
           "slid": "Say slid. No silent e, and the d closes in the i, so it’s short.",
           "trip": "Say trip. No silent e, and the p closes in the i, so it’s short.",
           "stuck": "Say stuck. No silent e, and the ck closes in the u, so it’s short.",
           "drum": "Say drum. No silent e, and the m closes in the u, so it’s short."}},
 "guess": [
  {"id": "morph", "reveal": "#morphNotice", "q": "Look at unhappy, unfair and unkind. What does un mean?", "opts": [
   {"t": "not", "ok": True, "why": "Yes! Unhappy means not happy. Unfair means not fair. Unkind means not kind."},
   {"t": "again", "ok": False, "why": "Re means again. Cover the un in unhappy. Happy is left. Does unhappy mean happy again, or not happy?"},
   {"t": "very", "ok": False, "why": "Cover the un in unkind. Kind is left. Is an unkind person very kind?"}]},
  {"id": "gram", "reveal": "#gramNotice", "q": "The wind pulled the kite. Which part is the predicate?", "opts": [
   {"t": "pulled the kite", "ok": True, "why": "Yes! It tells what the wind did."},
   {"t": "The wind", "ok": False, "why": "That tells what the sentence is about. That’s the subject. Which part tells what it did?"},
   {"t": "the kite", "ok": False, "why": "That’s only part of it. What did the wind do to the kite? Those words go together."}]},
  {"id": "spell", "reveal": "#spellNotice", "q": "Say rip. Now say ripe. What did the silent e do?", "opts": [
   {"t": "The i says its name now.", "ok": True, "why": "Yes! Rip has a short i. Ripe has a silent e, so the i says its name: eye."},
   {"t": "The i got short.", "ok": False, "why": "Say rip. That i is already short. Now say ripe. Does the i say its name?"},
   {"t": "Nothing changed.", "ok": False, "why": "Say them one after the other: rip, ripe. Listen to the i. Did it change?"}]},
  {"id": "ww", "q": "Which start pulls you right into Clara’s story?", "opts": [
   {"t": "This is a story about a bird.", "ok": False, "why": "That tells what the story is about, but it doesn’t put you on the porch. Which one shows something Clara did?"},
   {"t": "One day something happened.", "ok": False, "why": "What happened? Where? You can’t picture anything yet. Which one shows a real moment?"},
   {"t": "I pushed open the screen door and almost stepped on something.", "ok": True, "why": "Yes! You’re right there on the porch, wondering what she almost stepped on."}]}],
 "demos": [
  {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "unbuckle", "end": "Now try one with me.", "moves": [
   {"who": "opti", "act": "none", "say": "Here’s a word: unbuckle. Let’s look at the very front of it."},
   {"who": "opti", "act": "highlight", "find": "un", "say": "See the u and the n at the front? Cover them with your finger. Buckle is left, and buckle is a real word."},
   {"who": "opti", "act": "replace", "find": "unbuckle", "text": "un + buckle", "say": "So the word has two parts: the prefix un, plus the base word buckle."},
   {"who": "opti", "act": "type", "find": "un + buckle", "text": "\n= the opposite of buckle", "say": "Un means not. It turns a word into its opposite. You buckle your seat belt when you get in the car. You unbuckle it when you get out."}]},
  {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
   "doc": "“Arthur can’t help being jealous,” they said.\nWhat happened: Arthur piled heavy books on himself, so he could be flat like Stanley.",
   "end": "Here’s the trick. When a sentence doesn’t tell you enough, think about what just happened in the story. Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "jealous", "say": "Here’s a new word: jealous. Mr. and Mrs. Lambchop say it about Arthur."},
   {"who": "opti", "act": "none", "say": "This sentence doesn’t tell me much by itself. So I think about what just happened in the story."},
   {"who": "opti", "act": "highlight", "find": "piled heavy books on himself", "say": "The night before, Arthur piled heavy books on himself. Why would he do that?"},
   {"who": "opti", "act": "highlight", "find": "so he could be flat like Stanley", "say": "So he could be flat like Stanley. Everyone notices Stanley, and Arthur wants that too."},
   {"who": "opti", "act": "type", "find": "flat like Stanley.", "text": "\njealous = wanting what someone else has", "say": "So jealous means wanting what someone else has."}]},
  {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "My dog dug a hole in the yard.",
   "end": "Every sentence has two parts. The subject tells who or what. The predicate tells what they did.", "moves": [
   {"who": "clara", "act": "none", "say": "I wrote a sentence about my dog. My dog dug a hole in the yard."},
   {"who": "opti", "act": "highlight", "find": "My dog", "say": "Who is this sentence about? My dog. That part is called the subject."},
   {"who": "opti", "act": "highlight", "find": "dug a hole in the yard", "say": "What did your dog do? Dug a hole in the yard. That part is called the predicate."},
   {"who": "clara", "act": "replace", "find": "My dog", "text": "My little brother", "say": "What if I change the subject? My little brother dug a hole in the yard."},
   {"who": "opti", "act": "highlight", "find": "My little brother", "say": "Now someone else did it, because you changed the subject. The predicate stayed the same."}]},
  {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "plan\nplane\nno",
   "end": "When you sort, say each word out loud. Then look at the end. A silent e means the vowel says its name.", "moves": [
   {"who": "opti", "act": "highlight", "find": "plan", "say": "Say plan. The n closes the a in, like a door, so the a is short."},
   {"who": "opti", "act": "type", "find": "plan", "text": "  → closed, short a", "say": "That’s a closed syllable, with a short vowel."},
   {"who": "opti", "act": "highlight", "find": "plane", "say": "Now add a silent e: plane. The e makes no sound, but it makes the a say its name: ay."},
   {"who": "opti", "act": "type", "find": "plane", "text": "  → silent e, long a", "say": "That’s a silent e word, with a long vowel."},
   {"who": "opti", "act": "type", "find": "no", "text": "  → open, long o", "say": "Last, say no. Nothing comes after the o, so it’s open. An open vowel says its name too."}]}],
 "clues": {
  "spool": {"lead": "Arthur wishes he had a big kite. Stanley wants to help.", "clue": [
    {"t": "of string", "ok": True, "why": "Yes! A spool is something that holds string."},
    {"t": "kite was broken", "ok": False, "why": "That tells why the boy didn’t need his string. Look at the words right after spool."},
    {"t": "a boy", "ok": False, "why": "That tells who Stanley borrowed it from. Look at the words right after spool."}],
   "mean": [
    {"t": "A round holder that string winds around", "ok": True, "why": "Yes! Check the card."},
    {"t": "A broken kite", "ok": False, "why": "The kite was broken, but Stanley borrowed something else. Look at your clue: of string."},
    {"t": "A kind of tree", "ok": False, "why": "Look at your clue again: of string. Is that about a tree?"}]},
  "breeze": {"lead": "Stanley is about to be Arthur’s kite at the park.", "clue": [
    {"t": "windy", "ok": True, "why": "Yes! It was a windy day, and Stanley turned to meet the breeze. So a breeze is wind."},
    {"t": "sunny", "ok": False, "why": "Sunny is about the light. Which word is about the air moving?"},
    {"t": "turned", "ok": False, "why": "That tells what Stanley did. What kind of day was it?"}],
   "mean": [
    {"t": "A gentle wind", "ok": True, "why": "Yes! Check the card."},
    {"t": "Green grass", "ok": False, "why": "Look at your clue: windy. Is grass a kind of wind?"},
    {"t": "A bright light", "ok": False, "why": "Bright light goes with sunny. Your clue is windy."}]},
  "cross": {"lead": "Arthur left the string, and Stanley got stuck in a tree.", "clue": [
    {"t": "would not speak to his brother", "ok": True, "why": "Yes! When you won’t even talk to someone, you’re upset with them."},
    {"t": "that evening", "ok": False, "why": "That tells when. Look for what Stanley did."},
    {"t": "Stanley", "ok": False, "why": "That tells who. Look for what Stanley did that shows how he felt."}],
   "mean": [
    {"t": "Angry or annoyed", "ok": True, "why": "Yes! Check the card."},
    {"t": "Tired and sleepy", "ok": False, "why": "He wouldn’t speak to his brother. Is that because he’s sleepy, or upset?"},
    {"t": "Happy and proud", "ok": False, "why": "Look at your clue: he would not speak to his brother. Does that sound happy?"}]}},
 "rules": {
  "morph": {"rule": "The prefix un means not. It turns a word into its opposite.", "ex": "buckle → unbuckle"},
  "vocab": {"rule": "When a sentence doesn’t tell you enough, think about what just happened in the story.", "ex": "Arthur piled books on himself → jealous"},
  "gram": {"rule": "Every sentence has a subject (who or what) and a predicate (what they did).", "ex": "My dog | dug a hole in the yard."},
  "spell": {"rule": "A silent e makes the vowel say its name. With no silent e, a consonant closes the vowel in, so it’s short.", "ex": "plan, plane"}},
 "demo": {"title": "Clara writes her beginning", "doc": "This is a story about a bird I found.", "moves": [
   {"who": "opti", "act": "none", "say": "Clara, read me the first sentence of your story."},
   {"who": "clara", "act": "highlight", "find": "This is a story about a bird I found.", "say": "This is a story about a bird I found."},
   {"who": "opti", "act": "none", "say": "That tells me what your story is about, but it doesn’t put me there. Flat Stanley starts like this: Breakfast was ready. Right away, you’re in the Lambchops’ kitchen."},
   {"who": "clara", "act": "replace", "find": "This is a story about a bird I found.", "text": "I pushed open the screen door and almost stepped on something.", "say": "Oh! Then I’ll start with what I did. I pushed open the screen door and almost stepped on something."},
   {"who": "clara", "act": "type", "find": "almost stepped on something.", "text": " A tiny brown bird sat on our welcome mat.", "say": "A tiny brown bird sat on our welcome mat."},
   {"who": "opti", "act": "highlight", "find": "I pushed open the screen door", "say": "Now I’m right there on the porch with you. Starting in the moment means your first sentence shows something you did or saw, so your reader is there too."}],
  "end": "Now it’s your turn. Write your beginning in 2 or 3 sentences. Start with something you did or saw.",
  "ask": {"who": "clara", "q": "How will your story start?", "opts": [
   {"t": "With something I did", "reply": "Great! Like when I pushed open the door."},
   {"t": "With something I saw", "reply": "Nice. Your reader will see it too."},
   {"t": "With something I heard", "reply": "Ooh, a sound is a great way to pull someone in."},
   {"t": "I’m not sure yet", "reply": "Look at your story map. What’s in your beginning box? Start with what you did there."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My beginning", "glasses": GLASSES, "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My beginning", "min": 25, "items": [
   "My first sentence shows something I did or saw.", "I wrote 2 or 3 sentences.", "My beginning matches the beginning of my plan."],
  "next": "Next time, you’ll write the middle of your story with time-order words."},
 "helper": {"idle": W2["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "An event is something that happens. Find one, then ask: how did the character feel right after?",
    "ask": [{"q": "What counts as an event?", "a": "Anything that happens. Stanley gets stuck in a tree. That’s an event."}]},
   {"find": "Daily Oral", "say": "Look at the correct sentence. When you talk to someone by name, a comma goes before the name."},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Say the word with un in front. Then ask: does it mean the opposite now?",
    "ask": [{"q": "Is un a word by itself?", "a": "No. Un is a prefix. It only means something when it’s on the front of a word."}]},
   {"find": "Vocabulary", "say": "Read the What’s happening line first. Then read the sentence. Which words help you most?"},
   {"find": "Grammar", "say": "Ask: who or what is this about? That’s the subject. Then ask: what did they do? That’s the predicate."},
   {"find": "Spelling", "say": "Say the word out loud. Then look at the very end. Is there a silent e?"},
   {"find": "Mail Stanley", "say": "Read both choices out loud. Which one sounds right? You can scroll up to look at today’s rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about what being flat helped Stanley do before."},
   {"find": "Manners Watch", "say": "Think about what the Lambchops say about good manners. Did the person speak or act politely?"},
   {"find": "Chapter Thinking", "say": "Tell the kite steps in order. Use First, Next, Then and Finally."},
   {"find": "Writer", "say": "Look at your story map. What did you do first? Start your story right there.",
    "ask": [{"q": "Can I start with my name?", "a": "Try starting with something you did instead. For example: I jumped off the diving board."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] This week, you’ll watch how events change characters. An event is something that happens. For example, if your friend moves away, that’s an event. Afterward you might feel sad, and you might write them a letter. The event changed how you feel and what you do. Pick one of the two lenses below. Then write about one event in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, Stanley is talking to Arthur. When you talk to someone and say their name, a comma goes right before the name. For example: Can I have a turn, Mom? Then the comma that ends his words goes inside the closing quotation mark. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll learn a new prefix: un. Un means not, so it turns a word into its opposite. For example, un plus tidy is untidy, and untidy means not tidy. Watch me take one apart. Then you’ll build some.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll learn four words from Chapter 3. Sometimes the sentence alone doesn’t tell you enough. Then think about what just happened. For example: The dog was ravenous, so it gobbled its food in two seconds. Gobbled in two seconds tells me ravenous means very hungry. Watch me try jealous.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll split sentences into their two parts. The subject tells who or what. The predicate tells what they did. For example: The puppy chewed my shoe. The puppy is the subject. Chewed my shoe is the predicate. Watch Clara and me split one.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll hear what a silent e does. In mad, the d closes in the a, so it’s short. Add a silent e, and you get made. Now the a says its name, because the silent e changes the vowel. Watch me try three words. Then you’ll sort some.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapter 3, called Stanley the Kite. Read the Pause and Think question first. It’s the part where Stanley goes up into the sky. Stop there and say your answer out loud. Then keep reading, and watch what happens to the string.",
      "Read the question first. Then read all of Chapter 3 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud how Stanley becomes a kite, in order. Then answer the two questions in full sentences. When you tell whose fault something is, give a reason with because. For example: The milk spilled because my brother bumped the table.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] This week, your plan turns into a story. That first try is called a draft. Today you’ll write your beginning, and you’ll start right in the moment. That means your first sentence shows something you did or saw. For example, instead of, This is about my soccer game, try, I raced down the field with the ball at my feet. Now your reader is there with you. Let’s see how Clara does it.",
      "Tap Opti: today’s goal and listen. Then find Draft on the path below. That’s your step today.", "Opti: today’s goal")]}
}
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-3-1-teach-" + m["id"]

def _check_clues():
    import re, html as H
    pg = io.open(PR + 'lesson-3-1-stanley-ch3.html', encoding='utf-8').read()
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
    check_mail(D, 3, 1, sorted(glob.glob(PR + 'lesson-3-[1-4]-*.html')))
    write('lesson-3-1.json', D)
