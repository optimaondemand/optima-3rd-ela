#!/usr/bin/env python3
"""Lesson 8.2 DATA (Refresh 1): The Tale of Despereaux, Chapters 3-4. Book details checked in
Planning docs/despereaux_ocr.txt, Chapters 3-4 only (lines 292-494). Scripts follow the five writing rules; examples are
never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W8 = day1(8)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "seed",
 "carryLids": ["8.1"], "carryTitle": "Your character ideas",
 "connector": "Last time, you met Despereaux and wrote three character ideas. Today Despereaux finds something he loves, and you’ll give your character a name and a look.",
 "transcripts": {"welcome": "Welcome back! Last time, you met Despereaux, a tiny mouse born with his eyes open. Today his brother and sister try to teach him how to be a regular mouse. Here’s something to watch for: what does Despereaux love more than crumbs?"},
 "glossary": W8["glossary"] + [{"w": "stained glass", "m": "colored glass pieces put together to make a picture in a window"},
                                {"w": "scurry", "m": "to run with quick, short steps"}],
 "sayWords": ["scurried", "instructed", "brilliant", "nearsighted"],
 "notes": dict(W8["notes"], vocab=[["scurried", "ran with quick, short steps"], ["instructed", "told someone how to do something"],
                                   ["brilliant", "very bright"], ["nearsighted", "not able to see things clearly unless they are close"]]),
 "dol": {
  "a": {"raw": "my sister has two pet mouses named pip and kit",
        "fixed": "<strong>M</strong>y sister has two pet <strong>mice</strong> named <strong>P</strong>ip and <strong>K</strong>it<strong>.</strong>",
        "why": "My starts the sentence, and Pip and Kit are names, so they need capitals. More than one mouse is mice. The sentence ends with a period."},
  "b": {"raw": "jake brushed his teeths before bed",
        "fixed": "<strong>J</strong>ake brushed his <strong>teeth</strong> before bed<strong>.</strong>",
        "why": "Jake is a name, so it needs a capital. Teeth already means more than one tooth, so it doesn’t add s. The sentence ends with a period."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Merlot does after that.", "journal-q3": "… and tell what the princess says to her father about the mouse."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Merlot shows Despereaux how to nibble paper, so he can learn to be a mouse.", "ok": True, "why": "She’s trying to help her little brother, even if it isn’t what he wants."},
   {"t": "Merlot runs to tell their parents that something is not right with Despereaux.", "ok": False, "why": "She doesn’t ask him why he loves the book. She runs off to tell on him."},
   {"t": "The Princess Pea asks her papa to play music for the scared little mouse.", "ok": True, "why": "She sees he’s shaking, and she wants to help him feel better. That’s kind."}]},
 "since": {"reveal": {"8.1": "He gets distracted! He stares at the colored light, and then he reads the book Merlot wants him to eat."}},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 5, the Princess Pea gets a close look at Despereaux. What do you think she will do?",
  "opts": ["Scream and call for help", "Be kind to him", "Ask the king to catch him"]},
 "wordgame": dict(W8["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>spotless</b>?", "opts": ["spotl", "spot"], "a": 1, "why": "spot + less. Spotless means without a spot, so it’s very clean.", "miss": {"0": "Spotl isn’t a word. Cover the less at the end. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>sunless</b> mean?", "opts": ["without sun", "full of sun"], "a": 0, "why": "sun + less. Less means without.", "miss": {"1": "Ful means full of. Less means something else. Think of sleepless: without sleep."}},
   {"title": "Pick the word", "q": "Which word means <b>without breath</b>?", "opts": ["breathy", "breathless"], "a": 1, "why": "breath + less. After a long race, you might be breathless.", "miss": {"0": "Breathy doesn’t end in less. Which one has the ending that means without?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>bottom</b>?", "opts": ["bottomless", "button"], "a": 0, "why": "bottom + less. A bottomless pit has no bottom!", "miss": {"1": "Button starts with some of the same letters, but bottom isn’t hiding inside it."}},
   {"title": "Drop the e?", "q": "<b>use</b> + ing. Which spelling is right?", "opts": ["useing", "using"], "a": 1, "why": "Ing starts with a vowel, so the silent e drops: using.", "miss": {"0": "Ing starts with i, a vowel. What happens to the silent e before a vowel ending?"}},
   {"title": "Drop the e?", "q": "<b>carve</b> + ed. Which spelling is right?", "opts": ["carved", "carveed"], "a": 0, "why": "Ed starts with a vowel, so the silent e drops: carved.", "miss": {"1": "Ed starts with e, a vowel. The silent e drops, so there’s only one e."}},
   {"title": "Drop the e?", "q": "<b>rude</b> + est. Which spelling is right?", "opts": ["rudeest", "rudest"], "a": 1, "why": "Est starts with a vowel, so the silent e drops: rudest.", "miss": {"0": "Est starts with e, a vowel. Drop the silent e first."}},
   {"title": "Keep the e?", "q": "<b>wise</b> + ly. Which spelling is right?", "opts": ["wisely", "wisly"], "a": 0, "why": "Ly starts with a consonant, so the e stays: wisely.", "miss": {"1": "Ly starts with l. That’s a consonant. Does the e drop or stay?"}}])),
 "miss": {"match": VOCAB_MISS_W8B,
  "morph": {"helpless": "Cover the less. Help is left. Which meaning says without help?",
            "painless": "Cover the less. Pain is left. Which meaning says without pain?",
            "colorless": "Cover the less. Color is left. Which meaning is about having no color?",
            "speechless": "Cover the less. Speech is left. Speech is talking. Which meaning is about not being able to talk?"},
  "spot": {"gspot1": "Does that word mean more than one? Look for the noun that ends in s.",
           "gspot2": "Does that word mean more than one? Look for the noun that ends in s.",
           "gspot3": "Does that word mean more than one? Look for the noun that ends in s.",
           "gspot4": "Does that word mean more than one? Look for the noun that ends in s.",
           "spell1": "Take off the ed. What’s left? Did that base word end in a silent e? Try another one.",
           "spell2": "Take off the ing. What’s left? Did that base word end in a silent e? Try another one.",
           "spell3": "Take off the est. What’s left? Did that base word end in a silent e? Try another one.",
           "spell4": "Take off the ed. What’s left? Did that base word end in a silent e? Try another one."}},
 "guess": [
  {"id": "ww", "q": "Which sentence helps you picture Wren?", "opts": [
   {"t": "Wren is nice.", "ok": False, "why": "Nice is a feeling word. Can you see nice? Which one shows what she looks like?"},
   {"t": "Wren has dirt on her sneakers and a leaf in her hair.", "ok": True, "why": "Yes! You can see her sneakers and her hair. Now she’s a real person in your head."},
   {"t": "Wren is in third grade.", "ok": False, "why": "That tells about her, but you can’t picture her yet. Which one shows what you’d see?"}]}],
 "demo": {"title": "Clara helps you picture Wren", "doc": "Wren is a girl.\nShe is nice.", "moves": [
   {"who": "clara", "act": "none", "say": "I picked Wren. I wrote two sentences about her. Wren is a girl. She is nice."},
   {"who": "opti", "act": "highlight", "find": "She is nice.", "say": "Nice doesn’t help me picture her. The author tells us Despereaux is tiny, with huge ears. What does Wren look like?"},
   {"who": "clara", "act": "replace", "find": "She is nice.", "text": "She has a long braid with leaves stuck in it.", "say": "She has a long braid with leaves stuck in it."},
   {"who": "clara", "act": "type", "find": "leaves stuck in it.", "text": "\nThere’s always dirt on her sneakers.", "say": "And there’s always dirt on her sneakers."},
   {"who": "opti", "act": "none", "say": "Now I can see her! What does she do that shows she’s different?"},
   {"who": "clara", "act": "type", "find": "dirt on her sneakers.", "text": "\nShe hums to the tomato plants so they won’t feel lonely.", "say": "She hums to the tomato plants so they won’t feel lonely."},
   {"who": "opti", "act": "highlight", "find": "She hums to the tomato plants", "say": "A name, a look, and something she does. Now Wren feels like a real character."}],
  "end": "Now it’s your turn. Give your character a name. Write how they look, and one thing they do that shows they’re different.",
  "ask": {"who": "clara", "q": "What will you name your character?", "opts": [
   {"t": "A real name, like Wren", "reply": "Nice. Say it out loud. Does it sound like your character?"},
   {"t": "A funny name", "reply": "Fun! Despereaux has an unusual name too."},
   {"t": "A name that means something", "reply": "Great idea! Despereaux’s mother picked his name because of how she felt."},
   {"t": "I’m not sure yet", "reply": "Try three names out loud. Pick the one that fits best."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My character", "glasses": ["capital", "endmark", "i", "repeat"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My character", "min": 40, "items": [
   "I gave my character a name.", "I wrote 2 sentences about how they look.", "I wrote 1 thing they do that shows they’re different."],
  "next": "Next time, you’ll show how other characters react to yours."},
 "helper": {"idle": W8["helper"]["idle"], "spots": [s for s in W8["helper"]["spots"] if s.get("find") in ("Daily Oral", "Up to the Music", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Watch what Despereaux does when the other mice want him to scurry or nibble. What does he do instead?"},
   {"find": "Poetry", "say": "Read it slowly the first time. Then read it again, like you’re telling a little kid about two mice."},
   {"find": "Morphology", "say": "Cover the less. Say the word that’s left. Then say without in front of it."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Look for the noun that means more than one. It usually ends in s."},
   {"find": "Spelling", "say": "Take the ending off each word. Did the base word end in a silent e?"},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s in the library."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about how the princess acted when she first saw him."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 3 and 4. Use because to tell why."},
   {"find": "Writer", "say": "Close your eyes and picture your character. What do you see first?",
    "ask": [{"q": "Do I have to use my starred idea?", "a": "That’s the best place to start. If you changed your mind, pick another idea from your list."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Good readers keep collecting clues about a character. Today, watch what Despereaux does, and what he loves. For example, if a girl in a story stops to pet every dog she sees, you know she loves animals, even if the author never says so. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Look for a noun that means more than one. Remember, a few nouns change in the middle instead of adding s. For example, one woman, two women. And names always get capital letters. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the suffix less means without. Today you’ll match each less word to what it means. Here’s a trick: cover the less, say the word that’s left, then say without in front of it. For example, cordless. Cover the less, and you get cord. A cordless phone works without a cord.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four new words from Chapters 3 and 4. First, read each sentence and flip its card. Then match each word to its meaning. Here’s a tip: sometimes the author explains a word right after it, with the words that is. For example: The owl was nocturnal; that is, it was awake all night.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll find the plural noun in each sentence. Look for a noun that means more than one. It usually ends in s. For example: The goats ate the grass. Goats ends in s, and it means more than one goat. Then you’ll explain plurals in your own words.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll find the word that dropped its silent e. Take the ending off each word. Then ask: did the base word end in a silent e? For example, biked. Take off the ed, and you have bike, with a silent e. So biked dropped its e.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 3 and 4. Read the Pause and Think question first. It’s the part in the library, when Despereaux sees the first words in a book. Stop there and say your answer out loud. Then keep reading, and find out where the sweet sound comes from.",
      "Read the question first. Then read Chapters 3 and 4 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what Furlough and Merlot try to teach Despereaux. Then answer the two questions in full sentences. When you tell why a character does something, use because. For example: Max hid under the bed because he was scared of the thunder.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you picked an unusual character. Today you’ll give your character a name and a look. This book tells us Despereaux is tiny, with huge ears, before we know much else. For example, instead of, My dog is cute, try, My dog has one floppy ear and one ear that sticks straight up. Now your reader can see him. Watch Clara help you picture Wren.",
      "Tap Opti: today’s goal and listen. Then find Seed Ideas on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 8, 2, sorted(glob.glob(PR + 'lesson-8-[1-4]-*.html')))
    write('lesson-8-2.json', D)
