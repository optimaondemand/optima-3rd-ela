#!/usr/bin/env python3
"""Lesson 5.3 DATA (Refresh 1): summarize Chapter 4; final copy with a title. Book details checked in
Planning docs/flat_stanley_text.txt (Ch. 4, lines 244-384; the ending, lines 456-457). Scripts follow the five writing
rules; examples are never answers on the page or in Mail Stanley."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W5 = day1(5)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "publish",
 "carryLids": ["5.2"],
 "connector": "Last time, you summarized Chapter 5 and checked your verbs. Today you’ll summarize Chapter 4 and write your final copy, with a title.",
 "transcripts": {"welcome": "Welcome back! Today you’ll look back at Chapter 4, the museum chapter, and you’ll write the final copy of your true story. Here’s something to think about: what title would make someone want to read your story?"},
 "glossary": W5["glossary"] + [{"w": "title", "m": "the name of a story, written at the top"}],
 "sayWords": W5["sayWords"], "notes": W5["notes"],
 "dol": {
  "a": {"raw": "stanley and arthur shook hands",
        "fixed": "<strong>S</strong>tanley and <strong>A</strong>rthur shook hands<strong>.</strong>",
        "why": "Stanley and Arthur are names, so they get capitals. The sentence ends with a period."},
  "b": {"raw": "mr lambchop rushed into the room",
        "fixed": "<strong>M</strong>r<strong>.</strong> <strong>L</strong>ambchop rushed into the room<strong>.</strong>",
        "why": "Mr. Lambchop is a name, so both parts get capitals, and Mr. needs a period. The sentence ends with a period."}},
 "hints": {
  "fill1": {"h1": "Cover the d at the end of celebrated. Celebrate already ended with e.", "why": "celebrate + d = celebrated. The base word is celebrate."},
  "fill2": {"h1": "Cover the ed at the end of shouted. What word is left?", "why": "shout + ed = shouted."},
  "fill3": {"h1": "Cover the ed at the end of flattened. What word is left?", "why": "flatten + ed = flattened. Flatten means make flat."},
  "fill4": {"h1": "Cover the ed at the end of returned. What word is left?", "why": "return + ed = returned."},
  "vfill1": {"h1": "Which word means to be amazed?", "why": "marvel: we were amazed by the trick."},
  "vfill2": {"h1": "Which word is about how wide something is?", "why": "measurements: how wide and tall the window is."},
  "vfill3": {"h1": "Which word means wanting what someone else has?", "why": "jealous: I wanted a puppy too."},
  "vfill4": {"h1": "Which word means costing a lot of money?", "why": "expensive: it costs too much."},
  "gfill1": {"h1": "Just add ed.", "why": "walk + ed = walked."},
  "gfill2": {"h1": "Just add ed.", "why": "help + ed = helped."},
  "gfill3": {"h1": "Plan ends with one vowel and one consonant. Double the n, then add ed.", "why": "plan → planned. The n doubles."},
  "gfill4": {"h1": "Change the y to i, then add ed.", "why": "carry → carried. The y changes to i."}},
 "flags": {"journal-q2": {"quote": False, "count": 3}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and tell which part of the plan was the bravest.", "journal-q3": "… and tell what small detail you would end your own day with."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Mr. Dart asks Mrs. Lambchop if Stanley may help.", "ok": True, "why": "He asks a parent first. That’s respectful."},
   {"t": "Stanley wears the shepherdess dress like a good sport.", "ok": True, "why": "He didn’t like it, but he didn’t whine."},
   {"t": "Max calls Stanley a pretty little thing.", "ok": False, "why": "He didn’t know it was Stanley, but he was sneaking into a museum to steal. Not good manners at all!"}]},
 "wordgame": dict(W5["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>dumped</b>?", "opts": ["dum", "dump"], "a": 1, "why": "dump + ed = dumped.", "miss": {"0": "Dum isn’t a word. Cover the ed. What’s left?"}},
   {"title": "When did it happen?", "q": "Which one already happened?", "opts": ["We danced.", "We dance."], "a": 0, "why": "Danced ends with ed, so it already happened.", "miss": {"1": "Dance is happening now. Which one ends with ed?"}},
   {"title": "Pick the word", "q": "Which word means it already happened?", "opts": ["peeks", "peeked"], "a": 1, "why": "peek + ed. The ed tells you it already happened.", "miss": {"0": "Peeks is happening now. Which word ends with ed?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>honk</b>?", "opts": ["honked", "honey"], "a": 0, "why": "honk + ed = honked.", "miss": {"1": "Honey starts with hon, but honk isn’t hiding inside it."}},
   {"title": "Listen to ed", "q": "Say <b>brushed</b> slowly. Which one sounds like it?", "opts": ["brusht", "brushd"], "a": 0, "why": "Brushed sounds like brusht. The ed says t.", "miss": {"1": "Say it slowly and listen to the very last sound. Is it t or d?"}},
   {"title": "Listen to ed", "q": "Say <b>yawned</b> slowly. Which one sounds like it?", "opts": ["yawnt", "yawnd"], "a": 1, "why": "Yawned sounds like yawnd. The ed says d.", "miss": {"0": "Say it slowly and listen to the very last sound. Is it t or d?"}},
   {"title": "Extra beat", "q": "Which word ends with a whole extra beat?", "opts": ["folded", "filled"], "a": 0, "why": "Fold-ed. After a d, ed adds a whole extra beat.", "miss": {"1": "Clap filled: one clap! Now clap folded: fold-ed."}},
   {"title": "Listen to ed", "q": "Say <b>missed</b> slowly. Which one sounds like it?", "opts": ["missd", "misst"], "a": 1, "why": "Missed sounds like misst. The ed says t.", "miss": {"0": "Say it slowly and listen to the very last sound. Is it t or d?"}}])),
 "miss": {"spot": {
   "spell1": "Say hopped slowly: hopt. Listen to the very last sound.", "spell2": "Clap waited: wait-ed. How many beats? Wait ends with t.",
   "spell3": "Say cleaned slowly: cleand. Listen to the very last sound.", "spell4": "Say laughed slowly: laft. Listen to the very last sound."}},
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "Stop ends with one vowel and one consonant. How do you write it about yesterday?", "opts": [
   {"t": "stopped", "ok": True, "why": "Yes! Double the p, then add ed: stopped."},
   {"t": "stoped", "ok": False, "why": "Stoped would sound like stoaped. Double the last letter to keep the o short."}]},
  {"id": "ww", "q": "Which title fits Clara’s story best?", "opts": [
   {"t": "The Bird on the Welcome Mat", "ok": True, "why": "Yes! It tells what the story is about, and it makes you curious."},
   {"t": "My Story", "ok": False, "why": "That could be anyone’s story. Which title tells what happens in Clara’s?"},
   {"t": "Saturday", "ok": False, "why": "Lots of things happen on Saturdays. Which title tells what this story is about?"}]}],
 "demo": {"title": "Clara picks a title", "doc": "My Story", "moves": [
   {"who": "clara", "act": "none", "say": "My story is all fixed. Now I need a title. I wrote My Story, but that sounds boring."},
   {"who": "opti", "act": "none", "say": "A title is the first thing your reader sees. It should tell what your story is about, and make them want to read it."},
   {"who": "clara", "act": "replace", "find": "My Story", "text": "The Bird", "say": "My story is about a bird. So, The Bird?"},
   {"who": "opti", "act": "none", "say": "Getting closer. Where was the bird when you found it?"},
   {"who": "clara", "act": "replace", "find": "The Bird", "text": "The Bird on the Welcome Mat", "say": "On the welcome mat! The Bird on the Welcome Mat."},
   {"who": "opti", "act": "highlight", "find": "Welcome Mat", "say": "Now I want to know more. And look: the big words in a title get capital letters, just like a name."}],
  "end": "Now it’s your turn. Type your title on the first line. Then type your whole story, with every fix you made this week.",
  "ask": {"who": "clara", "q": "What will your title tell your reader?", "opts": [
   {"t": "Where it happened", "reply": "Nice, like The Day at the Lake."},
   {"t": "Who was in it", "reply": "Good. Like Me and Grandpa’s Boat."},
   {"t": "The big moment", "reply": "Ooh, like The Day I Lost My Tooth."},
   {"t": "I’m not sure yet", "reply": "Finish your story first. Then pick a title that fits the big moment."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My final copy", "glasses": W5["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My final copy", "min": 60, "items": [
   "My title is on the first line, and its big words have capitals.", "My whole story is there, with every fix from this week.", "I didn’t add anything new."],
  "next": "Next time, you’ll publish: read your story out loud and celebrate."},
 "helper": {"idle": W5["helper"]["idle"], "spots": [s for s in W5["helper"]["spots"] if s.get("find") in ("Mail Stanley", "My Word Study Week", "Manners Watch", "Daily Oral", "Copywork")] + [
   {"find": "What Good Readers", "say": "Somebody, wanted, but, so, then. Fill in one part at a time."},
   {"find": "Morphology", "say": "Cover the ed at the end. The word that’s left is the base word.",
    "ask": [{"q": "Why is celebrated only missing a d?", "a": "Celebrate already ends with e, so you only add d."}]},
   {"find": "Vocabulary", "say": "Read the whole sentence first. Then try each word in the blank."},
   {"find": "Grammar", "say": "Most verbs just add ed. Watch for a doubled letter or a y that changes to i."},
   {"find": "Spelling", "say": "Say the word out loud. Is the last sound t, d, or a whole extra beat?"},
   {"find": "Look Back", "say": "Skim Chapter 4. Who wanted something, and what was the problem?"},
   {"find": "Book Thinking", "say": "Use Somebody, wanted, but, so, then. Three or four sentences is enough."},
   {"find": "Writer", "say": "Title first. Then your whole story, with every fix. Don’t add anything new.",
    "ask": [{"q": "Which words in my title get capitals?", "a": "The first word and the big words. Small words like the, on and a stay small, unless they’re first."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, Mrs. Lambchop is a name, so it gets capitals, and Mrs. has a period. Made tells about the past, because the story already happened. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the ending ed means it already happened. Today you’ll type the base word hiding before ed. For example, cover the ed in sniffed, and sniff is left. Watch out: if a word already ends with e, like smiled, only the d was added.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll use our four old words in new sentences: marvel, measurements, jealous and expensive. Read the whole sentence, then pick the word that fits. For example, if a sentence talks about how tall something is, think measurements.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll write verbs in the past tense. Most just add ed. But some change first. For example, hug has one vowel and one consonant at the end, so you double the g: hugged. And cry changes its y to i: cried.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. Remember, ed has three sounds: t, d or an extra beat. Today, say each word and tap the sound you hear. For example, in rested, rest ends with t, so ed adds an extra beat: rest-ed.", G, "Opti: today’s goal"),
  mod("wgrd", "What Good Readers", "[warmly] Today you’ll summarize Chapter 4 with somebody, wanted, but, so, then. For example: Goldilocks wanted porridge, but it was too hot, so she tried the next bowl. Then she ate it all up! Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("read", "Look Back", "Today you’ll look back at Chapter 4. Read the Pause and Think question first. Flip to the part where Stanley gets his idea, and say your answer out loud. Then read the author’s sentence about hot chocolate.",
      "Read the question first. Then flip back to Chapter 4."),
  mod("chq", "Book Thinking", "Now show what you understood. First, say out loud what the problem was at the Famous Museum. Then answer the two questions in full sentences. Use somebody, wanted, but, so, then for your summary. For example: Max wanted the ball, but it rolled away, so he chased it.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll write your final copy. That’s your whole story, clean and finished, with every fix you made this week. Don’t add anything new. And it gets a title on top. A good title tells what your story is about. For example, instead of, My Story, try, The Day I Lost My Tooth. Watch Clara pick hers.",
      "Tap Opti: today’s goal and listen. Then find Publish on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 5, 3, sorted(glob.glob(PR + 'lesson-5-[1-4]-*.html')))
    write('lesson-5-3.json', D)
