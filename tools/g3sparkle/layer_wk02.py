"""Refresh 1, week 2 layer pieces (Dec 17 2026). Patches every copy of the layer source that holds the anchor
(g3-sparkle.js/.css, tools/g3sparkle/g3mod.js, g3.css, v3.js/.css, seed3.js), the same way layer_wk01*.py do.

1. kind: 'pick' guesses. Writer's Workshop week 2 needs "sort Clara's events into Beginning, Middle, End" (2.1)
   and "pick the time-order word for each event" (2.2). Each item gets one button per choice. A right tap locks
   the row and says why; every wrong tap gives its own reason from item.miss[choice] (Bethany, Dec 17: never just
   "Not quite, try again").
   DATA.guess entry: { id, kind: 'pick', q, choices: [..], items: [{ t, a, why, miss: { '1': reason } }], done }
2. DATA.carryLids: which lessons' notebook pages come back on the carry card. Without it the card shows this
   week's earlier pages (week 1 behavior). Lesson 2.1 needs week 1's pages (moment, telling, details), so it
   names them: ["1.2", "1.3", "1.4"].
3. dropSortChip wrong-drop reasons never showed on any page. The wrapper (ported from G4 ELA) reads the picked chip
   from g._oaoSel, which nothing has ever set, so `wrong` was always false: no DATA.miss.sort reason, no hint count,
   no owl on a right drop. It now falls back to the page's own sortSelected. Found by tools/g3sparkle/wrongtap.py on
   lesson 2.1; it also affects every Q3/Q4 page with a pickSortChip sort (40 pages), where DATA.miss.sort exists.
4. Finished layer cards (Mail Stanley, My Word Study Week, Pin It Up…) stayed full size (22px title, 44px chip,
   5px top border) next to finished activities (18px, 34px, 3px), so a folded Word Study tab had two font sizes
   (Bethany, Dec 18). They now fold the same way, and match the activity sizes on phones too.
5. Manners Watch on refresh pages was its own look (lavender box, bare emoji, Nunito 21px, an "After you read"
   label). It now has the card look of the activities around it: round icon chip, Lora title, a top band, and the
   same folded size. It keeps its lavender as the virtue card's color. Refresh pages only (.g3-r1), so the Q3/Q4
   Courage Watch doesn't change.
Each edit applies on its own, so the script can be re-run after layer_all.sh."""
import io, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(ROOT)

PICK_JS = r"""
/* Tap the right choice for each item (Writer's Workshop "try it together", week 2 on): sort events into
   Beginning / Middle / End, or pick the time-order word for each event. A right tap locks the row; every wrong
   tap says why (item.miss[choice]).
   item.a is the right choice's index, or a list when more than one is right (Next and Then both fit a middle event).
   DATA.guess entry: { id, kind: 'pick', q, choices: [..], items: [{ t, a, why, miss: { '1': reason } }], done } */
function g3Pick(G, host) {
  var KEY = 'oao.g3ela.guess.' + LID + '.' + G.id, picks = Sparkle.get(KEY, {}) || {};
  function ok(it, v) { return Array.isArray(it.a) ? it.a.indexOf(v) >= 0 : v === it.a; }
  function paint() {
    var all = G.items.every(function (it, i) { return picks[i] !== undefined && picks[i] !== null && ok(it, picks[i]); });
    host.innerHTML = '<div class="g3-guess g3-pick"><p class="g3-guess-q">' + esc(G.q) + '</p>' + G.items.map(function (it, i) {
      var pk = picks[i], has = pk !== undefined && pk !== null, right = has && ok(it, pk);
      return '<div class="g3-yn"><p class="g3-yn-t">' + esc(it.t) + '</p><div class="g3-yn-btns g3-pick-btns">' +
        G.choices.map(function (c, v) {
          return '<button type="button" class="g3-opt-btn g3-guess-btn' + (has && pk === v ? (right ? ' right' : ' wrong') : '') + '" data-i="' + i + '" data-v="' + v + '"' + (right ? ' disabled' : '') + '>' + esc(c) + '</button>';
        }).join('') + '</div>' +
        (has ? '<p class="g3-guess-why ' + (right ? 'ok' : 'no') + '">' + (right ? '✅ ' + esc(it.why || '') : '🤔 ' + esc((it.miss || {})[pk] || G.miss || 'Not that one. Read it again.')) + '</p>' : '') + '</div>';
    }).join('') + (all && G.done ? '<p class="g3-guess-why ok g3-pick-done">✅ ' + esc(G.done) + '</p>' : '') + '</div>';
    host.querySelectorAll('.g3-guess-btn').forEach(function (b) {
      b.onclick = function () { picks[+b.dataset.i] = +b.dataset.v; Sparkle.set(KEY, picks); paint(); };
    });
    if (window.refreshTallFrame) try { refreshTallFrame(); } catch (e) {}
  }
  paint();
}
"""
PICK_CSS = ("\n.g3-pick-btns { flex-wrap: wrap; } .g3-pick-btns .g3-guess-btn { min-width: 96px; }"
            "\n.g3-pick-btns .g3-guess-btn[disabled] { opacity: 1; cursor: default; }\n")

