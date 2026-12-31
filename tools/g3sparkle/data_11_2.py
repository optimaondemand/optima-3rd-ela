#!/usr/bin/env python3
"""Lesson 11.2 DATA (Refresh 1): The Tale of Despereaux, Chapters 26-27. Book details checked in
Planning docs/despereaux_ocr.txt, Chapters 26-27 only (lines 2566-2713). Uncle's insults aren't quoted. Scripts follow
the five writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W11 = day1(11)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "revise",
 "carryLids": ["10.2", "10.3", "11.1"], "carryTitle": "Your draft and your first revision",
 "connector": "Last time, you met Miggery Sow and her vicious circle, and you added a cause to your story. Today Mig sees something that changes her, and you link your events.",
 "transcripts": {"welcome": "Welcome back! Last time, you met Miggery Sow and her hard life with Uncle. Today, on her seventh birthday, Mig sees something glowing in the field. Here’s something to watch for: what causes Mig to feel hope for the very first time?"},
 "glossary": W11["glossary"] + [{"w": "horizon", "m": "where the land seems to meet the sky"},
                                 {"w": "rhymed verse", "m": "a poem where the ends of lines sound alike"}],
 "sayWords": ["horizon", "daintily", "slumbering", "nonsense"],
 "notes": dict(W11["notes"], vocab=[["horizon", "the line far away where the land seems to meet the sky"], ["daintily", "in a small, careful, delicate way"],
                                    ["slumbering", "sleeping, or quietly waiting to wake up"], ["nonsense", "silly talk that doesn’t make sense"]]),
 "dol": {
  "a": {"raw": "the dogs barks at the mail carrier on monday",
        "fixed": "<strong>T</strong>he dogs <strong>bark</strong> at the mail carrier on <strong>M</strong>onday<strong>.</strong>",
        "why": "The sentence starts with a capital. Dogs is more than one, so the verb has no s: bark. Monday is a day of the week, so it needs a capital. The sentence ends with a period."},
  "b": {"raw": "our teacher read to us on friday",
        "fixed": "<strong>O</strong>ur teacher <strong>reads</strong> to us on <strong>F</strong>riday<strong>.</strong>",
        "why": "The sentence starts with a capital. Teacher is one, so the verb gets an s: reads. Friday is a day of the week, so it needs a capital. The sentence ends with a period."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Mig does with her hand when she feels it.", "journal-q3": "… and tell what Uncle puts on his own head."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "The Pea waves to Mig and calls out, “Hello!”", "ok": True, "why": "She says hello to a girl she has never met."},
   {"t": "The Pea gets upset that Mig doesn’t wave back, because she is a princess.", "ok": False, "why": "She thinks Mig should wave just because she’s a princess. That’s not thinking about Mig."},
   {"t": "Uncle laughs at Mig’s wish to be a princess.", "ok": False, "why": "He makes fun of the thing she hopes for most."}]},
 "since": {"reveal": {"11.1": "It’s the royal family! They glitter so brightly that Mig thinks for a moment it’s the sun."}},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 28, a soldier knocks on Uncle’s door. Why do you think he comes?",
  "opts": ["To take the kettle and spoons", "To bring Mig a present", "To ask for directions"]},
 "wordgame": dict(W11["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>fondness</b>?", "opts": ["fondn", "fond"], "a": 1, "why": "fond + ness. Fondness is the state of being fond of something, or liking it.", "miss": {"0": "Fondn isn’t a word. Cover the ness. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>rudeness</b> mean?", "opts": ["being rude", "being polite"], "a": 0, "why": "rude + ness. Rudeness is the state of being rude.", "miss": {"1": "Cover the ness. Rude is left. Is that rude, or polite?"}},
   {"title": "Pick the word", "q": "Which word means <b>the state of being smooth</b>?", "opts": ["smoothly", "smoothness"], "a": 1, "why": "smooth + ness = smoothness.", "miss": {"0": "Smoothly ends in ly. That tells how something is done. Which one ends in ness?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>ripe</b>?", "opts": ["ripeness", "ripple"], "a": 0, "why": "ripe + ness. Ripeness is how ripe a fruit is.", "miss": {"1": "Ripple starts with r, i, p, but ripe isn’t hiding inside it."}},
   {"title": "Owner or more than one?", "q": "The nest belongs to the <b>robin</b>. Which is right?", "opts": ["the robins nest", "the robin’s nest"], "a": 1, "why": "The robin owns the nest, so add an apostrophe and s.", "miss": {"0": "Who owns the nest? The robin. An owner needs an apostrophe."}},
   {"title": "Owner or more than one?", "q": "There are lots of them. Which is right for more than one <b>pumpkin</b>?", "opts": ["lots of pumpkins", "lots of pumpkin’s"], "a": 0, "why": "Lots of pumpkins just means more than one. No apostrophe.", "miss": {"1": "The pumpkins don’t own anything. A plural has no apostrophe."}},
   {"title": "Owner or more than one?", "q": "The leash belongs to the <b>puppy</b>. Which is right?", "opts": ["the puppy’s leash", "the puppys leash"], "a": 0, "why": "The puppy owns the leash, so add an apostrophe and s.", "miss": {"1": "Who owns the leash? The puppy. An owner needs an apostrophe."}},
   {"title": "Owner or more than one?", "q": "There are two of them. Which is right for more than one <b>basket</b>?", "opts": ["two basket’s", "two baskets"], "a": 1, "why": "Two baskets just means more than one. No apostrophe.", "miss": {"0": "The baskets don’t own anything. A plural has no apostrophe."}}])),
 "miss": {"match": VOCAB_MISS_W11B,
  "morph": {"kindness": "Cover the ness. Kind is left. Which meaning is about being kind?",
            "fairness": "Cover the ness. Fair is left. Which meaning is about being fair?",
            "illness": "Cover the ness. Ill is left. Ill means sick. Which meaning is about being sick?",
            "stillness": "Cover the ness. Still is left. Still means not moving. Which meaning fits?"},
  "spot": {"gspot1": "Mig is one girl. When the subject is one, the verb usually gets an s.",
           "gspot2": "Knights is more than one. When the subject is more than one, the verb has no s.",
           "gspot3": "The princess is one girl. When the subject is one, the verb usually gets an s.",
           "gspot4": "Uncle is one man. When the subject is one, the verb usually gets an s.",
           "spell1": "The legs belong to the horse. An owner needs an apostrophe and s.",
           "spell2": "Two crowns just means more than one. The crowns don’t own anything, so no apostrophe.",
           "spell3": "The kettle belongs to Uncle. An owner needs an apostrophe and s.",
           "spell4": "Many knights just means more than one. They don’t own anything here, so no apostrophe."}},
 "guess": [
  {"id": "ww", "q": "Which pair of events is linked, so one causes the next?", "opts": [
   {"t": "Wren made posters. The sky was blue.", "ok": False, "why": "The blue sky didn’t happen because of the posters. Which pair is linked?"},
   {"t": "Mason tore down the posters, so nobody knew about the garden.", "ok": True, "why": "Yes! Tearing down the posters causes nobody to know. The first event causes the second."},
   {"t": "Wren ate lunch. Then she had math.", "ok": False, "why": "Those just happen in order. Lunch doesn’t cause math. Which pair is linked?"}]}],
 "demo": {"title": "Clara links her events", "doc": "Mason tore down the posters.\nOn Thursday, the bulldozer came.", "moves": [
   {"who": "clara", "act": "none", "say": "Here are two events from my middle. They just sit there, one after the other."},
   {"who": "opti", "act": "highlight", "find": "Mason tore down the posters.", "say": "What happened because Mason tore them down? In the book, one thing leads to the next. The queen dies, so the king makes soup against the law, so the soldier comes for Mig."},
   {"who": "clara", "act": "none", "say": "Oh! Because the posters were gone, nobody knew the garden was in danger."},
   {"who": "clara", "act": "replace", "find": "Mason tore down the posters.", "text": "Mason tore down the posters, so nobody knew the garden was in danger.", "say": "Mason tore down the posters, so nobody knew the garden was in danger."},
   {"who": "opti", "act": "none", "say": "And because nobody knew, what happens when the bulldozer comes?"},
   {"who": "clara", "act": "replace", "find": "On Thursday, the bulldozer came.", "text": "So on Thursday, when the bulldozer came, Wren had to face it all alone.", "say": "So on Thursday, when the bulldozer came, Wren had to face it all alone."}],
  "end": "Now it’s your turn. Find two events that sit next to each other in your story. Link them, so the first one causes the second.",
  "ask": {"who": "clara", "q": "Which two events will you link?", "opts": [
   {"t": "The beginning and the problem", "reply": "Good. What causes the problem to start?"},
   {"t": "The troublemaker and the worst moment", "reply": "Nice. How does the troublemaker make the worst moment happen?"},
   {"t": "The worst moment and the ending", "reply": "Ooh. What does the worst moment cause your character to do?"},
   {"t": "I’m not sure yet", "reply": "Read your middle out loud. After each event, ask: and because of that, what happened?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My linked events", "glasses": W11["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My linked events", "min": 40, "items": [
   "I picked two events next to each other.", "I showed how the first event causes the second.", "I used so, because or because of that."],
  "next": "Next time, you’ll add more cause-and-effect words to your story."},
 "helper": {"idle": W11["helper"]["idle"], "spots": [s for s in W11["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Mig’s Wish", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Find what Mig sees. Then find how it makes her feel. The first one causes the second."},
   {"find": "Poetry", "say": "Say the last word of each line out loud. Which ones sound alike?"},
   {"find": "Morphology", "say": "Cover the ness. Say the word that’s left. Then add the state of being."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Read the subject first. One, or more than one? Then pick the verb."},
   {"find": "Spelling", "say": "Ask: does it own something? Then it needs an apostrophe."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s in Chapter 26."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about the law the king made in Chapter 23."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 26 and 27. Find the feeling Mig has for the first time."},
   {"find": "Writer", "say": "After an event, ask: and because of that, what happened?",
    "ask": [{"q": "Can I add a new sentence?", "a": "Yes! Sometimes you need a new sentence to show what an event caused."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, something causes Mig to change. Watch what she sees on her birthday, and how it makes her feel. For example, you see a rainbow after a gloomy day, and suddenly you feel cheerful. The rainbow is the cause, and the cheerful feeling is the effect. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Find the subject first, then check the verb. For example: The boys run fast. Boys is more than one, so run has no s. And days of the week start with a capital letter. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, ness means the state of being. Today you’ll match each ness word to what it means. Here’s a trick: cover the ness, say the word that’s left, then say being in front of it. For example, gladness. Cover the ness: glad. Gladness means being glad.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four new words from Chapters 26 and 27. First, read each sentence and flip its card. Then match each word to its meaning. Here’s a tip: picture the scene. For example: The tiny kitten tiptoed across the piano keys. I can picture it stepping softly.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll pick the verb that agrees with its subject. Read the subject first. Is it one, or more than one? For example: The bird sings. One bird, so sings gets an s. Then you’ll explain the rule in your own words.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll pick the right spelling. Ask: does it show who owns something? Then it gets an apostrophe and s. Does it just mean more than one? Then no apostrophe. For example, the coach’s whistle, but three coaches.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 26 and 27. Read the Pause and Think question first. It’s in Chapter 26, when the royal family rides past Mig in the field. Stop there and say your answer out loud. Then read Chapter 27, when Mig tells Uncle her wish.",
      "Read the question first. Then read Chapters 26 and 27 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what Mig sees in the field. Then answer the two questions in full sentences. When you tell how something changes a character, tell what caused it. For example: The new kitten made Leo smile again, because he had been lonely.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you added a cause to one part of your story. Today, you’ll link two events, so the first one causes the second. For example, instead of, It rained. Pebble stayed home, try, It rained so hard that the pond flooded, so Pebble stayed home. Now one event leads to the next. Watch Clara link hers.",
      "Tap Opti: today’s goal and listen. Then find Revise on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 11, 2, sorted(glob.glob(PR + 'lesson-11-[1-4]-*.html')))
    write('lesson-11-2.json', D)
