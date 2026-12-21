#!/usr/bin/env python3
"""Lesson 3.2 DATA (Refresh 1): Chapter 4, The Museum Thieves. Book details checked in
Planning docs/flat_stanley_text.txt, Chapter 4 only (lines 244-384). The "kill him" line is never quoted or
paraphrased. Scripts follow the five writing rules; examples are never answers on the page or in Mail Stanley."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W3 = day1(3)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "draft",
 "carryLids": ["2.2", "3.1"],
 "connector": "Last time, Stanley was Arthur’s kite, and you wrote the beginning of your story. Today Stanley helps catch some thieves, and you’ll write your middle.",
 "transcripts": {"welcome": "Welcome back! Last time, Stanley flew as Arthur’s kite, and it didn’t end well. Today Stanley visits the Famous Museum, and he has a big idea. Here’s something to watch for: Stanley’s feelings change a lot in this chapter. What happens each time to change them?"},
 "glossary": W3["glossary"] + [{"w": "thief", "m": "someone who steals; more than one are thieves"}, {"w": "shepherdess", "m": "a girl or woman who takes care of sheep"}],
 "sayWords": ["museum", "sneak", "frightened", "disguise"],
 "notes": dict(W3["notes"], vocab=[["museum", "a building where art or important things are kept for people to see"], ["sneak", "to move quietly so no one notices you"],
                                   ["frightened", "very scared"], ["disguise", "clothes that make you look like someone else"]]),
 "dol": {
  "a": {"raw": "you will wear this dress said mr dart",
        "fixed": "<strong>“Y</strong>ou will wear this dress<strong>,”</strong> said <strong>M</strong>r<strong>.</strong> <strong>D</strong>art<strong>.</strong>",
        "why": "His words go inside quotation marks, with a comma inside the closing mark. You starts with a capital. Mr. needs a period, and Dart is a name."},
  "b": {"raw": "i want my cowboy suit said stanley",
        "fixed": "<strong>“I</strong> want my cowboy suit<strong>,”</strong> said <strong>S</strong>tanley<strong>.</strong>",
        "why": "His words go inside quotation marks, with a comma inside the closing mark. I is always a capital, and Stanley is a name."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell which part of the plan was Mr. Dart’s idea.", "journal-q3": "… and tell what might have happened if Stanley had stayed quiet."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Mr. Dart asks Mrs. Lambchop for permission before Stanley helps.", "ok": True, "why": "He checks with Stanley’s mom first. That’s polite and respectful."},
   {"t": "Stanley puts on the shepherdess dress, even though he doesn’t like it.", "ok": True, "why": "He was a good sport. He didn’t whine. He did what the plan needed."},
   {"t": "The thieves sneak in through a trapdoor at night.", "ok": False, "why": "Sneaking in to steal paintings isn’t good manners. It’s against the law!"}]},
 "since": {"reveal": {"3.1": "Yes! Stanley hides in an empty picture frame, dressed up as a shepherdess, so he looks like a painting."}},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 5, Stanley gets tired of being flat. What do you think will happen?",
  "opts": ["Someone finds a way to make him round again", "He stays flat forever", "He gets even flatter"]},
 "wordgame": dict(W3["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>unpack</b>?", "opts": ["unp", "pack"], "a": 1, "why": "un + pack. Unpack means take things out.", "miss": {"0": "Unp isn’t a word. Cover the un at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>untrue</b> mean?", "opts": ["not true", "true again"], "a": 0, "why": "un + true. Un means not.", "miss": {"1": "Re means again. Un means something else. Think of unsafe: not safe."}},
   {"title": "Pick the word", "q": "Which word means <b>not well</b>?", "opts": ["rewell", "unwell"], "a": 1, "why": "un + well. Unwell means sick.", "miss": {"0": "Re means again. Which prefix means not?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>zip</b>?", "opts": ["unzip", "zippy"], "a": 0, "why": "un + zip. Unzip means open the zipper.", "miss": {"1": "Zippy has zip in it, but it has no prefix at the front. Which word starts with un?"}},
   {"title": "Short or long?", "q": "Which word has a long o that says its name?", "opts": ["rob", "robe"], "a": 1, "why": "Robe has a silent e, so the o says its name.", "miss": {"0": "Rob has no silent e. The b closes in the o, so it’s short."}},
   {"title": "CVC or CVCe?", "q": "Which word is CVCe?", "opts": ["cute", "cut"], "a": 0, "why": "Cute ends with a silent e, so the u says its name.", "miss": {"1": "Cut ends with t. The t closes in the u, so it’s short. That’s CVC."}},
   {"title": "Open syllable", "q": "Which word ends with the vowel, so the vowel says its name?", "opts": ["got", "go"], "a": 1, "why": "Go ends with o, so the o says its name. That’s an open syllable.", "miss": {"0": "Got ends with t. The t closes in the o, so it’s short."}},
   {"title": "What did the e do?", "q": "<b>pin</b> becomes <b>pine</b>. What did the silent e do?", "opts": ["It made no change.", "It made the i say its name."], "a": 1, "why": "Pin has a short i. Add a silent e, and pine says its name: eye.", "miss": {"0": "Say pin, then pine. Listen to the i. Did it change?"}}])),
 "miss": {"match": VOCAB_MISS_W3B,
  "morph": {"uncover": "Cover the un in uncover. Cover is left. What do you do when you take a cover off?",
            "unaware": "Cover the un in unaware. Aware means knowing. So what does un do to it?",
            "unfold": "Cover the un in unfold. Fold is left. What’s the opposite of folding?",
            "unsafe": "Cover the un in unsafe. Safe is left. Un means not, so what does unsafe mean?"},
  "spot": {"gspot1": "That word doesn’t tell who. Ask: who stared at the sheep girl?",
           "gspot2": "That word doesn’t tell who. Ask: who came up through the trapdoor?",
           "gspot3": "That word doesn’t tell who. Ask: who shouted for the police?",
           "gspot4": "That word doesn’t tell who. Ask: who rushed into the main hall?",
           "frog": "Frog has a short o, closed in by the g. Look for a silent e at the end of a word.",
           "step": "Step has a short e, closed in by the p. Look for a silent e at the end of a word.",
           "chin": "Chin has a short i, closed in by the n. Look for a silent e at the end of a word.",
           "mud": "Mud has a short u, closed in by the d. Which word ends with a silent e?",
           "crab": "Crab has a short a, closed in by the b. Which word ends with a silent e?",
           "fish": "Fish has a short i, closed in by the sh. Which word ends with a silent e?",
           "nest": "Nest has a short e, closed in by the st. Look for the word with a silent e.",
           "clap": "Clap has a short a, closed in by the p. Look for the word with a silent e.",
           "dot": "Dot has a short o, closed in by the t. Look for the word with a silent e.",
           "grin": "Grin has a short i, closed in by the n. Which word ends with a silent e?",
           "shop": "Shop has a short o, closed in by the p. Which word ends with a silent e?",
           "bus": "Bus has a short u, closed in by the s. Which word ends with a silent e?"}},
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "The big truck rumbled down the street. Which part is the subject?", "opts": [
   {"t": "The big truck", "ok": True, "why": "Yes! The big truck is what the sentence is about."},
   {"t": "rumbled down the street", "ok": False, "why": "That tells what the truck did. That’s the predicate. Which part tells who or what?"}]},
  {"id": "ww", "kind": "order", "q": "What happened first in Clara’s middle? Tap the sentences in order.",
   "items": ["First, I bent down to look closer.", "Next, I saw that one wing was sticking out funny.", "Then I ran inside to get my mom."],
   "shuffle": [2, 0, 1], "miss": "Not that one yet. What did Clara have to do before that?", "done": "That’s Clara’s middle in order: First, Next, Then."}],
 "demo": {"title": "Clara writes her middle", "doc": "I bent down to look closer.\nI ran inside to get my mom.", "moves": [
   {"who": "clara", "act": "none", "say": "Opti, I’m stuck. My middle only has two sentences, and it feels like something is missing."},
   {"who": "opti", "act": "none", "say": "Let’s look at your story map. What did you notice about the bird before you ran inside?"},
   {"who": "clara", "act": "type", "find": "I bent down to look closer.", "text": "\nI saw that one wing was sticking out funny.", "say": "Oh! I saw that one wing was sticking out funny. That’s why I went to get my mom."},
   {"who": "opti", "act": "highlight", "find": "one wing was sticking out funny", "say": "That’s the missing piece. Without it, your reader doesn’t know why you ran inside."},
   {"who": "clara", "act": "replace", "find": "I bent down", "text": "First, I bent down", "say": "Now I’ll add time-order words. First, I bent down to look closer."},
   {"who": "clara", "act": "replace", "find": "I saw that", "text": "Next, I saw that", "say": "Next, I saw that one wing was sticking out funny."},
   {"who": "clara", "act": "replace", "find": "I ran inside", "text": "Then I ran inside", "say": "Then I ran inside to get my mom."},
   {"who": "opti", "act": "highlight", "find": "Then I ran inside", "say": "Now each event leads to the next one, just like Stanley’s plan in Chapter 4. Your reader can follow every step."}],
  "end": "Now it’s your turn. Write the middle of your story in 3 to 5 sentences. Use time-order words like First, Next and Then.",
  "ask": {"who": "clara", "q": "When you get stuck, what will you look at?", "opts": [
   {"t": "My story map", "reply": "Good plan. That’s what helped me find my missing piece."},
   {"t": "My beginning", "reply": "Smart. Ask yourself, what happened right after that?"},
   {"t": "Clara’s middle", "reply": "Sure! Look at how mine goes in order. Then write yours."},
   {"t": "I’m not sure yet", "reply": "Try telling your middle out loud first. Then write down what you said."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My middle", "glasses": W3["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My middle", "min": 35, "items": [
   "My middle tells what happened after my beginning.", "My events are in the order they happened.", "I used time-order words like First, Next and Then."],
  "next": "Next time, you’ll slow down at the most important part of your story."},
 "helper": {"idle": W3["helper"]["idle"], "spots": [s for s in W3["helper"]["spots"] if s.get("find") in ("Daily Oral", "Mail Stanley", "My Word Study Week", "Manners Watch", "What Good Readers")] + [
   {"find": "Poetry", "say": "Read it once to know the words. Then read it again, slowly, like you’re holding very still."},
   {"find": "Morphology", "say": "Cover the un with your finger. Say the word that’s left. Then say its opposite."},
   {"find": "Vocabulary", "say": "Flip each card and say the word in a sentence. Then play the match."},
   {"find": "Grammar", "say": "Ask: who or what is this sentence about? Tap that word.",
    "ask": [{"q": "Is the subject always the first word?", "a": "Often, but not always. Ask who or what the sentence is about, and tap that word."}]},
   {"find": "Spelling", "say": "Say each word slowly. Then look at the end. The word with a silent e has the vowel that says its name."},
   {"find": "Read:", "say": "Read the Pause and Think question first. Watch how Stanley’s feelings change."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about how Stanley might feel after being famous for a while."},
   {"find": "Chapter Thinking", "say": "Tell the plan in order, one step at a time. Start with First."},
   {"find": "Writer", "say": "Read your beginning again. Then ask: what happened right after that?",
    "ask": [{"q": "How long should my middle be?", "a": "3 to 5 sentences. Each one should tell one thing that happened, in order."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Good readers notice how an event changes a character. In this chapter, Stanley’s feelings change again and again, and each time, something happens first. For example, if your team loses a game, you might feel grumpy, and you might go straight to your room. The loss is the event. Pick one of the two lenses below. Then write about one event in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, Stanley is talking, so his words go inside quotation marks. His words start with I, and I is always a capital letter. His words end with a comma inside the closing mark, because the sentence keeps going: said Stanley. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the prefix un means not. It turns a word into its opposite. For example, untidy means not tidy. Today you’ll match each un word to what it means. Here’s a trick: cover the un, say the word that’s left, then say its opposite.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four new words from Chapter 4: museum, sneak, frightened and disguise. First, say each word and flip its card. Then match each word to its meaning. If you get stuck, think about the story. For example, the thieves came in at night through a secret door. So what kind of thieves were they?", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Remember, the subject tells who or what, and the predicate tells what they did. Today you’ll find the subject in each sentence. Here’s a trick: ask, who did it? For example: Grandma baked cookies. Who baked cookies? Grandma. So Grandma is the subject.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. Remember, a silent e at the end makes the vowel say its name. For example, in bike, the e is silent, and the i says its name: eye. Today you’re a sound detective. Say all four words in a row, and find the one where the vowel says its name.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapter 4, called The Museum Thieves. Read the Pause and Think question first. It’s the part where Mr. Dart shows Stanley his disguise. Stop there and say your answer out loud. Then keep reading, and notice the order things happen in.",
      "Read the question first. Then read all of Chapter 4 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what the problem is at the museum. Then answer the two questions in full sentences. When you tell a plan, tell it in order. For example: First, we packed the car. Next, we drove to the lake. Then we set up the tent.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you wrote your beginning. Today you’ll write the middle, in order. The middle tells what happened next, step by step. For example: First, I grabbed my skates. Next, I wobbled onto the ice. Then I fell right down. When each step leads to the next one, your reader never gets lost. Watch what Clara does when she gets stuck.",
      "Tap Opti: today’s goal and listen. Then find Draft on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 3, 2, sorted(glob.glob(PR + 'lesson-3-[1-4]-*.html')))
    write('lesson-3-2.json', D)
