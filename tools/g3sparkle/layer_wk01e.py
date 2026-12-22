"""Refresh 1: on the Reading Road board, only places the student has reached by this lesson's week are in color
(Bethany, Dec 17 2026: "stanley's street should be the only colored place on the map" on Lesson 1.1).
worldReached() also counted any saved progress in a later place, so a student (or a teacher previewing) who had
opened a later lesson on the same computer saw that place in color too. On refresh pages (DATA.refresh) a place
is colored only when this lesson's week has reached it. Q3/Q4 pages are unchanged until Bethany says so."""
import io
P = 'g3-sparkle.js'
s = io.open(P, encoding='utf-8').read()
if 'refresh pages: by week only' in s: raise SystemExit('layer_wk01e: already applied')
o = "  if (LESSON.week >= b.weeks[0]) return true;\n  for (var w = b.weeks[0];"
assert s.count(o) == 1
s = s.replace(o, "  if (LESSON.week >= b.weeks[0]) return true;\n  if (DATA && DATA.refresh) return false;   /* refresh pages: by week only */\n  for (var w = b.weeks[0];")
io.open(P, 'w', encoding='utf-8').write(s)
print('layer_wk01e: places light up by week')
