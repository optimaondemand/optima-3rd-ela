#!/usr/bin/env python3
"""Lesson 15.3 DATA (Refresh 1): The Tale of Despereaux, Reader's Theater (one scene from Ch. 11, 40 or 51, recorded on
the page). Book details checked in Planning docs/despereaux_ocr.txt (Ch. 11 = lines 1072-1182, Ch. 22 = 2247-2305,
Ch. 38 = 3916-3985, Ch. 40 = 4064-4195, Ch. 51 = 5209-5331). Scripts follow the five writing rules; examples are
never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W15 = day1(15)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "mic": 1, "wsprog": 1, "writingFocus": "response",
 "carryLids": ["15.2"], "carryTitle": "Your draft",
 "record": {"key": "theater-wk15", "title": "Record your scene", "host": ".g3-record-host",
            "sub": "Your recordings stay on this computer.",
            "todo": "Tap Record. Read your scene out loud, with a different voice for each character. Tap Stop when you finish. Then tap Play to hear yourself."},
 "connector": "Last time, you reread two turning points and drafted your explanation. Today you perform a scene out loud, and you make your draft clearer.",
 "transcripts": {"welcome": "Welcome back! Today is Reader’s Theater. You’ll pick one scene and read it out loud, like an actor. You can be the Mouse Council, Despereaux’s father, or the princess. Here’s something to think about: how does each character sound?"},
 "glossary": W15["glossary"],
 "sayWords": ["renounce", "revenge", "empathy", "duty"],
 "notes": dict(W15["notes"], vocab=[["renounce", "to say you give something up and take it back"], ["revenge", "hurting someone because they hurt you"],
                                    ["empathy", "understanding how someone else feels"], ["duty", "something you must do because it’s right or it’s your job"]]),
 "dol": {
  "a": {"raw": "i will try again said ben quietly",
        "fixed": "<strong>&ldquo;I</strong> will try again<strong>,&rdquo;</strong> said <strong>B</strong>en quietly<strong>.</strong>",
        "why": "Put quotation marks around Ben’s exact words. I is a capital, and so is Ben, a name. A comma goes inside the closing marks. Quietly tells how he said it. The sentence ends with a period."},
  "b": {"raw": "we did it shouted ana proudly",
        "fixed": "<strong>&ldquo;W</strong>e did it<strong>!&rdquo;</strong> shouted <strong>A</strong>na proudly<strong>.</strong>",
        "why": "Put quotation marks around Ana’s exact words. She shouted, so an exclamation point goes inside the closing marks. Ana is a name, so it gets a capital. Proudly tells how she shouted. The sentence ends with a period."}},
 "hints": {
  "mfill1": {"h1": "Sweep is an action. Add er to the end.", "why": "sweep + er = sweeper, one who sweeps."},
  "mfill2": {"h1": "Warm describes something. Add er to the end.", "why": "warm + er = warmer, more warm."},
  "mfill3": {"h1": "Climb is an action. Add er to the end. Keep the b!", "why": "climb + er = climber, one who climbs."},
  "mfill4": {"h1": "Short describes something. Add er to the end.", "why": "short + er = shorter, more short."},
  "sfill1": {"h1": "Say harvest. The a has an r right after it. Type the a, the r and the letter before them.", "why": "har · vest. The a and the r stay together."},
  "sfill2": {"h1": "Say border. The o has an r right after it. Type the o, the r and the letter before them.", "why": "bor · der. The o and the r stay together."},
  "sfill3": {"h1": "Say circus. The i has an r right after it. Type the i, the r and the letter before them.", "why": "cir · cus. The i and the r stay together."},
  "sfill4": {"h1": "Say purple. The u has an r right after it. Type the u, the r and the letter before them.", "why": "pur · ple. The u and the r stay together."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what that character does because of the feeling.", "journal-q3": "… and tell one place where you slowed down or got quiet."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Lester tells his son he was wrong and asks, “Will you forgive me?”", "ok": True, "why": "He’s sorry for what he did, and he says it out loud."},
   {"t": "The Head Mouse tells Lester not to ask the ghost to forgive him.", "ok": False, "why": "He wants Lester to stay on the council’s side, even though Lester was wrong."},
   {"t": "Despereaux says, “I forgive you, Pa.”", "ok": True, "why": "His father hurt him badly, and he forgives him anyway."}]},
 "wordgame": dict(W15["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>dreamer</b>?", "opts": ["drea", "dream"], "a": 1, "why": "dream + er = dreamer, one who dreams.", "miss": {"0": "Drea isn’t a word. Cover the er. What’s left?"}},
   {"title": "Pick the word", "q": "Which word means <b>one who leads</b>?", "opts": ["leading", "leader"], "a": 1, "why": "lead + er = leader, one who leads.", "miss": {"0": "Leading is the action. Which word has er, meaning one who?"}},
   {"title": "What does it mean?", "q": "What does <b>richer</b> mean?", "opts": ["more rich", "one who is rich"], "a": 0, "why": "Rich is a describing word, so er means more: more rich.", "miss": {"1": "Rich describes someone. After a describing word, er means more."}},
   {"title": "Pick the word", "q": "Which word means <b>more neat</b>?", "opts": ["neatly", "neater"], "a": 1, "why": "neat + er = neater, more neat. Neatly is an adverb. It tells how.", "miss": {"0": "Neatly ends in ly. It tells how you do something. Which word means more?"}},
   {"title": "Where does it split?", "q": "How do you split <b>morning</b> into syllables?", "opts": ["mor · ning", "mo · rning"], "a": 0, "why": "Keep the o and the r together: mor · ning.", "miss": {"1": "The r changes the o, so they stay together. Where does or end?"}},
   {"title": "Hear the r", "q": "Which word has the ar sound, like in car?", "opts": ["yard", "yawn"], "a": 0, "why": "The r comes right after the a, so it says /ar/: yard.", "miss": {"1": "Yawn has no r. Listen for /ar/."}},
   {"title": "Hear the r", "q": "Which word has the er sound, spelled ur?", "opts": ["cheek", "church"], "a": 1, "why": "In church, the r right after the u makes the er sound.", "miss": {"0": "Cheek has a long e and no r. Which word has ur?"}},
   {"title": "Where does it split?", "q": "How do you split <b>target</b> into syllables?", "opts": ["ta · rget", "tar · get"], "a": 1, "why": "Keep the a and the r together: tar · get.", "miss": {"0": "The r changes the a, so they stay together. Where does ar end?"}}])),
 "miss": {"match": VOCAB_MISS_W15C,
  "spot": {"gspot1": "Read both out loud. Peaceful describes a thing. How did the baby sleep? That needs ly.",
           "gspot2": "Read both out loud. Soft describes a thing. How did Pat speak? That needs ly.",
           "gspot3": "Look at happy. It ends in y. What happens to the y before ly?",
           "gspot4": "Late already tells when, so it doesn’t need ly. Lately means not long ago, which doesn’t fit."}},
 "guess": [
  {"id": "ww", "q": "Which one is clearer?", "opts": [
   {"t": "At the end, he does a good thing.", "ok": False, "why": "What good thing? A reader can’t picture it. Name the real scene."},
   {"t": "At the end, Despereaux finds the princess in the dungeon, and she calls him her knight.", "ok": True, "why": "Yes! A reader can picture it, and find it in the book."}]}],
 "demo": {"title": "Clara revises her explanation", "doc": "At the beginning, Despereaux’s family thinks something is wrong with him.\nIn the middle, he is brave.\nAt the end, he finds the princess, and she calls him her knight.", "moves": [
   {"who": "clara", "act": "none", "say": "I read my draft out loud. One part sounds kind of empty."},
   {"who": "opti", "act": "highlight", "find": "he is brave.", "say": "Brave how? Brave could mean a hundred things. Which scene shows it?"},
   {"who": "clara", "act": "replace", "find": "he is brave.", "text": "he tells the whole Mouse Council he won’t take back his love for the princess, even though they send him to the dungeon. (Chapter 11)", "say": "In the middle, he tells the whole Mouse Council he won’t take back his love for the princess, even though they send him to the dungeon. That’s Chapter 11."},
   {"who": "opti", "act": "highlight", "find": "(Chapter 11)", "say": "Now a reader can see it happen. And the chapter shows where to find it."}],
  "end": "Now it’s your turn. Read your draft out loud. Find a part that’s too general, and name the real scene.",
  "ask": {"who": "clara", "q": "Which part of your draft needs a real scene?", "opts": [
   {"t": "The beginning", "reply": "Good. What happens in Chapter 1 that shows it?"},
   {"t": "The middle", "reply": "Nice. Look for a moment when he chooses something hard."},
   {"t": "The end", "reply": "Ooh. What does he do in the dungeon? Name it."},
   {"t": "They’re all clear", "reply": "Great. Then check your last sentence. Does it say from what, to what?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My revised explanation", "glasses": W15["studio"]["glasses"], "stronger": False, "compareNb": ["15.2"]},
 "wwcheck": {"box": "journal-writing", "title": "My revised explanation", "min": 80, "items": [
   "Every part names a real scene from the book.", "I wrote the chapter for each scene.", "My last sentence says how Despereaux changes, from what to what."],
  "next": "Next time, you’ll write your final copy, with a title."},
 "helper": {"idle": W15["helper"]["idle"], "spots": [s for s in W15["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Back to the Beginning", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Read a line out loud two ways, loud and soft. Which one sounds more like the character?"},
   {"find": "Morphology", "say": "Read the base word and er out loud. Push them together."},
   {"find": "Vocabulary", "say": "You met these words before. Read the sentence, then flip the card to check."},
   {"find": "Grammar", "say": "Read both sentences out loud. Does the word that tells how end the right way?"},
   {"find": "Spelling", "say": "Find the vowel with an r right after it. The first syllable ends right after that r."},
   {"find": "Read:", "say": "Pick the scene you like best. Read it three times before you record.",
    "ask": [{"q": "How do I make my voices different?", "a": "Try a deep, slow voice for the Head Mouse, a shaky voice for Lester, and a clear, kind voice for the princess."}]},
   {"find": "Chapter Thinking", "say": "Think about your scene. Which character feels the most? Find the words that show it."},
   {"find": "Writer", "say": "Read your draft out loud. Stop at any part that sounds empty, and name the scene.",
    "ask": [{"q": "How do I know a part is too general?", "a": "Ask: could a reader picture it? If you wrote he was nice or he was brave, name the moment that shows it."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today is Reader’s Theater! You’ll read one scene out loud, like an actor. Figure out how each character feels, and let your voice show it. For example, a scared character might talk fast and quiet, and a proud one might talk slow and loud. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. This one has talking and an adverb. Put quotation marks around the exact words, and a comma inside the closing marks. For example: Let’s go, Kai said eagerly, with quotation marks around Let’s go. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll build e, r words. Read the base word and the meaning. Then put them together. For example: paint plus e, r is painter, one who paints.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four big words again. You saw them earlier in the book. Read each sentence, flip the card, and then match each word to its meaning. Here’s a tip: think about who says the word. For example, Roscuro says revenge, and Roscuro is angry.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll pick the sentence with the adverb written the right way. Read both out loud. For example: The fox ran swift, or the fox ran swiftly? It ran swiftly, because the word tells how it ran.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll find the first syllable in long words. Find the vowel with an r right after it. The first syllable ends right after the r. For example, barber: bar, ber. The first syllable is bar. Then you’ll explain r-controlled syllables in your own words.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today is Reader’s Theater. Pick one of the three scenes. Read the Pause and Think question first. Then read your scene three times: once to yourself, and twice out loud. Give each character their own voice. Then record it.",
      "Pick a scene. Read it three times. Then record it."),
  mod("chq", "Chapter Thinking", "Now tell about your performance. First, say out loud which scene you picked. Then answer the two questions in full sentences. When you tell how you used your voice, give the reason. For example: I whispered Lester’s line, because he was scared and sorry.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you drafted. Today, you revise. Read your draft out loud, and listen for a part that sounds empty. Then name the real scene. For example, he was nice becomes he shared his lunch with the new kid. Watch Clara revise hers.",
      "Tap Opti: today’s goal and listen. Then find Revise on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 15, 3, sorted(glob.glob(PR + 'lesson-15-[1-4]-*.html')))
    write('lesson-15-3.json', D)
