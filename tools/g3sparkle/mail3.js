/* ── Mail Stanley: one round a day (Flat Stanley, weeks 1-5) ────────
   DATA.wordgame = { type:'mail', title, sub, todo, win, winWeek,
     items:[ {title, q, opts:[…], a:n, why, miss:{n:'…'}} ] }
   Stanley is flat enough to mail in an envelope. Each right answer sticks
   one stamp on his big envelope; 8 a day, 32 by Day 4, when the envelope
   is postmarked and on its way. Same play as Up the North Tower. */
function mailSVG(have, day, per) {
  var total = per * 4;
  var s = '<svg viewBox="0 0 300 210" width="100%" style="max-width:330px" role="img" aria-label="An envelope with ' + have + ' of ' + total + ' stamps">' +
    '<rect x="6" y="20" width="288" height="180" rx="8" fill="#FFF8E6" stroke="#B9965A" stroke-width="2.5"/>' +
    '<path d="M6 28 L150 120 L294 28" fill="none" stroke="#D9C089" stroke-width="2"/>' +
    '<rect x="36" y="146" width="120" height="6" rx="3" fill="#E3D3AE"/><rect x="36" y="160" width="96" height="6" rx="3" fill="#E3D3AE"/><rect x="36" y="174" width="110" height="6" rx="3" fill="#E3D3AE"/>';
  for (var k = 0; k < total; k++) {
    var row = Math.floor(k / 8), col = k % 8, x = 132 + col * 19, y = 30 + row * 25;
    var on = k < have, today = k >= (day - 1) * per && k < day * per;
    if (on) {
      var hue = ['#C0623F', '#3B6EA5', '#4F7A3E', '#A8701F'][row];
      s += '<rect x="' + x + '" y="' + y + '" width="16" height="20" rx="1.5" fill="#fff" stroke="' + hue + '" stroke-width="1.2" stroke-dasharray="2 1.2"/>' +
           '<rect x="' + (x + 3) + '" y="' + (y + 3) + '" width="10" height="14" fill="' + hue + '"/>';
    } else {
      s += '<rect x="' + x + '" y="' + y + '" width="16" height="20" rx="1.5" fill="none" stroke="' + (today ? '#B9965A' : '#E3D3AE') + '" stroke-width="1" stroke-dasharray="3 2"/>';
    }
  }
  if (have >= total) {
    s += '<g transform="translate(72 82) rotate(-12)"><circle r="34" fill="none" stroke="#3B6EA5" stroke-width="3"/><circle r="27" fill="none" stroke="#3B6EA5" stroke-width="1.5"/>' +
         '<text y="-4" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="11" fill="#3B6EA5">ON ITS</text>' +
         '<text y="10" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="11" fill="#3B6EA5">WAY!</text></g>';
  }
  return s + '</svg>';
}
WORDGAME.mail = function (cfg) {
  var items = cfg.items || []; if (!items.length) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0 };
  if (!st.miss) st.miss = {};
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'mail', kind: 'mail', title: cfg.title || 'Mail Stanley', sub: cfg.sub || '' }, '✉️');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid g3-mail-grid"><div class="g3-mail-art" aria-hidden="true"></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var art = body.querySelector('.g3-mail-art'), play = body.querySelector('.g3-tw-play');
  function have() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    art.innerHTML = mailSVG(have(), day, PER);
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0, miss: {} }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i];
    var h = stepHead(st.i + 1, PER, it.title || 'Add a stamp') + '<p class="g3-tw-q">' + it.q + '</p><div class="g3-opts">';
    it.opts.forEach(function (o, n) { h += '<button type="button" class="g3-opt-btn' + (tried && tried.indexOf(n) >= 0 ? ' tried' : '') + '" data-n="' + n + '">' + esc(o) + '</button>'; });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-opt-btn').forEach(function (b) {
      b.onclick = function () {
        var n = +b.getAttribute('data-n');
        if (n === it.a) {
          st.i++; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) {   /* first tries go to My Word Study Week, by each item's strand */
            if (typeof wsReport === 'function') { var by = {}; items.forEach(function (x, k) { var s0 = x.s || 'morph'; by[s0] = by[s0] || [0, 0]; by[s0][1]++; if (!st.miss[k]) by[s0][0]++; }); Object.keys(by).forEach(function (s0) { wsReport(s0, 'mail', by[s0][0], by[s0][1]); }); }
            paint(); return; }
          paint('✓ ' + (it.why || 'That’s the one.'), true);
        } else {
          st.misses++; st.miss[st.i] = 1; Sparkle.set(KEY, st); wgSfx('bonk');
          if (typeof g3Missed === 'function') g3Missed({ q: it.q, opts: it.opts, a: it.a, why: it.why });
          paint((it.miss || {})[n] || 'Not that one. Read it again, then try another.', false, (tried || []).concat([n]));
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};
