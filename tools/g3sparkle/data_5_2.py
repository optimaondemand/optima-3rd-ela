#!/usr/bin/env python3
"""Lesson 5.2 DATA (Refresh 1): summarize Chapter 5; edit verbs. Book details checked in
Planning docs/flat_stanley_text.txt, Chapter 5 (lines 385-463). Scripts follow the five writing rules; examples are never
answers on the page or in Mail Stanley."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W5 = day1(5)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "publish",
 "carryLids": ["5.1"],
 "connector": "Last time, you summarized the whole book and fixed the capitals in your story. Today you’ll summarize the last chapter and check your verbs.",
 "transcripts": {"welcome": "Welcome back! Last time, you summarized all of Flat Stanley. Today you’ll zoom in on just the last chapter, Arthur’s Good Idea. Here’s something to think about: can you tell the whole chapter in just three sentences?"},
 "glossary": W5["glossary"], "sayWords": W5["sayWords"], "notes": W5["notes"],
 "dol": {
  "a": {"raw": "stanley shook his right foot",
        "fixed": "<strong>S</strong>tanley shook his right foot<strong>.</strong>",
        "why": "Stanley starts the sentence and is a name, so it gets a capital. The sentence ends with a period."},
  "b": {"raw": "arthur found a pump in the toy box",
        "fixed": "<strong>A</strong>rthur found a pump in the toy box<strong>.</strong>",
        "why": "Arthur starts the sentence and is a name, so it gets a capital. The sentence ends with a period."}},
 "flags": {"journal-q2": {"quote": False, "count": 3}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and tell which part of the chapter surprised you most.", "journal-q3": "… and write the sentence again without of course."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Arthur asks, “Are you okay?” when he hears Stanley crying.", "ok": True, "why": "He checks on his brother. That’s caring."},
   {"t": "Arthur says, “Please let’s be friends.”", "ok": True, "why": "He asks nicely, with please, to make things right."},
   {"t": "Kids call Stanley mean names for being flat.", "ok": False, "why": "Name-calling is unkind, and it hurt Stanley’s feelings."}]},
 "since": {"reveal": {"5.1": "I ran inside. Ran tells about something that already happened. Run is now, and am running is happening right now."}},
 "wordgame": dict(W5["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>buzzed</b>?", "opts": ["buzz", "buzze"], "a": 0, "why": "buzz + ed. The base word is buzz.", "miss": {"1": "Buzze isn’t a word. Cover the ed at the end. What’s left?"}},
   {"title": "When did it happen?", "q": "Which one already happened?", "opts": ["I waved.", "I wave."], "a": 0, "why": "Waved ends with ed, so it already happened.", "miss": {"1": "Wave is happening now. Which one ends with ed?"}},
   {"title": "Pick the word", "q": "Which word means it already happened?", "opts": ["fills", "filled"], "a": 1, "why": "fill + ed. The ed tells you it already happened.", "miss": {"0": "Fills is happening now. Which word ends with ed?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>rock</b>?", "opts": ["rocket", "rocked"], "a": 1, "why": "rock + ed = rocked.", "miss": {"0": "Rocket has rock in it, but et isn’t the ending ed. Which one ends with ed?"}},
   {"title": "Listen to ed", "q": "Say <b>dressed</b> slowly. Which one sounds like it?", "opts": ["dresst", "dressd"], "a": 0, "why": "Dressed sounds like dresst. The ed says t.", "miss": {"1": "Say it slowly and listen to the very last sound. Is it t or d?"}},
   {"title": "Listen to ed", "q": "Say <b>hummed</b> slowly. Which one sounds like it?", "opts": ["hummd", "hummt"], "a": 0, "why": "Hummed sounds like hummd. The ed says d.", "miss": {"1": "Say it slowly and listen to the very last sound. Is it d or t?"}},
   {"title": "Extra beat", "q": "Which word ends with a whole extra beat?", "opts": ["dusted", "dashed"], "a": 0, "why": "Dust-ed. After a t, ed adds a whole extra beat.", "miss": {"1": "Clap dashed: one clap! Now clap dusted: dust-ed."}},
   {"title": "Listen to ed", "q": "Say <b>sneezed</b> slowly. Which one sounds like it?", "opts": ["sneezt", "sneezd"], "a": 1, "why": "Sneezed sounds like sneezd. The ed says d.", "miss": {"0": "Say it slowly and listen to the very last sound. Is it d or t?"}}])),
 "miss": {"match": VOCAB_MISS_W5,
  "morph": {"floated": "Cover the ed at the end of floated. What real word is left?", "pushed": "Cover the ed at the end of pushed. What real word is left?",
            "smelled": "Cover the ed at the end of smelled. What real word is left?", "tossed": "Cover the ed at the end of tossed. What real word is left?"},
  "spot": {"gram1": "That word isn’t the verb. Ask: what did Mrs. Lambchop do?", "gram2": "That word isn’t the verb. Ask: what did the trapdoor do?",
           "gram3": "That word isn’t the verb. Ask: what did Stanley do?", "gram4": "That word isn’t the verb. Ask: what did Arthur do?",
           "walked": "Say walked: walkt. That sounds like t, with no extra beat.", "mailed": "Say mailed: maild. That sounds like d, with no extra beat.",
           "pumped": "Say pumped: pumpt. That sounds like t, with no extra beat.",
           "closed": "Say closed: closd. That sounds like d. Which one ends with a t sound?", "returned": "Say returned: returnd. That sounds like d. Which one ends with a t sound?",
           "landed": "Say landed: land-ed. That’s an extra beat. Which one ends with a t sound?",
           "wished": "Say wished: wisht. That sounds like t. Which one ends with a d sound?", "started": "Say started: start-ed. That’s an extra beat. Which one ends with a d sound?",
           "helped": "Say helped: helpt. That sounds like t. Which one ends with a d sound?",
           "called": "Say called: calld. One beat. Which word has two beats at the end?", "packed": "Say packed: packt. One beat. Which word has an extra beat?",
           "smiled": "Say smiled: smild. One beat. Which word has an extra beat?"}},
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "Grandpa fixed my bike. Which word is the past-tense verb?", "opts": [
   {"t": "fixed", "ok": True, "why": "Yes! Fixed tells what Grandpa already did, and it ends with ed."},
   {"t": "bike", "ok": False, "why": "Bike is a thing. Which word tells what Grandpa did?"}]},
  {"id": "ww", "q": "Mom ___ an old shoebox from her closet. Which verb fits a story that already happened?", "opts": [
   {"t": "grabbed", "ok": True, "why": "Yes! Grabbed tells about the past, so it matches the rest of Clara’s story."},
   {"t": "grabs", "ok": False, "why": "Grabs is happening now. Clara’s story already happened. Which word tells about the past?"},
   {"t": "will grab", "ok": False, "why": "Will grab hasn’t happened yet. Clara’s story already happened."}]}],
 "demo": {"title": "Clara checks her verbs", "doc": "Then I run inside to get Mom. She grab an old shoebox from her closet.", "moves": [
   {"who": "opti", "act": "none", "say": "Clara, your story happened one Saturday morning. So every verb should tell about the past. Let’s check."},
   {"who": "opti", "act": "highlight", "find": "run", "say": "Look at run. Is that now, or the past?"},
   {"who": "clara", "act": "replace", "find": "I run", "text": "I ran", "say": "That’s now! It already happened, so it’s ran. Then I ran inside to get Mom."},
   {"who": "clara", "act": "replace", "find": "She grab", "text": "She grabbed", "say": "And grab should be grabbed. She grabbed an old shoebox."},
   {"who": "opti", "act": "highlight", "find": "grabbed", "say": "Now your whole story stays in the past. Most verbs just add ed, but some change, like run and ran."}],
  "end": "Now it’s your turn. Type your story, and check every verb. If it slipped into now, change it to the past.",
  "ask": {"who": "clara", "q": "Which verb do you think slips into now the most?", "opts": [
   {"t": "go", "reply": "Good one. In the past, go becomes went."},
   {"t": "run", "reply": "Me too! Run becomes ran."},
   {"t": "see", "reply": "Nice. See becomes saw."},
   {"t": "I’m not sure yet", "reply": "Read your story out loud. If a verb sounds like now, change it."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My story with verbs checked", "glasses": W5["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My story with verbs checked", "min": 50, "items": [
   "I found every verb in my story.", "Every verb tells about the past.", "My capitals and end marks are still right."],
  "next": "Next time, you’ll write your final copy, with a title."},
 "helper": {"idle": W5["helper"]["idle"], "spots": [s for s in W5["helper"]["spots"] if s.get("find") in ("Mail Stanley", "My Word Study Week", "Manners Watch", "Daily Oral")] + [
   {"find": "What Good Readers", "say": "Somebody, wanted, but, so, then. Fill in one part at a time."},
   {"find": "Poetry", "say": "Read it once to know the words. Then read it again, slowly."},
   {"find": "Morphology", "say": "Cover the ed at the end. The word that’s left is the base word."},
   {"find": "Vocabulary", "say": "Think back to where each word was in the story. Then match it."},
   {"find": "Grammar", "say": "Ask: what did they do? The word that answers is the verb.",
    "ask": [{"q": "Do all past-tense verbs end with ed?", "a": "Most do, like jumped. Some change instead, like run and ran."}]},
   {"find": "Spelling", "say": "Say each word out loud and clap it. Listen for t, d or an extra beat."},
   {"find": "Look Back", "say": "Skim Chapter 5. Find who wanted what, and what the problem was."},
   {"find": "Book Thinking", "say": "Use Somebody, wanted, but, so, then. Three sentences is enough."},
   {"find": "Writer", "say": "Find each verb. Ask: did it already happen? Then make it past tense.",
    "ask": [{"q": "What about went and saw?", "a": "They’re past tense too! Some verbs change instead of adding ed."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] You can summarize one chapter with five words: somebody, wanted, but, so, then. For example: The cat wanted the fish, but the bowl was too high, so she climbed the shelf. Then she knocked it over! Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, Arthur and Stanley are names, so they get capitals. Look at the verb, too: pumped already happened, so it ends with ed. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the ending ed means it already happened. Today you’ll match each ed word to its base word. Here’s a trick: cover the ed with your finger. For example, cover the ed in melted, and melt is left. Melt is the base word.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll match our four old friends to their meanings: marvel, measurements, jealous and expensive. If you get stuck, think back to the story. For example, Arthur piled books on himself to be flat. That’s the jealous word.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Remember, a past-tense verb tells about something that already happened. Today you’ll tap it in each sentence. Here’s a trick: ask, what did they do? For example: The baby giggled. What did the baby do? Giggled. That’s the verb.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. Remember, ed has three sounds: t, d or an extra beat. Today you’re a sound detective. Say all four words and listen to the end. For example, rested has an extra beat, rest-ed, because rest ends with t.", G, "Opti: today’s goal"),
  mod("read", "Look Back", "Today you’ll look back at Chapter 5. Read the Pause and Think question first. Flip to the part where Arthur finds the bicycle pump, and say your answer out loud. Then read the author’s sentence with of course at the end.",
      "Read the question first. Then flip back to Chapter 5."),
  mod("chq", "Book Thinking", "Now show what you understood. First, say out loud who Chapter 5 is about, and what he wants. Then answer the two questions in full sentences. Use somebody, wanted, but, so, then. For example: Sam wanted a puppy, but Mom said no, so he saved his money.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll check your verbs. Your true story already happened, so every verb should tell about the past. Sometimes a verb slips into now, like, Then I run to the door. Change it to the past: Then I ran to the door. Watch Clara check hers.",
      "Tap Opti: today’s goal and listen. Then find Publish on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 5, 2, sorted(glob.glob(PR + 'lesson-5-[1-4]-*.html')))
    write('lesson-5-2.json', D)
