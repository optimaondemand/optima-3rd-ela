"""Week-level DATA shared by the refreshed lessons of a week: copied from that week's Day 1 DATA so the
glossary, journal notes and helper stay the same all week."""
import io, json, os
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def day1(week):
    return json.load(io.open(os.path.join(REPO, 'data', 'lesson-%d-1.json' % week), encoding='utf-8'))

def write(name, D):
    p = os.path.join(REPO, 'data', name)
    from plates_s1 import PLATES   # Semester Refresh 1 plates, weeks 2-6 (kept on every rerun)
    k = name.replace('lesson-', '').replace('.json', '')
    if k in PLATES and 'plate' not in D: D = dict(D, plate=PLATES[k])
    io.open(p, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, indent=1))
    n = sum(len(m.get('script', '')) for m in D.get('teach', {}).get('mods', [])) + len(D.get('transcripts', {}).get('welcome', ''))
    for d in [D.get('demo')] + D.get('demos', []):
        if d: n += sum(len(m.get('say', '')) for m in d['moves']) + len(d.get('end', '')) + (len(d['ask']['q']) + sum(len(o['reply']) for o in d['ask']['opts']) if d.get('ask') else 0)
    print('wrote', p, '· scripts:', n, 'characters')

def mod(id, find, script, todo, label=None, fold=None):
    m = {"id": id, "find": find, "fold": fold or [], "todo": todo, "script": script}
    if label: m["label"] = label
    return m

def mail(items):
    for k, it in enumerate(items): it["s"] = "morph" if k < 4 else "spell"
    return items

# Reasons for wrong taps on the vocabulary Quick Match (same four words all of week 1)
VOCAB_MISS_W1 = {
 "bulletin": "Bulletin goes with board. Which meaning is about a board where people leave messages?",
 "examined": "Think about what Dr. Dan did to Stanley in his office. Which meaning fits that?",
 "enormous": "The board was big enough to lie across a whole bed. Which meaning is about size?",
 "marvel": "Dr. Dan couldn’t explain a flat boy, and he was amazed. Which meaning is about that feeling?"}

# Week 2: Days 1-2 use four Chapter 1 words; Days 3-4 use four Chapter 2 words.
VOCAB_MISS_W2A = {
 "cheerfully": "Stanley wasn’t hurt, and he sounded happy under the board. Which meaning is about a happy way?",
 "politeness": "The Lambchops like careful speech. Which meaning is about good manners?",
 "measurements": "The nurse found out Stanley was four feet tall. Which meaning is about size?",
 "altered": "A tailor works on clothes so they fit. Which meaning is about changing something?"}
VOCAB_MISS_W2B = {
 "grating": "Mrs. Lambchop’s ring slipped between metal bars over a hole. Which meaning is about bars?",
 "envelope": "Stanley was mailed in one. Which meaning is about mailing?",
 "valuable": "Thomas wrote it on Stanley’s envelope so people would be careful. Which meaning is about being worth a lot?",
 "limber": "Stanley’s envelope was folded, and he straightened right up. Which meaning is about bending easily?"}


