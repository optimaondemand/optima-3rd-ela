#!/usr/bin/env python3
"""Lesson 2.3 DATA (Refresh 1): Chapter 2, Being Flat. Book details checked in Planning docs/flat_stanley_text.txt,
Chapter 2 only (lines 84-155). Scripts follow the five writing rules; examples are never answers on the page or in
Mail Stanley."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W2 = day1(2)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
NOTES = dict(W2["notes"], vocab=[["grating", "metal bars that cover a hole"], ["envelope", "a paper cover for mailing letters"],
                                 ["valuable", "worth a lot, or very important"], ["limber", "able to bend and move easily"]])
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "plan",
 "carryLids": ["2.1", "2.2"],
 "connector": "You’ve read Chapter 1 twice. Today Stanley gets used to being flat, and Chapter 2 brings a new setting and a new problem.",
 "transcripts": {"welcome": "Welcome back! Today you’ll read Chapter 2, called Being Flat. Stanley is getting used to his new shape. Here’s something to look for: in Chapter 1, being flat was the problem. In Chapter 2, can being flat help solve a problem?"},
 "glossary": W2["glossary"] + [{"w": "heart of a story", "m": "the most important part, where the biggest feeling is"}],
 "sayWords": ["grating", "envelope", "valuable", "limber"], "notes": NOTES,
 "dol": {
  "a": {"raw": "i found the ring shouted stanley",
        "fixed": "<strong>“I</strong> found the ring<strong>!”</strong> shouted <strong>S</strong>tanley<strong>.</strong>",
        "why": "His words go inside quotation marks. He’s shouting, so an exclamation point goes inside the closing mark. I and Stanley both need capitals."},
  "b": {"raw": "please be careful said mrs lambchop",
        "fixed": "<strong>“P</strong>lease be careful<strong>,”</strong> said <strong>M</strong>rs<strong>.</strong> <strong>L</strong>ambchop<strong>.</strong>",
        "why": "Her words go inside quotation marks, with a comma inside the closing mark. Mrs. needs a period, and Lambchop is a name."}},
 "hints": {
  "fill1": {"h1": "Cover the re at the front of repack. What word is left?", "why": "re + pack. Repack means pack again."},
  "fill2": {"h1": "Cover the re at the front of restart. What word is left?", "why": "re + start. Restart means start again."},
  "fill3": {"h1": "Cover the re at the front of reload. What word is left?", "why": "re + load. Reload means load again."},
  "fill4": {"h1": "Cover the re at the front of resend. What word is left?", "why": "re + send. Resend means send again."},
  "vcloze1": {"h1": "Which word means metal bars that cover a hole?", "why": "A drain has a grating: metal bars over the hole."},
  "vcloze2": {"h1": "Which word means a paper cover for mailing?", "why": "You put a letter in an envelope before you mail it."},
  "vcloze3": {"h1": "Which word means worth a lot?", "why": "Grandma keeps it safe because it’s valuable: worth a lot."},
  "vcloze4": {"h1": "Which word means able to bend easily?", "why": "Cats curl up in tiny boxes because they’re limber: they bend easily."},
  "gfill1": {"h1": "Can you put the in front of it? The envelope.", "why": "Envelope names a thing, so it’s a noun."},
  "gfill2": {"h1": "Can someone do it? Stanley slid.", "why": "Slid shows what happened, so it’s a verb."},
  "gfill3": {"h1": "Can you put the in front of it? The doctor.", "why": "Doctor names a person, so it’s a noun."},
  "gfill4": {"h1": "Can someone do it? The nurse measured.", "why": "Measured shows what happened, so it’s a verb."}},
 "flags": {"journal-q2": {"quote": False, "count": 3}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and tell what the policemen say when they understand.", "journal-q3": "… and tell what you would pack in your own envelope."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "A policeman calls Mrs. Lambchop a cuckoo.", "ok": False, "why": "That’s a rude remark. Mrs. Lambchop says people should think twice before saying rude things."},
   {"t": "The policemen say they’re sorry for being rude.", "ok": True, "why": "Saying sorry when you’re wrong is good manners."},
   {"t": "Stanley sees his mother crying and says he has an idea to help.", "ok": True, "why": "He notices she’s upset and helps right away. That’s kind."}]},
 "since": {"reveal": {"2.2": "Being flat turns out to be fun and helpful! Stanley can slide under closed doors, and in Chapter 2 he helps his mother get her ring back."}},
 "pinup": {"title": "Pin It Up", "sub": "Put the lost ring part of Chapter 2 on the Lambchops’ bulletin board, in order.",
  "todo": "Tap the event that happened first. Then tap the next one. Pin all five on the board in order.",
  "events": ["Mrs. Lambchop’s ring rolls down between the bars of a grating.", "Stanley ties shoelaces together to make one long lace.",
             "Mrs. Lambchop lowers Stanley into the deep, dark shaft.", "Two policemen make rude remarks about Mrs. Lambchop.",
             "Stanley shouts “Hooray!” He has found the ring."],
  "hints": ["What fell first, before anyone had an idea?", "What did Stanley make so his mother could hold on to him?",
            "Once the lace was ready, where did Stanley go?", "Who walked by while Mrs. Lambchop held the lace?",
            "What did Stanley shout down in the shaft?"],
  "done": "All five are pinned up in order. That’s how Stanley saved the ring!"},
 "wordgame": dict(W2["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>reprint</b>?", "opts": ["rep", "print"], "a": 1, "why": "re + print. Reprint means print again.", "miss": {"0": "Rep isn’t the base word. Cover the re. What’s the whole word after it?"}},
   {"title": "What does it mean?", "q": "What does <b>refreeze</b> mean?", "opts": ["freeze again", "not freeze"], "a": 0, "why": "re + freeze. Re means again.", "miss": {"1": "Un means not. Re means again."}},
   {"title": "Pick the word", "q": "Which word means <b>trace again</b>?", "opts": ["retrace", "untrace"], "a": 0, "why": "re + trace. Re means again.", "miss": {"1": "Un means not. Which prefix means again?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>mix</b>?", "opts": ["remix", "mist"], "a": 0, "why": "re + mix. Remix means mix again.", "miss": {"1": "Mist starts with m and i, but mix isn’t hiding inside it."}},
   {"title": "Short or long?", "q": "Which word has a long i that says its name?", "opts": ["spin", "spine"], "a": 1, "why": "Spine has a silent e, so the i says its name.", "miss": {"0": "In spin, the n closes in the i, so it’s short. Which word ends with a silent e?"}},
   {"title": "CVC or CVCe?", "q": "Which word is CVC, with a short vowel?", "opts": ["rat", "rate"], "a": 0, "why": "R, a, t: consonant, vowel, consonant. The a is short.", "miss": {"1": "Rate has a silent e, so the a says its name. That’s CVCe."}},
   {"title": "Open syllable", "q": "Which word ends with the vowel, so the vowel says its name?", "opts": ["so", "sob"], "a": 0, "why": "So ends with o, so the o says its name. That’s an open syllable.", "miss": {"1": "Sob ends with b. The b closes in the o, so it’s short."}},
   {"title": "Climb one rung", "q": "Add a silent e to <b>cod</b>. What word do you get?", "opts": ["coded", "code"], "a": 1, "why": "cod + e = code. Now the o says its name.", "miss": {"0": "That adds two letters. Just add one silent e at the end."}}])),
 "miss": {},
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "Which word is a noun?", "opts": [
   {"t": "lamp", "ok": True, "why": "Yes! The lamp works. Lamp names a thing, so it’s a noun."},
   {"t": "jumped", "ok": False, "why": "Try it: the jumped. That doesn’t work. Jumped shows what happened, so it’s a verb."}]},
  {"id": "ww", "q": "Which part is the heart of Clara’s story?", "opts": [
   {"t": "I pushed open the screen door.", "ok": False, "why": "That’s how it starts, but nothing big has happened yet. Where is Clara’s biggest feeling?"},
   {"t": "A tiny bird was shaking on the mat, and my heart jumped.", "ok": True, "why": "Yes! That’s where Clara’s biggest feeling is. That makes it the heart."},
   {"t": "We drove to the wildlife center.", "ok": False, "why": "That’s how it ends. It matters, but the biggest feeling came earlier. When did her heart jump?"}]}],
 "demo": {"title": "Clara finds her heart", "doc": "First, I push open the screen door.\nNext, I see a tiny bird shaking on the mat.\nThen Mom and I put it in a shoebox.\nFinally, we drive to the wildlife center.", "moves": [
   {"who": "opti", "act": "none", "say": "Clara, read your events. Which part matters most to you?"},
   {"who": "clara", "act": "highlight", "find": "I see a tiny bird shaking on the mat", "say": "This one. When I saw the bird shaking, my heart jumped."},
   {"who": "opti", "act": "none", "say": "Why that part, and not the drive to the wildlife center?"},
   {"who": "clara", "act": "type", "find": "shaking on the mat.", "text": " ⭐ heart: I felt scared for it.", "say": "Because that’s when I felt the most. I was scared for it. I didn’t know if it was hurt."},
   {"who": "opti", "act": "highlight", "find": "⭐ heart", "say": "That’s the heart of your story. It’s the part with the biggest feeling. When Clara writes her draft, she’ll slow down there and tell more."}],
  "end": "Now it’s your turn. Read your events. Find the part with your biggest feeling. Then write how you felt.",
  "ask": {"who": "clara", "q": "What was your biggest feeling in your moment?", "opts": [
   {"t": "Happy or excited", "reply": "Ooh! That’s a great heart. Write what made you so happy."},
   {"t": "Scared or worried", "reply": "Me too. Scared feelings make a strong heart."},
   {"t": "Surprised", "reply": "Surprises are the best! Write what surprised you."},
   {"t": "I’m not sure yet", "reply": "Close your eyes and picture each part. Which part makes your tummy flip?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "The heart of my story", "glasses": [], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "The heart of my story", "min": 25, "items": [
   "I wrote the most important part of my story.", "I wrote how I felt at that part.", "My heart part is one of my events."],
  "next": "Next time, you’ll check your whole plan before you start writing."},
 "helper": {"idle": W2["helper"]["idle"], "spots": [s for s in W2["helper"]["spots"] if s.get("find") in ("Copywork", "Mail Stanley", "My Word Study Week", "Manners Watch")] + [
   {"find": "Daily Oral", "say": "Look at the correct sentence. Stanley’s words end with a comma inside the closing mark. When someone shouts, use an exclamation point instead."},
   {"find": "Morphology", "say": "Cover the r and the e with your finger. The word that’s left is the base word."},
   {"find": "Vocabulary", "say": "Read the meanings in the box first. Then read each sentence and try each word in the blank."},
   {"find": "Grammar", "say": "Put the in front of the word. If it works, it’s a noun. If someone can do it, it’s a verb."},
   {"find": "Spelling", "say": "Read the change on the rung. Change just that one letter. Then say the new word out loud."},
   {"find": "What Good Readers", "say": "Think about where Stanley goes in Chapter 2. Is it the same place as Chapter 1?"},
   {"find": "Read:", "say": "Read the Pause and Think question first. Stop when the ring falls."},
   {"find": "Pin It Up", "say": "Start with what fell. What did Stanley do to help? Who walked by?"},
   {"find": "Chapter Thinking", "say": "Use time-order words in your first answer: First, Next, Then, Finally."},
   {"find": "Writer", "say": "Read your events. Which one makes you feel the most? That’s your heart.",
    "ask": [{"q": "Can the heart be the beginning?", "a": "Yes, if that’s where your biggest feeling is. For most stories, it’s in the middle."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, Stanley is talking, so his words go inside quotation marks. His words end with a comma, because the sentence keeps going: Stanley told his mother. If someone shouts, use an exclamation point instead. For example: “Watch out!” yelled Dad. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the prefix re means again. Today you’ll cover the re and type the base word. For example, in rename, cover the r and the e. Name is left. So name is the base word, and rename means name again.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four new words from Chapter 2: grating, envelope, valuable and limber. Read each meaning first. Then put each word in a sentence where it makes sense. For example, a grating is metal bars over a hole. So a sentence about a drain might need grating.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll decide if each word is a noun or a verb. Here’s a test. Put the in front of the word. The pencil works, so pencil is a noun. The painted doesn’t work. Painted shows what happened, so it’s a verb.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll climb a word ladder. Each rung changes one letter. Listen to what happens when a silent e comes and goes. For example, pal has a short a. Add an e, and pale says its name: ay. Take the e away, and you’re back to pal.", G, "Opti: today’s goal"),
  mod("wgrd", "What Good Readers", "[warmly] Good readers notice when a story moves. A new chapter can bring a new setting and a new problem. For example, in Chapter 1, the problem happens in Stanley’s bedroom. In Chapter 2, watch for where Stanley goes, and who has the problem this time. Pick one of the two lenses below. Then write the new problem in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read all of Chapter 2. Read the Pause and Think question first. It’s the part where Mrs. Lambchop’s ring falls through the grating. Stop there and say your answer out loud. Then read to the end of the chapter, after Stanley comes home.",
      "Read the question first. Then read all of Chapter 2 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say two things Stanley can do now that he’s flat. Then answer the two questions in full sentences. Tell the ring part in order, with time-order words. For example: First, I lost my shoe. Next, I looked under the bed. Finally, I found it. Then tell what you think about the envelope, and why.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll find the heart of your story. The heart is the most important part. It’s where you had your biggest feeling. For example, in a story about a soccer game, the heart might be the second you kicked the winning goal. Your stomach flipped! That’s the part your reader will remember most. Let’s see how Clara finds hers.",
      "Tap Opti: today’s goal and listen. Then find Plan on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 2, 3, sorted(glob.glob(PR + 'lesson-2-[1-4]-*.html')))
    write('lesson-2-3.json', D)
