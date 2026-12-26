#!/usr/bin/env python3
"""Lesson 16.2 DATA (Refresh 1): The Tale of Despereaux, compare week: reread Chapters 22 and 40 (different paths).
Book details checked in Planning docs/despereaux_ocr.txt (Ch. 13 = lines 1278-1392, Ch. 22 = 2247-2305, Ch. 40 =
4064-4195). Scripts follow the five writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W16 = day1(16)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "response",
 "carryLids": ["16.1"], "carryTitle": "Your alike and different lists",
 "connector": "Last time, you found what Despereaux and Roscuro both love. Today you reread how each one handles a hurting heart, and you turn your lists into a paragraph.",
 "transcripts": {"welcome": "Welcome back! Last time, you found out that Despereaux and Roscuro both love the light. Today, you’ll reread two chapters where each one is badly hurt. Here’s something to watch for: what does each one choose to do next?"},
 "glossary": W16["glossary"],
 "sayWords": ["encountered", "lopsided", "clasped", "ignored"],
 "notes": dict(W16["notes"], vocab=[["encountered", "came upon; met by surprise"], ["lopsided", "crooked, with one side higher or bigger than the other"],
                                    ["clasped", "held tightly together"], ["ignored", "paid no attention to"]]),
 "dol": {
  "a": {"raw": "mom said bring your hat gloves and boots",
        "fixed": "<strong>M</strong>om said<strong>, &ldquo;B</strong>ring your hat<strong>,</strong> gloves<strong>,</strong> and boots<strong>.&rdquo;</strong>",
        "why": "Mom is used as a name, so it gets a capital. A comma goes after said, then the quotation marks, and the talking starts with a capital B. Hat, gloves and boots are a list, so a comma goes after hat and after gloves. The period goes inside the closing marks."},
  "b": {"raw": "dad asked do you want rice beans or corn",
        "fixed": "<strong>D</strong>ad asked<strong>, &ldquo;D</strong>o you want rice<strong>,</strong> beans<strong>,</strong> or corn<strong>?&rdquo;</strong>",
        "why": "Dad is used as a name, so it gets a capital. A comma goes after asked, then the quotation marks, and the talking starts with a capital D. Rice, beans and corn are a list, so a comma goes after rice and after beans. It’s a question, so the question mark goes inside the closing marks."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell where each choice leads him by the end of the book.", "journal-q3": "… and tell what the author says happens to hearts that mend crooked."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Roscuro puts the queen’s spoon on his head and says he will have revenge.", "ok": False, "why": "He wants to hurt someone because he was hurt."},
   {"t": "Lester tells his son he was wrong, and says he destroyed the drum.", "ok": True, "why": "He’s sorry for what he did, and he tries to make it right."},
   {"t": "Despereaux says, “I forgive you, Pa.”", "ok": True, "why": "His father hurt him badly, and he forgives him anyway."}]},
 "wordgame": dict(W16["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>widest</b>?", "opts": ["wid", "wide"], "a": 1, "why": "wide + est = widest. The e at the end of wide and the e in est share.", "miss": {"0": "Wid isn’t a word. Put the e back on. What’s the real word?"}},
   {"title": "What does it mean?", "q": "What does <b>lowest</b> mean?", "opts": ["more low", "the most low"], "a": 1, "why": "Est means the most. The lowest is the most low of all.", "miss": {"0": "More low would be lower, with er. What does est mean?"}},
   {"title": "Pick the word", "q": "Which word means <b>the most rich</b>?", "opts": ["richest", "riches"], "a": 0, "why": "rich + est = richest, the most rich of all.", "miss": {"1": "Riches means lots of money and treasure. Which word has est?"}},
   {"title": "Fill the blank", "q": "Of all the apples in the bowl, this one is the ___.", "opts": ["riper", "ripest"], "a": 1, "why": "All the apples in the bowl is more than two, so it’s ripest.", "miss": {"0": "Riper compares just two. There’s a whole bowl. Which word picks the top one?"}},
   {"title": "Where does it split?", "q": "How do you split <b>lemon</b> into syllables?", "opts": ["lem · on", "le · mon"], "a": 0, "why": "Say it. The e is short, so the m stays with it: lem · on.", "miss": {"1": "Say lemon. Is the e long, like in me? If it’s short, the m closes it in."}},
   {"title": "What kind?", "q": "What kind of syllable is the first syllable of <b>paper</b>?", "opts": ["open, so the a says its name", "closed, so the a is short"], "a": 0, "why": "Pa ends with the vowel, so it’s open, and the a says its name.", "miss": {"1": "Say paper. Is the a short, like in cat? Look at how pa ends."}},
   {"title": "Silent e", "q": "Which word starts with a silent e syllable?", "opts": ["sadly", "safety"], "a": 1, "why": "Safe ends with f and a quiet e, so the a says its name: safe · ty.", "miss": {"0": "Sad ends with d, so the a is short. There’s no quiet e."}},
   {"title": "Where does it split?", "q": "How do you split <b>rabbit</b> into syllables?", "opts": ["ra · bbit", "rab · bit"], "a": 1, "why": "Two b’s in the middle? Split between them: rab · bit.", "miss": {"0": "When the middle has two of the same consonant, split between them."}}])),
 "miss": {"match": VOCAB_MISS_W16B,
  "morph": {"oldest": "Cover the est. Old is left. Est means the most. Which meaning is about the most old?",
            "tallest": "Cover the est. Tall is left. Est means the most. Which meaning is about the most tall?",
            "coldest": "Cover the est. Cold is left. Est means the most. Which meaning is about the most cold?",
            "quickest": "Cover the est. Quick is left. Est means the most. Which meaning is about the most quick?"},
  "spot": {"gspot1": "Find the talking first: Stories are light. What comes right before it? Does it need a comma?",
           "gspot2": "Count the things the king had: a guitar, a crown, a castle. Which one is missing its comma?",
           "gspot3": "The talking comes first: I want a crown. What goes right after crown, inside the marks?",
           "gspot4": "Count the things the Pea saw: mice, rats, a knight. Which one is missing its comma?",
           "spell1": "Look at can. It ends with n, a consonant. What kind of syllable ends with a consonant?",
           "spell2": "Look at ro. It ends with o, a vowel. What kind of syllable ends with a vowel?",
           "spell3": "Look at hope. It ends with p and a quiet e. What kind of syllable has a quiet e?",
           "spell4": "Look at ze. It ends with e, a vowel, and the e says its name. What kind of syllable ends with a vowel?"}},
 "guess": [
  {"id": "ww", "q": "Clara’s sentence: Despereaux and Roscuro ___ love light. Which word fits?", "opts": [
   {"t": "both", "ok": True, "why": "Yes! Both shows something is the same for the two of them."},
   {"t": "but", "ok": False, "why": "But shows a difference. Is loving light different for them, or the same?"}]}],
 "demo": {"title": "Clara drafts her paragraph", "doc": "Alike: Both love light. Both get hurt by others.\nDifferent: Despereaux forgives, but Roscuro wants revenge.", "moves": [
   {"who": "clara", "act": "none", "say": "Today I turn my lists into a paragraph. First how they’re alike, then how they’re different."},
   {"who": "clara", "act": "replace", "find": "Alike: Both love light. Both get hurt by others.", "text": "Despereaux and Roscuro are alike in some ways. Both of them love light. Both of them get hurt by others.", "say": "Despereaux and Roscuro are alike in some ways. Both of them love light. Both of them get hurt by others."},
   {"who": "opti", "act": "highlight", "find": "alike in some ways", "say": "Nice start. That first sentence tells the reader what’s coming."},
   {"who": "clara", "act": "replace", "find": "Different: Despereaux forgives, but Roscuro wants revenge.", "text": "But they are different. When Despereaux is hurt, he forgives his father. When Roscuro is hurt, he wants revenge.", "say": "But they are different. When Despereaux is hurt, he forgives his father. When Roscuro is hurt, he wants revenge."},
   {"who": "opti", "act": "highlight", "find": "But they are different.", "say": "And that sentence flips to the differences. The reader always knows where they are."}],
  "end": "Now it’s your turn. Start with how they’re alike, using both. Then flip to how they’re different, using but.",
  "ask": {"who": "clara", "q": "What will your first sentence say?", "opts": [
   {"t": "How they’re alike", "reply": "Good. Try: Despereaux and Roscuro are alike in some ways."},
   {"t": "What they both love", "reply": "Nice. Start with both, and name it."},
   {"t": "How they’re different", "reply": "You can! Just save the alike part for right after."},
   {"t": "I’m not sure yet", "reply": "Look at your alike list. Turn the first line into a sentence with both."}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My comparison draft", "glasses": W16["studio"]["glasses"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My comparison draft", "min": 60, "items": [
   "I told how they’re alike, using both.", "I told how they’re different, using but.", "I put in a detail from the book for each part."],
  "next": "Next time, you’ll add a strong last sentence."},
 "helper": {"idle": W16["helper"]["idle"], "spots": [s for s in W16["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Light and Dark", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Both characters are hurt. Look for what each one does right after."},
   {"find": "Poetry", "say": "Look at the last word of each line. Do any of them sound alike?"},
   {"find": "Morphology", "say": "Cover the est. Say the base word. Then add the most."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Find the talking or the list. Which word is missing the comma right after it?"},
   {"find": "Spelling", "say": "Look at how the bold syllable ends. A consonant, a vowel, or a quiet e?"},
   {"find": "Read:", "say": "Read the Pause and Think question first. Chapter 22 is short."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 22 and 40. Find what each one chooses after he’s hurt."},
   {"find": "Writer", "say": "Alike first, with both. Then different, with but.",
    "ask": [{"q": "How long should it be?", "a": "Four to six sentences is plenty: one to start, one or two alike, one or two different."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today, compare choices. Two characters can face the same problem and choose different things. For example, two kids both lose a game. One kicks the ball away, and one asks to play again. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. When said comes first, the comma goes after said, before the talking. For example: Jay said, come in. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll match each e, s, t word to what it means. Cover the e, s, t, say the base word, then add the most. For example, slowest. Cover the e, s, t, and slow is left. Slowest means the most slow.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four words from Chapters 22 and 40. First, read each sentence and flip its card. Then match each word to its meaning. Here’s a tip: act the word out. For example, if the word is clasped, squeeze your hands together.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Each sentence is missing one comma, in the talking or in a list. Find the talking or the list, then find the word that needs a comma after it. For example: Cats dogs, and fish. Cats needs a comma. Then you’ll explain both comma jobs in your own words.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll name the kind of syllable in bold. Look at how it ends. For example, in pumpkin, pump ends with p, so it’s closed.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll reread Chapters 22 and 40. In Chapter 22, Roscuro’s heart is broken. In Chapter 40, Despereaux comes home to his father. Read the Pause and Think question first. It’s at the end of Chapter 22. Stop there and say your answer out loud.",
      "Read the question first. Then reread Chapters 22 and 40 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what Roscuro puts on his head. Then answer the two questions in full sentences. When you compare choices, tell what each one chose. For example: Lily shared her lunch, but Max kept his.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Last time, you made two lists. Today, you turn them into a paragraph. Start with how they’re alike, using both. Then flip to how they’re different, using but. For example: Both pizza and tacos are yummy. But pizza is round, and tacos are folded. Watch Clara draft hers.",
      "Tap Opti: today’s goal and listen. Then find Draft on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 16, 2, sorted(glob.glob(PR + 'lesson-16-[1-4]-*.html')))
    write('lesson-16-2.json', D)