def check_mail(D, week, day, pages):
    """Word-game rules (skill: 8 items, none repeated in the week, none an answer on the page). Every bold target
    word and every right answer must be new this week, must not show up on any of the week's pages, and must not
    be an example in any script or demo. pages: the week's pristine files."""
    import re, html as H, glob
    def words(t): return set(re.findall(r"[a-z]+", H.unescape(re.sub(r'<[^>]+>', ' ', t)).lower()))
    def targets(D):
        out = set()
        for it in D["wordgame"]["items"]:
            out |= set(w for w in re.findall(r'<b>([^<]+)</b>', it["q"]) for w in [w.lower()] if len(w) > 2)
            r = it["opts"][it["a"]].strip().lower()
            if re.fullmatch(r"[a-z]+", r): out.add(r)   # a one-word right answer is a target too
        return out
    mine = targets(D)
    assert len(D["wordgame"]["items"]) == 8, 'need 8 word-game items'
    for k in range(1, 5):
        if k == day: continue
        f = os.path.join(REPO, 'data', 'lesson-%d-%d.json' % (week, k))
        if os.path.exists(f):
            other = targets(json.load(io.open(f, encoding='utf-8')))
            assert not (mine & other), 'word game repeats day %d: %s' % (k, sorted(mine & other))
    def answers(pg):
        """the words a student taps, types or sorts in the page's own games"""
        out = set()
        for pat in (r'data-answer="([^"]+)"', r'<span class="sort-chip"[^>]*>([^<]+)<', r'class="match-item is-word"[^>]*>([^<]+)<',
                    r'class="spotter-word"[^>]*>([^<]+)<', r'class="ladder-word"[^>]*>([^<]+)<', r'class="fillin-item">[^<]*<em>([^<]+)</em>',
                    r'class="spell-word[^"]*"[^>]*>([^<]+)<'):
            for m in re.findall(pat, pg): out |= set(re.findall(r"[a-z]+", H.unescape(m).lower()))
        m = re.search(r'var\s+(?:DICE|SPELL_DICE|diceWords)\w*\s*=\s*\[(.*?)\]', pg, re.S)
        if m: out |= set(re.findall(r"[a-z]+", m.group(1).lower()))
        return out
    seen = set()
    for f in pages: seen |= answers(io.open(f, encoding='utf-8').read())
    ex = json.dumps([D.get("demo", {}).get("doc"), [d.get("doc") for d in D.get("demos", [])],
                     [[o.get("t") for o in g.get("opts", [])] + [i if isinstance(i, str) else i.get("t") for i in g.get("items", [])] for g in D.get("guess", [])]], ensure_ascii=False)
    seen |= set(w for w in words(ex) if len(w) > 2)   # little words (so, we) turn up in any example sentence
    hit = sorted(w for w in mine if w in seen)
    assert not hit, 'word-game answers that are game answers on a week %d page or examples in a demo or guess: %s' % (week, hit)
    print('word game ok:', ', '.join(sorted(mine)))

# Week 3: one word set per chapter. Day 1 = Chapter 3, Day 2 = Chapter 4, Days 3-4 = Chapter 5.
VOCAB_MISS_W3A = {
 "jealous": "Arthur piled books on himself to get flat like Stanley. Which meaning is about wanting what someone else has?",
 "spool": "Stanley borrowed it so Arthur could fly him. Which meaning is about holding string?",
 "breeze": "It was a windy day, and Stanley turned to meet it. Which meaning is about wind?",
 "cross": "Stanley wouldn’t even speak to his brother. Which meaning is about being angry?"}
VOCAB_MISS_W3B = {
 "museum": "Mr. Dart is the director of the Famous Museum of Art. Which meaning is about a place where paintings are kept?",
 "sneak": "The thieves came in through a secret trapdoor so no one would see. Which meaning is about moving quietly?",
 "frightened": "Stanley heard the thieves talk about what they’d do if they were caught. Which meaning is about being scared?",
 "disguise": "Mr. Dart gave Stanley a dress, a hat and a wig so he’d look like a painting. Which meaning is about looking like someone else?"}
VOCAB_MISS_W3C = {
 "gloomy": "Mr. Dart was gloomy because paintings kept getting stolen. Which meaning is about feeling sad?",
 "brave": "Stanley kept his sad feelings to himself so his parents wouldn’t worry. Which meaning is about facing something hard?",
 "pump": "Arthur used one to blow Stanley back up. Which meaning is about pushing air?",
 "celebrate": "The Lambchops made hot chocolate when Stanley was round again. Which meaning is about a happy party?"}

# Week 4: one word set all week (mail words).
VOCAB_MISS_W4 = {
 "insurance": "The Lambchops paid extra in case something went wrong in the mail. Which meaning is about being paid back if something gets lost?",
 "expensive": "Mailing Stanley cost less than a ticket, because a ticket cost so much. Which meaning is about money?",
 "airmail": "Air is in the word. Which meaning is about mail that flies?",
 "postcard": "It has a picture on the front, and you mail it with no envelope. Which meaning fits that?"}

