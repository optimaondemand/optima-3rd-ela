#!/usr/bin/env python3
"""Lesson 13.3 DATA (Refresh 1): The Tale of Despereaux, Chapters 43-44 (midnight in the kitchen; Cook's secret soup).
Book details checked in Planning docs/despereaux_ocr.txt, Chapters 43-44 only (lines 4464-4637). Scripts follow the
five writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W13 = day1(13)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "draft",
 "carryLids": ["13.2"], "carryTitle": "Your theme and evidence",
 "connector": "Last time, Despereaux set out on his quest, and you found evidence for your theme. Today he sneaks into Cook’s kitchen, and you draft your paragraph.",
 "transcripts": {"welcome": "Welcome back! Last time, the king wouldn’t listen, so Despereaux decided to save the princess himself. Today, he pushes his spool of thread through the dark castle at midnight. Here’s something to watch for: what gives a tiny, tired mouse the strength to keep going?"},
 "glossary": W13["glossary"] + [{"w": "paragraph", "m": "a group of sentences about one idea"}],
 "sayWords": ["perspective", "purpose", "emboldened", "paralyzed"],
 "notes": dict(W13["notes"], vocab=[["perspective", "a way of seeing or thinking about something"], ["purpose", "the reason you do something"],
                                    ["emboldened", "made braver"], ["paralyzed", "not able to move at all"]]),
 "dol": {
  "a": {"raw": "our dog is more faster than your dog",
        "fixed": "<strong>O</strong>ur dog is <strong>faster</strong> than your dog<strong>.</strong>",
        "why": "The sentence starts with a capital. Use more or er, never both, so more faster becomes faster. The sentence ends with a period."},
  "b": {"raw": "this is the goodest pizza i ever ate",
        "fixed": "<strong>T</strong>his is the <strong>best</strong> pizza <strong>I</strong> ever ate<strong>.</strong>",
        "why": "The sentence starts with a capital. Good, better, best is a special set, so goodest becomes best. I is always a capital. The sentence ends with a period."}},
 "hints": {
  "mfill1": {"h1": "Toxic is the base word. Add non to the front.", "why": "non + toxic = nontoxic, not toxic."},
  "mfill2": {"h1": "Skid is the base word. Add non to the front.", "why": "non + skid = nonskid, made so it won’t skid."},
  "mfill3": {"h1": "Verbal means with words. Add non to the front.", "why": "non + verbal = nonverbal, without words."},
  "mfill4": {"h1": "Living is the base word. Add non to the front.", "why": "non + living = nonliving, not alive."},
  "gfill1": {"h1": "Two things: a mouse and an ant. Add er to small.", "why": "Comparing two, so smaller."},
  "gfill2": {"h1": "All the mice in the castle is more than two. Add est to small.", "why": "Comparing three or more, so smallest."},
  "gfill3": {"h1": "Two places: the dungeon and the kitchen. Add er to dark.", "why": "Comparing two, so darker."},
  "gfill4": {"h1": "Every night of the year is more than two. Add est to long.", "why": "Comparing three or more, so longest."},
  "sfill1": {"h1": "Find the two consonants in the middle of problem: b and l. Split between them. Type the first part.", "why": "prob · lem. Prob ends in b, so the o is short."},
  "sfill2": {"h1": "Find the two consonants in the middle of contest: n and t. Split between them. Type the first part.", "why": "con · test. Con ends in n, so the o is short."},
  "sfill3": {"h1": "Find the two consonants in the middle of dentist: n and t. Split between them. Type the first part.", "why": "den · tist. Den ends in n, so the e is short."},
  "sfill4": {"h1": "Find the two consonants in the middle of insect: n and s. Split between them. Type the first part.", "why": "in · sect. In ends in n, so the i is short."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Cook was making that is against the law.", "journal-q3": "… and tell what deal Cook makes with the mouse."},
 "virtue": {"name": "courage", "title": "Courage Watch: Was it brave?", "items": [
   {"t": "Despereaux keeps pushing the thread, even when he is tired and full of despair.", "ok": True, "why": "He thinks of Hovis believing in him, and he keeps going."},
   {"t": "Despereaux rolls his thread into the kitchen, even though Cook hates mice.", "ok": True, "why": "He’s afraid of Cook, but the princess is on the other side of that kitchen."},
   {"t": "Cook laughs at the scared little mouse.", "ok": False, "why": "Laughing at someone who is scared doesn’t take courage."}]},
 "since": {"reveal": {"13.2": "Cook! She’s in the kitchen at midnight, secretly making soup."}},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 45, Cook and the mouse are alone in the kitchen. What do you think Cook will do?",
  "opts": ["Share her soup", "Chase him out", "Call the king’s men"]},
 "wordgame": dict(W13["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>nonmagnetic</b>?", "opts": ["magnetic", "nonmag"], "a": 0, "why": "non + magnetic. Something nonmagnetic won’t stick to a magnet.", "miss": {"1": "Nonmag isn’t a word. Cover the non. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>nonflowering</b> mean?", "opts": ["has lots of flowers", "does not make flowers"], "a": 1, "why": "non + flowering. Non means not, so a nonflowering plant doesn’t make flowers.", "miss": {"0": "Non means not. Does nonflowering sound like lots of flowers, or no flowers?"}},
   {"title": "Which prefix?", "q": "Which is the real word for <b>not fair</b>?", "opts": ["unfair", "nonfair"], "a": 0, "why": "Some words use un for not. Unfair is the real word.", "miss": {"1": "Say it out loud. Have you ever heard nonfair? Some words use a different prefix for not."}},
   {"title": "Which prefix?", "q": "Which is the real word for <b>not agree</b>?", "opts": ["nonagree", "disagree"], "a": 1, "why": "Some words use dis for not. Disagree is the real word.", "miss": {"0": "Say it out loud. Have you ever heard nonagree? Some words use a different prefix for not."}},
   {"title": "Where does it split?", "q": "How do you split <b>tablet</b> into syllables?", "opts": ["tab · let", "ta · blet"], "a": 0, "why": "Two consonants in the middle, b and l. Split between them: tab · let.", "miss": {"1": "Find the two consonants in the middle. Split between them, not before them."}},
   {"title": "Closed or not?", "q": "Which word starts with a closed syllable?", "opts": ["admit", "acorn"], "a": 0, "why": "Ad ends in d, so the a is shut in and short.", "miss": {"1": "Say a in acorn. It’s just the vowel, so it’s long. Which one ends its first syllable with a consonant?"}},
   {"title": "Where does it split?", "q": "How do you split <b>album</b> into syllables?", "opts": ["alb · um", "al · bum"], "a": 1, "why": "Two consonants in the middle, l and b. Split between them: al · bum.", "miss": {"0": "Find the two consonants in the middle. Split between them, so each part has a vowel."}},
   {"title": "Short vowel?", "q": "Which word has a short vowel in its first syllable?", "opts": ["item", "invent"], "a": 1, "why": "In ends in n, so the i is shut in and short.", "miss": {"0": "Say i in item. It’s just the vowel, so it’s long. Which one has a short vowel?"}}])),
 "miss": {"match": VOCAB_MISS_W13C},
 "guess": [
  {"id": "ww", "q": "Which sentence explains the evidence?", "opts": [
   {"t": "Despereaux has very big ears.", "ok": False, "why": "That’s true, but it doesn’t explain how the evidence proves the theme."},
   {"t": "This shows that even a small mouse can be brave when someone needs him.", "ok": True, "why": "Yes! It starts with This shows, and it ties the evidence back to the theme."},
   {"t": "The end.", "ok": False, "why": "That stops the paragraph, but it doesn’t explain anything. Which one says what the evidence shows?"}]}],
 "demo": {"title": "Clara drafts her paragraph", "doc": "In The Tale of Despereaux, being brave means doing the right thing, even when you’re scared. For example, in Chapter 41, Despereaux is terrified of the crying king, but he speaks up anyway.", "moves": [
   {"who": "clara", "act": "none", "say": "Here’s my draft. My theme comes first. Then my evidence."},
   {"who": "opti", "act": "none", "say": "Good start. But your reader might ask: so what? You need one more sentence that explains how the evidence proves your theme. Try starting it with This shows."},
   {"who": "clara", "act": "none", "say": "Okay. Despereaux is scared, but he still helps. So…"},
   {"who": "clara", "act": "type", "find": "he speaks up anyway.", "text": " This shows that a brave person can feel scared and still do what’s right.", "say": "This shows that a brave person can feel scared and still do what’s right."},
   {"who": "opti", "act": "highlight", "find": "This shows", "say": "Now your paragraph has all three parts: the theme, the evidence, and what the evidence shows."}],
  "end": "Now it’s your turn. Write your theme, then your evidence, then a sentence that starts with This shows.",
  "ask": {"who": "clara", "q": "Which part of your paragraph is hardest?", "opts": [
   {"t": "The theme", "reply": "Start with: In The Tale of Despereaux, … Then say your lesson."},
   {"t": "The evidence", "reply": "Start with: For example, in Chapter … Then tell what happens."},
   {"t": "The This shows part", "reply": "Ask: how does my evidence prove my theme? Then say it in one sentence."},
   {"t": "I’m not sure yet", "reply": "Look at last time’s notebook page. Your theme and evidence are already there."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My literary response", "glasses": W13["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My literary response", "min": 40, "items": [
   "I started with my theme.", "I gave evidence from the book.", "I wrote a sentence that starts with This shows."],
  "next": "Next time, you’ll revise your paragraph and read it out loud."},
 "helper": {"idle": W13["helper"]["idle"], "spots": [s for s in W13["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "The Red Thread", "My Word Study Week", "Courage Watch")] + [
   {"find": "What Good Readers", "say": "Find what Despereaux thinks about when he feels like giving up."},
   {"find": "Morphology", "say": "Read the meaning. Find the base word. Then put non in front."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Count how many things are compared. Two? Add er. Three or more? Add est."},
   {"find": "Spelling", "say": "Find the two consonants in the middle. The first syllable ends right before the second one."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s at the end of Chapter 43."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about what Cook was making, and who she might want to share it with."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 43 and 44. The author tells you exactly how much the mouse weighs."},
   {"find": "Writer", "say": "Theme, then evidence, then This shows. Three parts, in that order.",
    "ask": [{"q": "Can I use two pieces of evidence?", "a": "Yes! Give each one its own For example, then explain."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, notice what helps Despereaux keep going. When an author shows what gives a character strength, that’s a theme clue. For example, a runner wants to quit, but she hears her friends cheering, so she finishes the race. The lesson might be: friends help you keep going. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Use more or er, but never both. For example: My backpack is heavier than yours. Not more heavier. And good is special: good, better, best. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll build non words yourself. Read what the word means, find the base word, then put non in front. For example: a pan that food does not stick to. Stick is the base word. Non plus stick is nonstick.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four words from Chapters 43 and 44. Read each sentence, flip the card, and then match each word to its meaning. Here’s a tip: say the word in your own sentence. For example, if the word is drowsy: After the long car ride, I felt drowsy.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll build comparing words. Two things? Add er. Three or more? Add est. For example: My cup is full. Your cup is fuller. Grandpa’s cup is the fullest of all.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll find the first syllable in long words. Find the two consonants in the middle, and split between them. For example, button. Two t’s in the middle. Split them: but, ton. The first syllable is but. Then you’ll explain closed syllables in your own words.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 43 and 44. Read the Pause and Think question first. It’s at the end of Chapter 43, when Cook shouts, Who’s there? Stop there and say your answer out loud. Then read Chapter 44.",
      "Read the question first. Then read Chapters 43 and 44 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud how much Despereaux weighs, and how heavy his spool is. Then answer the two questions in full sentences. When you tell how a character feels, give a reason. For example: Ella felt proud because she finally learned to ride her bike.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you found evidence for your theme. Today, you’ll put it all together in a paragraph: your theme, your evidence, and a sentence that explains it. Here’s one about The Three Little Pigs: The story teaches that hard work pays off. The wolf can’t blow down the brick house. This shows that doing the hard thing keeps you safe. Watch Clara try it.",
      "Tap Opti: today’s goal and listen. Then find Draft on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 13, 3, sorted(glob.glob(PR + 'lesson-13-[1-4]-*.html')))
    write('lesson-13-3.json', D)
