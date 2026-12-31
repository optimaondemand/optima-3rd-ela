#!/usr/bin/env python3
"""Lesson 10.1 DATA (Refresh 1, week 10 Day 1): The Tale of Despereaux, Chapters 16-17 (Book the Second begins).
Book details checked in Planning docs/despereaux_ocr.txt, Chapters 16-17 only (lines 1623-1907). Botticelli's lesson
on making prisoners suffer is not retold. Scripts follow the five writing rules; examples are never answers on the page
or in the word game. Week 10 glossary, notes, word game and helper live here (Days 2-4 copy them). Writer's Workshop:
Draft, the beginning of the made-up story (Wren, from weeks 8-9)."""
import sys, os, io, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbase import *

G = "Tap Opti: today’s goal and listen."
PR = os.path.expanduser('~/g3w01/pristine/')
W9 = day1(9)
D = {
 "refresh": 1, "wsprog": 1, "writingFocus": "draft",
 "carryLids": ["8.4", "9.4"], "carryTitle": "Your character and your story plan",
 "connector": "Last week Despereaux was sent to the dungeon, and you planned your whole story. This week the book goes back in time to tell a rat’s story, and you draft yours.",
 "transcripts": {"welcome": "Welcome back! Last week, Despereaux was sent down to the dark dungeon. This week, the book goes back in time, before Despereaux was born, to tell a rat’s story. Here’s something to watch for: two characters can look at the same thing and see it in different ways."},
 "glossary": [
  {"w": "draft", "m": "the first try at writing a story"},
  {"w": "perspective", "m": "how one character sees things"},
  {"w": "prefix", "m": "a word part added to the front of a word, like mis in misspell"},
  {"w": "pronoun", "m": "a word that takes the place of a name, like he, she or them"},
  {"w": "subject", "m": "the one in a sentence who does the action"},
  {"w": "object", "m": "the one in a sentence who gets the action"},
  {"w": "plural", "m": "a word that means more than one: cats, boxes, stories"},
  {"w": "jailer", "m": "the person who keeps the prisoners in a jail"},
  {"w": "prisoner", "m": "a person locked up in a jail or dungeon"}],
 "sayWords": ["suspended", "illumination", "obsession", "despicable"],
 "notes": {
  "wgrd": "Good readers notice that two characters can see the same thing in different ways.",
  "vocab": [["suspended", "hanging in the air"], ["illumination", "light, or anything that gives light"],
            ["obsession", "something you think about all the time"], ["despicable", "very bad or mean; not worth liking"]],
  "wordParts": "The prefix mis means wrong or badly: mis + spell = misspell, to spell wrong.",
  "grammar": "A subject pronoun does the action (I, he, she, we, they). An object pronoun gets the action (me, him, her, us, them).",
  "spelling": "Most plurals add s (cat, cats). After s, x, ch or sh, add es (bus, buses). Consonant + y: change y to i and add es (puppy, puppies)."},
 "dol": {
  "a": {"raw": "me and sam fed the ducks",
        "fixed": "<strong>S</strong>am and <strong>I</strong> fed the ducks<strong>.</strong>",
        "why": "Sam is a name, so it needs a capital. Sam and I do the action, so use the subject pronoun I, not me. Put the other person first. The sentence ends with a period."},
  "b": {"raw": "him and his dad fixed the fence",
        "fixed": "<strong>H</strong>e and his dad fixed the fence<strong>.</strong>",
        "why": "The sentence starts with a capital. He and his dad do the action, so use the subject pronoun he, not him. The sentence ends with a period."}},
 "hints": {
  "fill1": {"h1": "Cover the mis at the front of mistreat. Type the word that’s left.", "why": "mis + treat = mistreat. It means to treat someone badly."},
  "fill2": {"h1": "Cover the mis at the front of mislabel. Type the word that’s left.", "why": "mis + label = mislabel. It means to put the wrong label on something."},
  "fill3": {"h1": "Cover the mis at the front of misprint. Type the word that’s left.", "why": "mis + print = misprint. It means a mistake in printing."},
  "fill4": {"h1": "Cover the mis at the front of misjudge. Type the word that’s left.", "why": "mis + judge = misjudge. It means to judge someone wrong."}},
 "flags": {"journal-q2": {"quote": False, "count": 2}, "journal-q3": {"quote": False, "count": 2}},
 "scholar": {"journal-q2": "… and tell what Roscuro says out loud after the match goes out.", "journal-q3": "… and tell what Botticelli makes Roscuro say again and again."},
 "virtue": {"name": "kindness", "title": "Kindness Watch: Was it kind?", "items": [
   {"t": "Gregory holds a lit match close to Roscuro’s face, and his whiskers burn.", "ok": False, "why": "Roscuro was chewing the rope, but burning his whiskers hurts him. That isn’t kind."},
   {"t": "Gregory hands the new prisoner the red cloth and says he’ll need the warmth.", "ok": True, "why": "The dungeon is cold, and Gregory thinks about how the prisoner will feel."},
   {"t": "Botticelli tells Roscuro that rats are about making others suffer.", "ok": False, "why": "He wants Roscuro to hurt people. That is the opposite of kind."}]},
 "predict": {"title": "What will happen next?", "sub": "Make a guess. Next lesson, Opti will show you if you were right.",
  "q": "In Chapter 18, Roscuro goes to see the new prisoner. What do you think he will do?",
  "opts": ["Take the red cloth", "Help the prisoner escape", "Run upstairs right away"]},
 "wordgame": dict(W9["wordgame"], title="Up to the Light",
  sub="Roscuro wants to leave the dark dungeon and find the light. Every right answer lights a step.",
  winWeek="You reached the glowing window at the top. Roscuro found the light!",
  items=mail([
   {"title": "Find the base word", "q": "What is the base word in <b>miscopy</b>?", "opts": ["copy", "scopy"], "a": 0, "why": "mis + copy. To miscopy is to copy something wrong.", "miss": {"1": "Scopy isn’t a word. Cover the mis at the front. What’s left?"}},
   {"title": "What does it mean?", "q": "What does <b>misfile</b> mean?", "opts": ["to put a paper in the right folder", "to put a paper in the wrong folder"], "a": 1, "why": "mis + file. Mis means wrong, so misfile means to file it in the wrong place.", "miss": {"0": "Mis means wrong. Is that the right folder or the wrong one?"}},
   {"title": "Pick the word", "q": "Which word means <b>to send someone the wrong way</b>?", "opts": ["misdirect", "direct"], "a": 0, "why": "mis + direct. To direct is to show the way, so misdirect is to show the wrong way.", "miss": {"1": "Direct means to show the way. Which word has the prefix that means wrong?"}},
   {"title": "Pick the word", "q": "Which word is built on the base word <b>fire</b>?", "opts": ["mister", "misfire"], "a": 1, "why": "mis + fire. When a rocket misfires, it fires the wrong way, or not at all.", "miss": {"0": "Cover the mis in mister. Only ter is left. That’s not fire."}},
   {"title": "Pick the plural", "q": "One <b>fox</b>, two ___. Which spelling is right?", "opts": ["foxs", "foxes"], "a": 1, "why": "Fox ends in x. Words that end in x add es: foxes.", "miss": {"0": "Fox ends in x. Say foxes out loud. Hear the extra beat? That’s es."}},
   {"title": "Pick the plural", "q": "One <b>cherry</b>, two ___. Which spelling is right?", "opts": ["cherries", "cherrys"], "a": 0, "why": "The letter before the y is r, a consonant. So the y changes to i, then add es: cherries.", "miss": {"1": "Look at the letter before the y. It’s r, a consonant. What happens to the y?"}},
   {"title": "Pick the plural", "q": "One <b>bike</b>, two ___. Which spelling is right?", "opts": ["bikes", "bikies"], "a": 0, "why": "Bike doesn’t end in s, x, ch, sh or y. Just add s: bikes.", "miss": {"1": "Bike doesn’t end in y. Most words just add s."}},
   {"title": "Pick the plural", "q": "One <b>brush</b>, two ___. Which spelling is right?", "opts": ["brushs", "brushes"], "a": 1, "why": "Brush ends in sh. Words that end in sh add es: brushes.", "miss": {"0": "Brush ends in sh. Say brushes out loud. Hear the extra beat?"}}])),
 "miss": {"match": VOCAB_MISS_W10A,
  "sort": {"he": "He does the action: He ran. He is a subject pronoun.",
           "she": "She does the action: She laughed. She is a subject pronoun.",
           "we": "We do the action: We sang. We is a subject pronoun.",
           "they": "They do the action: They left. They is a subject pronoun.",
           "him": "Him gets the action: Mom hugged him. Him is an object pronoun.",
           "her": "Her gets the action: I called her. Her is an object pronoun.",
           "us": "Us gets the action: Dad called us. Us is an object pronoun.",
           "them": "Them gets the action: I saw them. Them is an object pronoun.",
           "rats": "Rat doesn’t end in s, x, ch, sh or y. It just adds s.",
           "cells": "Cell doesn’t end in s, x, ch, sh or y. It just adds s.",
           "crowns": "Crown doesn’t end in s, x, ch, sh or y. It just adds s.",
           "matches": "Match ends in ch. Say matches. Hear the extra beat? That’s es.",
           "wishes": "Wish ends in sh. Say wishes. Hear the extra beat? That’s es.",
           "boxes": "Box ends in x. Say boxes. Hear the extra beat? That’s es.",
           "stories": "Story ends in a consonant and y, so the y changed to i, then es.",
           "ladies": "Lady ends in a consonant and y, so the y changed to i, then es.",
           "cities": "City ends in a consonant and y, so the y changed to i, then es."}},
 "guess": [
  {"id": "morph", "reveal": "#morphNotice", "q": "Look at misspell, misread and mismatch. What does mis mean?", "opts": [
   {"t": "wrong, or badly", "ok": True, "why": "Yes! Misspell means spell wrong. Misread means read wrong. Mismatch means match wrong."},
   {"t": "not, or the opposite", "ok": False, "why": "That’s dis, from last week. Does misspell mean the opposite of spell, or spell it wrong?"},
   {"t": "again", "ok": False, "why": "Re means again. Does misread mean read again, or read it wrong?"}]},
  {"id": "gram", "reveal": "#gramNotice", "q": "Gregory is doing the catching. Which one is right?", "opts": [
   {"t": "He caught the rat.", "ok": True, "why": "Yes! He does the action, so use the subject pronoun he."},
   {"t": "Him caught the rat.", "ok": False, "why": "Read it out loud. Him gets an action, like Mom called him. Who is doing the catching?"},
   {"t": "His caught the rat.", "ok": False, "why": "His shows who owns something, like his rope. Who is doing the catching?"}]},
  {"id": "spell", "reveal": "#spellNotice", "q": "One lunch, two ___. Which one is right?", "opts": [
   {"t": "lunches", "ok": True, "why": "Yes! Lunch ends in ch, so it adds es. Say lunches. Hear the extra beat?"},
   {"t": "lunchs", "ok": False, "why": "Lunch ends in ch. Say it out loud with just s. It’s hard to say! What do ch words add?"},
   {"t": "lunchies", "ok": False, "why": "Lunch doesn’t end in y, so there’s no y to change. What do ch words add?"}]},
  {"id": "ww", "q": "Which beginning pulls you in?", "opts": [
   {"t": "This is a story about a girl named Wren.", "ok": False, "why": "That tells us what the story is about, but nothing is happening yet. What starts in the action?"},
   {"t": "Wren pressed her ear to a tomato plant. “You’re thirsty,” she whispered.", "ok": True, "why": "Yes! Wren is doing something, and we hear her talk. We want to know more."},
   {"t": "Once there was a garden. It was a nice garden.", "ok": False, "why": "That tells about the garden, but no one is doing anything. Which one shows a character in action?"}]}],
 "demos": [
  {"id": "morph", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "misbehave", "end": "Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "mis", "say": "Here’s a word: misbehave. Look at the front. See the m, i, s? Cover it with your finger. Behave is left, and behave is a real word."},
   {"who": "opti", "act": "replace", "find": "misbehave", "text": "mis + behave", "say": "So the word has two parts: the prefix mis, plus the base word behave."},
   {"who": "opti", "act": "type", "find": "mis + behave", "text": "\n= behave badly", "say": "Mis means wrong, or badly. When a puppy misbehaves, it behaves badly. It chews your shoe!"}]},
  {"id": "vocab", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.",
   "doc": "…picked the rat up by his tail and held him suspended upside down.\nWhat’s happening: Gregory catches Roscuro chewing on his rope.",
   "end": "Here’s the trick. Picture what the sentence is showing you, like a movie in your head. Now try one with me.", "moves": [
   {"who": "opti", "act": "highlight", "find": "suspended", "say": "Here’s a new word: suspended. Gregory does it to Roscuro."},
   {"who": "opti", "act": "highlight", "find": "picked the rat up by his tail", "say": "First, Gregory picks the rat up by his tail. So Roscuro’s feet are off the ground."},
   {"who": "opti", "act": "highlight", "find": "upside down", "say": "Then he holds him upside down. I can picture it: a rat hanging in the air by his tail."},
   {"who": "opti", "act": "type", "find": "his rope.", "text": "\nsuspended = hanging in the air", "say": "So suspended means hanging in the air."}]},
  {"id": "gram", "pageLabel": "Clara’s page", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "Wren and me planted seeds. Grandpa Joe gave they water.",
   "end": "Subject pronouns do the action. Object pronouns get the action. Say the sentence out loud, and your ear will help you.", "moves": [
   {"who": "clara", "act": "none", "say": "I wrote two sentences about Wren’s garden. Something sounds wrong."},
   {"who": "opti", "act": "highlight", "find": "Wren and me", "say": "Who planted the seeds? Wren and you. You’re doing the action, so use a subject pronoun. Take Wren away and say it: me planted seeds. That sounds wrong."},
   {"who": "clara", "act": "replace", "find": "Wren and me", "text": "Wren and I", "say": "Wren and I planted seeds. I planted seeds. That sounds right."},
   {"who": "opti", "act": "highlight", "find": "gave they", "say": "Now, who got the water? The seeds. They get the action, so use an object pronoun."},
   {"who": "clara", "act": "replace", "find": "gave they", "text": "gave them", "say": "Grandpa Joe gave them water. Now both pronouns are right."}]},
  {"id": "spell", "pageLabel": "Opti’s board", "intro": "Tap Play to watch, or Next to go one part at a time.", "doc": "one bus, two ___\none puppy, two ___",
   "end": "Listen to the end of the word. Ends in s, x, ch or sh? Add es. Ends in a consonant and y? Change the y to i and add es. Most other words just add s.", "moves": [
   {"who": "opti", "act": "highlight", "find": "one bus, two ___", "say": "Here’s bus. It ends in s. If I just add s, I get buss. I can’t even hear it!"},
   {"who": "opti", "act": "replace", "find": "one bus, two ___", "text": "one bus, two buses", "say": "So I add es. Buses. Now I hear an extra beat at the end."},
   {"who": "opti", "act": "highlight", "find": "one puppy, two ___", "say": "Here’s puppy. It ends in y, and the letter before the y is p. That’s a consonant."},
   {"who": "opti", "act": "replace", "find": "one puppy, two ___", "text": "one puppy, two puppies", "say": "So the y changes to i, then I add es. Puppies."}]}],
 "clues": {
  "illumination": {"lead": "Ever since Gregory lit the match, Roscuro can’t stop thinking about it.", "clue": [
    {"t": "on the lookout for light", "ok": True, "why": "Yes! Roscuro is always looking for light. Illumination is about light."},
    {"t": "of all sorts", "ok": False, "why": "That tells how many kinds. Look for what Roscuro is looking for."},
    {"t": "He was always", "ok": False, "why": "That tells how often. Look for what he’s always looking for."}],
   "mean": [
    {"t": "Light, or anything that gives light", "ok": True, "why": "Yes! Check the card."},
    {"t": "A loud noise", "ok": False, "why": "Look at your clue: on the lookout for light. Is that about sound?"},
    {"t": "Darkness", "ok": False, "why": "That’s the opposite. Roscuro is looking for light."}]},
  "obsession": {"lead": "Botticelli is talking to Roscuro, who keeps talking about the light.", "clue": [
    {"t": "tiresome", "ok": True, "why": "Yes! Something gets tiresome when you hear about it again and again. Roscuro talks about light all the time."},
    {"t": "Who cares", "ok": False, "why": "That shows Botticelli doesn’t care. Look for the word that shows he’s tired of hearing about it."},
    {"t": "the light", "ok": False, "why": "That tells what Roscuro thinks about. Look for how Botticelli feels about hearing it so much."}],
   "mean": [
    {"t": "Something you think about all the time", "ok": True, "why": "Yes! Check the card."},
    {"t": "Something you forget about", "ok": False, "why": "Roscuro can’t stop thinking about the light. Look at your clue."},
    {"t": "A kind of lamp", "ok": False, "why": "It’s about light, but the word means how Roscuro thinks about it. Look at your clue."}]},
  "despicable": {"lead": "Botticelli is telling Roscuro what rats think of mice.", "clue": [
    {"t": "the opposite of everything we strive to be", "ok": True, "why": "Yes! Botticelli thinks mice are the opposite of what rats want to be. He thinks they’re bad."},
    {"t": "They are", "ok": False, "why": "That tells who he means. Look for what he thinks of them."},
    {"t": "laughable", "ok": False, "why": "That’s another thing he calls mice. Look for the words that show how bad he thinks they are."}],
   "mean": [
    {"t": "Very bad or mean; not worth liking", "ok": True, "why": "Yes! Check the card."},
    {"t": "Very kind", "ok": False, "why": "Botticelli doesn’t like mice at all. Look at your clue."},
    {"t": "Very small", "ok": False, "why": "Mice are small, but the word is about what Botticelli thinks of them. Look at your clue."}]}},
 "rules": {
  "morph": {"rule": "The prefix mis means wrong, or badly.", "ex": "behave → misbehave"},
  "vocab": {"rule": "Picture what the sentence shows, like a movie in your head.", "ex": "suspended → held upside down by his tail"},
  "gram": {"rule": "A subject pronoun does the action. An object pronoun gets the action.", "ex": "Wren and I planted seeds. Grandpa Joe gave them water."},
  "spell": {"rule": "Most plurals add s. After s, x, ch or sh, add es. Consonant + y: change y to i, add es.", "ex": "buses, puppies"}},
 "demo": {"title": "Clara starts in the action", "doc": "Beginning: Wren loves the school garden.", "moves": [
   {"who": "clara", "act": "none", "say": "Here’s the first line of my plan. Wren loves the school garden. Can I just start my story with that?"},
   {"who": "opti", "act": "highlight", "find": "Wren loves the school garden.", "say": "That tells us she loves it. Show her doing something in the garden instead. Then we’ll see it for ourselves."},
   {"who": "clara", "act": "replace", "find": "Beginning: Wren loves the school garden.", "text": "Wren knelt in the school garden and pressed her ear to a tomato plant.", "say": "Wren knelt in the school garden and pressed her ear to a tomato plant."},
   {"who": "opti", "act": "none", "say": "Now I can see her. Why is she listening to a plant?"},
   {"who": "clara", "act": "type", "find": "tomato plant.", "text": "\n“You’re thirsty,” she whispered. The leaves rustled back.", "say": "You’re thirsty, she whispered. The leaves rustled back."},
   {"who": "opti", "act": "highlight", "find": "The leaves rustled back.", "say": "You never said she’s unusual, but now we know. The book did that too. It showed Roscuro chewing a rope before it told us anything about him."},
   {"who": "clara", "act": "type", "find": "rustled back.", "text": "\nThen she saw the new sign on the fence: PARKING LOT COMING SOON.", "say": "Then she saw the new sign on the fence. Parking lot coming soon."}],
  "end": "Now it’s your turn. Write the beginning of your story. Show your character doing something. Then show the first sign of the problem.",
  "ask": {"who": "clara", "q": "What will your character be doing when your story starts?", "opts": [
   {"t": "Something they love", "reply": "Like Wren in her garden! Now show it, so we can picture it."},
   {"t": "Something ordinary", "reply": "Good. Then let something surprising happen, so the problem can start."},
   {"t": "Something exciting", "reply": "Ooh. Drop us right into it, like the rope and the match in Chapter 16."},
   {"t": "I’m not sure yet", "reply": "Look at your plan. What is your character doing right before the problem shows up?"}]}},
 "studio": {"boxes": ["journal-writing"], "label": "My beginning", "glasses": ["capital", "endmark", "i"], "stronger": False},
 "wwcheck": {"box": "journal-writing", "title": "My beginning", "min": 50, "items": [
   "My first sentence shows my character doing something.", "I showed what my character is like without just telling it.", "I showed the first sign of the problem."],
  "next": "Next time, you’ll draft the middle, where the problem gets harder."},
 "helper": {"idle": W9["helper"]["idle"], "spots": [
   {"find": "What Good Readers", "say": "Ask how Roscuro feels about the light. Then ask how Botticelli feels about it. Same light, different eyes.",
    "ask": [{"q": "Can two characters both be right?", "a": "Sometimes! Each one sees things through what they want and what they believe."}]},
   {"find": "Daily Oral", "say": "Take away the other person and say the sentence. Me fed the ducks, or I fed the ducks?"},
   {"find": "Copywork", "say": "Copy one word at a time. Look back at your book after each word to check it."},
   {"find": "Morphology", "say": "Cover the mis at the front. Is the word that’s left a real word?",
    "ask": [{"q": "Does every word that starts with mis have the prefix?", "a": "No! In mist, if you cover mis, only t is left. That’s not a word, so mis isn’t a prefix there."}]},
   {"find": "Vocabulary", "say": "Read the What’s happening line first. Then picture the sentence like a movie."},
   {"find": "Grammar", "say": "Ask: does this pronoun do the action, or get the action?"},
   {"find": "Spelling", "say": "Say the plural out loud. Hear an extra beat at the end? That’s es."},
   {"find": "Up to the Light", "say": "Read both choices out loud. You can scroll up to look at today’s rules again."},
   {"find": "My Word Study Week", "say": "These stars show your first try on each activity. Doing an activity again is great practice, but the stars stay the same."},
   {"find": "Read:", "say": "Read the Pause and Think question first, so you know where to stop."},
   {"find": "What will happen next", "say": "There’s no wrong guess. Think about what Botticelli told Roscuro to do."},
   {"find": "Kindness Watch", "say": "Ask: does this help someone, or hurt them?"},
   {"find": "Chapter Thinking", "say": "Look back at Chapters 16 and 17. Use a detail from the book in each answer."},
   {"find": "Writer", "say": "Start with your character doing something. What are their hands doing? Where are they?",
    "ask": [{"q": "Do I have to use my plan?", "a": "Your plan is your map. You can change a little as you write. That’s what writers do."}]}]},
 "teach": {"dropTurnNotes": True, "mods": [
  mod("wgrd", "What Good Readers", "[warmly] This week, the story goes back in time, and you meet a rat named Roscuro. Watch for this: two characters can look at the same thing and see it in different ways. For example, a thunderstorm. You might think it’s scary, and your dog might hide under the bed, but your friend might think it’s exciting. Same storm, different eyes. Pick one of the two lenses below. Then write in your journal.",
      "Listen to Opti. Then tap the lens you will use today.", fold=[":scope > p:not(.g3-do)", ":scope > .key-concept"]),
  mod("dol", "Daily Oral", "Let’s fix a sentence. This week, watch the pronouns. When someone does the action, use I, he, she, we or they. Here’s a trick: take away the other person and say it. Me and Kate ran, becomes me ran. That sounds wrong. Kate and I ran. Tap each yellow part to see its rule. Then pick Sentence A or B, and type it the right way.",
      "Tap the yellow parts. Then pick Sentence A or B and type it the right way."),
  mod("morph", "Morphology", "Here’s your goal. You’ll learn a new prefix: mis. Mis goes at the front of a word, and it means wrong, or badly. For example, misspell means to spell wrong. Watch me take one apart. Then you’ll find some base words.", G, "Opti: today’s goal"),
  mod("vocab", "Vocabulary", "Here’s your goal. You’ll learn four words from Chapters 16 and 17. Here’s a detective trick: picture what the sentence is showing you, like a movie in your head. For example: The kitten was so tiny it fit in my palm. I picture a kitten in a hand, so tiny means very small. Watch me try suspended.", G, "Opti: today’s goal"),
  mod("gram", "Grammar", "Here’s your goal. You’ll learn about pronouns. A pronoun takes the place of a name. Some pronouns do the action, like he. Some get the action, like him. For example: He threw the ball. The dog chased him. Watch Clara and me fix her sentences.", G, "Opti: today’s goal"),
  mod("spell", "Spelling", "Here’s your goal. You’ll learn three ways to make a plural. A plural means more than one. Most words just add s, like cat and cats. But listen to the end of the word, because some words need more. Watch me make two plurals.", G, "Opti: today’s goal"),
  mod("read", "^\\s*\\S*\\s*Read:", "Today you’ll read Chapters 16 and 17. Book the Second starts here, years before Despereaux was born. Read the Pause and Think question first. It’s in Chapter 16, when Gregory lights a match. Stop there and say your answer out loud. Then read on.",
      "Read the question first. Then read Chapters 16 and 17 in your book."),
  mod("chq", "Chapter Thinking", "Now show what you understood. First, say out loud how Roscuro got his name. Then answer the two questions in full sentences. When two characters see something differently, tell what each one thinks. For example: Maya thought the movie was funny, but Leo thought it was boring.",
      "Say your answer to the first question out loud. Then answer the two questions in full sentences."),
  mod("write", "Writer.s Workshop", "[warmly] This week, your plan becomes a story. The first try is called a draft. Today you’ll write the beginning, and you’ll start in the action. That means your first sentence shows your character doing something. The book starts Roscuro’s story with him chewing on a rope. For example, instead of, This is a story about a turtle, try, Pebble dipped one toe in the pond and yanked it right back out. Let’s see how Clara starts.",
      "Tap Opti: today’s goal and listen. Then find Draft on the path below. That’s your step today.", "Opti: today’s goal")]}
}
for m in D["teach"]["mods"]:
    if m.get("id") in ("morph", "vocab", "gram", "spell"):
        m["video"] = "g3ela-10-1-teach-" + m["id"]

def _check_clues():
    import re, html as H
    pg = io.open(PR + 'lesson-10-1-despereaux.html', encoding='utf-8').read()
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
    check_mail(D, 10, 1, sorted(glob.glob(PR + 'lesson-10-[1-4]-*.html')))
    write('lesson-10-1.json', D)