# Week 5: review words, one from each of weeks 1-4.
VOCAB_MISS_W5 = {
 "marvel": "Dr. Dan had never seen a flat boy before. Which meaning is about being amazed?",
 "measurements": "The nurse found out how tall and wide Stanley was. Which meaning is about size?",
 "jealous": "Arthur piled books on himself to be flat like Stanley. Which meaning is about wanting what someone else has?",
 "expensive": "Mailing Stanley cost less than a ticket. Which meaning is about money?"}

# Week 6 (nonfiction): one word set per article. Day 1 maps, Day 2 mail, Day 3 postcards, Day 4 letter parts.
VOCAB_MISS_W6A = {
 "scale": "One inch on the map can stand for one mile. Which meaning is about how far apart places are?",
 "compass rose": "It shows the four directions. Which meaning is about north, south, east and west?",
 "key": "On a map, the key tells what the little pictures mean. Which meaning fits that?",
 "symbol": "A tiny tree can stand for a park. Which meaning is about standing for something?"}
VOCAB_MISS_W6B = {
 "carrier": "This person picks up your letter and brings mail to your door. Which meaning is about a person’s job?",
 "sort": "Machines put the letters into groups by ZIP code. Which meaning is about putting things into groups?",
 "ZIP code": "It’s a number on the envelope that tells where the letter is going. Which meaning is about a number?",
 "deliver": "The carrier brings the letter to the right mailbox. Which meaning is about bringing something?"}
VOCAB_MISS_W6C = {
 "souvenir": "People buy postcards on trips to remember where they went. Which meaning is about remembering a place?",
 "collect": "Some people kept lots of postcards, like trading cards. Which meaning is about saving many of one kind of thing?",
 "popular": "Picture postcards were liked by lots and lots of people. Which meaning is about being liked by many people?",
 "message": "The back of a postcard has a few lines for you to write. Which meaning is about words you send?"}
VOCAB_MISS_W6D = {
 "heading": "It goes at the very top, with your address and the date. Which meaning fits the top of a letter?",
 "greeting": "It says hello, like Dear Grandma. Which meaning is about saying hello?",
 "closing": "It says goodbye, like Your friend. Which meaning is about saying goodbye?",
 "signature": "It’s your name, written at the very end. Which meaning is about your name?"}

# Week 7 (nonfiction): one word set per article. Day 1 text features, Day 2 communication, Day 3 regions, Day 4 travel guides.
VOCAB_MISS_W7A = {
 "heading": "It’s a title, but just for one part of the article. Which meaning fits that?",
 "caption": "You find it under a picture. Which meaning is about a picture?",
 "glossary": "It’s at the back of a book, and it tells what words mean. Which meaning fits that?",
 "diagram": "It’s a drawing with labels and arrows. Which meaning is about a drawing?"}
VOCAB_MISS_W7B = {
 "telegraph": "It sent signals along wires in the 1800s. Which meaning is about wires?",
 "invention": "The telephone was one, and so was email. Which meaning is about something new that someone made?",
 "scroll": "Long ago, people wrote on it and rolled it up. Which meaning is about rolling up?",
 "instant": "An email gets there right away. Which meaning is about right away?"}
VOCAB_MISS_W7C = {
 "region": "The Midwest is one, and so is the Southwest. Which meaning is about a big part of a country?",
 "climate": "It tells if a place is usually warm or cold, wet or dry. Which meaning is about weather?",
 "canyon": "The Grand Canyon is more than a mile deep. Which meaning is about a deep valley?",
 "desert": "It gets very little rain. Which meaning is about a dry place?"}
VOCAB_MISS_W7D = {
 "vivid": "Vivid details paint a picture in your head. Which meaning is about being clear and bright?",
 "organize": "Headings help put a travel guide in order. Which meaning is about putting things in order?",
 "located": "A travel guide tells where a place is. Which meaning is about where something is?",
 "explore": "A travel guide helps you look around a new place. Which meaning is about looking around?"}

