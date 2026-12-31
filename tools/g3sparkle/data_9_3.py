#!/usr/bin/env python3
"""Lesson 9.3 DATA (Refresh 1): The Tale of Despereaux, Chapters 12-13. Book details checked in
Planning docs/despereaux_ocr.txt, Chapters 12-13 only (lines 1183-1391). What the guards say the rats will do is not
quoted or retold. Scripts follow the five writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W9 = day1(9)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "develop",
 "carryLids": ["9.1", "9.2"], "carryTitle": "Your character’s problem so far",
 "connector": "Last time, Despereaux said no at his trial, and you decided who helps your character. Today Despereaux is led to the dungeon stairs, and you plan the moment when everything goes wrong.",
 "transcripts": {"welcome": "Welcome back! Last time, Despereaux said no to the whole Mouse Council, and the threadmaster tied a red thread around his neck. Today two hooded mice lead him away. Here’s something to watch for: Despereaux wants help from his family. Does he get it?"},
 "glossary": W9["glossary"] + [{"w": "adieu", "m": "the French word for farewell"}, {"w": "hood", "m": "a cloth that covers the head"}],
 "sayWords": ["farewell", "unbearable", "perfidy", "trembling"],
 "notes": dict(W9["notes"], vocab=[["farewell", "goodbye, often for a long time"], ["unbearable", "too hard or sad to stand"],
                                   ["perfidy", "turning against someone who trusted you"], ["trembling", "shaking because you are scared or cold"]]),
 "dol": {
  "a": {"raw": "lucys cat sleeps on tylers bed",
        "fixed": "<strong>L</strong>ucy<strong>’s</strong> cat sleeps on <strong>T</strong>yler<strong>’s</strong> bed<strong>.</strong>",
        "why": "Lucy and Tyler are names, so they need capitals. The cat belongs to Lucy and the bed belongs to Tyler, so both get an apostrophe and s. The sentence ends with a period."},
  "b": {"raw": "the clocks hands pointed to noon",
        "fixed": "<strong>T</strong>he clock<strong>’s</strong> hands pointed to noon<strong>.</strong>",
        "why": "The sentence starts with a capital. The hands belong to the clock, so it’s clock’s. The sentence ends with a period."}},
 "hints": {
  "sfill1": {"h1": "The letter before the y in study is d, a consonant. Change the y to i, then add ed.", "why": "study + ed = studied."},
  "sfill2": {"h1": "The letter before the y in happy is p, a consonant. Change the y to i, then add ly.", "why": "happy + ly = happily."},
  "sfill3": {"h1": "The letter before the y in heavy is v, a consonant. Change the y to i, then add est.", "why": "heavy + est = heaviest."},
  "sfill4": {"h1": "The ending is ing. Does the y change before ing?", "why": "dry + ing = drying. The y stays before ing."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Despereaux’s heart does when he hears the answer.", "journal-q3": "… and tell which one hurts Despereaux the most, and why."},
 "virtue": {"name": "courage", "title": "Courage Watch: Was it brave?", "items": [
   {"t": "Despereaux tries hard not to tremble in front of his mother.", "ok": True, "why": "He is scared, but he tries hard not to shake in front of her."},
   {"t": "Despereaux asks if he can tell the princess what happened to him.", "ok": True, "why": "He still thinks about her, even on his way to the dungeon, and he asks out loud."},
   {"t": "Furlough says, “Rules are rules,” and won’t let his brother go.", "ok": False, "why": "Following the crowd is the easy choice. It would take courage to help his brother."}]},
 "since": {"reveal": {"9.2": "She says “adieu,” the French word for farewell. The author says that word promises nothing."}},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "At the end of Chapter 14, a very loud voice speaks in the dark dungeon. Who do you think it is?",
  "opts": ["The biggest rat in the dungeon", "A person who works in the dungeon", "Another mouse"]},
 "wordgame": dict(W9["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>disunite</b>?", "opts": ["unite", "sunite"], "a": 0, "why": "dis + unite. Unite means come together, so disunite means split apart.", "miss": {"1": "Sunite isn’t a word. Cover just the d, i, s at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>disregard</b> mean?", "opts": ["to not pay attention to", "to look at closely"], "a": 0, "why": "dis + regard. Regard means pay attention to, so disregard means the opposite.", "miss": {"1": "Regard means pay attention to. Dis means the opposite. Which choice is the opposite?"}},
   {"title": "Pick the word", "q": "Which word means <b>not organized, a big mess</b>?", "opts": ["disorganized", "organized"], "a": 0, "why": "dis + organized. Dis means not.", "miss": {"1": "Organized means neat and in order. Which word has the prefix that means not?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>courage</b>?", "opts": ["discover", "discourage"], "a": 1, "why": "dis + courage. To discourage someone is to take their courage away.", "miss": {"0": "Cover the dis in discover. Cover is left, not courage."}},
   {"title": "Change y to i?", "q": "<b>spy</b> + ed. Which spelling is right?", "opts": ["spyed", "spied"], "a": 1, "why": "The letter before the y is p, a consonant. So the y changes to i: spied.", "miss": {"0": "Look at the letter before the y. It’s p, a consonant. What happens to the y?"}},
   {"title": "Change y to i?", "q": "<b>silly</b> + est. Which spelling is right?", "opts": ["silliest", "sillyest"], "a": 0, "why": "The letter before the y is l, a consonant. So the y changes to i: silliest.", "miss": {"1": "The letter before the y is l, a consonant. The y changes to i."}},
   {"title": "Change y to i?", "q": "<b>noisy</b> + ly. Which spelling is right?", "opts": ["noisyly", "noisily"], "a": 1, "why": "The letter before the y is s, a consonant. So the y changes to i: noisily.", "miss": {"0": "The letter before the y is s, a consonant. Does the y stay or change?"}},
   {"title": "Keep the y?", "q": "<b>destroy</b> + ed. Which spelling is right?", "opts": ["destroyed", "destroied"], "a": 0, "why": "The letter before the y is o, a vowel. So the y stays: destroyed.", "miss": {"1": "The letter before the y is o. That’s a vowel. When a vowel comes before the y, the y stays."}}])),
 "miss": {"match": VOCAB_MISS_W9C,
  "spot": {"mspot1": "Cover the dis in dish. Only h is left, and that’s not a word. Try the other one.",
           "mspot2": "Cover the dis in distance. Tance is left, and that’s not a word. Try the other one.",
           "mspot3": "Cover the dis in disk. Only k is left, and that’s not a word. Try the other one.",
           "mspot4": "Cover the dis in discuss. Cuss is left, but discuss doesn’t mean not cuss. Try the other one.",
           "gspot1": "That one has no apostrophe. Guards with just an s means more than one guard. Which one shows the hood belongs to the guard?",
           "gspot2": "That one has no apostrophe. Which one shows the smile belongs to Pea?",
           "gspot3": "That one has no apostrophe. Which one shows the heart belongs to the mouse?",
           "gspot4": "That one has no apostrophe. Which one shows the candle belongs to Gregory?"}},
 "guess": [
  {"id": "ww", "q": "Which worst moment is a surprise?", "opts": [
   {"t": "Wren is sad.", "ok": False, "why": "That’s a feeling, not something that happens. What event could make everything go wrong?"},
   {"t": "The bulldozer comes a day early.", "ok": True, "why": "Yes! Nobody expected it. Now Wren has to act fast, and the reader holds their breath."},
   {"t": "Wren goes home after school.", "ok": False, "why": "That happens every day. What would be a surprise that makes things worse?"}]}],
 "demo": {"title": "Clara plans the worst moment", "doc": "Then something bad happens.", "moves": [
   {"who": "clara", "act": "none", "say": "I need the moment when everything goes wrong. I wrote: Then something bad happens."},
   {"who": "opti", "act": "highlight", "find": "something bad", "say": "What exactly happens? Make it a surprise. In the book, Despereaux finds out his own brother is one of the guards."},
   {"who": "clara", "act": "replace", "find": "Then something bad happens.", "text": "On Thursday, a day early, a bulldozer rumbles up to the garden.", "say": "On Thursday, a day early, a bulldozer rumbles up to the garden."},
   {"who": "opti", "act": "none", "say": "Oh no! Nobody was ready. What does Wren do? How does she feel?"},
   {"who": "clara", "act": "type", "find": "up to the garden.", "text": "\nWren runs out and stands in front of the tomato plants, all alone. Her heart pounds.", "say": "Wren runs out and stands in front of the tomato plants, all alone. Her heart pounds."},
   {"who": "opti", "act": "highlight", "find": "all alone", "say": "That’s the moment everything goes wrong. Readers will hold their breath to see what happens next."}],
  "end": "Now it’s your turn. Write the moment when everything goes wrong for your character. Tell what happens and how they feel.",
  "ask": {"who": "clara", "q": "How will your character feel in the worst moment?", "opts": [
   {"t": "Scared", "reply": "Show it with their body, like Wren’s pounding heart."},
   {"t": "Alone", "reply": "Like Despereaux at the top of the dungeon stairs. Who just left them?"},
   {"t": "Angry", "reply": "Okay. What does your character do with their hands, or their voice?"},
   {"t": "I’m not sure yet", "reply": "Picture the moment. What would you feel if it happened to you?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "When everything goes wrong", "glasses": ["capital", "endmark", "i", "repeat"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "When everything goes wrong", "min": 50, "items": [
   "I wrote what happens when everything goes wrong.", "It’s a surprise, not something that happens every day.", "I showed how my character feels."],
  "next": "Next time, you’ll put your whole story plan together."},
 "helper": {"idle": W9["helper"]["idle"], "spots": [s for s in W9["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Stories Are Light", "My Word Study Week", "Courage Watch")] + [
   {"find": "What Good Readers", "say": "Despereaux wants help from his family. Watch what his mother and Furlough do."},
   {"find": "Morphology", "say": "Cover the dis. If a real word is left, it’s the prefix. If not, it’s just letters."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Look for the apostrophe before the s. That’s the one that shows who owns it."},
   {"find": "Spelling", "say": "Look at the ending. Is it ing? Then the y stays. If not, check the letter before the y."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s when Despereaux finds out who is under a hood."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about who might be down in a castle dungeon."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 12 and 13. Tell what each character says or does."},
   {"find": "Writer", "say": "Make it something that happens, not just a feeling. Then show how your character feels about it.",
    "ask": [{"q": "Does it have to be really bad?", "a": "It has to be the worst moment in your story. It can be small, like losing something important."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, keep asking what Despereaux wants. Then watch closely: does he get it? For example, a boy wants a turn on the swing, so he asks nicely, but the other kid just keeps swinging. He wanted something, and he didn’t get it. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Look for two names that should show who owns something. Each one needs a capital letter, and an apostrophe and s. For example, the coat that belongs to Ben is Ben’s coat. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Some words start with d, i, s, but dis isn’t a prefix there. Cover the dis. If a real word is left, it’s the prefix. For example, disco. Cover the dis, and you get co. That’s not a word, so disco doesn’t have the prefix dis.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four new words from Chapters 12 and 13. First, read each sentence and flip its card. Then match each word to its meaning. One of them, perfidy, is a word the author asks you about, right in the book! If you get stuck, think about what is happening to Despereaux right then.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Each row has the same words written two ways. Tap the one that shows who owns something the right way. Look for the apostrophe before the s. For example, a bike that belongs to Grandpa is Grandpa’s bike.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll add endings to words that end in y, and then explain the rule. For example, busy plus ly. The letter before the y is s, a consonant, so the y changes to i: busily. And remember, the y always stays before ing.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 12 and 13. Read the Pause and Think question first. It’s in Chapter 13, when Despereaux finds out who is under one of the hoods. Stop there and say your answer out loud. Then read to the end of the chapter.",
      "Read the question first. Then read Chapters 12 and 13 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud how Despereaux’s mother says goodbye. Then answer the two questions in full sentences. When you name characters, tell what each one does. For example: Kim passed the ball, and Leo kicked it into the goal.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll plan the moment when everything goes wrong. In the book, Despereaux finds out his own brother is one of the guards taking him to the dungeon. Nobody saw that coming. For example, a turtle who is scared of water might be sitting on a log, and the log starts to float away. Watch Clara plan Wren’s worst moment.",
      "Tap Opti: today’s goal and listen. Then find Develop on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 9, 3, sorted(glob.glob(PR + 'lesson-9-[1-4]-*.html')))
    write('lesson-9-3.json', D)
