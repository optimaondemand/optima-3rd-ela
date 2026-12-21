"""Refresh 1, week 6 layer piece (Dec 21 2026). Patches every copy of the layer source that holds the anchor
(g3-sparkle.js, tools/g3sparkle/g3mod.js, v3.js), the same way layer_wk01*/wk02/wk04/wk05 do.

1. Carry-forward after the narrative. buildSeedCarry only ran in the personal-narrative weeks (it needs the 1.1
   seed), so the friendly letter (weeks 6-7) never showed yesterday's notebook page. Now a lesson outside the
   narrative that lists DATA.carryLids gets a plain card with those notebook pages, titled DATA.carryTitle.
The edits apply on their own, so the script can be re-run after layer_all.sh."""
import io, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(ROOT)

EDITS = [
 ("  var arc = writingArc(LESSON.week); if (!arc || arc.weeks[0] !== 1) return;\n  var st = Sparkle.get(SEED_KEY, null);",
  "  var arc = writingArc(LESSON.week); if (arc && arc.weeks[0] !== 1 && DATA.carryLids && DATA.carryLids.length) return buildPageCarry(box);   /* layer_wk06 */\n"
  "  if (!arc || arc.weeks[0] !== 1) return;\n  var st = Sparkle.get(SEED_KEY, null);"),
 ("/* Later lessons of the personal narrative: the starred moment comes back. */\nfunction buildSeedCarry() {",
  "/* layer_wk06: after the narrative (friendly letter and on), the day's earlier notebook pages come back on their own. */\n"
  "function buildPageCarry(box) {\n"
  "  var act = box.closest('.activity'), body = act && act.querySelector('.activity-body'); if (!body) return;\n"
  "  var pages = (Sparkle.get(NB_KEY, []) || []).filter(function (p) { return p.lid !== LID && DATA.carryLids.indexOf(String(p.lid)) >= 0; });\n"
  "  if (!pages.length) return;\n"
  "  var c = document.createElement('div'); c.className = 'g3-seed-carry g3-page-carry';\n"
  "  c.innerHTML = '<div class=\"g3-seed-carry-k\">📒 ' + esc(DATA.carryTitle || 'Your writing so far') + '</div><div class=\"g3-carry-pages\">' + pages.map(function (p) {\n"
  "    return '<div class=\"g3-carry-page\"><b>Lesson ' + esc(p.lid) + ' · ' + esc(p.title) + '</b><p>' + esc(p.text).replace(/\\n/g, '<br>') + '</p></div>'; }).join('') + '</div>' +\n"
  "    '<p class=\"g3-seed-carry-note\">This only remembers work done on this computer.</p>';\n"
  "  var hostEl = body.querySelector('.g3-carry-host'); if (hostEl) hostEl.appendChild(c); else body.insertBefore(c, body.firstChild);\n"
  "}\n\n"
  "/* Later lessons of the personal narrative: the starred moment comes back. */\nfunction buildSeedCarry() {")]
for P in ('g3-sparkle.js', 'tools/g3sparkle/g3mod.js', 'tools/g3sparkle/v3.js'):
    if not os.path.exists(P): continue
    s = io.open(P, encoding='utf-8').read()
    n = 0
    for old, new in EDITS:
        if new in s: continue
        if old not in s: continue
        assert s.count(old) == 1, P
        s = s.replace(old, new, 1); n += 1
    io.open(P, 'w', encoding='utf-8').write(s); print('layer_wk06: %d edits in %s' % (n, P))