# Week 8 (The Tale of Despereaux): Day 1 = Chapters 1-2, Day 2 = Chapters 3-4, Days 3-4 = Chapters 5-7.
VOCAB_MISS_W8A = {
 "sickly": "Despereaux coughed and sneezed so often he carried a handkerchief. Which meaning is about being sick?",
 "ridiculous": "Aunt Florence couldn’t believe a mouse could be that small. Which meaning is about something too strange to believe?",
 "disappointment": "His mother wanted more babies, and only one lived. Which meaning is about a sad, let-down feeling?",
 "determined": "The sun was weak, but it still shone through the window. Which meaning is about not giving up?"}
VOCAB_MISS_W8B = {
 "scurried": "Merlot went up a chair and hopped onto a table, fast. Which meaning is about running with quick little steps?",
 "instructed": "Furlough told Despereaux how to move: side to side. Which meaning is about telling someone how to do something?",
 "brilliant": "Despereaux stared up into the light from the colored windows. Which meaning is about light?",
 "nearsighted": "The king couldn’t tell a mouse from a bug unless it was right in front of him. Which meaning is about seeing?"}
VOCAB_MISS_W8C = {
 "adoringly": "Despereaux has just fallen in love with the princess. Which meaning is about love?",
 "council": "Lester calls a meeting so the mice can decide something together. Which meaning is about a group that meets?",
 "velvet": "The Pea says Despereaux’s ears are soft, like this. Which meaning is about something soft?",
 "honor": "The knight in Despereaux’s book says it to the fair maiden. Which meaning is about great respect?"}

# Week 9 (The Tale of Despereaux): Day 1 = Ch. 8-9, Day 2 = Ch. 10-11, Days 3-4 = Ch. 12-13 words.
VOCAB_MISS_W9A = {
 "commanding": "Furlough says the Council isn’t asking, they’re telling. Which meaning is about an order?",
 "endangers": "The Head Mouse says humans can’t be trusted, so sitting with them is risky for every mouse. Which meaning is about danger?",
 "assurance": "Despereaux wants to know his love will come to a good end. Which meaning is about a promise that things will be okay?",
 "drooping": "The mice listen with their ears flat and their whiskers hanging. Which meaning is about hanging down?"}
VOCAB_MISS_W9B = {
 "renounce": "The Head Mouse tells Despereaux to say he is sorry. Which meaning is about saying you give something up?",
 "civilized": "The Head Mouse wants the trial to be orderly. Which meaning is about calm and polite?",
 "defiance": "Despereaux has just said no to the whole Mouse Council. Which meaning is about standing up against someone?",
 "appreciate": "The threadmaster says thank you first. Which meaning is about being thankful?"}
VOCAB_MISS_W9C = {
 "farewell": "Adieu is what Antoinette shouts as her son is led away. Which meaning is about saying goodbye?",
 "unbearable": "Despereaux can’t stand not telling the princess what happened to him. Which meaning is about something too hard to stand?",
 "perfidy": "His own brother is taking him to the dungeon. Which meaning is about turning against someone who trusts you?",
 "trembling": "Despereaux tries hard not to shake in front of his mother. Which meaning is about shaking?"}
VOCAB_MISS_W10A = {
 "suspended": "Gregory holds Roscuro by his tail, upside down, off the ground. Which meaning is about hanging in the air?",
 "illumination": "Roscuro is always on the lookout for light. Which meaning is about light?",
 "obsession": "Botticelli is tired of Roscuro thinking about light all the time. Which meaning is about thinking about something all the time?",
 "despicable": "Botticelli says mice are the opposite of everything rats want to be. Which meaning is about being bad and not worth liking?"}
VOCAB_MISS_W10B = {
 "longingly": "Roscuro stares into the match light because he wants it so much. Which meaning is about wanting something very much?",
 "enchanted": "Everything glitters, and Roscuro is filled with delight. Which meaning is about delight, like a spell?",
 "glimmered": "The sequins on the Pea’s gown wink in the light. Which meaning is about a small, flickering shine?",
 "tapestries": "They hang in the castle, sewn in gold. Which meaning is about big cloths with pictures sewn in?"}