def patch(path, edits, tag=None):
    """apply each (old, new) edit whose old text is there and whose new text isn't yet"""
    if not os.path.exists(path): return
    s = io.open(path, encoding='utf-8').read()
    a = s.find("/* Tap the right choice for each item")
    if a >= 0:   # bring an already-added g3Pick up to this version
        b = s.index("/* Yes / Not yet checks on Clara's work", a)
        s = s[:a] + PICK_JS.lstrip('\n') + s[b:]
        edits = [e for e in edits if 'Tap the right choice' not in e[1]]
    n = 0
    for old, new in edits:
        if new in s or old not in s: continue
        assert s.count(old) == 1, (path, old[:60])
        s = s.replace(old, new, 1); n += 1
    if s != io.open(path, encoding='utf-8').read():
        io.open(path, 'w', encoding='utf-8').write(s); print('layer_wk02: %d edit(s) in %s' % (n, path))
    else: print('layer_wk02: already in', path)

JS_EDITS = [
    ("    if (G.kind === 'yesno') { g3YesNo(G, host); return; }\n",
     "    if (G.kind === 'yesno') { g3YesNo(G, host); return; }\n    if (G.kind === 'pick') { g3Pick(G, host); return; }   /* layer_wk02 */\n"),
    ("/* Yes / Not yet checks on Clara's work (Writer's Workshop \"try it together\").",
     PICK_JS.lstrip('\n') + "/* Yes / Not yet checks on Clara's work (Writer's Workshop \"try it together\")."),
    ("return p.lid !== LID && p.lid !== st.lid && String(p.lid).split('.')[0] === String(LESSON.week); });",
     "return p.lid !== LID && p.lid !== st.lid && (DATA.carryLids ? DATA.carryLids.indexOf(String(p.lid)) >= 0 : String(p.lid).split('.')[0] === String(LESSON.week)); });"),
    ("  var sel = g ? g._oaoSel : null;\n  var wrong = sel && sel.getAttribute('data-group') !== colName;",
     "  var sel = g ? (g._oaoSel || window.sortSelected || null) : null;   /* layer_wk02: _oaoSel was never set */\n  var wrong = sel && sel.getAttribute('data-group') !== colName;"),
]
for P in ('g3-sparkle.js', 'tools/g3sparkle/g3mod.js', 'tools/g3sparkle/v3.js', 'tools/g3sparkle/seed3.js'):
    patch(P, JS_EDITS, 'layer_wk02 */')

CSS_ANCHOR = ".g3-yn-btns { display: flex; gap: 8px; } .g3-yn-btns .g3-guess-btn { min-width: 110px; text-align: center; }\n"
for P in ('g3-sparkle.css', 'tools/g3sparkle/g3.css', 'tools/g3sparkle/v3.css'):
    patch(P, [(CSS_ANCHOR, CSS_ANCHOR + PICK_CSS.lstrip('\n'))], '.g3-pick-btns')

