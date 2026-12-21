#!/usr/bin/env python3
"""Lesson 5.4 DATA (Refresh 1): one-sentence summary; publish day. Book details checked in
Planning docs/flat_stanley_text.txt (the ending, lines 448-463). Scripts follow the five writing rules; examples are never
answers on the page or in Mail Stanley."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W5 = day1(5)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "mic": 1, "wsprog": 1, "writingFocus": "publish",
 "carryLids": ["5.3"],
 "record": {"key": "story-wk5", "title": "Record your published story", "host": ".g3-record-host",
            "sub": "Your recordings stay on this computer.",
            "todo": "Tap Record. Read your title, then your whole story, out loud. Tap Stop when you finish. Then tap Play to hear yourself."},
 "connector": "Last time, you wrote your final copy with a title. Today you publish: you’ll read your story out loud and celebrate.",
 "transcripts": {"welcome": "Welcome back! This is the last day of Flat Stanley, and it’s publish day. You started five weeks ago with a list of small moments. Now you have a finished true story. Here’s something to think about: what’s the one sentence in your story you’re proudest of?"},
 "glossary": W5["glossary"] + [{"w": "author", "m": "the person who wrote a story; that’s you!"}],
 "sayWords": W5["sayWords"], "notes": W5["notes"],
 "dol": {
  "a": {"raw": "the end of flat stanley is happy",
        "fixed": "<strong>T</strong>he end of <em><strong>F</strong>lat <strong>S</strong>tanley</em> is happy<strong>.</strong>",
        "why": "The starts the sentence. Flat Stanley is the title of a book, so its words get capitals. The sentence ends with a period."},
  "b": {"raw": "stanley and arthur said good night",
        "fixed": "<strong>S</strong>tanley and <strong>A</strong>rthur said good night<strong>.</strong>",
        "why": "Stanley and Arthur are names, so they get capitals. The sentence ends with a period."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and tell which chapter you liked best.", "journal-q3": "… and write a different last sentence the author could have used."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Mr. and Mrs. Lambchop tuck the boys into bed and kiss them good night.", "ok": True, "why": "They show their boys they love them."},
   {"t": "The family makes a toast to Arthur for his good idea.", "ok": True, "why": "They give Arthur credit for what he did. That’s kind."},
   {"t": "Mr. Lambchop starts to scold the boys for being up late, before he sees Stanley.", "ok": False, "why": "He was about to say shame on you! But when he saw what happened, he said, good for you."}]},
 "wordgame": dict(W5["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>unhooked</b>?", "opts": ["hook", "unh"], "a": 0, "why": "un + hook + ed. The base word is hook.", "miss": {"1": "Unh isn’t a word. Cover un at the front and ed at the end. What’s left?"}},
   {"title": "Two parts", "q": "<b>Repainted</b> means…", "opts": ["painted again", "not painted"], "a": 0, "why": "re means again, and ed means it already happened.", "miss": {"1": "Un means not. What does re mean?"}},
   {"title": "Pick the word", "q": "Which word means <b>heated before</b>?", "opts": ["reheated", "preheated"], "a": 1, "why": "pre + heat + ed. Pre means before.", "miss": {"0": "Re means again. Which prefix means before?"}},
   {"title": "Pick the word", "q": "Which word means <b>not locked</b>?", "opts": ["unlocked", "relocked"], "a": 0, "why": "un + lock + ed. Un means not.", "miss": {"1": "Re means again. Which prefix means not?"}},
   {"title": "Listen to ed", "q": "Say <b>washed</b> slowly. Which one sounds like it?", "opts": ["washt", "washd"], "a": 0, "why": "Washed sounds like washt. The ed says t.", "miss": {"1": "Say it slowly and listen to the very last sound. Is it t or d?"}},
   {"title": "Listen to ed", "q": "Say <b>spilled</b> slowly. Which one sounds like it?", "opts": ["spillt", "spilld"], "a": 1, "why": "Spilled sounds like spilld. The ed says d.", "miss": {"0": "Say it slowly and listen to the very last sound. Is it t or d?"}},
   {"title": "Extra beat", "q": "Which word ends with a whole extra beat?", "opts": ["hunted", "hugged"], "a": 0, "why": "Hunt-ed. After a t, ed adds a whole extra beat.", "miss": {"1": "Clap hugged: one clap! Now clap hunted: hunt-ed."}},
   {"title": "Listen to ed", "q": "Say <b>slipped</b> slowly. Which one sounds like it?", "opts": ["slipd", "slipt"], "a": 1, "why": "Slipped sounds like slipt. The ed says t.", "miss": {"0": "Say it slowly and listen to the very last sound. Is it t or d?"}}])),
 "miss": {"match": VOCAB_MISS_W5,
  "morph": {"unhappy": "Cover the un in unhappy. What real word is left?", "reread": "Cover the re in reread. What real word is left?",
            "preview": "Cover the pre in preview. What real word is left?", "walked": "Cover the ed in walked. What real word is left?"},
  "spot": {"gspot1": "That verb is in the past. Which verb slipped into now?", "gspot2": "That word is fine. Opened is past. Which verb slipped into now?",
           "gspot3": "That word is fine. Planned is past. Which verb slipped into now?", "gspot4": "That word is fine. Opened is past. Which verb slipped into now?",
           "jumped": "Jumped ends like jumpt. Kicked ends like kickt too. Which one has an extra beat?",
           "kicked": "Kicked ends like kickt. Jumped ends like jumpt too. Which one has an extra beat?",
           "played": "Played ends like playd. Smelled ends like smelld too. Which one sounds like t?",
           "smelled": "Smelled ends like smelld. Played ends like playd too. Which one sounds like t?",
           "needed": "Need-ed and land-ed both have an extra beat. Which one doesn’t?",
           "landed": "Land-ed and need-ed both have an extra beat. Which one doesn’t?",
           "baked": "Baked ends like bakt. Stuffed ends like stufft too. Which one sounds like d?",
           "stuffed": "Stuffed ends like stufft. Baked ends like bakt too. Which one sounds like d?"}},
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "Last night I read a book and go to bed. Which verb slipped into now?", "opts": [
   {"t": "go", "ok": True, "why": "Yes! It happened last night, so go becomes went."},
   {"t": "read", "ok": False, "why": "Here read is past: last night I read. It’s spelled the same, but you say red. Which verb slipped?"}]},
  {"id": "ww", "q": "Which part of Clara’s story did you like best?", "opts": [
   {"t": "The bird on the welcome mat", "ok": True, "why": "Clara says: Thanks! That’s my favorite start too."},
   {"t": "Mom saying, Get a box, quick!", "ok": True, "why": "Clara says: Thanks! I can still hear her saying it."},
   {"t": "Feeling proud and a little sad", "ok": True, "why": "Clara says: Thanks! That ending was hard to write, but it’s true."}]}],
 "demo": {"title": "Clara reads hers out loud", "doc": "The Bird on the Welcome Mat\n\nI pushed open the screen door and almost stepped on something. A tiny brown bird sat on our welcome mat…\n…I was proud that we helped. But I was a little sad to say goodbye.", "moves": [
   {"who": "opti", "act": "none", "say": "Clara, your story is finished. Publishing means sharing it with readers. Will you read it to us?"},
   {"who": "clara", "act": "highlight", "find": "The Bird on the Welcome Mat", "say": "Okay! The Bird on the Welcome Mat."},
   {"who": "clara", "act": "highlight", "find": "I pushed open the screen door and almost stepped on something.", "say": "I pushed open the screen door and almost stepped on something. A tiny brown bird sat on our welcome mat."},
   {"who": "clara", "act": "highlight", "find": "But I was a little sad to say goodbye.", "say": "And at the end: I was proud that we helped. But I was a little sad to say goodbye."},
   {"who": "opti", "act": "none", "say": "Clara, you started five weeks ago with a list of ideas. Now you’re an author. How does that feel?"},
   {"who": "clara", "act": "none", "say": "Really good. My little brother asked me to read it again!"}],
  "end": "Now it’s your turn. Copy the sentence you’re proudest of and tell why. Then record yourself reading your whole story.",
  "ask": {"who": "clara", "q": "Who will you read your story to?", "opts": [
   {"t": "Someone in my family", "reply": "Great. Watch their face when you get to the best part."},
   {"t": "A friend", "reply": "Fun! Ask them which part they liked."},
   {"t": "My pet", "reply": "Pets are great listeners. They never interrupt!"},
   {"t": "Just me, out loud", "reply": "That counts too. Then play your recording, and listen like a reader."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "The sentence I’m proudest of", "glasses": W5["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "The sentence I’m proudest of", "min": 12, "items": [
   "I copied the sentence I’m proudest of.", "I told why I’m proud of it.", "I recorded myself reading my whole story."],
  "next": "You did it! You wrote a true story from the first idea to the last page. Next week, you’ll start writing friendly letters."},
 "helper": {"idle": W5["helper"]["idle"], "spots": [s for s in W5["helper"]["spots"] if s.get("find") in ("Mail Stanley", "My Word Study Week", "Manners Watch", "Daily Oral")] + [
   {"find": "What Good Readers", "say": "One sentence: who, the big problem and how it ends."},
   {"find": "Poetry", "say": "Read it once to know the words. Then read it again, proudly."},
   {"find": "Morphology", "say": "Cover the part at the front or the end. The word that’s left is the base word."},
   {"find": "Vocabulary", "say": "Pick the word you remember best. Then use it in a sentence about you."},
   {"find": "Grammar", "say": "Find the two verbs. One is past. Which one slipped into now?"},
   {"find": "Spelling", "say": "Say all three words out loud. Listen to the very end. Which one sounds different?"},
   {"find": "Look Back", "say": "Who was the book about? What was his problem? How did it end?"},
   {"find": "Book Thinking", "say": "Tell who, the big problem and how it ended. One or two sentences."},
   {"find": "Writer", "say": "Read your story to yourself first. Which sentence makes you smile? That’s the one.",
    "ask": [{"q": "Where does my recording go?", "a": "It stays on this computer. Tap Save this recording to keep a copy, or play it for someone at home."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, Lambchops is the family’s name, so it gets a capital. Remember, a book title is a name too, so its big words get capitals. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll review every word part from this year so far: re, un, pre and ed. Match each word to the base word hiding inside. For example, cover the re in rebuilt, and built is left. Cover the un in unwrapped, and wrapped is left. Then cover the ed: wrap!", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll match our four old words one more time. Then pick one and use it in a sentence about your own life. For example: I was jealous when my cousin went to the beach without me.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Remember, a story that already happened stays in the past the whole way through. Today, one verb in each sentence slipped into now. Find it. For example, in, I opened the door and see a cat, see slipped. It should be saw.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. Remember, ed sounds like t, like d, or an extra beat. Today, two words in each row end with the same sound, and one is different. For example, rested and lifted both have an extra beat, but buzzed doesn’t. Find the odd one out.", G, "Opti: today’s goal"),
  mod("wgrd", "What Good Readers", "[warmly] Today you’ll tell all of Flat Stanley in one sentence. Name the character, the big problem and how it ends. For example: A girl named Goldilocks gets lost in the bears’ house, and she runs home when they find her. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("read", "Look Back", "Today you’ll look back at the very end of the book. Read the Pause and Think question first. Flip to the last page, and say your answer out loud. Then read the author’s quiet last sentence.",
      "Read the question first. Then flip to the end of your book."),
  mod("chq", "Book Thinking", "Now show what you understood. First, say out loud if you’d tell a friend to read Flat Stanley, and why. Then answer the two questions in full sentences. A one-sentence summary names who, the problem and the ending. For example: A puppy gets lost at the park, and a kind girl helps him find his family.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] It’s publish day! Publishing means sharing your writing with readers. Today you’ll pick the sentence you’re proudest of and tell why. Then you’ll record yourself reading your whole story, title first. Read it slowly, like an author at a book store. Watch Clara read hers.",
      "Tap Opti: today’s goal and listen. Then find Publish on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 5, 4, sorted(glob.glob(PR + 'lesson-5-[1-4]-*.html')))
    write('lesson-5-4.json', D)