VOCAB_MISS_W10C = {
 "ornate": "The chandelier is beautiful, with crystals hanging from it. Which meaning is about fancy decoration?",
 "spectacle": "Roscuro hangs from the chandelier, admiring the party below. Which meaning is about something amazing to watch?",
 "merriment": "There is so much music, laughing and juggling that no one hears the Pea. Which meaning is about happy fun?",
 "masterwork": "Cook made her very best soup for the banquet. Which meaning is about the best thing someone has made?"}
VOCAB_MISS_W10D = {
 "revenge": "Roscuro wants to pay the Pea back for how she looked at him. Which meaning is about hurting someone back?",
 "crooked": "Roscuro’s broken heart heals, but in a lopsided way. Which meaning is about being bent, not straight?",
 "consequence": "The author says every action has one, no matter how small. Which meaning is about what happens because of something you did?",
 "outlaw": "The king declares that all rats are against the law. Which meaning is about being against the law?"}
VOCAB_MISS_W11A = {
 "resemble": "Mig’s ears start to look like pieces of cauliflower. Which meaning is about looking like something else?",
 "unconcerned": "Uncle doesn’t care what Mig wants, and neither did her parents. Which meaning is about not caring?",
 "billowing": "The tablecloth puffs out behind her father as he walks away. Which meaning is about puffing out in the wind?",
 "duty": "The author says you must read on. Which meaning is about something you must do?"}
VOCAB_MISS_W11B = {
 "horizon": "Mig sees something glowing far away, where the sun is setting. Which meaning is about where the land meets the sky?",
 "daintily": "The white horse sets its feet down high and careful. Which meaning is about small and careful?",
 "slumbering": "Seeing the royal family wakes up a need that was asleep inside Mig. Which meaning is about sleeping?",
 "nonsense": "Uncle thinks Mig’s wish to be a princess is silly. Which meaning is about silly talk?"}
VOCAB_MISS_W11C = {
 "innumerable": "The author says Mig got so many clouts they were uncountable. Which meaning is about too many to count?",
 "possessions": "Uncle says his sheep and his girl are all he has left. Which meaning is about things that belong to someone?",
 "dour": "Louise never laughs. Ever. Which meaning is about being serious and gloomy?",
 "sympathy": "The Pea is sorry that Mig’s mother died too. Which meaning is about feeling sorry for someone?"}
VOCAB_MISS_W11D = {
 "seamstress": "Mig is supposed to sew, but she sews a cloak to her own dress. Which meaning is about a sewing job?",
 "reputation": "Everyone knows Cook is good with difficult helpers. Which meaning is about what people think of someone?",
 "depths": "The smell comes up from the deepest, darkest part of the dungeon. Which meaning is about the deepest parts?",
 "bungle": "Cook is sure Mig will mess up the job. Which meaning is about doing something badly?"}
VOCAB_MISS_W12A = {
 "ominous": "The dungeon is quiet, but not in a good way. Which meaning is about feeling that something bad will happen?",
 "ferocious": "Mig is amazed that Gregory eats the bones. Which meaning is about being fierce and wild?",
 "admiringly": "Mig watches Gregory eat, and she thinks he’s wonderful. Which meaning is about thinking someone is great?",
 "foolish": "Gregory says everyone has a silly dream, even him. Which meaning is about not being wise?"}
VOCAB_MISS_W12B = {
 "aspirations": "Roscuro says these make a serving girl wish to be a princess. Which meaning is about hopes and dreams?",
 "triumph": "Roscuro says it’s time for Mig to have glory. Which meaning is about a big win?",
 "diabolical": "Roscuro’s plan is to bring the princess to darkness. Which meaning is about being wicked?",
 "skedaddle": "Mig asks the mouse if he’s going to run off. Which meaning is about running away fast?"}