FOLD_ANCHOR = ".g3-r1 .g3-virtue { border-radius: 18px; }\n"
FOLD_CSS = ("/* finished layer cards fold exactly like finished activities: one title size, one chip size (layer_wk02, Dec 18) */\n"
            ".g3-r1.os-on .tab-panel .spk-card.os-closed { border-top-width: 3px !important; }\n"
            ".g3-r1.os-on .tab-panel .spk-card.os-closed .spk-card-num { width: 34px; height: 34px; font-size: 17px; }\n"
            ".g3-r1.os-on .tab-panel .spk-card.os-closed .spk-card-title { font-size: 18px !important; }\n"
            "@media (max-width: 560px) {\n"
            "  .g3-r1 .tab-panel .spk-card .spk-card-title { font-size: 19px !important; }\n"
            "  .g3-r1 .tab-panel .spk-card .spk-card-num { width: 38px; height: 38px; font-size: 19px; }\n}\n")
VIRTUE_ANCHOR = "  .g3-r1 .tab-panel .spk-card .spk-card-num { width: 38px; height: 38px; font-size: 19px; }\n}\n"
VIRTUE_CSS = ("/* Manners Watch wears the activity card look on refresh pages (layer_wk02, Dec 18) */\n"
  ".g3-r1 .tab-panel .g3-virtue { padding: 0 22px 20px; background: #fff; border: 1px solid var(--r1-line) !important; border-top: 5px solid #9B7BC8 !important;\n"
  "  border-radius: 18px; overflow: clip; box-shadow: 0 2px 0 rgba(20,33,61,.04), 0 10px 26px rgba(20,33,61,.06); }\n"
  ".g3-r1 .tab-panel .g3-virtue-head { margin: 0 -22px 14px; padding: 14px 20px; background: #F6F0FA; border-bottom: 1px solid var(--r1-line); }\n"
  ".g3-r1 .tab-panel .g3-virtue-ico { flex: none; width: 44px; height: 44px; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center;\n"
  "  font-size: 22px; background: #fff; box-shadow: inset 0 0 0 2px #9B7BC8; }\n"
  ".g3-r1 .tab-panel .g3-virtue-k { display: none; }\n"
  ".g3-r1 .tab-panel .g3-virtue-t { font: 700 22px/1.25 'Lora', Georgia, serif !important; color: var(--r1-ink); }\n"
  ".g3-r1.os-on .tab-panel .g3-virtue.os-closed { border-top-width: 3px !important; padding-bottom: 0; }\n"
  ".g3-r1.os-on .tab-panel .g3-virtue.os-closed .g3-virtue-head { margin-bottom: 0; border-bottom: 0; }\n"
  ".g3-r1.os-on .tab-panel .g3-virtue.os-closed .g3-virtue-ico { width: 34px; height: 34px; font-size: 17px; }\n"
  ".g3-r1.os-on .tab-panel .g3-virtue.os-closed .g3-virtue-t { font-size: 18px !important; }\n"
  ".g3-r1.os-on .tab-panel .g3-virtue.os-closed .g3-virtue-head > div { min-width: 0; }\n"
  ".g3-r1.os-on .tab-panel .g3-virtue.os-closed .g3-virtue-t { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }\n"
  "/* the same green check the activities get when done (onestep.js only adds it to activity, layer-card and RWM heads) */\n"
  ".g3-r1.os-on .tab-panel .g3-virtue.os-done .g3-virtue-head::after { content: '\\2713'; flex: none; margin-left: auto; width: 26px; height: 26px; border-radius: 999px;\n"
  "  background: #2E7D4F; color: #fff; display: inline-flex; align-items: center; justify-content: center; font: 800 15px/1 Nunito, sans-serif; }\n"
  "@media (max-width: 560px) {\n"
  "  .g3-r1 .tab-panel .g3-virtue { padding: 0 14px 16px; }\n"
  "  .g3-r1 .tab-panel .g3-virtue-head { margin: 0 -14px 12px; }\n"
  "  .g3-r1 .tab-panel .g3-virtue-t { font-size: 19px !important; }\n"
  "  .g3-r1 .tab-panel .g3-virtue-ico { width: 38px; height: 38px; font-size: 19px; }\n}\n")
for P in ('g3-sparkle.css', 'tools/g3sparkle/g3.css', 'tools/g3sparkle/refresh3.css'):
    patch(P, [(FOLD_ANCHOR, FOLD_ANCHOR + FOLD_CSS), (VIRTUE_ANCHOR, VIRTUE_ANCHOR + VIRTUE_CSS)])
