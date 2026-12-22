#!/usr/bin/env python3
"""Lesson 1.4 DATA (Refresh 1): Chapter 1 review. Book details checked in flat_stanley_text.txt, Ch. 1 (lines 45-78).
Scripts follow the five writing rules; examples are never answers on the page or in Mail Stanley."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W1 = day1(1)
G = "Tap Opti: today’s goal and listen."
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "seed ideas",
 "connector": "This is the last day of week 1. Today you’ll look back at all of Chapter 1 and check the questions you asked.",
 "transcripts": {"welcome": "Welcome back! This is the last day of week 1. Today you’ll look back at all of Chapter 1 and check the questions you asked this week. Here’s something to think about: why do you think the author made Stanley cheerful instead of scared?"},
 "glossary": W1["glossary"], "sayWords": W1["sayWords"], "notes": W1["notes"],
 "dol": {
  "a": {"raw": "mrs lambchop said lets go home",
        "fixed": "<strong>M</strong>rs<strong>.</strong> <strong>L</strong>ambchop said<strong>,</strong> <strong>“L</strong>et<strong>’</strong>s go home<strong>.”</strong>",
        "why": "Mrs. needs a period. A comma comes after said. Let’s needs an apostrophe. The period goes inside the closing quotation mark."},
  "b": {"raw": "dr dan said well see you soon",
        "fixed": "<strong>D</strong>r<strong>.</strong> <strong>D</strong>an said<strong>,</strong> <strong>“W</strong>e<strong>’</strong>ll see you soon<strong>.”</strong>",
        "why": "Dr. needs a period. A comma comes after said. We’ll is short for we will, so it needs an apostrophe. The period goes inside the closing quotation mark."}},
 "flags": {"journal-q2": {"quote": False, "count": 1}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and tell how the story would feel if Stanley were scared.", "journal-q3": "… and guess what Stanley would answer."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Dr. Dan asks Stanley how he feels.", "ok": True, "why": "He asks kindly and listens to Stanley’s answer."},
   {"t": "Arthur shouts “Hey! Come and look! Hey!”", "ok": False, "why": "Shouting isn’t careful speech. His dad reminds him."},
   {"t": "Arthur says “Excuse me” after his dad reminds him.", "ok": True, "why": "He fixes his words and speaks politely."}]},
 "wordgame": dict(W1["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>camping</b>?", "opts": ["camp", "ping"], "a": 0, "why": "camp + ing. Camp means something all by itself.", "miss": {"1": "ping is not the base here. Take off the ending ing."}},
   {"title": "Find the base word", "q": "What is the base word in <b>unbend</b>?", "opts": ["un", "bend"], "a": 1, "why": "un + bend. Bend is the base word.", "miss": {"0": "un is a part added to the front. Which part is a whole word?"}},
   {"title": "Find the base word", "q": "What is the base word in <b>refill</b>?", "opts": ["fill", "ref"], "a": 0, "why": "re + fill. Refill means fill again.", "miss": {"1": "ref is not the base. Cover the re at the front."}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>loud</b>?", "opts": ["louder", "cloud"], "a": 0, "why": "loud + er. Loud is hiding inside.", "miss": {"1": "Cloud has the same letters, but it’s a different word."}},
   {"title": "Closed or not?", "q": "Which word has a short vowel closed in by a consonant?", "opts": ["mat", "mate"], "a": 0, "why": "In mat, the t closes in the a, so it says its short sound.", "miss": {"1": "Mate has a silent e, so the a says its name."}},
   {"title": "Closed or not?", "q": "Which word is a closed syllable?", "opts": ["fine", "fin"], "a": 1, "why": "Fin ends with n, and the i is short.", "miss": {"0": "Fine has a silent e, so the i says its name."}},
   {"title": "Closed or not?", "q": "Which word does <b>not</b> have a closed syllable?", "opts": ["cube", "cub"], "a": 0, "why": "Cube has a silent e, so the u says its name.", "miss": {"1": "Cub ends with b, and the u is short. It is closed."}},
   {"title": "Split it", "q": "Where does <b>kitten</b> split?", "opts": ["kit · ten", "ki · tten"], "a": 0, "why": "kit · ten. Each part ends with a consonant, so both vowels are short.", "miss": {"1": "Say it slowly: kit, ten. Where do you hear the break?"}}])),
 "miss": {
  "morph": {"cheerfully": "Take off ful and ly. What real word is left?", "sleeping": "Cover the ing at the end of sleeping. What real word is left?",
            "unroll": "Cover the un at the front of unroll. What real word is left?", "examined": "Take off the d. The base word still ends in e."},
  "spot": {"gspot1": "That word isn’t the problem. Read it without the first word: The board fell on Stanley. Which word made it wait?",
           "gspot2": "That word isn’t the problem. Which word at the very front makes you wait for more?",
           "gspot3": "That word isn’t the problem. Read it without the first word: Stanley was flat. Which word made it wait?",
           "gspot4": "That word isn’t the problem. Read it without the first word: The doctor came in. Which word made it wait?"}},
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "Which one is a whole sentence?", "opts": [
   {"t": "The baby laughed.", "ok": True, "why": "Yes! Who: the baby. What happened: laughed. The thought is finished."},
   {"t": "When the baby laughed.", "ok": False, "why": "When leaves you waiting. When the baby laughed, what happened?"}]},
  {"id": "ww", "kind": "yesno", "q": "Is each one true? Tap Yes or Not yet.", "items": [
   {"t": "Summer vacation is one small moment.", "ok": False, "why": "Summer is too big. It has a hundred moments inside it. That’s why Clara crossed it out."},
   {"t": "Clara remembers how she felt when she found the bird.", "ok": True, "why": "Her heart jumped. She remembers that feeling."},
   {"t": "Clara can picture how her moment started.", "ok": True, "why": "She pushed open the screen door and almost stepped on something."}]}],
 "demo": {"title": "Clara checks her moment", "doc": "The morning I found a baby bird\n☐ Is it one small moment?\n☐ Do I remember how I felt?\n☐ Can I picture how it started?", "moves": [
   {"who": "opti", "act": "none", "say": "Clara, let’s check your moment before you plan it. Will it make a good story?"},
   {"who": "clara", "act": "replace", "find": "☐ Is it one small moment?", "text": "✅ Is it one small moment?", "say": "Is it one small moment? Yes! It’s just one morning, on my porch."},
   {"who": "clara", "act": "replace", "find": "☐ Do I remember how I felt?", "text": "✅ Do I remember how I felt?", "say": "Do I remember how I felt? Yes. My heart jumped."},
   {"who": "clara", "act": "replace", "find": "☐ Can I picture how it started?", "text": "✅ Can I picture how it started?", "say": "Can I picture how it started? Yes. I pushed open the screen door."},
   {"who": "opti", "act": "none", "say": "Clara checked her moment three ways, and it passed all three. So she knows it will make a good story. If one check said not yet, she could pick a different moment from her list."}],
  "end": "Now check your moment the same way. Then write two sentences that tell why it will make a good story.",
  "ask": {"who": "clara", "q": "Which check do you think is the hardest?", "opts": [
   {"t": "Is it one small moment?", "reply": "Me too! I had to cross out summer vacation."},
   {"t": "Do I remember how I felt?", "reply": "Close your eyes and picture it. Your body might remember."},
   {"t": "Can I picture how it started?", "reply": "Think about the very first second. Where were you standing?"},
   {"t": "They’re all easy", "reply": "Then your moment is ready for next week!"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "Why my moment works", "glasses": [], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "Why my moment works", "min": 20, "items": [
   "My moment is one small moment.", "I remember how I felt.", "I can picture how it started.", "I wrote two sentences about why it works."],
  "next": "Next week, you’ll plan your story: beginning, middle and end."},
 "helper": {"idle": W1["helper"]["idle"], "spots": [
   {"find": "Daily Oral", "say": "Find the comma, the apostrophe and the period in the correct sentence. Put yours in the same spots."},
   {"find": "Morphology", "say": "Cover the ending with your finger. What real word is left?"},
   {"find": "Vocabulary", "say": "Start with a person or thing, then use the word. For example: My brother marveled at…"},
   {"find": "Grammar", "say": "Read each one out loud. Which word at the front leaves you waiting?"},
   {"find": "Spelling", "say": "Say the word slowly. Does the vowel sound short and quick? Is there a consonant right after it?"},
   {"find": "What Good Readers", "say": "Think back to Lesson 1.1. What did you guess the book would be about?"},
   {"find": "Read:", "say": "Skim means read fast to find the big parts. You don’t need every word today."},
   {"find": "Chapter Thinking", "say": "Imagine Stanley crying under the board. How would the story feel then?"},
   {"find": "Writer", "say": "Look at your three checks. Turn each one into a sentence: My moment is small because…"}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, Dr. is short for doctor, so it ends with a period. A comma comes after said, before his words start. And Let’s has an apostrophe, because it’s short for let us. For example, I’m is short for I am. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll match each word to its base word, and some are tricky. Sometimes the base word loses an e when an ending is added. For example, bake plus ing is baking. The e in bake drops off, but bake is still the base word.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ve used our four words all week. Today you’ll write your own sentences with two of them. A good sentence shows what the word means. For example: The puppy was so tiny it fit in my hand. The words fit in my hand show that tiny means very small.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Some words can break a sentence, like because, when, after and although. For example: Because it rained. That leaves you waiting. Because it rained, what? You can fix it two ways. Take off because: It rained. Or finish the thought: Because it rained, we stayed inside.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. Roll the dice to get a word. Say it out loud, and decide: is the vowel short, and is the syllable closed? For example, in pig, the g closes in the i, so the i is short. That’s a closed syllable. Then tap to check yourself.", G, "Opti: today’s goal"),
  mod("wgrd", "What Good Readers", "[warmly] On Day 1, you previewed the book and made a guess. Now you can check it. Good readers look back and ask, was my guess right? For example, if you guessed that something strange would happen to Stanley, you were right. Pick a lens. Then write how previewing helped you read.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll look back at all of Chapter 1. Skim means read fast to find the big parts, so you don’t need every word. Think about the questions you asked this week. Stop at the last line of the chapter. Then say which questions the chapter answered, and which one is still open.",
      "Read the question first. Then skim Chapter 1 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, retell Chapter 1 out loud in three parts: beginning, middle and end. Then answer the two questions in full sentences. The first one asks why the author made Stanley cheerful. Picture the story if Stanley were scared instead. Would it feel funny, or sad? That difference is your clue.",
      "Retell Chapter 1 out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] This week you found a small moment, told it out loud and gathered details. Today you’ll check that your moment will make a good story. Writers check three things. Is it one small moment? Do I remember how I felt? Can I picture how it started? For example, summer vacation fails the first check, because it’s too big. Watch Clara check hers.",
      "Tap Opti: today’s goal and listen. Then find Seed Ideas on the path below. That’s your step today.", "Opti: today’s goal")]}
}
if __name__ == '__main__':
    write('lesson-1-4.json', D)
