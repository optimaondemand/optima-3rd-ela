#!/usr/bin/env python3
"""Lesson 3.4 DATA (Refresh 1): whole-book discussion and review. Book details checked in
Planning docs/flat_stanley_text.txt, all five chapters. Scripts follow the five writing rules; examples are never answers
on the page or in Mail Stanley."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W3 = day1(3)
D3 = json.load(io.open(os.path.join(REPO, 'data', 'lesson-3-3.json'), encoding='utf-8'))
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
NOT_PREFIX = {
 "uncle": "Cover the un in uncle. Is cle a word? No, so un isn’t a prefix here. It’s just letters.",
 "under": "Cover the un in under. Is der a word? No, so un is just part of the word.",
 "until": "Cover the un in until. Is til a word? No, so un is just part of the word.",
 "unit": "Cover the un in unit. It is left, but a unit doesn’t mean not it. Here un is just part of the word.",
 "unicorn": "Cover the un in unicorn. Is icorn a word? No, so un is just part of the word.",
 "union": "Cover the un in union. Is ion a word? No, so un is just part of the word.",
 "uniform": "Cover the un in uniform. Is iform a word? No, so un is just part of the word.",
 "unless": "Cover the un in unless. Less is a word, but unless doesn’t mean not less. Here un is just part of the word."}
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "draft",
 "carryLids": ["3.1", "3.2", "3.3"],
 "connector": "Last time, you finished Flat Stanley and slowed down the heart of your story. Today you’ll look back at the whole book and finish your draft.",
 "transcripts": {"welcome": "Welcome back! You finished Flat Stanley. Today you’ll look back at the whole book, from the bulletin board all the way to the bicycle pump. Here’s something to think about: how was Stanley different at the end than at the beginning?"},
 "glossary": W3["glossary"], "sayWords": D3["sayWords"], "notes": D3["notes"],
 "dol": {
  "a": {"raw": "stanley are you okay asked arthur",
        "fixed": "<strong>“S</strong>tanley<strong>,</strong> are you okay<strong>?”</strong> asked <strong>A</strong>rthur<strong>.</strong>",
        "why": "Arthur is talking to Stanley, so a comma comes after his name. It’s a question, so a question mark goes inside the closing mark. Stanley and Arthur need capitals."},
  "b": {"raw": "you are round again said mr lambchop",
        "fixed": "<strong>“Y</strong>ou are round again<strong>,”</strong> said <strong>M</strong>r<strong>.</strong> <strong>L</strong>ambchop<strong>.</strong>",
        "why": "His words go inside quotation marks, with a comma inside the closing mark. You starts with a capital. Mr. needs a period, and Lambchop is a name."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 1}},
 "scholar": {"journal-q2": "… and tell which event you think changed him the most.", "journal-q3": "… and tell what Mrs. Lambchop would say about it."},
 "virtue": {"name": "good manners", "title": "Manners Watch: Did they use good manners?", "items": [
   {"t": "Stanley says, “How do you do?” to Mr. Jones, even after the wallpaper joke.", "ok": True, "why": "He stayed polite to a grown-up, even when it wasn’t fair."},
   {"t": "The policemen say they’re sorry to Mrs. Lambchop.", "ok": True, "why": "They were rude first, but saying sorry was good manners."},
   {"t": "Max and Luther take a painting off the museum wall at night.", "ok": False, "why": "Taking what isn’t yours is stealing. Nothing polite about that!"}]},
 "wordgame": dict(W3["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>unlucky</b>?", "opts": ["unl", "lucky"], "a": 1, "why": "un + lucky. Unlucky means not lucky.", "miss": {"0": "Unl isn’t a word. Cover the un at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>unbroken</b> mean?", "opts": ["not broken", "broken again"], "a": 0, "why": "un + broken. Un means not.", "miss": {"1": "Re means again. Un means not."}},
   {"title": "Real prefix?", "q": "In which word does <b>un</b> mean not?", "opts": ["untied", "uncle"], "a": 0, "why": "Cover the un in untied. Tied is left, so untied means not tied.", "miss": {"1": "Cover the un in uncle. Cle isn’t a word, so un is just letters there."}},
   {"title": "Pick the word", "q": "Which word means <b>not finished</b>?", "opts": ["refinished", "unfinished"], "a": 1, "why": "un + finished. Un means not.", "miss": {"0": "Refinished means finished again. Which prefix means not?"}},
   {"title": "Short or long?", "q": "Which word has a long i that says its name?", "opts": ["bite", "bit"], "a": 0, "why": "Bite has a silent e, so the i says its name.", "miss": {"1": "Bit has no silent e. The t closes in the i, so it’s short."}},
   {"title": "CVC or CVCe?", "q": "Which word is CVCe?", "opts": ["mop", "mope"], "a": 1, "why": "Mope ends with a silent e, so the o says its name.", "miss": {"0": "Mop ends with p. The p closes in the o, so it’s short. That’s CVC."}},
   {"title": "Open syllable", "q": "Which word ends with the vowel, so the vowel says its name?", "opts": ["men", "me"], "a": 1, "why": "Me ends with e, so the e says its name. That’s an open syllable.", "miss": {"0": "Men ends with n. The n closes in the e, so it’s short."}},
   {"title": "What did the e do?", "q": "<b>dim</b> becomes <b>dime</b>. What did the silent e do?", "opts": ["It made no change.", "It made the i say its name."], "a": 1, "why": "Dim has a short i. Add a silent e, and dime says its name: eye.", "miss": {"0": "Say dim, then dime. Listen to the i. Did it change?"}}])),
 "miss": {"match": VOCAB_MISS_W3C,
  "spot": dict(NOT_PREFIX, **{
   "gspot1": "That word belongs in the sentence. Which word says Stanley a second time?",
   "gspot2": "That word belongs in the sentence. Which word says Arthur a second time?",
   "gspot3": "That word belongs in the sentence. Which word says Mr. Dart a second time?",
   "gspot4": "That word belongs in the sentence. Which word says Mrs. Lambchop a second time?"})},
 "guess": [
  {"id": "gram", "reveal": "#gramNotice", "q": "My dog he ate my sock. Which word is extra?", "opts": [
   {"t": "he", "ok": True, "why": "Yes! My dog is already the subject, so he says it a second time."},
   {"t": "dog", "ok": False, "why": "Dog tells who did it. We need it. Which word says the dog a second time?"},
   {"t": "ate", "ok": False, "why": "Ate tells what the dog did. That’s the predicate, and we need it."}]},
  {"id": "ww", "q": "Which ending tells how Clara felt?", "opts": [
   {"t": "The end.", "ok": False, "why": "That tells the reader it’s over, but not how Clara felt. Which one shows her feelings?"},
   {"t": "We drove the bird to the wildlife center.", "ok": False, "why": "That tells what happened last, but not how Clara felt about it."},
   {"t": "I was proud we helped, but a little sad to say goodbye.", "ok": True, "why": "Yes! Clara tells two feelings, so you know how the whole story left her."}]}],
 "demo": {"title": "Clara writes her ending", "doc": "Finally, we drove the bird to the wildlife center.", "moves": [
   {"who": "clara", "act": "none", "say": "Opti, here’s my last sentence. Finally, we drove the bird to the wildlife center. Is my story done?"},
   {"who": "opti", "act": "none", "say": "That tells what happened last. But how did you feel when you drove away? Flat Stanley ends with the whole family happy, and you know just how they feel."},
   {"who": "clara", "act": "type", "find": "the wildlife center.", "text": "\nI was proud that we helped.", "say": "I was proud that we helped."},
   {"who": "clara", "act": "type", "find": "proud that we helped.", "text": " But I was a little sad to say goodbye.", "say": "But I was a little sad to say goodbye."},
   {"who": "opti", "act": "highlight", "find": "a little sad to say goodbye", "say": "Two feelings at once. That’s real life! Now your reader knows how the whole story left you. Next, read your whole draft out loud, from the first sentence to this one."}],
  "end": "Now it’s your turn. Write your ending in 2 or 3 sentences, and tell how you felt. Then read your whole draft out loud.",
  "ask": {"who": "clara", "q": "How did you feel at the end of your story?", "opts": [
   {"t": "Happy or proud", "reply": "Say why! Proud of what?"},
   {"t": "Sad or a little sad", "reply": "That’s okay. Sad endings can be the most real ones."},
   {"t": "Two feelings at once", "reply": "Just like me! Use but to join them."},
   {"t": "I’m not sure yet", "reply": "Close your eyes and think about the very end. How did your face look?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My ending", "glasses": W3["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My ending", "min": 20, "items": [
   "My ending tells how the story ended.", "I told how I felt at the end.", "I read my whole draft out loud, from beginning to end."],
  "next": "Next week, you’ll make your draft even better."},
 "helper": {"idle": W3["helper"]["idle"], "spots": [s for s in W3["helper"]["spots"] if s.get("find") in ("Mail Stanley", "My Word Study Week", "Manners Watch")] + [
   {"find": "What Good Readers", "say": "Think about Stanley at the very start, and Stanley at the very end. What happened in between?"},
   {"find": "Daily Oral", "say": "Look at the correct sentence. The exclamation point goes inside the closing quotation mark."},
   {"find": "Poetry", "say": "Read it once to know the words. Then read it again, slowly, on the last line."},
   {"find": "Morphology", "say": "Cover the un with your finger. Is a real word left? If yes, un means not.",
    "ask": [{"q": "Why isn’t uncle an un word?", "a": "Cover the un. Cle isn’t a word. So un is just the first two letters of uncle."}]},
   {"find": "Vocabulary", "say": "Say the word in a sentence from Chapter 5. Then ask yourself what it means there."},
   {"find": "Grammar", "say": "Find who the sentence is about. Then look for a little word that says it again, like he or she."},
   {"find": "Spelling", "say": "Say the word. Tap it. Say the new word. Listen to the vowel change."},
   {"find": "Read:", "say": "Flip back through your book. You don’t need to read every page again."},
   {"find": "Chapter Thinking", "say": "Think about Stanley on the first page and on the last page. What’s different?"},
   {"find": "Writer", "say": "How did you feel at the very end of your story? Write that feeling down.",
    "ask": [{"q": "Can my ending be sad?", "a": "Yes! Tell the real feeling. Sad endings can be strong endings."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("dol", "Daily Oral", "Let’s fix a sentence. In the correct one, Arthur is excited, so his words end with an exclamation point. It goes inside the closing quotation mark. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Remember, the prefix un means not. But some words start with u n, and it isn’t a prefix at all. Here’s the test: cover the un. If a real word is left, un means not. For example, cover the un in unplug, and plug is left. Today, tap the word where un really means not.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll match our Chapter 5 words to their meanings: gloomy, brave, pump and celebrate. Then pick one word and show what you know. Tell what it means in your own words, and use it in a sentence about Flat Stanley.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Remember, a sentence names its subject one time. Sometimes people say it twice, like, My brother he likes pizza. My brother is the subject, so he is extra. Today, tap the extra word in each sentence.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. Remember, a silent e makes the vowel say its name. Today you’ll watch it happen. Say each word first. Then tap it to add an e, and say the new word. For example, hug becomes huge. The u changed from short to long, because of the silent e.", G, "Opti: today’s goal"),
  mod("wgrd", "What Good Readers", "[warmly] You finished the whole book! Good readers look back and ask which events changed the character the most. For example, think about a new kid at school. On the first day, he’s shy. Then someone asks him to play, and by Friday he’s laughing with friends. One event changed his whole week. Pick one of the two lenses below. Then write about Stanley in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll look back at the whole book. You don’t need to read it all again. Read the Pause and Think question first. Then flip to the part where Arthur finds the bicycle pump, and say your answer out loud.",
      "Read the question first. Then flip back through your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood about the whole book. First, say the four events in order, out loud. Then answer the two questions in full sentences. To show a change, tell the before and the after. For example: At the start of the year, I couldn’t ride a bike. Now I ride to the park.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll finish your draft. An ending tells how the story ended, and how you felt. For example, instead of, The end, try, I went to bed tired, but I couldn’t stop smiling. That tells your reader how the day left you. When your ending is done, read your whole draft out loud, from the first sentence to the last. Watch Clara finish hers.",
      "Tap Opti: today’s goal and listen. Then find Draft on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 3, 4, sorted(glob.glob(PR + 'lesson-3-[1-4]-*.html')))
    write('lesson-3-4.json', D)
