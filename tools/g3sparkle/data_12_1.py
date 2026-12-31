#!/usr/bin/env python3
"""Lesson 12.1 DATA (Refresh 1, week 12 Day 1): The Tale of Despereaux, Chapters 31-32 (Mig takes Gregory his
lunch). Book details checked in Planning docs/despereaux_ocr.txt, Chapters 31-32 only (lines 3137-3289). The
dungeon's "blood and muck" isn't repeated. Scripts follow the five writing rules; examples are never answers on the
page or in the word game. Week 12 glossary, notes, word game and helper live here (Days 2-4 copy them). Writer's
Workshop: Revise the setting (Wren, from weeks 8-11)."""
import sys, os, io, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
W11 = day1(11)
GL = ["capital", "endmark", "i", "andthen"]
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "revise",
 "carryLids": ["11.4"], "carryTitle": "Your revised story",
 "connector": "Last week, Mig came to the castle, and you revised your story for cause and effect. This week Mig carries a tray down into the dungeon, and you make your setting come alive.",
 "transcripts": {"welcome": "Welcome back! Last week, Mig tried job after job, until Cook sent her down to the dungeon. This week, she carries Gregory’s lunch down the dark stairs. Here’s something to watch for: what would you hear down there, and why doesn’t Mig hear it?"},
 "glossary": [
  {"w": "setting", "m": "where and when a story happens"},
  {"w": "dialogue", "m": "the words characters say out loud in a story"},
  {"w": "quotation marks", "m": "the marks “ and ” that go around the exact words someone says"},
  {"w": "base word", "m": "a word all by itself, before any parts are added, like help in helpful"},
  {"w": "suffix", "m": "a word part added to the end of a word, like ful in helpful"},
  {"w": "syllable", "m": "a beat in a word: won-der-ful has three"},
  {"w": "revise", "m": "to make your writing better by changing it"},
  {"w": "jailer", "m": "the person who guards a jail or dungeon"}],
 "sayWords": ["ominous", "ferocious", "admiringly", "foolish"],
 "notes": {
  "wgrd": "Good readers notice the setting: where and when a story happens, and how it makes them feel.",
  "vocab": [["ominous", "making you feel that something bad will happen"], ["ferocious", "very fierce and wild"],
            ["admiringly", "in a way that shows you think someone is great"], ["foolish", "silly; not wise"]],
  "wordParts": "A suffix goes on the end of a base word and changes its meaning: ful (full of), less (without), ly (in a way), er (one who), est (the most), ment (the act of).",
  "grammar": "Put quotation marks around the exact words someone says. The first spoken word gets a capital. Commas and end marks go inside the closing marks: “Let’s go,” said Sam.",
  "spelling": "To spell a long word, spell the base word, then the suffix. Ful has one l. Less and ness end in two s’s."},
 "dol": {
  "a": {"raw": "let’s go now said mom",
        "fixed": "<strong>“L</strong>et’s go now<strong>,”</strong> said <strong>M</strong>om<strong>.</strong>",
        "why": "Quotation marks go around the words Mom says, and the first word starts with a capital. A comma goes inside the closing marks, because said comes after. Mom is used as a name, so it needs a capital. The sentence ends with a period."},
  "b": {"raw": "time for bed said grandma",
        "fixed": "<strong>“T</strong>ime for bed<strong>,”</strong> said <strong>G</strong>randma<strong>.</strong>",
        "why": "Quotation marks go around the words Grandma says, and the first word starts with a capital. A comma goes inside the closing marks, because said comes after. Grandma is used as a name, so it needs a capital. The sentence ends with a period."}},
 "hints": {
  "mfill1": {"h1": "Cover the ful at the end of helpful. Type the word that’s left.", "why": "help + ful = helpful, full of help."},
  "mfill2": {"h1": "Cover the ly at the end of quickly. Type the word that’s left.", "why": "quick + ly = quickly, in a quick way."},
  "mfill3": {"h1": "Cover the er at the end of teacher. Type the word that’s left.", "why": "teach + er = teacher, one who teaches."},
  "mfill4": {"h1": "Cover the est at the end of darkest. Type the word that’s left.", "why": "dark + est = darkest, the most dark."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell why Mig doesn’t hear any of those sounds.", "journal-q3": "… and tell what Gregory dreams of."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "When Gregory sneezes, Mig shouts, “Bless you, bless you.”", "ok": True, "why": "She wishes him well, even though she shouts it."},
   {"t": "Gregory warns Mig to beware of the rats.", "ok": True, "why": "He’s looking out for her, so she won’t get hurt."},
   {"t": "Hidden under Mig’s skirts, Roscuro plans his revenge on Gregory.", "ok": False, "why": "He wants to hurt the old man who once kept him out of trouble."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 33, Roscuro talks to Mig on the stairs. What do you think he wants?",
  "opts": ["To get her help with a plan", "To be her friend", "To eat her lunch"]},
 "wordgame": dict(W11["wordgame"], title="The Candle’s Light",
  sub="Mig carries one candle up the dark stairs. Every right answer lights another step.",
  winWeek="You lit the whole stairway, all the way to the top. Gor!",
  items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>boldly</b>?", "opts": ["boldl", "bold"], "a": 1, "why": "bold + ly. Boldly means in a bold way.", "miss": {"0": "Boldl isn’t a word. Cover the ly. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>harmful</b> mean?", "opts": ["full of harm", "without harm"], "a": 0, "why": "harm + ful. Ful means full of, so harmful means full of harm.", "miss": {"1": "Without is what less means. This word ends in ful. What does ful mean?"}},
   {"title": "Pick the word", "q": "Which word means <b>one who farms</b>?", "opts": ["farming", "farmer"], "a": 1, "why": "farm + er. The suffix er can mean one who.", "miss": {"0": "Farming ends in ing. That tells what someone is doing. Which one means one who?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>slow</b>?", "opts": ["slowest", "slogan"], "a": 0, "why": "slow + est. Slowest means the most slow.", "miss": {"1": "Slogan starts with s, l, o, but slow isn’t hiding inside it."}},
   {"title": "Which spelling is right?", "q": "Which word means <b>full of use</b>?", "opts": ["useful", "usefull"], "a": 0, "why": "use + ful. The suffix ful has only one l.", "miss": {"1": "Count the l’s at the end. The suffix ful has only one."}},
   {"title": "Which spelling is right?", "q": "Which word means <b>without a home</b>?", "opts": ["homeles", "homeless"], "a": 1, "why": "home + less. The suffix less ends in two s’s.", "miss": {"0": "Count the s’s at the end. The suffix less ends in two."}},
   {"title": "Which spelling is right?", "q": "Which word means <b>the act of amazing</b>?", "opts": ["amazment", "amazement"], "a": 1, "why": "amaze + ment. Ment starts with a consonant, so the e in amaze stays.", "miss": {"0": "Spell the base word first: a, m, a, z, e. Did the e get lost?"}},
   {"title": "Which spelling is right?", "q": "Which word means <b>full of doubt</b>?", "opts": ["doubtfull", "doubtful"], "a": 1, "why": "doubt + ful. The suffix ful has only one l.", "miss": {"0": "Count the l’s at the end. The suffix ful has only one."}}])),
 "miss": {"match": VOCAB_MISS_W12A,
  "sort": {"“It’s dark,” said Mig.": "Check it again: quotation marks on both sides, a comma inside, and Mig has a capital. Is anything wrong?",
           "Gregory said, “Give it here.”": "Check it again: a comma after said, quotation marks around the words, and a capital G in Give. Is anything wrong?",
           "“Who said that?” asked Mig.": "Check it again: a question keeps its question mark, inside the closing marks. Is anything wrong?",
           "“Gregory is done,” he said.": "Check it again: quotation marks on both sides, and a comma inside. He isn’t a name, so it stays small. Is anything wrong?",
           "“Beware of them.” said Gregory.": "Look at the mark before the closing quotation marks. When said comes after, what mark goes there?",
           "“gor,” said Mig.": "Look at the first word Mig says. What does the first spoken word need?",
           "Mig said “I will be a princess.”": "Look right after said. What mark goes there before the talking starts?",
           "“Bless you, said Mig.": "Find where Mig stops talking. Is there a closing quotation mark?",
           "thankful": "Cover the end of the word. Thank is the base word. What suffix is left?",
           "joyful": "Cover the end of the word. Joy is the base word. What suffix is left?",
           "graceful": "Cover the end of the word. Grace is the base word. What suffix is left?",
           "endless": "Cover the end of the word. End is the base word. What suffix is left?",
           "spotless": "Cover the end of the word. Spot is the base word. What suffix is left?",
           "helpless": "Cover the end of the word. Help is the base word. What suffix is left?",
           "payment": "Cover the end of the word. Pay is the base word. What suffix is left?",
           "movement": "Cover the end of the word. Move is the base word. What suffix is left?",
           "shipment": "Cover the end of the word. Ship is the base word. What suffix is left?"}},
 "guess": [
  {"id": "morph", "reveal": "#morphNotice", "q": "In the word skillful, which part is the suffix?", "opts": [
   {"t": "ful", "ok": True, "why": "Yes! Skill is the base word, and ful is the suffix. Skillful means full of skill."},
   {"t": "skill", "ok": False, "why": "Skill is a word all by itself. That’s the base word. Which part is added to the end?"},
   {"t": "ski", "ok": False, "why": "Ski is a word, but cover it and llful is left. That’s not a suffix. Look at the end."}]},
  {"id": "gram", "reveal": "#gramNotice", "q": "Which one is punctuated right?", "opts": [
   {"t": "“I’m hungry,” said Max.", "ok": True, "why": "Yes! Quotation marks around the words, a comma inside, and Max has a capital."},
   {"t": "“I’m hungry” said Max.", "ok": False, "why": "Look between hungry and the closing marks. What’s missing?"},
   {"t": "“I’m hungry,” said max.", "ok": False, "why": "Look at the name. What does a name always need?"}]},
  {"id": "spell", "reveal": "#spellNotice", "q": "Which is the right spelling for full of truth?", "opts": [
   {"t": "truthful", "ok": True, "why": "Yes! truth + ful. The suffix ful has only one l."},
   {"t": "truthfull", "ok": False, "why": "Count the l’s at the end. The suffix ful has only one."},
   {"t": "truthfil", "ok": False, "why": "Say the end slowly: ful. Which letter makes that middle sound?"}]},
  {"id": "ww", "q": "Which one shows the setting?", "opts": [
   {"t": "Wren stood in the garden.", "ok": False, "why": "We know where she is, but we can’t see, hear or smell anything. Which one has details?"},
   {"t": "Wren stood among the sunflowers while bees hummed and the wet dirt smelled sweet.", "ok": True, "why": "Yes! You can see the sunflowers, hear the bees and smell the dirt."},
   {"t": "Wren was very happy.", "ok": False, "why": "That tells a feeling, but not where she is. Which one shows the place?"}]}],
 "demos": [
  {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "thoughtful", "end": "Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "ful", "say": "Here’s a long word: thoughtful. Look at the end. See the f, u, l? Cover it with your finger. Thought is left, and thought is a real word."},
   {"who": "opti", "act": "replace", "find": "thoughtful", "text": "thought + ful", "say": "So the word has two parts: the base word thought, plus the suffix ful."},
   {"who": "opti", "act": "type", "find": "thought + ful", "text": "\n= full of thought", "say": "Ful means full of. So thoughtful means full of thought. A thoughtful friend thinks about how you feel."}]},
  {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
   "doc": "The dungeon was quiet, but it was not quiet in a good way. It was quiet in an ominous way.\nWhat’s happening: Mig carries a tray down into the dark dungeon.",
   "end": "Here’s the trick. Look for clue words that tell you if a word is good or bad. Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "ominous", "say": "Here’s a new word: ominous. It’s about the dungeon."},
   {"who": "opti", "act": "highlight", "find": "not quiet in a good way", "say": "The author says the dungeon is quiet, but not in a good way. So ominous is not a good kind of quiet. Something feels wrong."},
   {"who": "opti", "act": "highlight", "find": "dark dungeon", "say": "It’s a dark dungeon, full of rats. When a place is quiet and dark and wrong, you feel like something bad is coming."},
   {"who": "opti", "act": "type", "find": "the dark dungeon.", "text": "\nominous = making you feel that something bad will happen", "say": "So ominous means making you feel that something bad will happen."}]},
  {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "Let’s plant beans said Wren.\nMason asked what are you doing",
   "end": "Find the exact words someone says. Put quotation marks around them. Then check the capital and the comma.", "moves": [
   {"who": "clara", "act": "none", "say": "My characters are talking here. But you can’t tell where the talking starts and stops."},
   {"who": "opti", "act": "highlight", "find": "Let’s plant beans", "say": "What does Wren say, exactly? Let’s plant beans. Those words go inside quotation marks. Said comes after, so a comma goes inside the closing marks."},
   {"who": "clara", "act": "replace", "find": "Let’s plant beans said Wren.", "text": "“Let’s plant beans,” said Wren.", "say": "Let’s plant beans, said Wren. Now you can see Wren’s exact words."},
   {"who": "opti", "act": "highlight", "find": "Mason asked what are you doing", "say": "Now Mason. This time, asked comes first. Put a comma after asked. Then the quotation marks, and a capital W, because it’s the first word he says."},
   {"who": "clara", "act": "replace", "find": "Mason asked what are you doing", "text": "Mason asked, “What are you doing?”", "say": "Mason asked, What are you doing? And his question mark goes inside the marks."}]},
  {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "punishment",
   "end": "Spell the base word first. Then spell the suffix. A long word is just two parts you already know.", "moves": [
   {"who": "opti", "act": "highlight", "find": "ment", "say": "Here’s a long word: punishment. Three beats: pun, ish, ment. Look at the end. That’s the suffix ment."},
   {"who": "opti", "act": "replace", "find": "punishment", "text": "punish + ment", "say": "So the parts are punish plus ment."},
   {"who": "opti", "act": "type", "find": "punish + ment", "text": "\np-u-n-i-s-h + m-e-n-t", "say": "First I spell punish: p, u, n, i, s, h. Then I spell ment: m, e, n, t. Put them together, and that’s punishment."}]}],
 "clues": {
  "ferocious": {"lead": "Gregory has just eaten a whole chicken leg, bones and all.", "clue": [
    {"t": "You eats the bones", "ok": True, "why": "Yes! Mig is amazed that Gregory chews up the bones, like a wild animal would."},
    {"t": "said Mig", "ok": False, "why": "That tells who is talking. Look for what Gregory does that seems so wild."},
    {"t": "Not forgotten", "ok": False, "why": "That’s Gregory saying he didn’t forget the bones. Look for what Mig says he does with them."}],
   "mean": [
    {"t": "Very fierce and wild", "ok": True, "why": "Yes! Check the card."},
    {"t": "Very sleepy", "ok": False, "why": "Gregory is chewing bones. Does that sound sleepy? Look at your clue."},
    {"t": "Very polite", "ok": False, "why": "Eating bones isn’t about good manners. Look at your clue."}]},
  "admiringly": {"lead": "Mig thinks eating the bones is amazing.", "clue": [
    {"t": "bones and all", "ok": True, "why": "Yes! Gregory eats the bones, too, and Mig thinks that’s wonderful."},
    {"t": "Mig watched him", "ok": False, "why": "That tells who is watching. Look for what Gregory does that impresses her."},
    {"t": "another piece of chicken", "ok": False, "why": "That tells what he eats. Look for the part that amazes Mig."}],
   "mean": [
    {"t": "In a way that shows you think someone is great", "ok": True, "why": "Yes! Check the card."},
    {"t": "In an angry way", "ok": False, "why": "Mig is amazed, not mad. Look at your clue."},
    {"t": "In a bored way", "ok": False, "why": "Mig keeps watching, because she thinks it’s wonderful. Look at your clue."}]},
  "foolish": {"lead": "Mig has just told Gregory her deepest wish.", "clue": [
    {"t": "So you aim to be a princess", "ok": True, "why": "Yes! Gregory thinks a serving girl’s wish to be a princess is silly."},
    {"t": "everyone has", "ok": False, "why": "That tells who has one. Look for the dream Gregory is talking about."},
    {"t": "Well", "ok": False, "why": "Well is just how Gregory starts talking. Look for the dream itself."}],
   "mean": [
    {"t": "Silly; not wise", "ok": True, "why": "Yes! Check the card."},
    {"t": "Very smart", "ok": False, "why": "Gregory doesn’t think it’s a smart dream. Look at your clue."},
    {"t": "Scary", "ok": False, "why": "The dream isn’t scary to Gregory. Look at your clue."}]}},
 "rules": {
  "morph": {"rule": "A suffix goes on the end of a base word and changes what it means. Find the base word first.", "ex": "thought + ful = thoughtful"},
  "vocab": {"rule": "Look for clue words that tell you if a word is good or bad.", "ex": "ominous → not quiet in a good way"},
  "gram": {"rule": "Put quotation marks around the exact words. Commas and end marks go inside the closing marks.", "ex": "“Let’s plant beans,” said Wren."},
  "spell": {"rule": "Spell the base word, then the suffix. Ful has one l. Less ends in two s’s.", "ex": "punish + ment = punishment"}},
 "demo": {"title": "Clara brings her garden to life", "doc": "Wren went to the garden.", "moves": [
   {"who": "clara", "act": "none", "say": "This is the start of my story. Wren went to the garden."},
   {"who": "opti", "act": "highlight", "find": "the garden", "say": "Which garden? What does it look like? What does it sound like, or smell like? The book does this. The author doesn’t just say Mig went to the dungeon. She tells you what you would hear if you stood down there."},
   {"who": "clara", "act": "none", "say": "Hmm. It’s behind the school. There are tomato vines on the fence. And it smells like dirt after the rain."},
   {"who": "clara", "act": "replace", "find": "Wren went to the garden.", "text": "Wren went to the garden behind the school, where tomato vines climbed the fence and the dirt smelled like rain.", "say": "Wren went to the garden behind the school, where tomato vines climbed the fence and the dirt smelled like rain."},
   {"who": "opti", "act": "highlight", "find": "the dirt smelled like rain", "say": "Now I can see the vines and smell the dirt. Your reader is standing right there with Wren."}],
  "end": "Now it’s your turn. Pick one place in your story. Add something your reader can see, and something they can hear or smell.",
  "ask": {"who": "clara", "q": "Which sense will you add to your setting?", "opts": [
   {"t": "Something to see", "reply": "Good. Pick colors and shapes your reader can picture."},
   {"t": "Something to hear", "reply": "Nice. Is it loud, like a bus, or quiet, like a ticking clock?"},
   {"t": "Something to smell", "reply": "Ooh. Smells make a place feel real. What would your character smell there?"},
   {"t": "I’m not sure yet", "reply": "Close your eyes and picture your character’s place. What’s the first thing you notice?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My setting details", "glasses": GL, "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My setting details", "min": 40, "items": [
   "I picked one place in my story.", "I added a detail my reader can see.", "I added a detail my reader can hear or smell."],
  "next": "Next time, you’ll use your setting to show a feeling."},
 "helper": {"idle": W11["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "Close your eyes and picture the dungeon. What would you hear?",
    "ask": [{"q": "What is a setting?", "a": "It’s where and when a story happens. The dungeon is a setting. So is the castle kitchen."}]},
   {"find": "Daily Oral", "say": "Find the exact words someone says. Those go inside quotation marks."},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Cover the suffix at the end. Is the word that’s left a real word?",
    "ask": [{"q": "What if the word that’s left isn’t a real word?", "a": "Then that ending might not be a suffix. In butterfly, if you cover ly, butterf is left. That’s not a word."}]},
   {"find": "Vocabulary", "say": "Read the What’s happening line first. Then look for clue words."},
   {"find": "Grammar", "say": "Check three things: quotation marks on both sides, a capital on the first spoken word, and a comma or end mark inside."},
   {"find": "Spelling", "say": "Cover the base word. What’s left at the end? That’s the suffix."},
   {"find": "The Candle’s Light", "say": "Read both choices out loud. You can scroll up to look at today’s rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about what Roscuro whispers at the end of Chapter 32."},
   {"find": "Kindness Watch", "say": "Ask: does this help someone, or hurt them?"},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 31 and 32. Use a detail from the book in each answer."},
   {"find": "Writer", "say": "Picture the place in your story. What would you see, hear and smell there?",
    "ask": [{"q": "Do I have to change my whole story?", "a": "Not today! Just pick one place and make it come alive."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] This week, watch the setting. The setting is where and when a story happens. Authors make a setting real with details you can see, hear and smell. For example, a story at the beach: waves crash, the sand is hot, and everything smells like sunscreen. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. This week, the sentences have talking in them. Put quotation marks around the exact words someone says. For example: Let’s eat, said Dad. The words Let’s eat go inside the marks, with a comma before the closing marks. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll take long words apart into a base word and a suffix. The suffix goes on the end and changes the meaning. For example, brightly. Cover the ly, and bright is left. Ly means in a way, so brightly means in a bright way. Watch me take one apart. Then you’ll find some base words.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll learn four words from Chapters 31 and 32. Here’s a detective trick: look for clue words that tell you if a word is good or bad. For example: The sky turned a dark, angry gray. Dark and angry tell me something bad is coming, like a storm. Watch me try ominous.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll learn how to punctuate dialogue. Dialogue is the words characters say out loud. Put quotation marks around the exact words. For example: Sam asked, Can I help? The comma goes after asked, and the words Can I help go inside the marks. Watch Clara and me fix her sentences.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll spell long words that end in a suffix. Long words look hard, but they’re just parts you already know. Spell the base word first, then the suffix. For example, punishment: punish, then ment. Watch me try it.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 31 and 32. Mig carries Gregory’s lunch down into the dungeon. Read the Pause and Think question first. It’s in Chapter 31, when Mig reaches the bottom of the stairs. Stop there and say your answer out loud. Then read on.",
      "Read the question first. Then read Chapters 31 and 32 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what Mig brings to the dungeon, and who it’s for. Then answer the two questions in full sentences. When you write about a setting, use details. For example: The gym smelled like sneakers and echoed with bouncing balls.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] This week, you’ll revise again. This time, you’ll make your setting come alive. Readers want to feel like they’re standing right there. For example, instead of, Pebble swam in the pond, try, Pebble swam through the cold, green pond, past the croaking frogs. Now you can see it and hear it. Let’s see how Clara does it.",
      "Tap Opti: today’s goal and listen. Then find Revise on the path below. That’s your step today.", "Opti: today’s goal")]}
}
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-12-1-teach-" + m["id"]

def _check_clues():
    import re, html as H
    pg = io.open(PR + 'lesson-12-1-despereaux.html', encoding='utf-8').read()
    found = set()
    for m in re.finditer(r'<div class="decode-sentence"[^>]*>(.*?)</div>', pg, re.S):
        w = re.search(r'<strong>(.*?)</strong>', m.group(1))
        if not w or w.group(1).lower() not in D["clues"]: continue
        txt = H.unescape(re.sub(r'<[^>]+>', '', m.group(1))); found.add(w.group(1).lower())
        for o in D["clues"][w.group(1).lower()]["clue"]:
            assert o["t"] in txt, 'clue choice "%s" is not in the %s sentence: %s' % (o["t"], w.group(1), txt)
    assert found == set(D["clues"]), found

if __name__ == '__main__':
    _check_clues()
    check_mail(D, 12, 1, sorted(glob.glob(PR + 'lesson-12-[1-4]-*.html')))
    write('lesson-12-1.json', D)
