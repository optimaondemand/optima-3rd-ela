#!/usr/bin/env python3
"""Lesson 10.3 DATA (Refresh 1): The Tale of Despereaux, Chapters 20-21. Book details checked in
Planning docs/despereaux_ocr.txt, Chapters 20-21 only (lines 2073-2246). The queen's death is told briefly and plainly.
Scripts follow the five writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W10 = day1(10)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "draft",
 "carryLids": ["9.3", "10.2"], "carryTitle": "Your worst moment and your middle",
 "connector": "Last time, Roscuro came upstairs and found the banquet, and you drafted your story’s middle. Today one moment changes everything, and you draft your worst moment.",
 "transcripts": {"welcome": "Welcome back! Last time, Roscuro came upstairs and found a party full of light. Today he climbs up high to get a better look, and one small moment changes everything. Here’s something to watch for: the same moment looks different to the Pea, the queen and Roscuro."},
 "glossary": W10["glossary"] + [{"w": "banquet", "m": "a big, fancy dinner party"},
                                 {"w": "chandelier", "m": "a fancy light that hangs from the ceiling, often with glass crystals"}],
 "sayWords": ["ornate", "spectacle", "merriment", "masterwork"],
 "notes": dict(W10["notes"], vocab=[["ornate", "fancy, with lots of decoration"], ["spectacle", "an amazing thing to watch"],
                                    ["merriment", "happy fun and laughing"], ["masterwork", "the very best thing someone has made"]]),
 "dol": {
  "a": {"raw": "my sister and me made soup for him",
        "fixed": "<strong>M</strong>y sister and <strong>I</strong> made soup for him<strong>.</strong>",
        "why": "The sentence starts with a capital. My sister and I do the action, so use the subject pronoun I. Him gets the soup, so him is right. The sentence ends with a period."},
  "b": {"raw": "the coach gave they new shirts on tuesday",
        "fixed": "<strong>T</strong>he coach gave <strong>them</strong> new shirts on <strong>T</strong>uesday<strong>.</strong>",
        "why": "The sentence starts with a capital. They get the shirts, so use the object pronoun them. Tuesday is a day of the week, so it needs a capital. The sentence ends with a period."}},
 "hints": {
  "sfill1": {"h1": "Peach ends in ch. Say the plural out loud. Hear the extra beat?", "why": "peach → peaches. Words that end in ch add es."},
  "sfill2": {"h1": "Baby ends in a consonant and y. Change the y to i, then add es.", "why": "baby → babies."},
  "sfill3": {"h1": "Glass ends in s. Say the plural out loud. Hear the extra beat?", "why": "glass → glasses. Words that end in s add es."},
  "sfill4": {"h1": "Candle doesn’t end in s, x, ch, sh or y. What do most words add?", "why": "candle → candles. Most words just add s."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Roscuro realizes about being a rat.", "journal-q3": "… and tell why Roscuro turned to look back at all."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Roscuro says to the queen, “I beg your pardon.”", "ok": True, "why": "He has fallen into her soup by accident, and he says sorry politely."},
   {"t": "The Pea points right at Roscuro and shouts that it’s a rat.", "ok": False, "why": "She’s telling the truth, but she isn’t thinking about how the word makes him feel."},
   {"t": "The Pea glares at Roscuro as he leaves.", "ok": False, "why": "Her look says, go back to the dark. It breaks his heart."}]},
 "since": {"reveal": {"10.2": "The Pea spots him! He hears her call him a rat, loses his grip and falls."}},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 22, Roscuro finds the queen’s spoon on the floor. What do you think he will do with it?",
  "opts": ["Put it on his head like a crown", "Give it back to the king", "Leave it there"]},
 "wordgame": dict(W10["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>misguide</b>?", "opts": ["guide", "sguide"], "a": 0, "why": "mis + guide. To misguide someone is to guide them the wrong way.", "miss": {"1": "Sguide isn’t a word. Cover the mis at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>misrule</b> mean?", "opts": ["to rule a kingdom well", "to rule a kingdom badly"], "a": 1, "why": "mis + rule. Mis means badly, so misrule means to rule badly.", "miss": {"0": "Mis means wrong, or badly. Is that ruling well, or badly?"}},
   {"title": "Pick the word", "q": "Which word means <b>to aim the wrong way</b>?", "opts": ["misaim", "aim"], "a": 0, "why": "mis + aim. If you misaim, the ball goes the wrong way.", "miss": {"1": "Aim just means to point at something. Which word has the prefix that means wrong?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>fit</b>?", "opts": ["mitten", "misfit"], "a": 1, "why": "mis + fit. A misfit is someone who doesn’t fit in, like Roscuro upstairs.", "miss": {"0": "Mitten starts with m, i, but there’s no mis. And fit isn’t hiding inside it."}},
   {"title": "Pick the plural", "q": "One <b>inch</b>, two ___. Which spelling is right?", "opts": ["inchs", "inches"], "a": 1, "why": "Inch ends in ch. Words that end in ch add es: inches.", "miss": {"0": "Inch ends in ch. Say inches out loud. Hear the extra beat?"}},
   {"title": "Pick the plural", "q": "One <b>penny</b>, two ___. Which spelling is right?", "opts": ["pennies", "pennys"], "a": 0, "why": "The letter before the y is n, a consonant. So the y changes to i, then add es: pennies.", "miss": {"1": "The letter before the y is n, a consonant. What happens to the y?"}},
   {"title": "Pick the plural", "q": "One <b>sandwich</b>, two ___. Which spelling is right?", "opts": ["sandwiches", "sandwichs"], "a": 0, "why": "Sandwich ends in ch. Words that end in ch add es: sandwiches.", "miss": {"1": "Sandwich ends in ch. Say it out loud with just s. Hard to say! What do ch words add?"}},
   {"title": "Pick the plural", "q": "One <b>horse</b>, two ___. Which spelling is right?", "opts": ["horsies", "horses"], "a": 1, "why": "Horse ends in e, not s or y. Just add s: horses.", "miss": {"0": "Horse doesn’t end in y, so there’s no y to change. Just add s."}}])),
 "miss": {"match": VOCAB_MISS_W10C,
  "spot": {"mspot1": "Cover the mis in mist. Only t is left, and that’s not a word. Try the other one.",
           "mspot2": "Cover the mis in mister. Only ter is left, and that’s not a word. Try the other one.",
           "mspot3": "Cover the mis in mission. Only sion is left, and that’s not a word. Try the other one.",
           "mspot4": "Cover the mis in misty. Only ty is left, and that’s not a word. Try the other one.",
           "gspot1": "Read it out loud: Her shouted. The Pea is doing the shouting, so use a subject pronoun.",
           "gspot2": "Read it out loud: stared at he. Roscuro gets stared at, so use an object pronoun.",
           "gspot3": "Read it out loud: loved she. The Pea gets loved, so use an object pronoun.",
           "gspot4": "Read it out loud: Them stopped. The minstrels do the stopping, so use a subject pronoun."}},
 "guess": [
  {"id": "ww", "q": "Which one slows down the worst moment?", "opts": [
   {"t": "The bulldozer came, and Wren was scared.", "ok": False, "why": "That tells it fast. We don’t see, hear or feel anything. Which one slows it down?"},
   {"t": "The ground shook under Wren’s sneakers. The bulldozer growled closer. Her heart pounded.", "ok": True, "why": "Yes! We feel the ground, hear the bulldozer and feel her heart. It’s slowed down."},
   {"t": "Then the bulldozer came and then it was bad and then Wren ran.", "ok": False, "why": "Three thens make it rush by. Which one lets us see, hear and feel it?"}]}],
 "demo": {"title": "Clara slows down the worst moment", "doc": "On Thursday, a bulldozer came.", "moves": [
   {"who": "clara", "act": "none", "say": "This is the worst moment in my story. On Thursday, a bulldozer came. But it goes by so fast!"},
   {"who": "opti", "act": "highlight", "find": "a bulldozer came", "say": "The worst moment is the most important part, so slow it down. The book does that too. When Roscuro falls, the author stops to tell us the word rat, and how ugly it sounds to him."},
   {"who": "clara", "act": "replace", "find": "On Thursday, a bulldozer came.", "text": "On Thursday, a day early, a yellow bulldozer rumbled up to the garden fence.", "say": "On Thursday, a day early, a yellow bulldozer rumbled up to the garden fence."},
   {"who": "opti", "act": "none", "say": "Now I can see it and hear it. What does Wren feel in her body?"},
   {"who": "clara", "act": "type", "find": "garden fence.", "text": "\nThe ground shook under her sneakers. Her heart pounded.", "say": "The ground shook under her sneakers. Her heart pounded."},
   {"who": "opti", "act": "none", "say": "And what does she do?"},
   {"who": "clara", "act": "type", "find": "Her heart pounded.", "text": "\nWren ran and stood in front of the tomato plants, all alone.", "say": "Wren ran and stood in front of the tomato plants, all alone."}],
  "end": "Now it’s your turn. Write the moment when everything goes wrong. Tell what your character sees, hears and feels.",
  "ask": {"who": "clara", "q": "What will your character hear in the worst moment?", "opts": [
   {"t": "A loud noise", "reply": "Good. Use a sound word, like rumbled or crashed."},
   {"t": "Someone’s voice", "reply": "Nice. Write exactly what they say, in quotation marks."},
   {"t": "Nothing at all", "reply": "Ooh. Silence can be scary. Tell us how quiet it gets."},
   {"t": "I’m not sure yet", "reply": "Close your eyes and picture the moment. What is the first sound you notice?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My worst moment", "glasses": ["capital", "endmark", "i"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My worst moment", "min": 60, "items": [
   "I told what my character sees or hears.", "I told what my character feels, in their body.", "I slowed it down, so it isn’t just one sentence."],
  "next": "Next time, you’ll draft your ending and read your whole story out loud."},
 "helper": {"idle": W10["helper"]["idle"], "spots": [s for s in W10["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Up to the Light", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Pick one character at the banquet. What do they see, and how do they feel?"},
   {"find": "Morphology", "say": "Cover the mis. Is a real word left? If not, mis is just letters."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit?"},
   {"find": "Grammar", "say": "Read both sentences out loud. Your ear will help you hear the right one."},
   {"find": "Spelling", "say": "Look at the last letters. Ends in s, x, ch or sh? Ends in a consonant and y?"},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s in Chapter 20, when the Pea shouts."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about how much Roscuro wants something beautiful."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 20 and 21. Find the word the Pea shouts, and the look she gives him."},
   {"find": "Writer", "say": "Slow it down. What does your character see? Hear? Feel in their body?",
    "ask": [{"q": "How long should the worst moment be?", "a": "Longer than one sentence! Three or four sentences let your reader feel it."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, one moment changes everything at the banquet. Try telling it three ways: the way the Pea would tell it, the way the queen would, and the way Roscuro would. For example, when a ball breaks a window, the kid who threw it, the person inside and the person who owns the window each tell it differently. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Check every pronoun. Does it do the action, or get it? Here’s a trick: say the pronoun by itself with the verb. Me made soup? No. I made soup. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Some words start with m, i, s, but mis isn’t a prefix there. Cover the mis. If a real word is left, it’s the prefix. For example, miser. Cover the mis, and you get er. That’s not a word, so miser doesn’t have the prefix mis.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four new words from Chapters 20 and 21. First, read each sentence and flip its card. Then match each word to its meaning. If you get stuck, picture the banquet: the music, the lights, the soup.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Each row has two sentences. Read both out loud, and tap the one with the right pronoun. For example: Us went home, or We went home? We does the going, so we is right.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll write plurals, and then explain the rule. Look at how each word ends. For example, beach ends in ch, so I add es: beaches. Fairy ends in a consonant and y, so I change the y to i and add es: fairies.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 20 and 21. Read the Pause and Think question first. It’s in Chapter 20, when the Pea shouts from the table. Stop there and say your answer out loud. Then read Chapter 21. Something very sad happens to the queen.",
      "Read the question first. Then read Chapters 20 and 21 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud where Roscuro lands when he falls. Then answer the two questions in full sentences. When a word hurts a character, tell why. For example: The word baby hurt Sam’s feelings, because he wanted to be big.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll draft the worst moment, and you’ll slow it down. The worst moment is the most important part, so don’t rush it. Tell what your character sees, hears and feels. For example, instead of, Pebble fell in the pond, try, The log tipped. Cold water rushed up to Pebble’s neck. He couldn’t feel the bottom. Watch Clara slow hers down.",
      "Tap Opti: today’s goal and listen. Then find Draft on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 10, 3, sorted(glob.glob(PR + 'lesson-10-[1-4]-*.html')))
    write('lesson-10-3.json', D)