VOCAB_MISS_W12C = {
 "pondering": "Despereaux sits and wonders what he’ll do without his tail. Which meaning is about thinking hard?",
 "gratitude": "Despereaux was saved just in time, and he’s thankful. Which meaning is about feeling thankful?",
 "exhaustion": "Right after he weeps, Despereaux lies down and sleeps. Which meaning is about being very tired?",
 "covert": "Roscuro tells Mig to whisper so no one finds out. Which meaning is about being secret?"}
VOCAB_MISS_W12D = {
 "annoyed": "The Pea is woken up in the night and asked, Whatever for? Which meaning is about being bothered?",
 "defiant": "The Pea lifts her head and stares right at the rat. Which meaning is about standing up to someone?",
 "sorrow": "The Pea is deeply sad that her mother is gone. Which meaning is about deep sadness?",
 "empathy": "The Pea thinks about how badly Mig wants to be a princess. Which meaning is about understanding how someone feels?"}
VOCAB_MISS_W13A = {
 "despair": "Despereaux slept too long, and the rat has already taken the princess. Which meaning is about having no hope?",
 "comfort": "Cook is crying, and soup used to make people feel better. Which meaning is about helping someone feel better?",
 "forgiveness": "Lester asks his son to stop being angry at him. Which meaning is about letting go of anger?",
 "repent": "Despereaux tells the Council they did wrong and should be sorry. Which meaning is about being truly sorry?"}
VOCAB_MISS_W13B = {
 "extraordinary": "The king loves with his whole heart, and that’s special. Which meaning is about being very unusual?",
 "dismay": "The king won’t listen, and Despereaux stares at him, worried. Which meaning is about a sinking, worried feeling?",
 "quest": "Despereaux is going back into the dungeon to save the princess. Which meaning is about a long, important trip?",
 "disagreeable": "Hovis talks about the jobs nobody wants to do. Which meaning is about something unpleasant?"}
VOCAB_MISS_W13C = {
 "perspective": "The author helps you see how small Despereaux really is. Which meaning is about a way of seeing something?",
 "purpose": "Despereaux has a reason for pushing the thread: to save the princess. Which meaning is about the reason you do something?",
 "emboldened": "The smell of soup makes Despereaux feel braver. Which meaning is about being made braver?",
 "paralyzed": "Despereaux is so scared he can’t move at all. Which meaning is about not being able to move?"}
VOCAB_MISS_W13D = {
 "wafted": "The smell of soup floats over to Despereaux’s nose. Which meaning is about floating through the air?",
 "anxiously": "Cook is worried that Despereaux won’t like her soup. Which meaning is about being worried?",
 "opportunity": "Cook says this is a mouse’s one chance to get away. Which meaning is about a good chance?",
 "indicator": "Cook says feeding a mouse soup is a sign of strange days. Which meaning is about a sign?"}
VOCAB_MISS_W14A = {
 "accustomed": "Despereaux’s eyes get used to the dark, so he moves faster. Which meaning is about getting used to something?",
 "gusto": "Despereaux pushes the thread so hard that it rolls away from him. Which meaning is about lots of energy?",
 "dire": "Despereaux is tiny, alone, and surrounded by rats. Which meaning is about very bad and dangerous?",
 "assistance": "Botticelli offers to help Despereaux find the princess. Which meaning is about help?"}
VOCAB_MISS_W14B = {
 "unpleasant": "Holding a rat’s tail feels scaly and cold. Which meaning is about not nice?",
 "vengeful": "The rats want to get back at mice. Which meaning is about getting back at someone?",
 "contemplate": "What Despereaux sees is too horrible to think about. Which meaning is about thinking for a long time?",
 "sentiment": "Mig has heard many times that nobody cares what she wants. Which meaning is about a feeling or idea someone says?"}
VOCAB_MISS_W14C = {
 "fragile": "The Pea feels how easily her heart could be hurt. Which meaning is about being easy to break?",
 "torment": "Roscuro thinks the princess is teasing him about soup. Which meaning is about making someone suffer?",
 "mend": "Hearts can break and then heal again. Which meaning is about fixing something?",
 "atone": "Mig’s father treats her like a princess to make up for what he did. Which meaning is about making up for something wrong?"}
