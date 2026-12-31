#!/usr/bin/env python3
"""Lesson 16.4 DATA (Refresh 1): The Tale of Despereaux, final celebration (publish the comparison; favorite chapter
read aloud; poem sort). Book details checked in Planning docs/despereaux_ocr.txt (Ch. 4 = lines 412-494, Ch. 16 =
1623-1776, Ch. 22 = 2247-2305, Ch. 40 = 4064-4195, Ch. 49 = 5044-5182, Ch. 52 = 5332-5404). Scripts follow the five
writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W16 = day1(16)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "response",
 "carryLids": ["10.4", "14.3", "15.4", "16.3"], "carryTitle": "Your writing in this book unit",
 "connector": "Last time, you gave your comparison a strong last sentence. Today you publish it, and you celebrate finishing The Tale of Despereaux.",
 "transcripts": {"welcome": "Welcome back! This is the very last lesson with Despereaux. You read the whole book, you wrote a story, and you compared a mouse and a rat. Today, we celebrate. Here’s something to think about: which character will you miss the most?"},
 "glossary": W16["glossary"] + [{"w": "rhymed verse", "m": "a poem whose line endings sound alike"}],
 "sayWords": ["chiaroscuro", "illumination", "mend", "perfidy"],
 "notes": dict(W16["notes"], vocab=[["chiaroscuro", "light and dark arranged together"], ["illumination", "light, or lighting something up"],
                                    ["mend", "to fix something that is broken"], ["perfidy", "being a false friend; breaking someone’s trust"]]),
 "dol": {
  "a": {"raw": "the teacher said read write and draw",
        "fixed": "<strong>T</strong>he teacher said<strong>, &ldquo;R</strong>ead<strong>,</strong> write<strong>,</strong> and draw<strong>.&rdquo;</strong>",
        "why": "The sentence starts with a capital. A comma goes after said, then the quotation marks, and the talking starts with a capital R. Read, write and draw are a list, so a comma goes after read and after write. The period goes inside the closing marks."},
  "b": {"raw": "grandpa said grab a bucket a net and a pole",
        "fixed": "<strong>G</strong>randpa said<strong>, &ldquo;G</strong>rab a bucket<strong>,</strong> a net<strong>,</strong> and a pole<strong>.&rdquo;</strong>",
        "why": "Grandpa is used as a name, so it gets a capital. A comma goes after said, then the quotation marks, and the talking starts with a capital G. A bucket, a net and a pole are a list, so a comma goes after bucket and after net. The period goes inside the closing marks."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what each of them does about it by the end of the book.", "journal-q3": "… and tell the chapter it’s in."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "The princess holds Mig’s hand and says she misses her mother, too.", "ok": True, "why": "She shows Mig she understands how she feels."},
   {"t": "Gregory hides Despereaux in a napkin, so the rats can’t get him.", "ok": True, "why": "Gregory saves the little mouse, and asks only for a story."},
   {"t": "The Mouse Council sends Despereaux to the dungeon for loving the princess.", "ok": False, "why": "They punish him for loving someone."}]},
 "wordgame": dict(W16["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>largest</b>?", "opts": ["larg", "large"], "a": 1, "why": "large + est = largest. The e at the end of large and the e in est share.", "miss": {"0": "Larg isn’t a word. Put the e back on. What’s the real word?"}},
   {"title": "What does it mean?", "q": "What does <b>happiest</b> mean?", "opts": ["the most happy", "more happy"], "a": 0, "why": "happy + est = happiest. The y changes to i, and it means the most happy.", "miss": {"1": "More happy would be happier, with er. What does est mean?"}},
   {"title": "Pick the word", "q": "Which word means <b>the most big</b>?", "opts": ["bigger", "biggest"], "a": 1, "why": "big + est = biggest. The g doubles, and it means the most big.", "miss": {"0": "Bigger has er. It compares just two. Which word means the most?"}},
   {"title": "Fill the blank", "q": "Of all my friends, Jo lives the ___ away.", "opts": ["farthest", "farther"], "a": 0, "why": "All my friends is more than two, so it’s farthest.", "miss": {"1": "Farther compares just two. You’re comparing all your friends. Which word picks the top one?"}},
   {"title": "What kind?", "q": "What kind of syllable is the first syllable of <b>tulip</b>?", "opts": ["open, so the u says its name", "closed, so the u is short"], "a": 0, "why": "Tu ends with the vowel, so it’s open, and the u says its name.", "miss": {"1": "Say tulip. Is the u short, like in cup? Look at how tu ends."}},
   {"title": "Where does it split?", "q": "How do you split <b>comet</b> into syllables?", "opts": ["co · met", "com · et"], "a": 1, "why": "Say it. The o is short, so the m stays with it: com · et.", "miss": {"0": "Say comet. Is the o long, like in go? If it’s short, the m closes it in."}},
   {"title": "Silent e", "q": "Which word starts with a silent e syllable?", "opts": ["cutting", "cuteness"], "a": 1, "why": "Cute ends with t and a quiet e, so the u says its name: cute · ness.", "miss": {"0": "Cut ends with t, so the u is short. There’s no quiet e."}},
   {"title": "Open or not?", "q": "Which word starts with an open syllable?", "opts": ["biscuit", "bison"], "a": 1, "why": "Bi ends with the vowel, so the i says its name: bi · son.", "miss": {"0": "Bis ends with s, so the i in biscuit is short. Which one has a long i?"}}])),
 "miss": {"match": VOCAB_MISS_W16D,
  "sort": {"The Swing": "Think of the swing poem. Swing and thing, blue and do. Do the line endings sound alike?",
           "Who Has Seen the Wind?": "Think of the wind poem. You and through sound alike at the ends of the lines.",
           "Dreams": "Think of the broken-winged bird. Die and fly sound alike. So do go and snow.",
           "The Arrow and the Song": "Think of the arrow. Air and where sound alike at the ends of the lines.",
           "Fog": "Think of the fog on little cat feet. Do the line endings sound alike?",
           "In a Station of the Metro": "Think of the faces like petals. Crowd and bough: do they rhyme?",
           "Wind and Silver": "Think of the autumn moon over the fish ponds. Do the line endings sound alike?",
           "Window": "Think of night from a train. Window, thing, light: do they rhyme?",
           "muffin": "Split it: muf · fin. Muf ends with f, a consonant, so the u is short.",
           "contest": "Split it: con · test. Con ends with n, a consonant, so the o is short.",
           "signal": "Split it: sig · nal. Sig ends with g, a consonant, so the i is short.",
           "bacon": "Split it: ba · con. Ba ends with the vowel, so the a says its name.",
           "lady": "Split it: la · dy. La ends with the vowel, so the a says its name.",
           "spider": "Split it: spi · der. Spi ends with the vowel, so the i says its name.",
           "lifetime": "Split it: life · time. Life has a quiet e, so the i says its name.",
           "homesick": "Split it: home · sick. Home has a quiet e, so the o says its name.",
           "safely": "Split it: safe · ly. Safe has a quiet e, so the a says its name."},
  "spot": {"mspot1": "Of all means three or more. Which word has est, meaning the most?",
           "mspot2": "Than one other means just two. Which word has er, meaning more?",
           "mspot3": "Of all means three or more. Which word has est, meaning the most?",
           "mspot4": "Than one other means just two. Which word has er, meaning more?",
           "gspot1": "The talking comes first: I am a knight. What goes right after knight, inside the marks?",
           "gspot2": "Look right after and. Does a comma belong there?",
           "gspot3": "Said comes first. What mark goes after said, before the talking starts?",
           "gspot4": "Count the things Mig liked: hats, crowns, cake. Which one is missing its comma?"}},
 "guess": [
  {"id": "ww", "q": "Which part of Clara’s paragraph did you like best?", "opts": [
   {"t": "Both of them love light", "ok": True, "why": "Clara says: Thanks! I didn’t notice that until I reread Chapter 16."},
   {"t": "Despereaux forgives his father", "ok": True, "why": "Clara says: Thanks! That’s the part that made me want to cry."},
   {"t": "What you do with a hurting heart matters", "ok": True, "why": "Clara says: Thanks! That last sentence took me the longest."},
   {"t": "Her title", "ok": True, "why": "Clara says: Thanks! I wanted a title that sounds like a fairy tale."}]}],
 "demo": {"title": "Clara celebrates", "doc": "The Mouse and the Rat\nDespereaux and Roscuro are alike in some ways. Both of them love light…\nSo the book shows that what you do with a hurting heart matters.", "moves": [
   {"who": "clara", "act": "none", "say": "This is my final copy. I gave it a title: The Mouse and the Rat. Here’s how it starts."},
   {"who": "clara", "act": "highlight", "find": "Despereaux and Roscuro are alike in some ways. Both of them love light…", "say": "Despereaux and Roscuro are alike in some ways. Both of them love light."},
   {"who": "clara", "act": "highlight", "find": "So the book shows that what you do with a hurting heart matters.", "say": "And here’s how it ends. So the book shows that what you do with a hurting heart matters."},
   {"who": "opti", "act": "none", "say": "Back in week eight, you were just picking a character for a story. Now you can compare two characters across a whole book. That’s a lot of growing."}],
  "end": "Now it’s your turn. Write your final copy with a title. Then read it out loud to someone, and celebrate.",
  "ask": {"who": "clara", "q": "How will you celebrate finishing the book?", "opts": [
   {"t": "A bowl of soup", "reply": "Perfect! Despereaux would be proud."},
   {"t": "Read it to my family", "reply": "Great. Ask them which character they’d want to meet."},
   {"t": "Start a new book", "reply": "Ooh. Every good reader needs a next book."},
   {"t": "Something else", "reply": "Whatever it is, you earned it!"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My final comparison", "glasses": W16["studio"]["glasses"], "stronger": False, "compareNb": ["16.2"]},
 "wwcheck": {"box": "journal-writing", "title": "My final comparison", "min": 80, "items": [
   "My title is on the first line.", "I told how they’re alike and how they’re different.", "My last sentence tells what the comparison shows."],
  "next": "Next, you’ll start a brand-new book after the break."},
 "helper": {"idle": W16["helper"]["idle"], "spots": [s for s in W16["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Light and Dark", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "Pick any two characters. Ask how they’re alike and how they’re different."},
   {"find": "Poetry", "say": "Say the last word of each line out loud. If they sound alike, the poem rhymes."},
   {"find": "Morphology", "say": "Read the meaning. Of all? Pick est. Than one other? Pick er."},
   {"find": "Vocabulary", "say": "You met these words before. Read the sentence, then flip the card to check."},
   {"find": "Grammar", "say": "Read each sentence out loud. Check the talking and the list. Which word has the mistake?"},
   {"find": "Spelling", "say": "Say the word slowly. How does the first syllable end?"},
   {"find": "Read:", "say": "Pick the chapter you liked best. Read it out loud with a voice for each character."},
   {"find": "Chapter Thinking", "say": "Think about Mig and the princess in Chapter 49. What do they both miss?"},
   {"find": "Writer", "say": "Add a title. Then write your whole paragraph neatly, with every fix.",
    "ask": [{"q": "How do I pick a title?", "a": "Name the two things you compared, like The Mouse and the Rat, or say the big idea, like Two Broken Hearts."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] You finished the whole book! Today, try comparing two more characters. You can pick any two. For example, a teacher and a coach are both helpers, but one helps in a classroom and one helps on a field. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix one last sentence. Said comes first, so the comma goes after said, and the list inside gets its commas, too. For example: Nan said, buy milk, eggs, and bread. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. Read each meaning, and pick e, r or e, s, t. If it says than one other, that’s two things, so pick e, r. If it says of all, that’s three or more, so pick e, s, t. For example: the shortest of all four cousins.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four big words again, all about light and hearts. Match each word to its meaning. Then use two of them to compare Despereaux and Roscuro. Here’s a tip: some long words have a small word inside, like light in delight.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. Each sentence has one comma mistake. A comma is missing, or one is where it doesn’t belong. Tap the word with the mistake. For example: I like pie, cake, and, tea. The comma after and doesn’t belong.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll sort long words by their first syllable: closed, open, or silent e. Say the word, and look at how the first syllable ends. For example, in hotdog, hot ends with t, so it’s closed.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today is a celebration! Pick the chapter you liked best in the whole book, and read it out loud to someone. Give each character a voice, the way you did in Reader’s Theater. Read the Pause and Think question first, and say your answer before you start.",
      "Read the question first. Then pick your favorite chapter and read it out loud."),
  mod("chq", "Chapter Thinking", "Now show what you’ll remember. First, say out loud who your favorite character is. Then answer the two questions in full sentences. When you compare two characters, use both and but. For example: Both kittens love yarn, but one likes to nap and one likes to pounce.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] It’s publish day! Today, you write the final copy of your comparison, with a title. Then you read it out loud and celebrate. For example, a title can name the two things you compared, like The Cat and the Dog. Watch Clara celebrate.",
      "Tap Opti: today’s goal and listen. Then find Publish on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 16, 4, sorted(glob.glob(PR + 'lesson-16-[1-4]-*.html')))
    write('lesson-16-4.json', D)
