#!/usr/bin/env python3
"""Lesson 10.2 DATA (Refresh 1): The Tale of Despereaux, Chapters 18-19. Book details checked in
Planning docs/despereaux_ocr.txt, Chapters 18-19 only (lines 1908-2072). The prisoner's confession (he traded his
daughter) is told only as "a secret he is ashamed of". Scripts follow the five writing rules; examples are never
answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W10 = day1(10)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "draft",
 "carryLids": ["9.4", "10.1"], "carryTitle": "Your plan and your beginning",
 "connector": "Last time, you met Roscuro, a rat who fell in love with light, and you wrote your story’s beginning. Today Roscuro goes upstairs, and you draft your middle.",
 "transcripts": {"welcome": "Welcome back! Last time, Roscuro saw a match and fell in love with light. Today he visits the new prisoner, and then he climbs upstairs for the very first time. Here’s something to watch for: how does the castle look to a rat who has only ever seen the dark?"},
 "glossary": W10["glossary"] + [{"w": "banquet", "m": "a big, fancy dinner party"},
                                 {"w": "free verse", "m": "a poem with no rhyme"}],
 "sayWords": ["longingly", "enchanted", "glimmered", "tapestries"],
 "notes": dict(W10["notes"], vocab=[["longingly", "in a way that shows you want something very much"], ["enchanted", "filled with delight, as if under a spell"],
                                    ["glimmered", "shone with a small, flickering light"], ["tapestries", "big cloths with pictures sewn in, hung on walls"]]),
 "dol": {
  "a": {"raw": "him and me found the keys on monday",
        "fixed": "<strong>H</strong>e and <strong>I</strong> found the keys on <strong>M</strong>onday<strong>.</strong>",
        "why": "He and I do the action, so use subject pronouns. Monday is a day of the week, so it needs a capital. The sentence ends with a period."},
  "b": {"raw": "grandpa told we a story on friday",
        "fixed": "<strong>G</strong>randpa told <strong>us</strong> a story on <strong>F</strong>riday<strong>.</strong>",
        "why": "The sentence starts with a capital. We get the story, so use the object pronoun us. Friday is a day of the week, so it needs a capital. The sentence ends with a period."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Botticelli told Roscuro the cloth would do.", "journal-q3": "… and tell what Roscuro decides he will never do again."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Roscuro tells the prisoner he has come to keep him company, but he really wants the red cloth.", "ok": False, "why": "He pretends to care, so he can take something. That’s a trick, not kindness."},
   {"t": "Roscuro pulls the red cloth away, even though the prisoner says it’s all he has.", "ok": False, "why": "He takes the one warm thing the man has left."},
   {"t": "Upstairs, Roscuro says he will never make a prisoner suffer again.", "ok": True, "why": "The light changes him, and he wants to stop hurting people."}]},
 "since": {"reveal": {"10.1": "He takes the red cloth! But when he looks at it, he knows what he really wants is the light."}},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 20, Roscuro climbs onto the chandelier to watch the party. What do you think will happen?",
  "opts": ["Someone spots him", "He enjoys the whole party", "He goes back downstairs"]},
 "wordgame": dict(W10["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>misspend</b>?", "opts": ["sspend", "spend"], "a": 1, "why": "mis + spend. To misspend money is to spend it the wrong way.", "miss": {"0": "Sspend isn’t a word. Cover just the m, i, s at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>misdeed</b> mean?", "opts": ["a wrong thing someone did", "a kind thing someone did"], "a": 0, "why": "mis + deed. A deed is something you do. A misdeed is a wrong thing you do.", "miss": {"1": "Mis means wrong. Is a misdeed a kind thing, or a wrong thing?"}},
   {"title": "Pick the word", "q": "Which word means <b>to give someone wrong facts</b>?", "opts": ["inform", "misinform"], "a": 1, "why": "mis + inform. To inform is to give facts, so misinform is to give wrong facts.", "miss": {"0": "Inform means to give facts. Which word has the prefix that means wrong?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>time</b>?", "opts": ["mistime", "mistake"], "a": 0, "why": "mis + time. To mistime a jump is to jump at the wrong time.", "miss": {"1": "Cover the mis in mistake. Take is left, not time."}},
   {"title": "Pick the plural", "q": "One <b>tax</b>, two ___. Which spelling is right?", "opts": ["taxes", "taxs"], "a": 0, "why": "Tax ends in x. Words that end in x add es: taxes.", "miss": {"1": "Tax ends in x. Say taxes out loud. Hear the extra beat?"}},
   {"title": "Pick the plural", "q": "One <b>bunny</b>, two ___. Which spelling is right?", "opts": ["bunnys", "bunnies"], "a": 1, "why": "The letter before the y is n, a consonant. So the y changes to i, then add es: bunnies.", "miss": {"0": "The letter before the y is n, a consonant. What happens to the y?"}},
   {"title": "Pick the plural", "q": "One <b>kite</b>, two ___. Which spelling is right?", "opts": ["kites", "kitees"], "a": 0, "why": "Kite doesn’t end in s, x, ch, sh or y. Just add s: kites.", "miss": {"1": "Kite already ends in e. Just add s."}},
   {"title": "Pick the plural", "q": "One <b>dress</b>, two ___. Which spelling is right?", "opts": ["dresss", "dresses"], "a": 1, "why": "Dress ends in s. Words that end in s add es: dresses.", "miss": {"0": "Three s’s in a row? Dress ends in s, so it adds es."}}])),
 "miss": {"match": VOCAB_MISS_W10B,
  "morph": {"misplace": "Cover the mis. Place is left. Which meaning is about putting something in the wrong place?",
            "misuse": "Cover the mis. Use is left. Which meaning is about using something the wrong way?",
            "mislead": "Cover the mis. Lead is left, like a leader. Which meaning is about leading someone the wrong way?",
            "misunderstand": "Cover the mis. Understand is left. Which meaning is about getting the wrong idea?"},
  "spot": {"gspot1": "Who gets the action here? Gregory holds someone. Tap the word for the one who gets held.",
           "gspot2": "Roscuro does the pulling. Tap the word for the thing that gets pulled.",
           "gspot3": "The rat does the watching. Tap the word for the one who gets watched.",
           "gspot4": "Roscuro does the seeing. Tap the word for the ones he had never seen.",
           "spell1": "Bench ends in ch. Say it out loud. Can you hear an extra beat at the end?",
           "spell2": "Pony ends in a consonant and y. What happens to the y?",
           "spell3": "Knight ends in t. It doesn’t end in s, x, ch, sh or y. What do most words add?",
           "spell4": "Dish ends in sh. Say it out loud. Can you hear an extra beat at the end?"}},
 "guess": [
  {"id": "ww", "q": "Which one shows the problem getting harder?", "opts": [
   {"t": "Mason was mean to Wren.", "ok": False, "why": "That tells us he was mean, but we can’t see it or hear it. Which one shows what he does?"},
   {"t": "“Nobody reads these,” Mason said. He ripped a poster off the wall.", "ok": True, "why": "Yes! We hear Mason and we see what he does. Now the problem is harder."},
   {"t": "Wren had a hard day.", "ok": False, "why": "That tells us, but nothing happens. Which one shows it?"}]}],
 "demo": {"title": "Clara lets us hear her characters", "doc": "Middle: Grandpa Joe helps with posters. Mason tears them down.", "moves": [
   {"who": "clara", "act": "none", "say": "Here’s the middle of my plan. Grandpa Joe helps with posters. Mason tears them down."},
   {"who": "opti", "act": "highlight", "find": "Grandpa Joe helps with posters.", "say": "Turn that plan line into a scene. Show us what they do, so we can see it happen."},
   {"who": "clara", "act": "replace", "find": "Middle: Grandpa Joe helps with posters.", "text": "Wren and Grandpa Joe taped SAVE OUR GARDEN posters all down the hall.", "say": "Wren and Grandpa Joe taped Save Our Garden posters all down the hall."},
   {"who": "opti", "act": "highlight", "find": "Mason tears them down.", "say": "Now let us hear Mason. When a character talks, the reader feels like they’re right there. Remember Botticelli in Chapter 17? We know just what he thinks, because we hear him."},
   {"who": "clara", "act": "replace", "find": "Mason tears them down.", "text": "“Nobody reads these,” Mason said. He ripped one off the wall.", "say": "Nobody reads these, Mason said. He ripped one off the wall."},
   {"who": "opti", "act": "none", "say": "Ouch. And how does Wren feel?"},
   {"who": "clara", "act": "type", "find": "off the wall.", "text": "\nWren’s face got hot. She picked up the torn poster and held it tight.", "say": "Wren’s face got hot. She picked up the torn poster and held it tight."}],
  "end": "Now it’s your turn. Write the middle of your story. Show the helper and the troublemaker, and let one of them talk.",
  "ask": {"who": "clara", "q": "Who will talk in your middle part?", "opts": [
   {"t": "The helper", "reply": "Good. What do they say that helps?"},
   {"t": "The troublemaker", "reply": "Ooh. What do they say that makes things worse?"},
   {"t": "My character", "reply": "Nice. What does your character say back?"},
   {"t": "I’m not sure yet", "reply": "Pick one person in the scene. What is one thing they would say out loud?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My middle: it gets harder", "glasses": ["capital", "endmark", "i"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My middle: it gets harder", "min": 60, "items": [
   "I showed my helper doing something.", "I showed my troublemaker making the problem harder.", "One character talks, with quotation marks."],
  "next": "Next time, you’ll draft the worst moment, and slow it down."},
 "helper": {"idle": W10["helper"]["idle"], "spots": [s for s in W10["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Up to the Light", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Roscuro has only seen the dark dungeon. Imagine seeing bright windows and gold for the very first time."},
   {"find": "Poetry", "say": "Picture a dark, crowded train station. Then picture pale petals on a wet, black branch."},
   {"find": "Morphology", "say": "Cover the mis. Say the word that’s left. Then add wrong to it."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Find who does the action first. The object pronoun is the one who gets it."},
   {"find": "Spelling", "say": "Say the plural out loud. Look at the last letters of the word."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s at the end of Chapter 18."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about how loud and busy the party is."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 18 and 19. Find what Roscuro thinks when he looks at the cloth."},
   {"find": "Writer", "say": "Let one character talk. Put their words inside quotation marks.",
    "ask": [{"q": "Where do the quotation marks go?", "a": "Around the words the character says out loud, like this: “Nobody reads these,” Mason said."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, Roscuro goes upstairs for the first time. The king sees his banquet hall every day, so it’s ordinary to him. But Roscuro has only seen the dark. For example, if you’ve never seen snow, your first snowy morning feels like magic. Someone who shovels it every day just sees work. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Watch the pronouns again. If someone gets the action, use me, him, her, us or them. For example: The coach called us over. And days of the week start with a capital letter. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, mis means wrong. Today you’ll match each mis word to what it means. Here’s a trick: cover the mis, say the word that’s left, then add the word wrong. For example, misspell. Cover the mis, and you get spell. Misspell means spell wrong.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four new words from Chapters 18 and 19. First, read each sentence and flip its card. Then match each word to its meaning. Here’s a tip: look at the words right next to the new word. For example: The puppy wagged and wiggled and yipped. Wagged and yipped help you picture wiggled.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll find the object pronoun in each sentence. First, find who does the action. Then find the pronoun that gets it. For example: The teacher thanked her. The teacher does the thanking. Her gets thanked, so her is the object pronoun. Then you’ll explain it in your own words.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll pick the right spelling for plurals. Say the word out loud and look at how it ends. For example, pass. It ends in s, so I add es: passes. I can hear the extra beat.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 18 and 19. Read the Pause and Think question first. It’s at the end of Chapter 18, when Roscuro drags the red cloth back to his nest. Stop there and say your answer out loud. Then read Chapter 19, and go upstairs with him.",
      "Read the question first. Then read Chapters 18 and 19 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what Roscuro takes from the prisoner. Then answer the two questions in full sentences. When you tell how a place looks to a character, give details. For example: To Ava, the new school looked huge, with long halls and a hundred doors.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you wrote your beginning. Today you’ll draft the middle, where the problem gets harder. The best way is to let us see and hear it. Show what the characters do, and let one of them talk. For example, instead of, The crab was mean to Pebble, try, The crab snapped his claws. Scaredy-turtle, he said. Watch Clara turn her plan into a scene.",
      "Tap Opti: today’s goal and listen. Then find Draft on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 10, 2, sorted(glob.glob(PR + 'lesson-10-[1-4]-*.html')))
    write('lesson-10-2.json', D)
