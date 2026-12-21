#!/usr/bin/env python3
"""Week check for refreshed G3 ELA pages (Refresh 1, Dec 17 2026).

    python3 tools/g3sparkle/wrongtap.py <page.html> [width]      (needs the repo served on localhost:8765)

On a fresh page (empty storage) it:
  - lists every onclick function and fails any that doesn't exist
  - taps ONE wrong answer in every game on the page and prints the reason that shows. A missing reason, or the
    page's generic "Not quite…" line, fails (Bethany, Dec 17: every wrong tap gives a reason)
  - fails on page errors, on [sparkle] "failed" / "did not run" console warnings, and on sideways scroll
Exit code 1 on any failure."""
import asyncio, sys, json
from playwright.async_api import async_playwright

F = sys.argv[1]; W = int(sys.argv[2]) if len(sys.argv) > 2 else 1150
GENERIC = ('Not quite', 'Read it again, then try another', 'Something else happened before that', 'Read it again and try the other one',
           'Not that one. Read it again.', 'Not that one yet. What happened before that?')

JS = r"""
async () => {
  const DATA = JSON.parse(document.getElementById("oao-data").textContent);
  const out = [], sleep = ms => new Promise(r => setTimeout(r, ms));
  const txt = el => el ? el.textContent.replace(/\s+/g, ' ').trim() : '';
  const say = (game, t) => out.push([game, t]);
  // 1. onclick functions
  const fns = new Set(); document.querySelectorAll('[onclick]').forEach(e => { const m = e.getAttribute('onclick').match(/^\s*([A-Za-z_$][\w$]*)\s*\(/); if (m) fns.add(m[1]); });
  const missing = [...fns].filter(f => !['document', 'this'].includes(f) && typeof window[f] !== 'function');
  // 2. guesses (choice / order / yesno / pick)
  for (const G of (DATA.guess || [])) {
    const host = document.querySelector('.g3-guess-host[data-guess="' + G.id + '"]'); if (!host) { say('guess ' + G.id, 'NO HOST'); continue; }
    let b;
    if (!G.kind && G.opts && G.opts.every(o => o.ok)) { say('guess ' + G.id, 'every choice is right (nothing to get wrong)'); continue; }
    if (G.kind === 'order') b = [...host.querySelectorAll('.g3-guess-btn')].find(x => +x.dataset.i !== 0);
    else if (G.kind === 'yesno') b = host.querySelector('.g3-guess-btn[data-i="0"][data-v="' + (G.items[0].ok ? 0 : 1) + '"]');
    else if (G.kind === 'pick') { const a = [].concat(G.items[0].a); const v = G.choices.findIndex((c, k) => !a.includes(k)); b = host.querySelector('.g3-guess-btn[data-i="0"][data-v="' + v + '"]'); }
    else b = host.querySelector('.g3-guess-btn[data-k="' + G.opts.findIndex(o => !o.ok) + '"]');
    if (!b) { say('guess ' + G.id, 'NO WRONG BUTTON'); continue; }
    b.click(); await sleep(60); say('guess ' + G.id + (G.kind ? ' (' + G.kind + ')' : ''), txt(host.querySelector('.g3-guess-why.no')));
  }
  // 3. vocabulary clue cards: a wrong clue, then the right clue and a wrong meaning
  const open = document.querySelector('.g3-vd .vocab-decode-item:not(.g3-vd-done):not(.g3-vd-later)');
  if (open) {
    const word = (open.querySelector('.g3-vd-word') || {}).textContent, Q = DATA.clues[word];
    open.querySelector('.g3-vd-chip[data-kind="c"][data-k="' + Q.clue.findIndex(o => !o.ok) + '"]').click(); await sleep(60);
    say('clue card ' + word + ': clue', txt(open.querySelector('.g3-vd-fb.no')));
    open.querySelector('.g3-vd-chip[data-kind="c"][data-k="' + Q.clue.findIndex(o => o.ok) + '"]').click(); await sleep(60);
    open.querySelector('.g3-vd-chip[data-kind="m"][data-k="' + Q.mean.findIndex(o => !o.ok) + '"]').click(); await sleep(60);
    say('clue card ' + word + ': meaning', txt(open.querySelector('.g3-vd-fb.no')));
  }
  // 4. match grids (matchClick, morphMatchClick)
  for (const g of document.querySelectorAll('.match-grid')) {
    const w = g.querySelector('.match-item.is-word'), m = [...g.querySelectorAll('.match-item:not(.is-word)')].find(x => x.dataset.match !== w.dataset.match);
    w.click(); await sleep(30); m.click(); await sleep(60);
    say((g.querySelector('[onclick]').getAttribute('onclick').split('(')[0]) + ' "' + txt(w) + '"', txt(g.parentNode.querySelector('.spk-miss')));
  }
  // 5. sorts (gramSortPick/gramSortDrop, pickSortChip/dropSortChip)
  for (const s of document.querySelectorAll('.sort-game')) {
    const chip = s.querySelector('.sort-chip'); if (!chip) continue;
    const col = [...s.querySelectorAll('.sort-col-drop')].find(c => c.dataset.col !== chip.dataset.group);
    chip.click(); await sleep(30); col.click(); await sleep(60);
    say('sort ' + (s.id || '') + ' "' + txt(chip) + '"', txt(s.querySelector('.spk-miss')));
  }
  // 6. tap-the-word rows (spotterPick, gramSpotFix, gramSpotAll): every row
  for (const r of document.querySelectorAll('.spotter-sentence')) {
    const w = r.querySelector('.spotter-word[data-correct="false"]'); if (!w) continue;
    w.click(); await sleep(80);
    say('row ' + r.id + ' "' + txt(w) + '"', txt(document.getElementById(r.id + '-result')));
  }
  // 7. fill-ins: a wrong answer in the first box of each game, then Check
  for (const g of document.querySelectorAll('.fillin-game')) {
    const i = g.querySelector('.fillin-input'), btn = g.querySelector('.fillin-check-btn'); if (!i || !btn) continue;
    i.value = 'zzz'; i.dispatchEvent(new Event('input', { bubbles: true })); btn.click(); await sleep(120);
    say('fill-in ' + g.id + ' #' + i.id, txt(i.parentNode.querySelector('.spk-hint')));
  }
  // 8. Mail Stanley: a wrong option on the first item
  const tw = document.querySelector('.g3-tw-q');
  if (tw) {
    const card = tw.closest('.spk-card, .g3-wg, section, div'); const it = DATA.wordgame.items[0];
    const b = [...tw.parentNode.querySelectorAll('.g3-opt-btn')].find(x => +x.dataset.n !== it.a);
    b.click(); await sleep(80); say('Mail Stanley item 1', txt(document.querySelector('.g3-fb.no')));
  } else if (DATA.wordgame) say('Mail Stanley', 'NOT FOUND');
  // 9. Manners Watch
  const vb = document.querySelector('.g3-virtue-btns');
  if (vb && DATA.virtue) {
    const it = DATA.virtue.items[0], btns = [...vb.querySelectorAll('button')];
    const wrong = btns.find(x => /yes/i.test(x.textContent) !== !!it.ok); wrong.click(); await sleep(60);
    say('Manners Watch', txt(document.querySelector('.g3-virtue-fb')));
  }
  // 10. Pin It Up
  const pin = document.querySelector('.g3-pin-card');
  if (pin) { [...document.querySelectorAll('.g3-pin-card')].find(x => +x.dataset.k !== 0).click(); await sleep(60); say('Pin It Up', txt(document.querySelector('.g3-pin-fb.no'))); }
  return { missing, fns: [...fns].sort(), out, sideways: document.documentElement.scrollWidth - innerWidth };
}
"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': W, 'height': 860})
        errs, warns = [], []
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        pg.on('console', lambda m: warns.append(m.text[:200]) if '[sparkle]' in m.text else None)
        await pg.goto('http://localhost:8765/' + F); await pg.evaluate('localStorage.clear(); sessionStorage.clear()')
        await pg.reload(); await pg.wait_for_timeout(2500)
        r = await pg.evaluate(JS)
        await pg.wait_for_timeout(300)
        bad = []
        print('== %s @ %d px' % (F, W))
        print('onclick functions:', ', '.join(r['fns']))
        if r['missing']: bad.append('missing functions: %s' % r['missing'])
        for game, t in r['out']:
            flag = (not t) or any(g in t for g in GENERIC) or t in ('NO HOST', 'NO WRONG BUTTON', 'NOT FOUND')
            print('  %s %-44s %s' % ('✗' if flag else '✓', game[:44], t[:140]))
            if flag: bad.append('%s: %r' % (game, t))
        fail_warn = [w for w in warns if 'failed' in w or 'did not run' in w]
        print('  sideways scroll: %dpx · page errors: %d · [sparkle] warnings: %d' % (max(0, r['sideways']), len(errs), len(fail_warn)))
        for e in errs + fail_warn: print('    ', e)
        if r['sideways'] > 2: bad.append('sideways scroll %d' % r['sideways'])
        bad += errs + fail_warn
        await b.close()
        print('RESULT', 'PASS' if not bad else 'FAIL: ' + '; '.join(bad))
        sys.exit(1 if bad else 0)
asyncio.run(main())
