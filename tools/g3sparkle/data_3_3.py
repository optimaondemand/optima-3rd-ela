#!/usr/bin/env python3
"""Lesson 3.3 DATA (Refresh 1): Chapter 5, Arthur's Good Idea. Book details checked in
Planning docs/flat_stanley_text.txt, Chapter 5 only (lines 385-463). The teasing and crying are handled gently, and
the hurtful names are not repeated. Scripts follow the five writing rules; examples are never answers on the page or
in Mail Stanley."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W3 = day1(3)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "draft",
 "carryLids": ["1.3", "2.3"],
 "connector": "Last time, Stanley caught the museum thieves, and you wrote the middle of your story. Today you’ll read the last chapter, and you’ll slow down at the heart of your story.",
 "transcripts": {"welcome": "Welcome back! Last time, Stanley caught the sneak thieves and got a medal. Today you’ll read the very last chapter. Stanley has a hard time in this one, and his brother Arthur comes up with a good idea. Here’s something to watch for: who helps Stanley feel better, and how?"},
 "glossary": W3["glossary"],
 "sayWords": ["gloomy", "brave", "pump", "celebrate"],
 "notes": dict(W3["notes"], vocab=[["gloomy", "sad, with no hope"], ["brave", "able to face something hard or scary"],
                                   ["pump", "a tool that pushes air in"], ["celebrate", "do something fun because something good happened"]]),
 "dol": {
  "a": {"raw": "look at stanley now cried mrs lambchop",
        "fixed": "<strong>“L</strong>ook at Stanley now<strong>!”</strong> cried <strong>M</strong>rs<strong>.</strong> <strong>L</strong>ambchop<strong>.</strong>",
        "why": "She’s excited, so her words end with an exclamation point inside the closing mark. Look starts with a capital. Stanley and Lambchop are names, and Mrs. needs a period."},
  "b": {"raw": "thank you arthur said stanley",
        "fixed": "<strong>“T</strong>hank you<strong>,</strong> <strong>A</strong>rthur<strong>,”</strong> said <strong>S</strong>tanley<strong>.</strong>",
        "why": "Stanley is talking to Arthur, so a comma comes before Arthur’s name. His words end with a comma inside the closing mark. Thank, Arthur and Stanley need capitals."}},
 "hints": {
  "fill1": {"h1": "Cover the un at the front of unhappy. What word is left?", "why": "un + happy. Unhappy means not happy."},
  "fill2": {"h1": "Cover the un at the front of unfair. What word is left?", "why": "un + fair. Unfair means not fair."},
  "fill3": {"h1": "Cover the un at the front of unsure. What word is left?", "why": "un + sure. Unsure means not sure."},
  "fill4": {"h1": "Cover the un at the front of unbutton. What word is left?", "why": "un + button. Unbutton means open the buttons."},
  "vcloze1": {"h1": "Which word means sad, with no hope?", "why": "Rainy days can make people feel gloomy: sad and down."},
  "vcloze2": {"h1": "Which word means able to face something scary?", "why": "She didn’t cry at a scary shot. That’s brave."},
  "vcloze3": {"h1": "Which word is a tool that pushes air in?", "why": "A pump pushes air into a flat tire."},
  "vcloze4": {"h1": "Which word means do something fun because something good happened?", "why": "Cake and balloons are how we celebrate a birthday."},
  "gfill1": {"h1": "Does the slanted part tell who, or what they did?", "why": "Arthur tells who found the pump, so it’s the subject."},
  "gfill2": {"h1": "Does the slanted part tell who, or what they did?", "why": "Popped off tells what the buttons did, so it’s the predicate."},
  "gfill3": {"h1": "Does the slanted part tell who, or what they did?", "why": "Mrs. Lambchop tells who made it, so it’s the subject."},
  "gfill4": {"h1": "Does the slanted part tell who, or what they did?", "why": "Shook hands tells what the brothers did, so it’s the predicate."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Stanley asked Arthur not to tell their parents.", "journal-q3": "… and tell why the family made a toast to Arthur."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Kids shout mean names at Stanley because he looks different.", "ok": False, "why": "Making fun of how someone looks is unkind. Mrs. Lambchop says it’s wrong."},
   {"t": "Arthur kneels by Stanley’s bed and asks if he’s okay.", "ok": True, "why": "He noticed his brother was sad, and he checked on him. That’s caring."},
   {"t": "Stanley says, “Thank you, Arthur. Thank you very much.”", "ok": True, "why": "He thanks his brother, and he means it."}]},
 "since": {"reveal": {"3.2": "Someone does find a way! Arthur gets a great idea, and Stanley is round again by the end of Chapter 5."}},
 "pinup": {"title": "Pin It Up", "sub": "Put Arthur’s good idea on the Lambchops’ bulletin board, in order.",
  "todo": "Tap the event that happened first. Then tap the next one. Pin all five on the board in order.",
  "events": ["Stanley tells Arthur he’s tired of being flat.", "Arthur takes Stanley’s hand, and the brothers sit together.",
             "Arthur finds an old bicycle pump in the toy box.", "Arthur pumps, and Stanley’s buttons pop off.",
             "Stanley shakes his right foot, and he’s round again."],
  "hints": ["What did Stanley tell Arthur in the dark?", "What did Arthur do right after Stanley told him?",
            "What did Arthur find in the big storage box?", "What happened to Stanley’s pajama top?",
            "Which foot stayed flat until the very end?"],
  "done": "All five are pinned up in order. That’s how Arthur got his brother back!"},
 "wordgame": dict(W3["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>unbend</b>?", "opts": ["bend", "unb"], "a": 0, "why": "un + bend. Unbend means straighten out.", "miss": {"1": "Unb isn’t a word. Cover the un at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>unlit</b> mean?", "opts": ["lit again", "not lit"], "a": 1, "why": "un + lit. Unlit means not lit, like a candle with no flame.", "miss": {"0": "Re means again. Un means not."}},
   {"title": "Pick the word", "q": "Which word means <b>not done</b>?", "opts": ["undone", "redone"], "a": 0, "why": "un + done. Undone means not done.", "miss": {"1": "Redone means done again. Which prefix means not?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>sold</b>?", "opts": ["soldier", "unsold"], "a": 1, "why": "un + sold. Unsold means not sold yet.", "miss": {"0": "Soldier has sold in it, but it has no un at the front, and it isn’t about selling."}},
   {"title": "Short or long?", "q": "Which word has a long a that says its name?", "opts": ["tape", "tap"], "a": 0, "why": "Tape has a silent e, so the a says its name.", "miss": {"1": "Tap has no silent e. The p closes in the a, so it’s short."}},
   {"title": "CVC or CVCe?", "q": "Which word is CVC?", "opts": ["hope", "hop"], "a": 1, "why": "Hop ends with p. The p closes in the o, so it’s short. That’s CVC.", "miss": {"0": "Hope ends with a silent e, so the o says its name. That’s CVCe."}},
   {"title": "Open syllable", "q": "Which word ends with the vowel, so the vowel says its name?", "opts": ["we", "wet"], "a": 0, "why": "We ends with e, so the e says its name. That’s an open syllable.", "miss": {"1": "Wet ends with t. The t closes in the e, so it’s short."}},
   {"title": "What did the e do?", "q": "<b>cub</b> becomes <b>cube</b>. What did the silent e do?", "opts": ["It made the u say its name.", "It made the u short."], "a": 0, "why": "Cub has a short u. Add a silent e, and cube says its name: you.", "miss": {"1": "Cub already has a short u. Say cube. Does the u sound different now?"}}])),
 "miss": {"sort": {
   "shake": "Say shake. The a says its name, like in cake.", "flame": "Say flame. The a says its name, like in cake.", "grape": "Say grape. The a says its name, like in cake.",
   "smile": "Say smile. The i says its name, like in bike.", "wide": "Say wide. The i says its name, like in bike.", "prize": "Say prize. The i says its name, like in bike.",
   "rope": "Say rope. The o says its name, like in home.", "nose": "Say nose. The o says its name, like in home."}},
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "My best friend lives next door. Which part is the predicate?", "opts": [
   {"t": "lives next door", "ok": True, "why": "Yes! It tells what your friend does."},
   {"t": "My best friend", "ok": False, "why": "That tells who the sentence is about. That’s the subject. Which part tells what they do?"}]},
  {"id": "ww", "q": "Which sentence shows how Clara felt?", "opts": [
   {"t": "I was scared.", "ok": False, "why": "That tells the feeling, but it goes by fast. Which one lets you feel it with her?"},
   {"t": "My heart jumped, and my hands started to shake.", "ok": True, "why": "Yes! You can feel what her body did, so you know she was scared without her saying it."},
   {"t": "There was a bird.", "ok": False, "why": "That tells what she saw, but not how she felt. Look for something her body did."}]}],
 "demo": {"title": "Clara slows down her heart", "doc": "I found the bird and it was hurt.", "moves": [
   {"who": "clara", "act": "none", "say": "Opti, this is the most important part of my story, but it’s only one sentence. It goes by so fast."},
   {"who": "opti", "act": "none", "say": "That’s the heart of your story, so let’s slow it down. Close your eyes. What did you see when you looked at the bird?"},
   {"who": "clara", "act": "replace", "find": "I found the bird and it was hurt.", "text": "The tiny bird was shaking.", "say": "It was shaking. The tiny bird was shaking."},
   {"who": "opti", "act": "none", "say": "Good. Now, what did your body do?"},
   {"who": "clara", "act": "type", "find": "was shaking.", "text": " My heart jumped.", "say": "My heart jumped!"},
   {"who": "clara", "act": "type", "find": "My heart jumped.", "text": " I held my breath so I wouldn’t scare it.", "say": "And I held my breath so I wouldn’t scare it."},
   {"who": "opti", "act": "highlight", "find": "My heart jumped.", "say": "Now your reader is right there, holding their breath too. Slowing down means you tell what you saw and what your body did, one small piece at a time."}],
  "end": "Now it’s your turn. Write the heart of your story in 2 or 3 sentences. Tell what you saw, heard or felt in your body.",
  "ask": {"who": "clara", "q": "What will you add to your heart?", "opts": [
   {"t": "What I saw", "reply": "Great. Tell one small thing, like the bird shaking."},
   {"t": "What my body did", "reply": "Yes! Hearts jump, hands shake, knees wobble."},
   {"t": "What I heard", "reply": "Nice. A sound can pull your reader right in."},
   {"t": "I’m not sure yet", "reply": "Close your eyes and go back to that moment. What do you notice first?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "The heart of my story", "glasses": W3["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "The heart of my story", "min": 25, "items": [
   "I wrote about the most important moment.", "I told what I saw, heard or felt in my body.", "I wrote 2 or 3 sentences."],
  "next": "Next time, you’ll write your ending and read your whole draft."},
 "helper": {"idle": W3["helper"]["idle"], "spots": [s for s in W3["helper"]["spots"] if s.get("find") in ("Mail Stanley", "My Word Study Week", "Manners Watch", "What Good Readers")] + [
   {"find": "Daily Oral", "say": "Look at the correct sentence. The comma goes inside the closing quotation mark, right before said."},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Cover the un with your finger. The word that’s left is the base word."},
   {"find": "Vocabulary", "say": "Read the whole sentence first. Then try each word in the blank. Which one makes sense?"},
   {"find": "Grammar", "say": "Look at the slanted words. Do they tell who, or what they did?"},
   {"find": "Spelling", "say": "Say the word slowly. Which vowel says its name? Then tap that column."},
   {"find": "Pin It Up", "say": "Think back to the story. What happened first, after Stanley told Arthur how he felt?"},
   {"find": "Read:", "say": "Read the Pause and Think question first. Watch who helps Stanley, and how."},
   {"find": "Chapter Thinking", "say": "Give a reason with because. For example: Arthur shows he cares because…"},
   {"find": "Writer", "say": "Pick the most important moment. Then tell one small thing you saw, and one thing your body did.",
    "ask": [{"q": "What’s the heart of my story?", "a": "It’s the part that matters most, the moment you’d tell first if you only had one minute."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, Mrs. Lambchop is excited, so her words end with an exclamation point. It goes inside the closing quotation mark, just like a comma would. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the prefix un means not. Today you’ll find the base word hiding after un. Here’s how: cover the un with your finger, and read what’s left. For example, cover the un in unscrew, and screw is left. So screw is the base word.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four new words from Chapter 5: gloomy, brave, pump and celebrate. Read what each one means. Then finish each sentence with the word that fits. Here’s a trick: read the whole sentence first, then try each word in the blank. Only one will make sense.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Remember, the subject tells who or what, and the predicate tells what they did. Today you’ll look at the slanted words and decide which part they are. For example: The baby laughed. If baby is slanted, it tells who, so it’s the subject.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. Remember, a silent e makes the vowel say its name. Today you’ll listen for which vowel it is. For example, in flute, the u says its name: oo. So flute has a long u. Say each word, then tap the vowel sound you hear.", G, "Opti: today’s goal"),
  mod("wgrd", "What Good Readers", "[warmly] This chapter has some sad parts and some happy parts. Good readers notice what event changes a feeling. For example, if you lose your favorite hat, you feel sad. If your friend finds it, you feel happy again. Two events, two feelings. Pick one of the two lenses below. Then write about one event in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read the last chapter, called Arthur’s Good Idea. Read the Pause and Think question first. It’s the part where Arthur kneels by Stanley’s bed. Stop there and say your answer out loud. Then read all the way to The End.",
      "Read the question first. Then read all of Chapter 5 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud why Stanley is unhappy at the start of the chapter. Then answer the two questions in full sentences. Give a reason with because. For example: My mom shows she cares because she packs my lunch every day.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Every story has a heart. That’s the most important moment. Today you’ll slow it down, so your reader feels it too. To slow down, tell one small thing at a time: what you saw, what you heard, what your body did. For example, instead of, I was nervous, try, My knees wobbled as I stepped up to the stage. Watch Clara slow down her heart.",
      "Tap Opti: today’s goal and listen. Then find Draft on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 3, 3, sorted(glob.glob(PR + 'lesson-3-[1-4]-*.html')))
    write('lesson-3-3.json', D)
