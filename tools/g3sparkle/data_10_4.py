#!/usr/bin/env python3
"""Lesson 10.4 DATA (Refresh 1): The Tale of Despereaux, Chapters 22-23, end of Book the Second. Book details checked
in Planning docs/despereaux_ocr.txt, Chapters 22-23 only (lines 2247-2447). The king's men lost in the dungeon are not
retold. Scripts follow the five writing rules; examples are never answers on the page or in the word game."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

W10 = day1(10)
G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "draft",
 "carryLids": ["10.1", "10.2", "10.3"], "carryTitle": "Your story so far",
 "connector": "Last time, Roscuro fell into the queen’s soup, and you drafted your worst moment. Today Book the Second ends, and you finish your whole draft.",
 "transcripts": {"welcome": "Welcome back! Last time, Roscuro fell into the queen’s soup, and the Pea’s look broke his heart. Today you’ll finish Book the Second. Here’s something to watch for: the same sad day makes the king and Roscuro do very different things."},
 "glossary": W10["glossary"] + [{"w": "consequence", "m": "what happens because of something you did"},
                                 {"w": "free verse", "m": "a poem with no rhyme"}],
 "sayWords": ["revenge", "crooked", "consequence", "outlaw"],
 "notes": dict(W10["notes"], vocab=[["revenge", "hurting someone back because they hurt you"], ["crooked", "bent, not straight"],
                                    ["consequence", "what happens because of something you did"], ["outlaw", "someone who is against the law"]]),
 "dol": {
  "a": {"raw": "her and grandma baked cookies for we",
        "fixed": "<strong>S</strong>he and <strong>G</strong>randma baked cookies for <strong>us</strong><strong>.</strong>",
        "why": "She and Grandma do the action, so use the subject pronoun she. Grandma is a name here, so it needs a capital. We get the cookies, so use the object pronoun us. The sentence ends with a period."},
  "b": {"raw": "them asked him and i to play",
        "fixed": "<strong>T</strong>hey asked him and <strong>me</strong> to play<strong>.</strong>",
        "why": "They do the asking, so use the subject pronoun they. Him and me get asked, so use object pronouns. Take away him and say it: they asked me. The sentence ends with a period."}},
 "hints": {
  "fill1": {"h1": "Dial is the base word. Put mis in front of it.", "why": "mis + dial = misdial. To dial the wrong number."},
  "fill2": {"h1": "Name is the base word. Put mis in front of it.", "why": "mis + name = misname. To call someone the wrong name."},
  "fill3": {"h1": "Remember is the base word. Put mis in front of it.", "why": "mis + remember = misremember. To remember something wrong."},
  "fill4": {"h1": "Fortune means luck. Put mis in front of it.", "why": "mis + fortune = misfortune. Bad luck."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what two things Roscuro says he will have.", "journal-q3": "… and tell what else the king makes against the law."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Roscuro swears he will make the princess suffer for how she looked at him.", "ok": False, "why": "He wants to hurt her back. Revenge is the opposite of kind."},
   {"t": "The author says we must forgive the king, because he loved the queen and was lost without her.", "ok": True, "why": "The author asks you to understand why the king did what he did. That’s a kind way to think."},
   {"t": "Botticelli tells Roscuro his job is to make others suffer.", "ok": False, "why": "He teaches Roscuro to hurt people."}]},
 "since": {"reveal": {"10.3": "He puts it on his head like a crown! He says he will have something beautiful, and revenge."}},
 "wordgame": dict(W10["wordgame"], items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>misnumber</b>?", "opts": ["number", "snumber"], "a": 0, "why": "mis + number. To misnumber the pages is to put the wrong numbers on them.", "miss": {"1": "Snumber isn’t a word. Cover the mis at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>mispronounce</b> mean?", "opts": ["to say a word the wrong way", "to say a word very loudly"], "a": 0, "why": "mis + pronounce. To pronounce a word is to say it, so mispronounce is to say it wrong.", "miss": {"1": "Mis means wrong. Is it about saying it loud, or saying it wrong?"}},
   {"title": "Pick the word", "q": "Which word means <b>to tell the news wrong</b>?", "opts": ["report", "misreport"], "a": 1, "why": "mis + report. To report is to tell the news, so misreport is to tell it wrong.", "miss": {"0": "Report just means to tell the news. Which word has the prefix that means wrong?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>shape</b>?", "opts": ["misshapen", "mistletoe"], "a": 0, "why": "mis + shapen. A misshapen pumpkin has a wrong, lumpy shape.", "miss": {"1": "Cover the mis in mistletoe. Tletoe is left. Shape isn’t hiding there."}},
   {"title": "Pick the plural", "q": "One <b>party</b>, two ___. Which spelling is right?", "opts": ["partys", "parties"], "a": 1, "why": "The letter before the y is t, a consonant. So the y changes to i, then add es: parties.", "miss": {"0": "The letter before the y is t, a consonant. What happens to the y?"}},
   {"title": "Pick the plural", "q": "One <b>watch</b>, two ___. Which spelling is right?", "opts": ["watches", "watchs"], "a": 0, "why": "Watch ends in ch. Words that end in ch add es: watches.", "miss": {"1": "Watch ends in ch. Say watches out loud. Hear the extra beat?"}},
   {"title": "Pick the plural", "q": "One <b>cloud</b>, two ___. Which spelling is right?", "opts": ["cloudes", "clouds"], "a": 1, "why": "Cloud doesn’t end in s, x, ch, sh or y. Just add s: clouds.", "miss": {"0": "Cloud ends in d. Most words just add s."}},
   {"title": "Pick the plural", "q": "One <b>class</b>, two ___. Which spelling is right?", "opts": ["classes", "classs"], "a": 0, "why": "Class ends in s. Words that end in s add es: classes.", "miss": {"1": "Three s’s in a row? Class ends in s, so it adds es."}}])),
 "miss": {"match": VOCAB_MISS_W10D,
  "spot": {"gspot1": "Read it out loud. Who does the putting? Roscuro does. Which word should be he?",
           "gspot2": "Read it out loud. The men look for the rat. He gets looked for. Which word should be him?",
           "gspot3": "Read it out loud. Botticelli talks to Roscuro. He gets talked to. Which word should be him?",
           "gspot4": "Read it out loud. Who does the piling? Which word should be they?"},
  "sort": {"kettles": "Kettle ends in e. It doesn’t end in s, x, ch, sh or y. It just adds s.",
           "spoons": "Spoon doesn’t end in s, x, ch, sh or y. It just adds s.",
           "soldiers": "Soldier doesn’t end in s, x, ch, sh or y. It just adds s.",
           "branches": "Branch ends in ch. Say branches. Hear the extra beat? That’s es.",
           "kisses": "Kiss ends in s. Say kisses. Hear the extra beat? That’s es.",
           "bushes": "Bush ends in sh. Say bushes. Hear the extra beat? That’s es.",
           "berries": "Berry ends in a consonant and y, so the y changed to i, then es.",
           "armies": "Army ends in a consonant and y, so the y changed to i, then es.",
           "families": "Family ends in a consonant and y, so the y changed to i, then es."}},
 "guess": [
  {"id": "ww", "q": "Which ending shows Wren solving the problem herself?", "opts": [
   {"t": "A grown-up came and fixed everything.", "ok": False, "why": "Then someone else solves Wren’s problem. Which ending lets her do it?"},
   {"t": "Wren put her hand on the bulldozer. “Listen,” she said. “The tomatoes are scared.”", "ok": True, "why": "Yes! Wren does it herself, using the thing that makes her different."},
   {"t": "Then Wren woke up, and it was all a dream.", "ok": False, "why": "That takes away everything that happened. Which ending lets Wren solve it?"}]}],
 "demo": {"title": "Clara drafts her ending", "doc": "End: The garden gets saved.", "moves": [
   {"who": "clara", "act": "none", "say": "Here’s the end of my plan. The garden gets saved. Is that enough?"},
   {"who": "opti", "act": "highlight", "find": "The garden gets saved.", "say": "Who saves it? The best endings let your character solve the problem herself. Show Wren doing it."},
   {"who": "clara", "act": "replace", "find": "End: The garden gets saved.", "text": "Wren put her hand on the bulldozer’s cold door. “Listen,” she said. “The tomatoes are scared.”", "say": "Wren put her hand on the bulldozer’s cold door. Listen, she said. The tomatoes are scared."},
   {"who": "opti", "act": "none", "say": "She uses the thing that makes her different. What happens next?"},
   {"who": "clara", "act": "type", "find": "are scared.”", "text": "\nKids ran out to stand with her. Even Mason came.", "say": "Kids ran out to stand with her. Even Mason came."},
   {"who": "clara", "act": "type", "find": "Even Mason came.", "text": "\nPrincipal Ortiz looked at the long line of kids. “The garden stays,” she said.", "say": "Principal Ortiz looked at the long line of kids. The garden stays, she said."},
   {"who": "opti", "act": "none", "say": "Now read your whole story out loud, from the very first line. You’ll hear if anything is missing."}],
  "end": "Now it’s your turn. Write your ending. Show your character solving the problem. Then read your whole story out loud.",
  "ask": {"who": "clara", "q": "How will your character solve the problem?", "opts": [
   {"t": "Being brave", "reply": "Like Despereaux in the dark! Show the brave thing they do."},
   {"t": "Something only they can do", "reply": "Like Wren hearing the plants! That makes a great ending."},
   {"t": "With help from a friend", "reply": "Good. Just make sure your character does the most important part."},
   {"t": "I’m not sure yet", "reply": "Ask: what can my character do that nobody else in the story can?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My ending", "glasses": ["capital", "endmark", "i"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My ending", "min": 50, "items": [
   "My character solves the problem.", "I showed how my character feels at the end.", "I read my whole story out loud, from beginning to end."],
  "next": "Next week, you’ll start revising: making your story even better."},
 "helper": {"idle": W10["helper"]["idle"], "spots": [s for s in W10["helper"]["spots"] if s.get("find") in ("Daily Oral", "Copywork", "Up to the Light", "My Word Study Week", "Kindness Watch")] + [
   {"find": "What Good Readers", "say": "The king and Roscuro are both sad after the banquet. Look at what each one does next."},
   {"find": "Poetry", "say": "Line one: something you saw. Line two: something in nature it looks like. No rhyme needed."},
   {"find": "Morphology", "say": "Read the meaning. Find the base word in it. Then put mis in front."},
   {"find": "Vocabulary", "say": "Read the sentence first. Then flip the card. Does the meaning fit the sentence?"},
   {"find": "Grammar", "say": "Read each sentence out loud. Which pronoun sounds wrong? Does it do the action, or get it?"},
   {"find": "Spelling", "say": "Say the plural out loud. Look at the last letters of the base word."},
   {"find": "Read:", "say": "Read the Pause and Think question first. It’s in Chapter 22, when Roscuro finds the spoon."},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 22 and 23. Find what Roscuro makes, and what the king does."},
   {"find": "Writer", "say": "Let your character solve the problem. Then read the whole story out loud.",
    "ask": [{"q": "What if my ending isn’t perfect?", "a": "That’s okay! This is a draft. Next week you’ll make it even better."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] Today the queen has died, and two characters are very sad. Watch what each one does. The king makes new laws. Roscuro makes a plan. For example, two kids both lose a soccer game. One practices harder. The other one stomps off and won’t play. Same loss, different choices. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. Check every pronoun one more time. Doing the action? Use I, he, she, we or they. Getting the action? Use me, him, her, us or them. For example: We thanked her. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll build mis words yourself. Read what each word means, then put mis on the front. For example: to manage badly. Mis plus manage is mismanage.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll meet four words from Chapters 22 and 23 and match them to their meanings. Then you’ll use two of them in sentences about Roscuro. Here’s a tip: say your sentence out loud first, then write it. For example, if the word is gloomy: The dungeon was dark and gloomy.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. In each sentence, one pronoun is used the wrong way. Read it out loud and find it. For example: Her ate the last cookie. Her sounds wrong, because she is doing the eating. It should be she.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll sort nine plurals: just s, es, or y to i and es. Find the base word first. For example, daisies. Take off the ies, put the y back, and you get daisy. So daisy changed its y.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 22 and 23, the end of Book the Second. Read the Pause and Think question first. It’s in Chapter 22, when Roscuro finds the queen’s spoon. Stop there and say your answer out loud. Then read Chapter 23, where everything starts to connect.",
      "Read the question first. Then read Chapters 22 and 23 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud what Roscuro makes for himself. Then answer the two questions in full sentences. When you explain what an author means, put it in your own words. For example: When Mom said I had ants in my pants, she meant I couldn’t sit still.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] Today you’ll finish your draft. Write the ending, where your character solves the problem. The best endings let your character do it themselves. For example, the turtle who is scared of water finally paddles across the pond to reach his friend. Nobody carries him. Then you’ll read your whole story out loud. Watch Clara finish hers.",
      "Tap Opti: today’s goal and listen. Then find Draft on the path below. That’s your step today.", "Opti: today’s goal")]}
}

if __name__ == '__main__':
    check_mail(D, 10, 4, sorted(glob.glob(PR + 'lesson-10-[1-4]-*.html')))
    write('lesson-10-4.json', D)