VOCAB_MISS_W14D = {
 "cupped": "Gregory held Despereaux in his curved hand. Which meaning is about a hand shaped like a cup?",
 "adoring": "The king loves the princess very much. Which meaning is about loving someone a lot?",
 "banquet": "Everyone gathers at a big table with a kettle of soup. Which meaning is about a big, fancy meal?",
 "light": "Gregory says stories help in the dark. Which meaning is about bringing hope?"}
VOCAB_MISS_W15A = {
 "exhausted": "Despereaux’s mother has just worked hard to have her babies. Which meaning is about being very tired?",
 "proclaimed": "Antoinette says it from her bed so everyone hears. Which meaning is about saying something loudly?",
 "released": "Gregory lets go of Roscuro’s tail and flings him away. Which meaning is about letting go?",
 "apologize": "Gregory wants Roscuro to say sorry for chewing the rope. Which meaning is about saying sorry?"}
VOCAB_MISS_W15B = {
 "beckoning": "The crystals swing and twinkle, as if they’re waving Roscuro closer. Which meaning is about calling someone closer?",
 "discovered": "Somebody is bound to spot a rat on a chandelier. Which meaning is about being found?",
 "insult": "Rat is a word that hurts Roscuro’s feelings. Which meaning is about words that hurt?",
 "enemy": "The princess doesn’t like Roscuro. He took her to the dungeon. Which meaning is about someone against you?"}
VOCAB_MISS_W15C = {
 "renounce": "The council wants Despereaux to take back what he did. Which meaning is about giving something up?",
 "revenge": "Roscuro wants to hurt the princess because she hurt his feelings. Which meaning is about getting back at someone?",
 "empathy": "The princess thinks about how Mig must feel. Which meaning is about understanding someone’s feelings?",
 "duty": "A knight must protect the princess. Which meaning is about something you must do?"}
VOCAB_MISS_W15D = {
 "determined": "The sun is weak, but it keeps shining through the window. Which meaning is about not giving up?",
 "bravery": "Despereaux says no to the whole Mouse Council. Which meaning is about doing something scary?",
 "forgiveness": "Despereaux chooses to stop being angry at his father. Which meaning is about forgiving?",
 "knight": "The princess calls Despereaux her protector, with a needle for a sword. Which meaning is about a brave fighter?"}
VOCAB_MISS_W16A = {
 "dreamily": "Despereaux stares at the colored light as if he’s in a happy dream. Which meaning is about a dreamy way?",
 "revealed": "Despereaux comes out of his hiding hole, and the princess sees him. Which meaning is about showing something hidden?",
 "glimmer": "Roscuro will take even the tiniest bit of light. Which meaning is about a tiny bit of light?",
 "longed": "Roscuro wants light more than anything. Which meaning is about wanting very much?"}
VOCAB_MISS_W16B = {
 "encountered": "Roscuro comes upon the queen’s spoon lying on the floor. Which meaning is about coming upon something?",
 "lopsided": "Roscuro’s heart heals crooked, like bad stitching. Which meaning is about crooked?",
 "clasped": "Lester holds his paws tightly together while he begs. Which meaning is about holding tightly?",
 "ignored": "The Head Mouse keeps talking, but Lester doesn’t listen to him. Which meaning is about paying no attention?"}
VOCAB_MISS_W16C = {
 "access": "The princess lets Roscuro go upstairs whenever he wants. Which meaning is about being allowed in?",
 "belonged": "Roscuro never feels at home upstairs or downstairs. Which meaning is about fitting in?",
 "adventures": "Despereaux and the princess do exciting things together. Which meaning is about exciting trips?",
 "glowing": "The princess shines with happiness at the banquet. Which meaning is about shining?"}
VOCAB_MISS_W16D = {
 "chiaroscuro": "Roscuro’s full name means light and dark together. Which meaning is about light and dark?",
 "illumination": "Roscuro loves light of all kinds. Which meaning is about light?",
 "mend": "Some broken hearts never get fixed. Which meaning is about fixing?",
 "perfidy": "Despereaux’s own father and brother turned against him. Which meaning is about breaking trust?"}
