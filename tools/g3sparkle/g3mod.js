/* ══════════════════════════════════════════════════════════════
   G3 ELA ADDITIONS (Nov 2026): Opti's Story Map
   Everything here is driven by the lesson's own DATA. Nothing below
   names a lesson, a book or a chapter.
     DATA.glossary  = [ {w, m, key} ]      dotted words, 🔊 on key words
     DATA.sayWords  = [ 'word', … ]          🔊 on the vocab cards (says just the word)
     DATA.cards     = [ {id, kind, tab, after, title, sub, look, todo, …} ]
     DATA.wordgame  = {type:'tower'|'wagon'|'chase'|'sewer'|'castle'|'illuminate'|'market'|'wardrobe'|'delight'|'icehole'|'thaw'|'skip'|'statues'|'row'|'pillars', …}  Up the North Tower / Fill the Wagon / The Chase / Out of the Sewer / Build the Castle / Illuminate the Page  / Market Day / Through the Wardrobe
   The rules for 8-year-olds: every module opens with a "What to do:"
   line Opti reads, shows one step at a time, and every picture opens
   on notice/wonder before it says what it is.
   ══════════════════════════════════════════════════════════════ */
function g3slug(w) { return String(w).toLowerCase().replace(/[’']/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); }
function wordSrc(w) { return MEDIA.audioBase + 'words/g3ela-word-' + g3slug(w) + '.mp3'; }

/* a small 🔊 that says just the word; hidden until the file is really there */
function sayBtn(w) {
  var b = document.createElement('button');
  b.type = 'button'; b.className = 'g3-say'; b.hidden = true;
  b.setAttribute('aria-label', 'Hear the word ' + w); b.title = 'Hear the word';
  b.textContent = '🔊';
  var a = new Audio(); a.preload = 'metadata'; a.src = wordSrc(w);
  a.addEventListener('loadedmetadata', function () { b.hidden = false; });
  a.addEventListener('error', function () { b.remove(); });
  b.addEventListener('click', function (e) {
    e.stopPropagation(); e.preventDefault();
    audioStopAll(a); _nowPlaying = a; try { a.currentTime = 0; } catch (x) {} a.play().catch(function () {});
  });
  return b;
}

/* "What to do:", the opening of every module. Pilot feedback (Nov 10
   2026): the "👀 What am I looking at?" box was one more thing to read
   before the work, so modules open on "What to do:" alone (Opti reads
   it). A card's `look` text now lives behind a picture's notice/wonder. */
function lookCard(look, todo) {
  return todo ? '<p class="g3-todo"><b>What to do:</b> ' + todo + '</p>' : '';
}

/* Notice first, reveal after. Under a picture: look, notice, wonder,
   then one tap tells you what it is. */
function noticeCard(about, btn) {
  btn = btn || 'Tap to learn about this picture';
  if (!about) return '';
  return '<div class="g3-notice"><div class="g3-notice-h">👀 Look closely.</div>' +
    '<p class="g3-notice-q">What do you <b>notice</b>? What do you <b>wonder</b>? Say it out loud.</p>' +
    '<button type="button" class="g3-notice-btn" aria-expanded="false" data-label="' + esc(btn) + '">' + esc(btn) + '</button>' +
    '<p class="g3-notice-a" hidden>' + about + '</p></div>';
}
document.addEventListener('click', function (e) {
  var b = e.target && e.target.closest && e.target.closest('.g3-notice-btn'); if (!b) return;
  var a = b.nextElementSibling; if (!a) return;
  a.hidden = !a.hidden; b.setAttribute('aria-expanded', String(!a.hidden));
  b.textContent = a.hidden ? (b.getAttribute('data-label') || 'Tap to learn about this picture') : 'Hide the answer';
  markTaps(b.parentNode);
});

/* A new tab starts at the top of the lesson (pilot feedback, Nov 10
   2026). G4 holds the scroll across a switch; G3 does not: an
   8-year-old who taps Reading should land on Reading's first line. The
   lesson's own switchTab already scrolls to #pageTop; G4's
   hookTabScroll is left out of the G3 build (port.py), and this also
   asks Canvas to scroll its page up, since the lesson sits in an
   iframe there. */
function g3TabTop() {
  if (typeof window.switchTab !== 'function' || window.switchTab._g3top) return;
  var inner = window.switchTab;
  var f = function () {
    var r = inner.apply(this, arguments);
    var top = document.getElementById('pageTop');
    try { if (top) top.scrollIntoView({ block: 'start' }); else window.scrollTo(0, 0); } catch (e) { window.scrollTo(0, 0); }
    try {
      if (window.parent && window.parent !== window) {
        window.parent.postMessage(JSON.stringify({ subject: 'lti.scrollToTop' }), '*');
        window.parent.postMessage({ subject: 'lti.scrollToTop' }, '*');
      }
    } catch (e) {}
    return r;
  };
  f._g3top = true; window.switchTab = f;
}

/* What is a button and what is not (pilot feedback, Nov 10 2026).
   One rule across the page: if you can tap it, it shows 👆 and lifts
   like a key. Boxes you only read stay flat. A key line under the
   header says so once. */
var G3_TAP_BTN = 'button.g3-seed-star, button.dol-check-btn, button.fillin-check-btn, button.tab-next-btn, button.spk-mini-btn, ' +
  'button.spk-dol-swap, button.g3-opt-btn, button.g3-tw-chip, button.g3-notice-btn, button.spk-btn, button.gathered-btn';
function markTaps(root) {
  (root || document).querySelectorAll(G3_TAP_BTN).forEach(function (b) {
    if (b.querySelector('.g3-hand')) return;
    /* one icon per button: a leading emoji gives way to the hand */
    var t = b.firstChild;
    if (t && t.nodeType === 3) t.nodeValue = t.nodeValue.replace(/^\s*(?:\p{Extended_Pictographic}\uFE0F?\s*)+/u, '');
    var h = document.createElement('span'); h.className = 'g3-hand'; h.setAttribute('aria-hidden', 'true'); h.textContent = '👆';
    b.insertBefore(h, b.firstChild);
  });
  (root || document).querySelectorAll('.fc-tap').forEach(function (t) {
    if (!/👆/.test(t.textContent)) t.textContent = '👆 ' + t.textContent;
  });
}
function buildTapKey() {
  if (document.querySelector('.g3-tapkey')) return;
  var hdr = document.querySelector('.spk-hd, .header'); if (!hdr) return;
  var k = document.createElement('div'); k.className = 'g3-tapkey';
  k.innerHTML = '<span><b>👆</b> You can tap it.</span><span><b>🔊</b> You can listen.</span><span><b class="g3-dot">dotted word</b> Tap it to see what it means.</span>';
  hdr.parentNode.insertBefore(k, hdr.nextSibling);
}
function buildTaps() {
  markTaps(); buildTapKey(); g3TabTop();
  if (window.MutationObserver) {
    var t = null;
    new MutationObserver(function () { clearTimeout(t); t = setTimeout(function () { markTaps(); }, 60); })
      .observe(document.body, { childList: true, subtree: true });
  }
}

/* ── glossary: dotted words with a tooltip; key words get a 🔊 ─────── */
var G3_SKIP = '[class*="match"], .flip-card, .fillin-game, .fillin-item, [class*="sort"], [class*="spotter"], ' +
              '[class*="dice"], input, textarea, button, select, script, style, a, .spk-card, .g3-card, .g3-tip, ' +
              '.header, .q-text, .textbox-prompt, [class*="reveal"], [class*="answer"], .decode-sentence, h1, h2, h3, ' +
              '.activity-title, .tab-btn, .footer';
function buildGlossary() {
  var G = DATA.glossary; if (!G || !G.length) return;
  var panels = document.querySelectorAll('.tab-panel');
  panels.forEach(function (panel) {
    G.forEach(function (g) {
      /* plurals count (conjunction / conjunctions); cs:true matches case exactly,
         so "whipping boy" is glossed but the book title "The Whipping Boy" is not */
      var re = new RegExp('\\b(' + g.w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?:e?s)?)\\b', g.cs ? '' : 'i');
      var walker = document.createTreeWalker(panel, NodeFilter.SHOW_TEXT, {
        acceptNode: function (n) {
          if (!n.nodeValue || !re.test(n.nodeValue)) return NodeFilter.FILTER_REJECT;
          var p = n.parentElement; if (!p || p.closest(G3_SKIP) || p.closest('.g3-gl')) return NodeFilter.FILTER_REJECT;
          return NodeFilter.FILTER_ACCEPT;
        }
      });
      var node = walker.nextNode(); if (!node) return;           /* first use on each tab only */
      var m = re.exec(node.nodeValue);
      var after = node.splitText(m.index); after.nodeValue = after.nodeValue.slice(m[1].length);
      var span = document.createElement('span');
      span.className = 'g3-gl'; span.tabIndex = 0;
      span.setAttribute('aria-label', m[1] + ': ' + g.m);
      var word = document.createElement('span'); word.className = 'g3-gl-w'; word.textContent = m[1];
      span.appendChild(word);
      var tip = document.createElement('span');
      tip.className = 'g3-tip'; tip.setAttribute('role', 'tooltip');
      var b = document.createElement('b'); b.textContent = g.w; tip.appendChild(b);
      if (g.key) tip.appendChild(sayBtn(g.w));
      var t = document.createElement('span'); t.className = 'g3-tip-m'; t.textContent = g.m; tip.appendChild(t);
      span.appendChild(tip);
      span.addEventListener('click', function (e) { if (e.target.closest('.g3-say')) return; span.classList.toggle('open'); });
      span.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') span.classList.remove('open');
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); span.classList.toggle('open'); }
      });
      node.parentNode.insertBefore(span, after);
    });
  });
  document.addEventListener('click', function (e) {
    document.querySelectorAll('.g3-gl.open').forEach(function (s) { if (!s.contains(e.target)) s.classList.remove('open'); });
  });
}

/* ── 🔊 on the vocabulary: a row of the day's words at the head of the
   Vocabulary activity. Each says just the word, never the meaning; a
   word whose recording is not there yet does not show, and the row
   shows only once one of them does. ───────────────────────────────── */
function buildSayWords() {
  var W = DATA.sayWords; if (!W || !W.length) return;
  var titles = document.querySelectorAll('#tab-words .activity-title'), act = null;
  for (var i = 0; i < titles.length; i++) if (/vocabular/i.test(titles[i].textContent || '')) { act = titles[i].closest('.activity'); break; }
  if (!act || act.querySelector('.g3-sayrow')) return;
  var head = act.querySelector('.activity-head');
  var row = document.createElement('div'); row.className = 'g3-sayrow'; row.hidden = true;
  row.innerHTML = '<span class="g3-sayrow-l">🔊 Hear this week’s words:</span>';
  W.forEach(function (w) {
    var chip = document.createElement('span'); chip.className = 'g3-saychip'; chip.hidden = true;
    var b = sayBtn(w);
    b.textContent = w + ' 🔊'; b.className = 'g3-say g3-say-chip';
    chip.appendChild(b); row.appendChild(chip);
    if (window.MutationObserver) {
      var ob = new MutationObserver(function () { if (!b.hidden) { chip.hidden = false; row.hidden = false; ob.disconnect(); } });
      ob.observe(b, { attributes: true, attributeFilter: ['hidden'] });
    }
  });
  if (head && head.parentNode === act) act.insertBefore(row, head.nextSibling); else act.insertBefore(row, act.firstChild);
}

/* ── where a card goes ──────────────────────────────────────────── */
function g3Anchor(c) {
  var panel = document.getElementById('tab-' + (c.tab || 'reading')); if (!panel) return null;
  if (c.after === 'top') return { host: panel, before: panel.firstChild };
  if (c.after && c.after !== 'end') {               /* an activity title, matched loosely */
    var re = new RegExp(c.after, 'i');
    var acts = panel.querySelectorAll('.activity');
    for (var i = 0; i < acts.length; i++) {
      var t = acts[i].querySelector('.activity-title');
      if (t && re.test(t.textContent || '')) {
        return c.before ? { host: acts[i].parentNode, before: acts[i] }
                        : { host: acts[i].parentNode, before: acts[i].nextSibling };
      }
    }
  }
  var nx = panel.querySelector('.tab-next-wrap');
  return { host: nx ? nx.parentNode : panel, before: nx };
}
function cardShell(c, icon) {
  var card = document.createElement('section');
  card.className = 'spk-card g3-card g3-' + c.kind; card.id = 'g3card-' + c.id;
  card.innerHTML =
    '<div class="spk-card-head"><div class="spk-card-num">' + (icon || '✦') + '</div><div>' +
    '<div class="spk-card-title">' + esc(c.title || '') + '</div>' +
    (c.sub ? '<div class="spk-card-sub">' + esc(c.sub) + '</div>' : '') +
    '</div></div><div class="spk-card-body"></div>';
  return card;
}
/* Opti's clip for a card, if one has been recorded: guide/opti/g3ela-w-d-card-<id>.mp3 */
function cardVoice(id, body) {
  var src = MEDIA.audioBase + 'guide/opti/g3ela-' + LESSON.week + '-' + dayNum(LESSON.day) + '-card-' + id + '.mp3';
  var ac = audioControl('Listen to Opti', src); if (!ac) return;
  var words = (DATA.transcripts || {})['card-' + id];
  if (ac._audio && words) spotlight('card-' + id, words, ac._audio);
  var row = document.createElement('div'); row.className = 'g3-opti-row'; row.hidden = true;
  row.innerHTML = '<span class="g3-opti-face" aria-hidden="true">' + owlSVG('opti', 46) + '</span>';
  row.appendChild(ac);
  if (words) {
    var ra = document.createElement('details'); ra.className = 'spk-note spk-readalong';
    var sm = document.createElement('summary'); sm.textContent = '📄 Read Opti’s words instead'; ra.appendChild(sm);
    var bd = document.createElement('div'); bd.className = 'spk-note-body'; bd.textContent = words; ra.appendChild(bd);
    row.appendChild(ra);
  }
  if (window.MutationObserver) {
    var ob = new MutationObserver(function () { if (!ac.hidden) { row.hidden = false; ob.disconnect(); } });
    ob.observe(ac, { attributes: true, attributeFilter: ['hidden'] });
  }
  body.insertBefore(row, body.firstChild);
}
function stepHead(i, n, title) {
  return '<div class="g3-step-h">Step ' + i + ' of ' + n + ' · ' + esc(title) + '</div>';
}
function artFig(a, cls) {
  if (!a || !a.file) return '';
  return '<figure class="g3-art ' + (cls || '') + '"><img src="' + artURL(a.file) + '" alt="' + esc(a.alt || a.title || '') +
    '" loading="lazy" onerror="this.parentNode.remove()"><figcaption>' + esc(a.title || '') +
    (a.creator ? ', ' + esc(a.creator) : '') + (a.date ? ' (' + esc(a.date) + ')' : '') +
    (a.license ? ' · ' + esc(a.license) : '') + '</figcaption></figure>';
}

/* card kind 'info': art + what it is + a few plain sentences */
function cardInfo(c, body) {
  var h = lookCard(null, c.todo) + artFig(c.art) + (c.art ? noticeCard(c.look, c.lookBtn) : '');
  (c.text || []).forEach(function (p) { h += '<p class="g3-p">' + p + '</p>'; });
  body.insertAdjacentHTML('beforeend', h);
}

/* card kind 'tapwords': one phrase at a time. Tap the phrase and its
   everyday words open right underneath it; "Next" moves on. Phrases
   already done stay stacked above, each with its meaning under it. */
function cardTapwords(c, body) {
  var items = c.items || []; if (!items.length) return;
  var KEY = 'oao.g3ela.card.' + LID + '.' + c.id;
  var done = Math.min(items.length, Sparkle.get(KEY, 0) || 0);
  body.insertAdjacentHTML('beforeend', lookCard(c.look, c.todo) + '<div class="g3-done-list"></div><div class="g3-steps"></div>');
  var steps = body.querySelector('.g3-steps'), list = body.querySelector('.g3-done-list');
  function pair(it) {
    return '<div class="g3-tw-said">“' + esc(it.said) + '”</div>' +
           '<div class="g3-tw-means"><span class="g3-tw-tag">Everyday words</span>' + esc(it.means) + '</div>';
  }
  function show() {
    list.innerHTML = '';
    for (var k = 0; k < done; k++) { var d = document.createElement('div'); d.className = 'g3-tw-done'; d.innerHTML = pair(items[k]); list.appendChild(d); }
    if (done >= items.length) {
      steps.innerHTML = '<div class="g3-finish">✓ ' + esc(c.finish || 'All done!') + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Start again</button>';
      steps.querySelector('.g3-again').onclick = function () { done = 0; Sparkle.set(KEY, 0); show(); };
      return;
    }
    var it = items[done];
    steps.innerHTML = stepHead(done + 1, items.length, it.title || 'Tap the words') +
      '<p class="g3-step-p">' + esc(it.context || '') + '</p>' +
      '<div class="g3-tw-live"><button type="button" class="g3-tw-chip" aria-expanded="false">“' + esc(it.said) + '” <span class="g3-tw-tap" aria-hidden="true">👆 tap</span></button>' +
      '<div class="g3-tw-reveal" hidden><div class="g3-tw-means"><span class="g3-tw-tag">Everyday words</span>' + esc(it.means) + '</div>' +
      '<button type="button" class="spk-mini-btn g3-tw-next">' + (done + 1 < items.length ? 'Next words →' : 'Finish ✓') + '</button></div></div>';
    var chip = steps.querySelector('.g3-tw-chip'), rev = steps.querySelector('.g3-tw-reveal');
    chip.onclick = function () {
      if (!rev.hidden) return;
      rev.hidden = false; chip.setAttribute('aria-expanded', 'true'); chip.classList.add('open'); wgSfx('chime');
      steps.querySelector('.g3-tw-next').focus({ preventScroll: true });
    };
    steps.querySelector('.g3-tw-next').onclick = function () { done++; Sparkle.set(KEY, done); show(); };
  }
  show();
}

/* card kind 'crest': hold the lantern to the saddle (reveal), then design your own */
var CREST_SYMBOLS = {
  crown: '<path d="M-22 10 L-26 -14 L-12 -2 L0 -20 L12 -2 L26 -14 L22 10 Z" fill="#E9C46A" stroke="#7A5A10" stroke-width="2"/><circle cx="0" cy="-20" r="3" fill="#C0392B"/>',
  owl: '<ellipse cx="0" cy="2" rx="18" ry="22" fill="#B87333" stroke="#5E3A14" stroke-width="2"/><circle cx="-7" cy="-4" r="6" fill="#FFF8E9"/><circle cx="7" cy="-4" r="6" fill="#FFF8E9"/><circle cx="-7" cy="-4" r="2.6" fill="#0E1C42"/><circle cx="7" cy="-4" r="2.6" fill="#0E1C42"/><path d="M-3 3 L0 8 L3 3 Z" fill="#E9C46A"/><path d="M-16 -18 L-10 -24 L-8 -15 Z M16 -18 L10 -24 L8 -15 Z" fill="#5E3A14"/>',
  book: '<path d="M-22 -14 Q-11 -18 0 -12 Q11 -18 22 -14 L22 14 Q11 10 0 16 Q-11 10 -22 14 Z" fill="#FFF8E9" stroke="#3B2A14" stroke-width="2"/><path d="M0 -12 V16" stroke="#3B2A14" stroke-width="2"/>',
  key: '<circle cx="-12" cy="0" r="9" fill="none" stroke="#E9C46A" stroke-width="5"/><path d="M-3 0 H22 M14 0 V8 M20 0 V6" stroke="#E9C46A" stroke-width="5" stroke-linecap="round"/>',
  tower: '<path d="M-14 22 V-10 H-18 V-20 H-11 V-14 H-4 V-20 H4 V-14 H11 V-20 H18 V-10 H14 V22 Z" fill="#D2C9B1" stroke="#5E5340" stroke-width="2"/><path d="M-4 22 V8 Q0 2 4 8 V22 Z" fill="#5E5340"/>',
  star: '<path d="M0 -22 L6 -7 L22 -7 L9 3 L14 19 L0 9 L-14 19 L-9 3 L-22 -7 L-6 -7 Z" fill="#E9C46A" stroke="#7A5A10" stroke-width="2"/>',
  horse: '<path d="M-14 20 L-10 0 Q-14 -10 -6 -18 L2 -24 L4 -16 Q14 -12 16 -2 L10 0 Q4 -4 2 2 L6 20 Z" fill="#F6E9CE" stroke="#3B2A14" stroke-width="2"/>',
  heart: '<path d="M0 18 C-26 0 -18 -20 0 -8 C18 -20 26 0 0 18 Z" fill="#C0392B" stroke="#7A1E14" stroke-width="2"/>'
};
var CREST_COLORS = { 'Royal blue': '#2A3A8C', 'Ruby red': '#A32020', 'Forest green': '#2F6B3B', 'Royal purple': '#5B2C83', 'Sky blue': '#4A86C5', 'Night black': '#222831' };
function crestSVG(o, size) {
  var col = CREST_COLORS[o.color] || '#2A3A8C', sym = CREST_SYMBOLS[o.symbol] || CREST_SYMBOLS.crown;
  var motto = esc((o.motto || '').toUpperCase().slice(0, 14));
  return '<svg viewBox="0 0 200 240" width="' + (size || 200) + '" class="g3-crest-svg" role="img" aria-label="Your crest">' +
    '<path d="M30 14 H170 V104 Q170 172 100 204 Q30 172 30 104 Z" fill="' + col + '" stroke="#C7922C" stroke-width="8"/>' +
    (o.split ? '<path d="M100 18 V200" stroke="#C7922C" stroke-width="4"/><path d="M34 94 H166" stroke="#C7922C" stroke-width="4"/>' : '') +
    '<g transform="translate(100 96) scale(2)">' + sym + '</g>' +
    (motto ? '<path d="M14 196 Q100 226 186 196 L180 222 Q100 250 20 222 Z" fill="#FFF8E9" stroke="#C7922C" stroke-width="3"/>' +
      '<text x="100" y="224" text-anchor="middle" font-family="Lora,Georgia,serif" font-weight="700" font-size="15" fill="#3B2A14">' + motto + '</text>' : '') +
    '</svg>';
}
function cardCrest(c, body) {
  var KEY = 'oao.g3ela.card.' + LID + '.' + c.id;
  var st = Sparkle.get(KEY, null) || { step: 0, mine: { color: 'Royal blue', symbol: 'owl', motto: '', split: false } };
  if (!CREST_COLORS[st.mine.color]) st.mine.color = 'Royal blue';
  body.insertAdjacentHTML('beforeend', lookCard(c.look, c.todo) + '<div class="g3-steps"></div>');
  var steps = body.querySelector('.g3-steps');
  function save() { Sparkle.set(KEY, st); }
  function reveal() {
    return artFig(c.art, 'g3-crest-real') + (c.revealText || []).map(function (p) { return '<p class="g3-p">' + p + '</p>'; }).join('');
  }
  function paint() {
    if (st.step === 0) {
      steps.innerHTML = stepHead(1, 2, c.step1 || 'Look at the saddle') +
        '<p class="g3-step-p">' + esc(c.step1p || '') + '</p>' +
        '<div class="g3-saddle"><svg viewBox="0 0 320 150" width="100%" style="max-width:360px" aria-hidden="true">' +
          '<rect x="0" y="0" width="320" height="150" rx="10" fill="#1E2433"/>' +
          '<path d="M0 150 Q80 120 160 132 Q240 120 320 150 Z" fill="#2B3247"/>' +
          '<path d="M64 110 Q72 64 128 66 Q166 44 206 66 Q258 64 262 110 Z" fill="#6B3E1E" stroke="#3B220E" stroke-width="3"/>' +
          '<path d="M60 112 H266" stroke="#3B220E" stroke-width="7" stroke-linecap="round"/>' +
          '<path d="M128 112 V140 M200 112 V140" stroke="#3B220E" stroke-width="4"/>' +
          '<circle cx="164" cy="88" r="14" fill="#4E2C12" stroke="#8C6A2E" stroke-width="2"/>' +
        '</svg></div>' +
        '<button type="button" class="spk-btn g3-lantern">🏮 Hold up the lantern</button>';
      steps.querySelector('.g3-lantern').onclick = function () { st.step = 1; save(); wgSfx('chime'); paint(); };
    } else if (st.step === 1) {
      steps.innerHTML = stepHead(1, 2, c.step1 || 'Look at the saddle') + reveal() +
        '<button type="button" class="spk-btn g3-next">Next: design your own crest →</button>' +
        '<p class="g3-opt">Step 2 is just for fun. You can skip it.</p>';
      steps.querySelector('.g3-next').onclick = function () { st.step = 2; save(); paint(); };
    } else {
      var m = st.mine;
      var colors = Object.keys(CREST_COLORS).map(function (k) {
        return '<button type="button" class="g3-sw' + (m.color === k ? ' sel' : '') + '" data-c="' + k + '" style="background:' + CREST_COLORS[k] + '" aria-label="' + k + '" title="' + k + '"></button>';
      }).join('');
      var syms = Object.keys(CREST_SYMBOLS).map(function (k) {
        return '<button type="button" class="g3-sym' + (m.symbol === k ? ' sel' : '') + '" data-s="' + k + '"><svg viewBox="-30 -30 60 60" width="40" aria-hidden="true">' + CREST_SYMBOLS[k] + '</svg><span>' + k + '</span></button>';
      }).join('');
      steps.innerHTML = '<details class="g3-redo"><summary>See the king’s crest again</summary>' + reveal() + '</details>' +
        stepHead(2, 2, c.step2 || 'Design your own crest') +
        '<p class="g3-step-p">' + esc(c.step2p || '') + '</p>' +
        '<div class="g3-crest-wrap"><div class="g3-crest-live">' + crestSVG(m, 200) + '</div><div class="g3-crest-tools">' +
          '<div class="g3-tl">1. Tap a color</div><div class="g3-row">' + colors + '</div>' +
          '<div class="g3-tl">2. Tap a picture</div><div class="g3-row g3-syms">' + syms + '</div>' +
          '<label class="g3-tl g3-chk"><input type="checkbox" class="g3-split"' + (m.split ? ' checked' : '') + '> Add gold lines across the shield</label>' +
          '<div class="g3-tl">3. Type one word for your banner</div>' +
          '<input class="g3-motto" maxlength="14" placeholder="Brave" value="' + esc(m.motto || '') + '"><div class="g3-warn" hidden></div>' +
          '<button type="button" class="spk-btn g3-dl">⬇ Save my crest as a picture</button>' +
        '</div></div>';
      var live = function () { steps.querySelector('.g3-crest-live').innerHTML = crestSVG(m, 200); save(); };
      steps.querySelectorAll('.g3-sw').forEach(function (b) { b.onclick = function () { m.color = b.getAttribute('data-c'); steps.querySelectorAll('.g3-sw').forEach(function (x) { x.classList.toggle('sel', x === b); }); live(); }; });
      steps.querySelectorAll('.g3-sym').forEach(function (b) { b.onclick = function () { m.symbol = b.getAttribute('data-s'); steps.querySelectorAll('.g3-sym').forEach(function (x) { x.classList.toggle('sel', x === b); }); live(); }; });
      steps.querySelector('.g3-split').onchange = function (e) { m.split = e.target.checked; live(); };
      var mi = steps.querySelector('.g3-motto'), warn = steps.querySelector('.g3-warn');
      mi.oninput = function () {
        var v = mi.value.replace(/[^A-Za-z \-']/g, '');
        if (v && nameProblem(v) === 'block') { warn.hidden = false; warn.textContent = 'Pick a kind word for your crest.'; return; }
        warn.hidden = true; m.motto = v; live();
      };
      steps.querySelector('.g3-dl').onclick = function () {
        var svg = crestSVG(m, 400).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ');
        var img = new Image();
        img.onload = function () {
          var cv = document.createElement('canvas'); cv.width = 400; cv.height = 480;
          var cx = cv.getContext('2d'); cx.fillStyle = '#FFFDF4'; cx.fillRect(0, 0, 400, 480); cx.drawImage(img, 0, 0, 400, 480);
          var a = document.createElement('a'); a.download = 'my-crest.png'; a.href = cv.toDataURL('image/png');
          document.body.appendChild(a); a.click(); a.remove();
        };
        img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
      };
    }
  }
  paint();
}

function buildCards() {
  var C = DATA.cards; if (!C || !C.length) return;
  var ICON = { info: '👀', tapwords: '💬', crest: '🛡️', backward: '🔄', awards: '🏅', lookback: '🗺️', cert: '📜' };
  /* reversed, so two cards anchored to the same activity keep DATA order */
  C.slice().reverse().forEach(function (c) {
    if (document.getElementById('g3card-' + c.id)) return;
    var at = g3Anchor(c); if (!at) return;
    var card = cardShell(c, c.icon || ICON[c.kind]);
    var body = card.querySelector('.spk-card-body');
    if (c.kind === 'info') cardInfo(c, body);
    else if (c.kind === 'tapwords') cardTapwords(c, body);
    else if (c.kind === 'crest') cardCrest(c, body);
    else if (c.kind === 'backward') cardBackward(c, body);
    else if (c.kind === 'awards') cardAwards(c, body);
    else if (c.kind === 'lookback') cardLookback(c, body);
    else if (c.kind === 'cert') cardCert(c, body);
    else return;
    cardVoice(c.id, body);
    at.host.insertBefore(card, at.before || null);
  });
}

/* ── Opti beside every guide clip: he is the one talking ────────── */
function optiFaces() {
  document.querySelectorAll('.spk-guide-wrap, .spk-audio.spk-guide, #spkGreet .spk-audio').forEach(function (w) {
    var outer = w.parentElement && w.parentElement.closest('.spk-guide-wrap');
    if (outer) return;
    if (w.querySelector(':scope > .g3-opti-face')) return;
    var f = document.createElement('span'); f.className = 'g3-opti-face'; f.setAttribute('aria-hidden', 'true');
    f.innerHTML = owlSVG('opti', 46);
    w.classList.add('g3-opti-wrap'); w.insertBefore(f, w.firstChild);
    /* Opti shows only once one of his recordings is really there */
    var media = [].slice.call(w.querySelectorAll('.spk-audio, .spk-video'));
    if (w.matches('.spk-audio, .spk-video')) media.push(w);
    var shown = function () { return media.some(function (m) { return !m.hidden && m.isConnected; }); };
    f.hidden = !shown();
    if (f.hidden && window.MutationObserver) {
      var ob = new MutationObserver(function () { if (shown()) { f.hidden = false; ob.disconnect(); } });
      media.forEach(function (m) { ob.observe(m, { attributes: true, attributeFilter: ['hidden'] }); });
    }
  });
}

/* ── Up the North Tower: one round a day ────────────────────────────
   DATA.wordgame = { type:'tower', title, sub, look, todo, win, winWeek,
     items:[ {title, q, opts:[…], a:n, why, miss:{n:'…'}} ] }
   Day d starts with days 1…d-1's steps already lit, so the week climbs
   one tower and day 4 reaches Jemmy's chamber at the top. The game is
   practice beside the strand's own activity; it never replaces or
   fills a graded box. */
WORDGAME.tower = function (cfg) {
  var items = cfg.items || []; if (!items.length) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length, TOTAL = PER * 4;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0 };
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'tower', kind: 'tower', title: cfg.title || 'Up the North Tower', sub: cfg.sub || '' }, '🏰');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid"><div class="g3-tower" aria-hidden="true"></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var towerEl = body.querySelector('.g3-tower'), play = body.querySelector('.g3-tw-play');
  function pos(k) {
    var row = Math.floor(k / 4), col = k % 4, dir = row % 2 === 0 ? 1 : -1;
    return { x: dir > 0 ? 58 + col * 26 : 136 - col * 26, y: 372 - k * 7.4 };
  }
  function towerSVG(lit) {
    var s = '<svg viewBox="0 0 220 420" width="100%" style="max-width:230px">' +
      '<defs><linearGradient id="g3TwSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B2547"/><stop offset="1" stop-color="#4A5580"/></linearGradient></defs>' +
      '<rect width="220" height="420" fill="url(#g3TwSky)" rx="12"/>' +
      '<circle cx="182" cy="38" r="15" fill="#F4E7B8" opacity=".9"/>' +
      '<circle cx="30" cy="30" r="1.4" fill="#fff"/><circle cx="60" cy="58" r="1.1" fill="#fff"/><circle cx="196" cy="88" r="1.2" fill="#fff"/>' +
      '<path d="M48 392 V96 H38 V70 H56 V84 H74 V70 H92 V84 H110 V70 H128 V84 H146 V70 H164 V84 H182 V96 H172 V392 Z" fill="#9C927C" stroke="#5E5340" stroke-width="2"/>' +
      '<rect x="0" y="390" width="220" height="30" fill="#3E5A34"/>';
    for (var y = 112; y < 390; y += 20) s += '<path d="M48 ' + y + ' H172" stroke="#857B66" stroke-width="1"/>';
    var top = lit >= TOTAL;
    s += '<path d="M98 140 V114 Q110 98 122 114 V140 Z" fill="' + (top ? '#FFD86B' : '#2A2E3E') + '" stroke="#5E5340" stroke-width="2"/>';
    if (top) s += '<circle cx="110" cy="124" r="28" fill="#FFD86B" opacity=".25"/>';
    for (var k = 0; k < TOTAL; k++) {
      var p = pos(k), on = k < lit, today = k >= (day - 1) * PER && k < day * PER;
      s += '<rect x="' + p.x + '" y="' + p.y.toFixed(1) + '" width="24" height="6" rx="1.5" fill="' + (on ? '#F2C14E' : (today ? '#D9D1BB' : '#7E7563')) +
           '" stroke="' + (on ? '#B5841C' : '#5E5340') + '" stroke-width="1"/>';
    }
    var c = pos(Math.max(0, Math.min(lit, TOTAL) - 1));
    if (lit === 0) c = { x: 58, y: 384 };
    s += '<g transform="translate(' + (c.x + 12) + ' ' + (c.y - 9).toFixed(1) + ')"><circle r="10" fill="#FFD86B" opacity=".35"/>' +
         '<rect x="-3.5" y="-5" width="7" height="9" rx="1.5" fill="#FFD86B" stroke="#7A5A10"/><path d="M-2 -5 Q0 -9 2 -5" stroke="#7A5A10" fill="none"/></g>';
    return s + '</svg>';
  }
  function lit() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    towerEl.innerHTML = towerSVG(lit());
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0 }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i];
    var h = stepHead(st.i + 1, PER, it.title || 'Climb one step') + '<p class="g3-tw-q">' + it.q + '</p><div class="g3-opts">';
    it.opts.forEach(function (o, n) { h += '<button type="button" class="g3-opt-btn' + (tried && tried.indexOf(n) >= 0 ? ' tried' : '') + '" data-n="' + n + '">' + esc(o) + '</button>'; });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-opt-btn').forEach(function (b) {
      b.onclick = function () {
        var n = +b.getAttribute('data-n');
        if (n === it.a) {
          st.i++; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) { paint(); return; }
          paint('✓ ' + (it.why || 'That’s the one.'), true);
        } else {
          st.misses++; Sparkle.set(KEY, st); wgSfx('bonk');
          var t = (tried || []).concat([n]);
          paint((it.miss || {})[n] || 'Not that one. Read it again, then try another.', false, t);
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};

/* ── The Chase: one round a day (week 20, Ch. 13) ───────────────────
   DATA.wordgame = { type:'chase', title, sub, look, todo, win, winWeek,
     items:[ {title, q, opts:[…], a:n, why, miss:{n:'…'}} ] }
   Same play as Up the North Tower (one question at a time). Each right
   answer moves Jemmy one stone along the forest path, with Cutwater
   three stones behind. Day d starts with days 1…d-1's stones done, so
   the week is one chase and day 4 reaches the hollow tree. Practice
   only; never fills a graded box. */
function chaseSVG(lit, day, per) {
  var total = per * 4;
  function pos(k) {
    var row = k < total / 2 ? 0 : 1, c = row ? k - total / 2 : k, n = total / 2;
    var x = row ? 286 - c * (240 / (n - 1)) : 34 + c * (240 / (n - 1));
    return { x: x, y: row ? 132 + Math.sin(c * 0.9) * 3 : 66 + Math.sin(c * 0.9) * 3 };
  }
  var s = '<svg viewBox="0 0 320 180" width="100%" style="max-width:340px" role="img" aria-label="Jemmy has run ' + Math.min(lit, total) + ' of ' + total + ' steps toward the hollow tree">' +
    '<rect width="320" height="180" rx="12" fill="#DCE8CF"/>' +
    '<path d="M24 66 H296 Q312 66 312 99 Q312 132 296 132 H24" fill="none" stroke="#C9B48A" stroke-width="16" stroke-linecap="round"/>';
  [[18, 30], [62, 24], [110, 32], [158, 22], [206, 30], [252, 24], [298, 30], [60, 102], [120, 96], [180, 104], [240, 98], [90, 168], [150, 172], [210, 166], [270, 170]].forEach(function (t, i) {
    var h = 22 + (i % 3) * 4;
    s += '<rect x="' + (t[0] - 2) + '" y="' + (t[1] + h * 0.35) + '" width="4" height="7" fill="#6B4423"/>' +
         '<path d="M' + t[0] + ' ' + (t[1] - h * 0.65) + ' L' + (t[0] + 10) + ' ' + (t[1] + h * 0.35) + ' L' + (t[0] - 10) + ' ' + (t[1] + h * 0.35) + ' Z" fill="' + (i % 2 ? '#3E6B3A' : '#4F7D45') + '"/>';
  });
  /* the hollow tree at the end of the path */
  var done = lit >= total;
  s += '<g transform="translate(14 112)"><rect x="-2" y="0" width="22" height="34" rx="6" fill="#8A6A44" stroke="#5A4128" stroke-width="2"/>' +
       '<ellipse cx="9" cy="20" rx="6" ry="9" fill="' + (done ? '#FFD86B' : '#3A2A18') + '"/>' +
       '<path d="M-4 34 Q-10 40 -12 44 M20 34 Q26 40 30 44" stroke="#5A4128" stroke-width="3" fill="none"/></g>';
  if (done) s += '<circle cx="23" cy="132" r="22" fill="#FFD86B" opacity=".28"/>';
  for (var k = 0; k < total; k++) {
    var p = pos(k), on = k < lit, today = k >= (day - 1) * per && k < day * per;
    s += '<ellipse cx="' + p.x.toFixed(1) + '" cy="' + p.y.toFixed(1) + '" rx="6" ry="3.6" fill="' + (on ? '#F2C14E' : (today ? '#EFE6CC' : '#A89C80')) +
         '" stroke="' + (on ? '#B5841C' : '#7E7258') + '" stroke-width="1"/>';
  }
  function person(x, y, col, tall) {
    var t = tall ? 1.25 : 1;
    return '<g transform="translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') scale(' + t + ')">' +
      '<path d="M-3 0 L-4 -10 M3 0 L4 -10" stroke="#3B2A14" stroke-width="2"/>' +
      '<rect x="-5" y="-21" width="10" height="12" rx="3" fill="' + col + '"/>' +
      '<circle cy="-25" r="4" fill="#E8C9A4" stroke="#3B2A14" stroke-width=".8"/></g>';
  }
  if (!done) {
    var j = pos(Math.max(0, Math.min(lit, total) - 1)); if (lit === 0) j = { x: 34, y: 66 };
    if (lit >= 3) { var c = pos(lit - 3); s += person(c.x, c.y - 2, '#6E6A63', true); }
    s += person(j.x, j.y - 2, '#2E6FB5', false);
  } else {
    s += '<text x="170" y="104" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="15" fill="#2F6B3B">Safe in the hollow tree!</text>';
  }
  return s + '</svg>';
}
WORDGAME.chase = function (cfg) {
  var items = cfg.items || []; if (!items.length) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0 };
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'chase', kind: 'chase', title: cfg.title || 'The Chase', sub: cfg.sub || '' }, '🌲');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid"><div class="g3-chase"></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var pathEl = body.querySelector('.g3-chase'), play = body.querySelector('.g3-tw-play');
  function lit() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    pathEl.innerHTML = chaseSVG(lit(), day, PER);
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0 }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i];
    var h = stepHead(st.i + 1, PER, it.title || 'Run one step') + '<p class="g3-tw-q">' + it.q + '</p><div class="g3-opts">';
    it.opts.forEach(function (o, n) { h += '<button type="button" class="g3-opt-btn' + (tried && tried.indexOf(n) >= 0 ? ' tried' : '') + '" data-n="' + n + '">' + esc(o) + '</button>'; });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-opt-btn').forEach(function (b) {
      b.onclick = function () {
        var n = +b.getAttribute('data-n');
        if (n === it.a) {
          st.i++; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) { paint(); return; }
          paint('✓ ' + (it.why || 'That’s the one.'), true);
        } else {
          st.misses++; Sparkle.set(KEY, st); wgSfx('bonk');
          var t = (tried || []).concat([n]);
          paint((it.miss || {})[n] || 'Not that one. Read it again, then try another.', false, t);
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};

/* ── Out of the Sewer: one round a day (week 21, Ch. 19) ────────────
   DATA.wordgame = { type:'sewer', title, sub, look, todo, win, winWeek,
     items:[ {title, q, opts:[left, right], a:0|1, why, miss:{n:'…'}} ] }
   Each question is a fork with two tunnels. The right tunnel moves Jemmy
   and the prince one lamp closer to daylight; the wrong one gets a squeak
   from the brewery rats. Day d starts with days 1…d-1's lamps lit, so the
   week is one escape and day 4 reaches the river. Practice only; never
   fills a graded box. */
function sewerSVG(lit, day, per) {
  var total = per * 4, n = total / 2;
  function pos(k) {
    var row = k < n ? 0 : 1, c = row ? k - n : k;
    var x = row ? 278 - c * (232 / (n - 1)) : 46 + c * (232 / (n - 1));
    return { x: x, y: row ? 136 : 62 };
  }
  var s = '<svg viewBox="0 0 320 180" width="100%" style="max-width:340px" role="img" aria-label="Jemmy and the prince have passed ' + Math.min(lit, total) + ' of ' + total + ' lamps on the way out of the sewer">' +
    '<rect width="320" height="180" rx="12" fill="#3A3330"/>';
  /* brick courses */
  for (var r = 0; r < 9; r++) for (var b = 0; b < 9; b++) {
    s += '<rect x="' + (b * 38 - (r % 2 ? 19 : 0) + 2) + '" y="' + (r * 20 + 2) + '" width="34" height="16" rx="2" fill="' + ((r + b) % 3 ? '#4A403B' : '#544843') + '"/>';
  }
  /* the tunnel: two arched passages joined by a bend */
  s += '<path d="M30 62 H290 Q308 62 308 99 Q308 136 290 136 H30" fill="none" stroke="#1E1A18" stroke-width="34" stroke-linecap="round"/>' +
       '<path d="M30 70 H290 Q300 70 300 99 Q300 128 290 128" fill="none" stroke="#2F4A52" stroke-width="6" opacity=".9"/>' +
       '<path d="M290 136 H30" fill="none" stroke="#2F4A52" stroke-width="6" transform="translate(0 8)" opacity=".9"/>';
  /* side tunnels toward the brewery (where the rats are) */
  [[96, 40], [196, 40], [140, 158], [240, 158]].forEach(function (t) {
    s += '<path d="M' + (t[0] - 9) + ' ' + (t[1] + (t[1] < 99 ? 8 : -8)) + ' a9 9 0 0 1 18 0" fill="#141110" stroke="#1E1A18" stroke-width="2" transform="' + (t[1] > 99 ? 'rotate(180 ' + t[0] + ' ' + t[1] + ')' : '') + '"/>';
  });
  /* daylight at the river mouth (end of the bottom passage) */
  var done = lit >= total;
  s += '<circle cx="24" cy="136" r="' + (done ? 26 : 15) + '" fill="#FFE9A8" opacity="' + (done ? '.95' : (0.25 + 0.6 * Math.min(lit, total) / total).toFixed(2)) + '"/>' +
       '<path d="M8 150 Q24 144 40 150" stroke="#6FA8C8" stroke-width="3" fill="none"/>';
  for (var k = 0; k < total; k++) {
    var p = pos(k), on = k < lit, today = k >= (day - 1) * per && k < day * per;
    s += '<g transform="translate(' + p.x.toFixed(1) + ' ' + (p.y - 15) + ')">' +
         (on ? '<circle r="7" fill="#FFD86B" opacity=".35"/>' : '') +
         '<rect x="-2.5" y="-3" width="5" height="6" rx="1.5" fill="' + (on ? '#FFD86B' : (today ? '#8C8070' : '#5E5650')) + '" stroke="#211C19" stroke-width=".8"/></g>';
  }
  function person(x, y, col) {
    return '<g transform="translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ')">' +
      '<path d="M-3 0 L-4 -10 M3 0 L4 -10" stroke="#E8DCC8" stroke-width="2"/>' +
      '<rect x="-5" y="-21" width="10" height="12" rx="3" fill="' + col + '"/>' +
      '<circle cy="-25" r="4" fill="#E8C9A4" stroke="#211C19" stroke-width=".8"/></g>';
  }
  if (!done) {
    var j = lit === 0 ? { x: 46, y: 62 } : pos(Math.min(lit, total) - 1);
    var dir = (lit <= n) ? -1 : 1;
    s += person(j.x + dir * 9, j.y + 10, '#B5473A') + person(j.x, j.y + 10, '#2E6FB5') +
         '<path d="M' + (j.x + dir * 4).toFixed(1) + ' ' + (j.y - 4) + ' h' + (dir * 1) + '" stroke="#E8C9A4" stroke-width="2"/>';
  } else {
    s += person(30, 160, '#2E6FB5') + person(44, 160, '#B5473A') +
         '<text x="176" y="104" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="15" fill="#FFE9A8">Out into the sunshine!</text>';
  }
  return s + '</svg>';
}
WORDGAME.sewer = function (cfg) {
  var items = cfg.items || []; if (!items.length) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0 };
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'sewer', kind: 'sewer', title: cfg.title || 'Out of the Sewer', sub: cfg.sub || '' }, '🕯️');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid"><div class="g3-sewer"></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var mapEl = body.querySelector('.g3-sewer'), play = body.querySelector('.g3-tw-play');
  function lit() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    mapEl.innerHTML = sewerSVG(lit(), day, PER);
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0 }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i], side = ['Left tunnel', 'Right tunnel'];
    var h = stepHead(st.i + 1, PER, it.title || 'Pick a tunnel') + '<p class="g3-tw-q">' + it.q + '</p><div class="g3-opts g3-tunnels">';
    it.opts.forEach(function (o, n) {
      h += '<button type="button" class="g3-opt-btn g3-tunnel' + (tried && tried.indexOf(n) >= 0 ? ' tried' : '') + '" data-n="' + n + '">' +
        '<span class="g3-tunnel-tag">' + side[n] + '</span><span class="g3-tunnel-txt">' + esc(o) + '</span></button>';
    });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-opt-btn').forEach(function (b) {
      b.onclick = function () {
        var n = +b.getAttribute('data-n');
        if (n === it.a) {
          st.i++; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) { paint(); return; }
          paint('✓ ' + (it.why || 'That’s the way out.'), true);
        } else {
          st.misses++; Sparkle.set(KEY, st); wgSfx('bonk');
          var t = (tried || []).concat([n]);
          paint('🐀 Squeak! ' + ((it.miss || {})[n] || 'Rats down that way. Read it again, then try the other tunnel.'), false, t);
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};

/* ── Build the Castle: one round a day (week 22, struct = build) ────
   DATA.wordgame = { type:'castle', title, sub, look, todo, win, winWeek,
     items:[ {title, q, opts:[…2 or 3], a, why, miss:{n:'…'}} ] }
   Each right answer lays one stone in the castle wall, bottom row first,
   so every stone sits on the row below it. Day d starts with days
   1…d-1's stones laid, so the week builds one castle; day 4 adds the
   towers, the gate and the flag. Practice only; never fills a graded box. */
function castleSVG(laid, day, per) {
  var total = per * 4, cols = 8, W = 27, H = 17, x0 = 52, g = 148;
  var s = '<svg viewBox="0 0 320 180" width="100%" style="max-width:340px" role="img" aria-label="' + Math.min(laid, total) + ' of ' + total + ' stones are laid in the castle wall">' +
    '<rect width="320" height="180" rx="12" fill="#DCEBF5"/>' +
    '<path d="M0 ' + g + ' H320 V180 H0 Z" fill="#9DBF7E"/><path d="M0 ' + g + ' H320" stroke="#6E9254" stroke-width="2"/>';
  var done = laid >= total;
  /* towers: a dashed builder's plan until the wall is finished */
  [[20, 32], [268, 32]].forEach(function (t) {
    if (done) {
      s += '<rect x="' + t[0] + '" y="52" width="' + t[1] + '" height="' + (g - 52) + '" fill="#B9AE9C" stroke="#6B6152" stroke-width="1.5"/>';
      for (var yy = 60; yy < g; yy += 14) s += '<path d="M' + t[0] + ' ' + yy + ' h' + t[1] + '" stroke="#8D8272" stroke-width="1"/>';
      for (var c = 0; c < 4; c++) s += '<rect x="' + (t[0] + c * 8.7) + '" y="44" width="5.5" height="9" fill="#B9AE9C" stroke="#6B6152" stroke-width="1.2"/>';
      s += '<rect x="' + (t[0] + 12) + '" y="74" width="8" height="12" rx="4" fill="#3B3328"/>';
    } else {
      s += '<rect x="' + t[0] + '" y="52" width="' + t[1] + '" height="' + (g - 52) + '" fill="none" stroke="#7F93A6" stroke-width="1.2" stroke-dasharray="4 3"/>';
    }
  });
  for (var k = 0; k < total; k++) {
    var r = Math.floor(k / cols), c2 = k % cols;
    var x = x0 + c2 * W, y = g - (r + 1) * H;
    var today = k >= (day - 1) * per && k < day * per;
    if (k < laid) {
      var shade = ['#C8BDA9', '#BDB29E', '#D1C7B4'][(k * 7) % 3];
      s += '<rect x="' + (x + 0.8) + '" y="' + (y + 0.8) + '" width="' + (W - 1.6) + '" height="' + (H - 1.6) + '" rx="2" fill="' + shade + '" stroke="#6B6152" stroke-width="1.2"/>';
    } else {
      s += '<rect x="' + (x + 0.8) + '" y="' + (y + 0.8) + '" width="' + (W - 1.6) + '" height="' + (H - 1.6) + '" rx="2" fill="none" stroke="' + (today ? '#8A6212' : '#9FB0C0') + '" stroke-width="1" stroke-dasharray="3 2" opacity="' + (today ? '.9' : '.5') + '"/>';
    }
  }
  if (done) {
    var top = g - 4 * H;
    for (var b = 0; b < cols; b += 2) s += '<rect x="' + (x0 + b * W + 4) + '" y="' + (top - 9) + '" width="' + (W - 8) + '" height="9" fill="#C8BDA9" stroke="#6B6152" stroke-width="1.2"/>';
    s += '<path d="M146 ' + g + ' V' + (g - 22) + ' a14 14 0 0 1 28 0 V' + g + ' Z" fill="#7A4E26" stroke="#4E3016" stroke-width="1.5"/>' +
         '<path d="M160 ' + (g - 36) + ' V' + g + '" stroke="#4E3016" stroke-width="1"/>' +
         '<path d="M284 44 V16" stroke="#4E3016" stroke-width="1.6"/><path d="M284 16 l16 5 l-16 5 Z" fill="#B5473A"/>' +
         '<text x="160" y="30" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="15" fill="#2E4A66">The castle is built!</text>';
  }
  return s + '</svg>';
}
WORDGAME.castle = function (cfg) {
  var items = cfg.items || []; if (!items.length) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0 };
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'castle', kind: 'castle', title: cfg.title || 'Build the Castle', sub: cfg.sub || '' }, '🏰');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid"><div class="g3-castle"></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var mapEl = body.querySelector('.g3-castle'), play = body.querySelector('.g3-tw-play');
  function laid() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    mapEl.innerHTML = castleSVG(laid(), day, PER);
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0 }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i];
    var h = stepHead(st.i + 1, PER, it.title || 'Lay a stone') + '<p class="g3-tw-q">' + it.q + '</p><div class="g3-opts">';
    it.opts.forEach(function (o, n) {
      h += '<button type="button" class="g3-opt-btn' + (tried && tried.indexOf(n) >= 0 ? ' tried' : '') + '" data-n="' + n + '">' + esc(o) + '</button>';
    });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-opt-btn').forEach(function (b) {
      b.onclick = function () {
        var n = +b.getAttribute('data-n');
        if (n === it.a) {
          st.i++; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) { paint(); return; }
          paint('✓ ' + (it.why || 'The stone fits.'), true);
        } else {
          st.misses++; Sparkle.set(KEY, st); wgSfx('bonk');
          var t = (tried || []).concat([n]);
          paint('🧱 That stone won’t fit. ' + ((it.miss || {})[n] || 'Read it again, then try another answer.'), false, t);
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};

/* ── Illuminate the Page: one round a day (week 23, medieval nonfiction) ──
   DATA.wordgame = { type:'illuminate', title, sub, look, todo, win, winWeek,
     items:[ {title, q, opts:[…2 or 3], a, why, miss:{n:'…'}} ] }
   A medieval book page lies on a wooden desk, drawn in pencil. Each right
   answer paints one part: day 1 the big gold capital, day 2 the border,
   day 3 the little castle picture, day 4 the lines of writing. Day d starts
   with days 1…d-1 painted, so the week finishes one page. Practice only;
   never fills a graded box. */
function illumPieces() {
  function R(x, y, w, h, f) { return { t: 'rect', a: 'x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '"', f: f }; }
  function P(d, f) { return { t: 'path', a: 'd="' + d + '"', f: f }; }
  function G(pts, f) { return { t: 'polygon', a: 'points="' + pts + '"', f: f }; }
  function C(x, y, r, f) { return { t: 'circle', a: 'cx="' + x + '" cy="' + y + '" r="' + r + '"', f: f }; }
  function Ln(x1, x2, y) { return { t: 'ink', x1: x1, x2: x2, y: y }; }
  return [
    /* day 1: the big capital M */
    R(84, 22, 56, 56, '#2F4F8F'), P('M82 20h60v60h-60z M86 24v52h52v-52z', '#C9A227'),
    R(94, 34, 7, 34, '#E3B93A'), G('94,34 101,34 116,55 112,61', '#E3B93A'), G('123,34 130,34 112,61 108,55', '#E3B93A'),
    R(123, 34, 7, 34, '#E3B93A'), { t: 'dots', f: '#B5473A' }, R(82, 84, 60, 3, '#C9A227'),
    /* day 2: the border */
    R(74, 12, 88, 5, '#2F5D9E'), R(162, 12, 84, 5, '#B5473A'), R(241, 17, 5, 85, '#2F5D9E'), R(241, 102, 5, 86, '#B5473A'),
    R(160, 183, 86, 5, '#2F5D9E'), R(74, 183, 86, 5, '#B5473A'), R(74, 100, 5, 83, '#2F5D9E'), R(74, 17, 5, 83, '#B5473A'),
    /* day 3: the little picture */
    R(84, 92, 70, 44, '#8DB6E0'), R(84, 136, 70, 26, '#6E9E4E'), R(96, 112, 46, 26, '#CFC6B2'), R(92, 100, 12, 38, '#BDB29E'),
    R(134, 100, 12, 38, '#BDB29E'), P('M113 138v-12a6 6 0 0 1 12 0v12z', '#6B4423'), P('M98 100V88l10 3-10 3', '#B5473A'), C(120, 101, 6, '#F2C94C'),
    /* day 4: the lines of writing */
    Ln(148, 236, 32), Ln(148, 236, 44), Ln(148, 236, 56), Ln(148, 236, 68),
    Ln(162, 236, 102), Ln(162, 236, 116), Ln(162, 236, 130), Ln(162, 236, 144)
  ];
}
function illumSVG(laid, day, per) {
  var total = per * 4, pcs = illumPieces();
  var s = '<svg viewBox="0 0 320 200" width="100%" style="max-width:340px" role="img" aria-label="' + Math.min(laid, total) + ' of ' + total + ' parts of the page are painted">' +
    '<rect width="320" height="200" rx="12" fill="#8B5E3C"/>' +
    '<path d="M0 40 H320 M0 95 H320 M0 150 H320" stroke="#7A5233" stroke-width="1.5"/>' +
    '<rect x="73" y="11" width="180" height="184" fill="#5E3D24" opacity=".45"/>' +
    '<rect x="70" y="8" width="180" height="184" fill="#F3E7C9" stroke="#C8B48A" stroke-width="1"/>';
  pcs.forEach(function (p, k) {
    if (k >= total) return;
    var on = k < laid, today = k >= (day - 1) * per && k < day * per;
    var ghost = 'fill="none" stroke="' + (today ? '#8A6212' : '#B8A57F') + '" stroke-width="' + (today ? 1.2 : 0.9) + '" stroke-dasharray="3 2"';
    if (p.t === 'ink') {
      if (on) s += '<rect x="' + p.x1 + '" y="' + (p.y - 1.5) + '" width="6" height="4" fill="#B5473A"/>' +
                   '<path d="M' + (p.x1 + 8) + ' ' + p.y + ' H' + p.x2 + '" stroke="#3B2A14" stroke-width="2.4" stroke-dasharray="9 2 14 2 6 2" stroke-linecap="round"/>';
      else s += '<path d="M' + p.x1 + ' ' + p.y + ' H' + p.x2 + '" stroke="' + (today ? '#8A6212' : '#C2B08A') + '" stroke-width=".8" stroke-dasharray="3 2"/>';
    } else if (p.t === 'dots') {
      [[82, 20], [142, 20], [82, 80], [142, 80]].forEach(function (c) {
        s += '<circle cx="' + c[0] + '" cy="' + c[1] + '" r="4" ' + (on ? 'fill="' + p.f + '" stroke="#6B2A22" stroke-width="1"' : ghost) + '/>';
      });
    } else {
      s += '<' + p.t + ' ' + p.a + ' ' + (on ? 'fill="' + p.f + '" stroke="#4A3A24" stroke-width="0.8"' : ghost) + '/>';
    }
  });
  if (laid >= total) s += '<circle cx="226" cy="168" r="11" fill="#9E2B25" stroke="#6B1A16" stroke-width="1.5"/><path d="M220 168l4 4 8-8" stroke="#F3E7C9" stroke-width="2.4" fill="none" stroke-linecap="round"/>';
  return s + '</svg>';
}
WORDGAME.illuminate = function (cfg) {
  var items = cfg.items || []; if (!items.length) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0 };
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'illuminate', kind: 'illuminate', title: cfg.title || 'Illuminate the Page', sub: cfg.sub || '' }, '🖌️');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid"><div class="g3-illum"></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var mapEl = body.querySelector('.g3-illum'), play = body.querySelector('.g3-tw-play');
  function laid() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    mapEl.innerHTML = illumSVG(laid(), day, PER);
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0 }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i];
    var h = stepHead(st.i + 1, PER, it.title || 'Paint a part') + '<p class="g3-tw-q">' + it.q + '</p><div class="g3-opts">';
    it.opts.forEach(function (o, n) {
      h += '<button type="button" class="g3-opt-btn' + (tried && tried.indexOf(n) >= 0 ? ' tried' : '') + '" data-n="' + n + '">' + esc(o) + '</button>';
    });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-opt-btn').forEach(function (b) {
      b.onclick = function () {
        var n = +b.getAttribute('data-n');
        if (n === it.a) {
          st.i++; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) { paint(); return; }
          paint('✓ ' + (it.why || 'The paint goes on.'), true);
        } else {
          st.misses++; Sparkle.set(KEY, st); wgSfx('bonk');
          var t = (tried || []).concat([n]);
          paint('🖌️ Not that one. ' + ((it.miss || {})[n] || 'Read it again, then try another answer.'), false, t);
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};

/* ── Market Day: one round a day (week 24, medieval nonfiction) ──
   DATA.wordgame = { type:'market', title, sub, look, todo, stepTitle, win, winWeek,
     bins:[ {id, label, ic} ] (2-4 stalls), items:[ {t, bin, why, miss:{binId:'…'}} ] }
   A market square in a medieval town: one striped stall per bin, each with
   its picture sign. Read the word on the basket, tap the stall that sells
   it (the buttons carry the words; nothing is written on the picture).
   Each right answer puts a crate on that stall's counter and brings one
   customer into the square. Day d starts with days 1…d-1's customers, so
   the week fills one square. Practice only; never fills a graded box. */
function marketSVG(have, day, per, bins, crates) {
  var total = per * 4, n = bins.length, W = 320, H = 210;
  var awn = [['#B5473A', '#F3E7C9'], ['#2F5D9E', '#F3E7C9'], ['#2F7A4A', '#F3E7C9'], ['#C7922C', '#F3E7C9']];
  var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="max-width:360px" role="img" aria-label="' +
    Math.min(have, total) + ' of ' + total + ' customers are at the market">' +
    '<rect width="' + W + '" height="' + H + '" rx="12" fill="#DCEBF5"/>' +
    /* town houses behind the square */
    '<path d="M0 70 L20 52 L40 70 Z M40 70 L64 46 L88 70 Z M88 70 L106 54 L124 70 Z M196 70 L220 48 L244 70 Z M244 70 L266 54 L288 70 Z M288 70 L304 56 L320 70 Z" fill="#9E5A44"/>' +
    '<rect x="0" y="70" width="124" height="34" fill="#E9D8B4"/><rect x="196" y="70" width="124" height="34" fill="#E9D8B4"/>' +
    '<path d="M136 104 V56 L160 26 L184 56 V104 Z" fill="#CFC6B2" stroke="#8A7F68"/><path d="M152 104 v-14 a8 8 0 0 1 16 0 v14 Z" fill="#6B4423"/>' +
    '<path d="M160 26 v-10 M155 20 h10" stroke="#6B4423" stroke-width="2"/>' +
    [14, 54, 98, 206, 250, 292].map(function (x) { return '<rect x="' + x + '" y="80" width="10" height="12" fill="#6E8FB0"/>'; }).join('') +
    /* cobbled square */
    '<rect x="0" y="104" width="' + W + '" height="' + (H - 104) + '" fill="#C9B79A"/>' +
    '<path d="M0 122 H320 M0 146 H320 M0 172 H320 M0 196 H320" stroke="#B3A083" stroke-width="1"/>';
  var sw = Math.min(70, (W - 30) / n - 8), gap = (W - n * sw) / (n + 1);
  bins.forEach(function (b, k) {
    var x = gap + k * (sw + gap), c = awn[k % 4], top = 92, cy = 128;
    /* posts stand on the cobbles */
    s += '<rect x="' + (x + 3) + '" y="' + top + '" width="4" height="' + (cy + 22 - top) + '" fill="#6B4423"/>' +
         '<rect x="' + (x + sw - 7) + '" y="' + top + '" width="4" height="' + (cy + 22 - top) + '" fill="#6B4423"/>';
    /* striped awning */
    for (var i = 0; i < 5; i++) {
      var sx = x - 3 + i * (sw + 6) / 5;
      s += '<path d="M' + sx.toFixed(1) + ' ' + top + ' h' + ((sw + 6) / 5).toFixed(1) + ' v14 q' + (-(sw + 6) / 10).toFixed(1) + ' 7 ' + (-(sw + 6) / 5).toFixed(1) + ' 0 Z" fill="' + c[i % 2] + '" stroke="#5E3D24" stroke-width=".6"/>';
    }
    /* picture sign hangs from the awning */
    s += '<path d="M' + (x + sw / 2 - 6) + ' ' + (top + 14) + ' v6 M' + (x + sw / 2 + 6) + ' ' + (top + 14) + ' v6" stroke="#5E3D24" stroke-width="1"/>' +
         '<rect x="' + (x + sw / 2 - 11) + '" y="' + (top + 19) + '" width="22" height="16" rx="3" fill="#F3E7C9" stroke="#5E3D24"/>' +
         '<text x="' + (x + sw / 2) + '" y="' + (top + 31.5) + '" text-anchor="middle" font-size="11">' + (b.ic || '🧺') + '</text>';
    /* counter */
    s += '<rect x="' + (x - 2) + '" y="' + cy + '" width="' + (sw + 4) + '" height="22" fill="#8A5A2B" stroke="#4E3016" stroke-width="1.5"/>' +
         '<path d="M' + (x - 2) + ' ' + (cy + 8) + ' h' + (sw + 4) + '" stroke="#6B4423"/>';
    /* crates sold today sit on the counter */
    var got = crates[b.id] || 0;
    for (var j = 0; j < Math.min(got, 4); j++) {
      var bx = x + 3 + j * ((sw - 6) / 4);
      s += '<rect x="' + bx.toFixed(1) + '" y="' + (cy - 9) + '" width="' + ((sw - 6) / 4 - 2).toFixed(1) + '" height="9" fill="#C7922C" stroke="#6B4423" stroke-width="1"/>';
    }
  });
  /* customers: two rows standing on the cobbles, feet on the ground line */
  for (var p = 0; p < total; p++) {
    var row = Math.floor(p / 16), col = p % 16;
    var fx = 12 + col * 19 + (row ? 9 : 0), fy = row ? 205 : 180;
    var today = p >= (day - 1) * per && p < day * per;
    var tun = ['#7A3B69', '#2F5D9E', '#2F7A4A', '#B5473A', '#8A6212'][p % 5];
    if (p < have) {
      s += '<path d="M' + (fx - 2.5) + ' ' + fy + ' v-6 M' + (fx + 2.5) + ' ' + fy + ' v-6" stroke="#3B2A14" stroke-width="2"/>' +
           '<path d="M' + (fx - 5) + ' ' + (fy - 5) + ' L' + (fx - 3.5) + ' ' + (fy - 15) + ' H' + (fx + 3.5) + ' L' + (fx + 5) + ' ' + (fy - 5) + ' Z" fill="' + tun + '"/>' +
           '<circle cx="' + fx + '" cy="' + (fy - 18.5) + '" r="3.6" fill="#E8B98F" stroke="#7A5233" stroke-width=".6"/>';
    } else if (today) {
      s += '<path d="M' + (fx - 5) + ' ' + fy + ' L' + (fx - 3.5) + ' ' + (fy - 15) + ' H' + (fx + 3.5) + ' L' + (fx + 5) + ' ' + fy + ' Z" fill="none" stroke="#8A7A5A" stroke-width=".8" stroke-dasharray="2 2"/>' +
           '<circle cx="' + fx + '" cy="' + (fy - 18.5) + '" r="3.6" fill="none" stroke="#8A7A5A" stroke-width=".8" stroke-dasharray="2 2"/>';
    }
  }
  if (have >= total) s += '<rect x="96" y="6" width="128" height="22" rx="11" fill="#2F7A4A"/><text x="160" y="21.5" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="13" fill="#fff">The square is full!</text>';
  return s + '</svg>';
}
WORDGAME.market = function (cfg) {
  var items = cfg.items || [], bins = cfg.bins || []; if (!items.length || bins.length < 2) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0, c: {} };
  if (!st.c) st.c = {};
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'market', kind: 'market', title: cfg.title || 'Market Day', sub: cfg.sub || '' }, '🧺');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid"><div class="g3-market"></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var mk = body.querySelector('.g3-market'), play = body.querySelector('.g3-tw-play');
  function have() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    mk.innerHTML = marketSVG(have(), day, PER, bins, st.c);
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0, c: {} }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i];
    var h = stepHead(st.i + 1, PER, cfg.stepTitle || 'Which stall sells it?') +
      '<div class="g3-mk-basket"><span class="g3-mk-ic" aria-hidden="true">🧺</span><span>' + it.t + '</span></div><div class="g3-stalls">';
    bins.forEach(function (b) {
      h += '<button type="button" class="g3-stall' + (tried && tried.indexOf(b.id) >= 0 ? ' tried' : '') + '" data-b="' + esc(b.id) + '">' +
           '<span class="g3-sack-ic" aria-hidden="true">' + esc(b.ic || '🧺') + '</span><span>' + esc(b.label) + '</span></button>';
    });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-stall').forEach(function (b) {
      b.onclick = function () {
        var id = b.getAttribute('data-b');
        if (id === it.bin) {
          st.i++; st.c[id] = (st.c[id] || 0) + 1; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) { paint(); return; }
          paint('✓ ' + esc(it.why || 'Sold! A customer comes to the market.'), true);
          var sv = mk.querySelector('svg'); if (sv) { sv.classList.remove('g3-clink'); void sv.getBoundingClientRect(); sv.classList.add('g3-clink'); }
        } else {
          st.misses++; Sparkle.set(KEY, st); wgSfx('bonk');
          paint(esc((it.miss || {})[id] || 'Not that stall. Read the word again, then try another.'), false, (tried || []).concat([id]));
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};

/* ── Through the Wardrobe: one round a day (week 25, LWW Ch. 1-3) ──
   DATA.wordgame = { type:'wardrobe', title, sub, look, todo, stepTitle, win, winWeek,
     bins:[ {id, label, ic} ] (2-4 vowels), items:[ {t, bin, why, miss:{binId:'…'}} ] }
   The inside of an old wardrobe: a row of fur coats hangs on the rail and
   hides what is behind. Read the word on the coat tag (in the play area,
   never on the picture), tap the vowel that makes its lazy schwa. Each right
   answer slides one coat to the side, so more of the snowy wood and the
   lamp-post shows. Snow falls for every right answer all week; the lamp-post
   glows brighter each day and shines when the day's coats are all aside.
   Practice only; never fills a graded box. */
function wardrobeSVG(have, day, per, done) {
  var total = per * 4, W = 320, H = 220, ox = 34, ow = 252, oy = 22, oh = 180;
  var lit = Math.min(1, ((day - 1) * per + done) / total), full = done >= per;
  var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="max-width:360px" role="img" aria-label="' +
    done + ' of ' + per + ' coats pushed aside today">' +
    '<defs><radialGradient id="g3wdGlow"><stop offset="0" stop-color="#FFE9A8" stop-opacity="1"/><stop offset="1" stop-color="#FFE9A8" stop-opacity="0"/></radialGradient>' +
    '<linearGradient id="g3wdSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E1C42"/><stop offset="1" stop-color="#2E4777"/></linearGradient></defs>' +
    /* the wardrobe: dark wood frame, doors swung open at the sides, standing on its feet */
    '<rect x="14" y="8" width="292" height="200" rx="6" fill="#5A3A22" stroke="#3B2414" stroke-width="2"/>' +
    '<path d="M2 18 L32 22 V202 L2 206 Z" fill="#6E4A2C" stroke="#3B2414" stroke-width="1.5"/><path d="M318 18 L288 22 V202 L318 206 Z" fill="#6E4A2C" stroke="#3B2414" stroke-width="1.5"/>' +
    '<rect x="22" y="208" width="14" height="10" fill="#3B2414"/><rect x="284" y="208" width="14" height="10" fill="#3B2414"/>' +
    /* behind the coats: the snowy wood at night */
    '<rect x="' + ox + '" y="' + oy + '" width="' + ow + '" height="' + oh + '" fill="url(#g3wdSky)"/>' +
    [[50, 150, 26], [84, 140, 34], [236, 142, 32], [268, 152, 24], [118, 156, 20], [204, 158, 20]].map(function (t) {
      return '<path d="M' + t[0] + ' ' + (t[1] - t[2] * 2) + ' L' + (t[0] + t[2] * .6) + ' ' + t[1] + ' H' + (t[0] - t[2] * .6) + ' Z" fill="#1F4A3A"/>' +
             '<path d="M' + t[0] + ' ' + (t[1] - t[2] * 2) + ' l' + (t[2] * .25) + ' ' + (t[2] * .6) + ' h' + (-t[2] * .5) + ' Z" fill="#F4F8FF"/>' +
             '<rect x="' + (t[0] - 2) + '" y="' + t[1] + '" width="4" height="12" fill="#3B2A1A"/>';
    }).join('') +
    '<path d="M' + ox + ' 168 Q160 156 ' + (ox + ow) + ' 168 V' + (oy + oh) + ' H' + ox + ' Z" fill="#EEF3FA"/>' +
    /* the lamp-post stands in the snow; its glow grows all week */
    '<circle cx="160" cy="98" r="' + (16 + 34 * lit + (full ? 10 : 0)) + '" fill="url(#g3wdGlow)" opacity="' + (0.25 + 0.75 * lit).toFixed(2) + '"/>' +
    '<rect x="157.5" y="104" width="5" height="62" fill="#2B2B2B"/><rect x="152" y="162" width="16" height="5" rx="1" fill="#2B2B2B"/>' +
    '<path d="M151 92 h18 l-3 12 h-12 Z" fill="' + (lit > 0 ? '#FFE28A' : '#8A8A70') + '" stroke="#2B2B2B" stroke-width="1.5"/><path d="M149 92 h22 l-11 -7 Z" fill="#2B2B2B"/>';
  /* snow: one flake for every right answer this week */
  for (var k = 0; k < Math.min(have, total); k++) {
    var fx = ox + 8 + ((k * 73) % (ow - 16)), fy = oy + 8 + ((k * 47) % 140);
    s += '<circle cx="' + fx + '" cy="' + fy + '" r="1.8" fill="#FFFFFF" opacity=".9"/>';
  }
  /* the rail, then the coats hanging from it by hooks */
  s += '<rect x="' + ox + '" y="30" width="' + ow + '" height="4" rx="2" fill="#9A7A4A" stroke="#5E4426" stroke-width=".8"/>';
  var furs = ['#7A5638', '#5E4A3E', '#8C6E52', '#4E3B30', '#9A7F66', '#6B5240', '#857060', '#594436'];
  function coat(x, w, c) {
    return '<path d="M' + (x + w / 2) + ' 34 v-5 a3 3 0 1 1 3 -3" fill="none" stroke="#3B3B3B" stroke-width="1.2"/>' +
      '<path d="M' + (x + w / 2) + ' 34 L' + (x + 2) + ' 44 H' + (x + w - 2) + ' Z" fill="none" stroke="#3B3B3B" stroke-width="1.2"/>' +
      '<path d="M' + (x + 3) + ' 42 Q' + (x + w / 2) + ' 36 ' + (x + w - 3) + ' 42 L' + (x + w) + ' 188 Q' + (x + w / 2) + ' 194 ' + x + ' 188 Z" fill="' + c + '" stroke="#2E2018" stroke-width="1"/>' +
      '<path d="M' + (x + w * .3) + ' 60 v120 M' + (x + w * .62) + ' 54 v128" stroke="#000" stroke-opacity=".12" stroke-width="1.5"/>' +
      '<path d="M' + (x + 1) + ' 182 Q' + (x + w / 2) + ' 192 ' + (x + w - 1) + ' 182" stroke="#E8DCCB" stroke-width="3" fill="none" opacity=".7"/>';
  }
  var cw = ow / per;
  for (var i = 0; i < per; i++) {
    if (i < done) {   /* pushed aside: squashed against the side walls */
      var left = i % 2 === 0, slot = Math.floor(i / 2);
      s += coat(left ? ox + slot * 6 : ox + ow - 10 - slot * 6, 10, furs[i % 8]);
    } else {
      s += coat(ox + i * cw - 2, cw + 4, furs[i % 8]);
    }
  }
  if (full) s += '<rect x="86" y="196" width="148" height="20" rx="10" fill="#1F4A3A"/><text x="160" y="210" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="12" fill="#fff">' +
                 (day >= 4 ? 'All the way through!' : 'The lamp-post is shining!') + '</text>';
  return s + '</svg>';
}
WORDGAME.wardrobe = function (cfg) {
  var items = cfg.items || [], bins = cfg.bins || []; if (!items.length || bins.length < 2) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0 };
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'wardrobe', kind: 'wardrobe', title: cfg.title || 'Through the Wardrobe', sub: cfg.sub || '' }, '🧥');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid"><div class="g3-wardrobe"></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var wd = body.querySelector('.g3-wardrobe'), play = body.querySelector('.g3-tw-play');
  function have() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    wd.innerHTML = wardrobeSVG(have(), day, PER, st.i);
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0 }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i];
    var h = stepHead(st.i + 1, PER, cfg.stepTitle || 'Which vowel says uh?') +
      '<div class="g3-mk-basket g3-wd-tag"><span class="g3-mk-ic" aria-hidden="true">🧥</span><span>' + it.t + '</span></div><div class="g3-stalls g3-vowels">';
    bins.forEach(function (b) {
      h += '<button type="button" class="g3-stall' + (tried && tried.indexOf(b.id) >= 0 ? ' tried' : '') + '" data-b="' + esc(b.id) + '">' +
           '<span class="g3-vowel-ic" aria-hidden="true">' + esc(b.ic || b.id) + '</span><span>' + esc(b.label) + '</span></button>';
    });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-stall').forEach(function (b) {
      b.onclick = function () {
        var id = b.getAttribute('data-b');
        if (id === it.bin) {
          st.i++; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) { paint(); return; }
          paint('✓ ' + esc(it.why || 'Right! The coat slides aside.'), true);
          var sv = wd.querySelector('svg'); if (sv) { sv.classList.remove('g3-clink'); void sv.getBoundingClientRect(); sv.classList.add('g3-clink'); }
        } else {
          st.misses++; Sparkle.set(KEY, st); wgSfx('bonk');
          paint(esc((it.miss || {})[id] || 'Not that vowel. Say the word again, then try another.'), false, (tried || []).concat([id]));
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};

/* ── The Turkish Delight Box: one round a day (week 26, LWW Ch. 4-6) ──
   DATA.wordgame = { type:'delight', title, sub, look, todo, stepTitle, win, winWeek,
     bins:[ {id, label, ic} ] (2-4), items:[ {t, bin, why, miss:{binId:'…'}} ] }
   The Queen's round box, tied with green silk ribbon, sits open on the snow.
   Read what is on the sweet (in the play area, never on the picture), tap
   the right answer. Each right answer puts one sweet in its place; day d
   starts with days 1…d-1's sweets, so the week fills one box (4 rows of
   8). Practice only; never fills a graded box. */
function delightSVG(have, day, per) {
  var total = per * 4, W = 320, H = 210;
  var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="max-width:360px" role="img" aria-label="' +
    Math.min(have, total) + ' of ' + total + ' sweets are in the box">' +
    '<rect width="' + W + '" height="' + H + '" rx="12" fill="#E8EEF7"/>' +
    /* snow the box sits on */
    '<path d="M0 168 Q160 150 320 168 V210 H0 Z" fill="#FFFFFF"/>' +
    /* lid leaning behind, with its green silk ribbon */
    '<path d="M44 22 H276 L268 58 H52 Z" fill="#B23A48" stroke="#6E1F2A" stroke-width="2"/>' +
    '<path d="M154 22 h12 l-2 36 h-8 Z" fill="#2F7A4A"/>' +
    '<path d="M160 30 q-26 -22 -30 2 q6 8 30 -2 q26 -22 30 2 q-6 8 -30 -2" fill="#3C9A5D" stroke="#1E5C35" stroke-width="1.2"/>' +
    /* the open box: wooden-red sides, cream paper inside, standing on the snow */
    '<path d="M30 70 H290 L282 170 H38 Z" fill="#8E2A36" stroke="#5A1520" stroke-width="2"/>' +
    '<rect x="44" y="78" width="232" height="84" rx="4" fill="#F6EBDD"/>';
  var cw = 232 / 8, ch = 84 / 4;
  for (var k = 0; k < total; k++) {
    var row = Math.floor(k / 8), col = k % 8;
    var x = 44 + col * cw + 3, y = 78 + row * ch + 3, w2 = cw - 6, h2 = ch - 6;
    var today = k >= (day - 1) * per && k < day * per;
    if (k < have) {
      var c = ['#F4B6C2', '#FBE3B0', '#F7F2EA', '#C9E7C5'][k % 4];
      s += '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w2.toFixed(1) + '" height="' + h2.toFixed(1) + '" rx="3" fill="' + c + '" stroke="#C8A9A0" stroke-width=".8"/>' +
           '<circle cx="' + (x + w2 * .3).toFixed(1) + '" cy="' + (y + h2 * .35).toFixed(1) + '" r="1.3" fill="#fff"/><circle cx="' + (x + w2 * .7).toFixed(1) + '" cy="' + (y + h2 * .6).toFixed(1) + '" r="1.1" fill="#fff"/>';
    } else if (today) {
      s += '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w2.toFixed(1) + '" height="' + h2.toFixed(1) + '" rx="3" fill="none" stroke="#B9A08F" stroke-width=".9" stroke-dasharray="2 2"/>';
    }
  }
  if (have >= total) s += '<rect x="92" y="180" width="136" height="22" rx="11" fill="#2F7A4A"/><text x="160" y="195.5" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="13" fill="#fff">The box is full!</text>';
  return s + '</svg>';
}
WORDGAME.delight = function (cfg) {
  var items = cfg.items || [], bins = cfg.bins || []; if (!items.length || bins.length < 2) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0 };
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'delight', kind: 'delight', title: cfg.title || 'The Turkish Delight Box', sub: cfg.sub || '' }, '🍬');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid"><div class="g3-delight"></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var bx = body.querySelector('.g3-delight'), play = body.querySelector('.g3-tw-play');
  function have() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    bx.innerHTML = delightSVG(have(), day, PER);
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0 }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i];
    var h = stepHead(st.i + 1, PER, cfg.stepTitle || 'Which one is right?') +
      '<div class="g3-mk-basket"><span class="g3-mk-ic" aria-hidden="true">🍬</span><span>' + it.t + '</span></div><div class="g3-stalls">';
    bins.forEach(function (b) {
      h += '<button type="button" class="g3-stall' + (tried && tried.indexOf(b.id) >= 0 ? ' tried' : '') + '" data-b="' + esc(b.id) + '">' +
           '<span class="g3-sack-ic" aria-hidden="true">' + esc(b.ic || '🍬') + '</span><span>' + esc(b.label) + '</span></button>';
    });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-stall').forEach(function (b) {
      b.onclick = function () {
        var id = b.getAttribute('data-b');
        if (id === it.bin) {
          st.i++; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) { paint(); return; }
          paint('✓ ' + esc(it.why || 'Right! A sweet goes in the box.'), true);
          var sv = bx.querySelector('svg'); if (sv) { sv.classList.remove('g3-clink'); void sv.getBoundingClientRect(); sv.classList.add('g3-clink'); }
        } else {
          st.misses++; Sparkle.set(KEY, st); wgSfx('bonk');
          paint(esc((it.miss || {})[id] || 'Not that one. Read it again, then try another.'), false, (tried || []).concat([id]));
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};

/* ── Mr. Beaver's Ice Hole: one round a day (week 27, LWW Ch. 7-9) ──
   DATA.wordgame = { type:'icehole', title, sub, look, todo, stepTitle, win, winWeek,
     bins:[ {id, label, ic} ] (2-4), items:[ {t, bin, why, miss:{binId:'…'}} ] }
   A frozen pool with Mr. Beaver's fishing hole and his pail. Read the word
   on the fish (in the play area, never on the picture), tap the right
   answer. Each right answer lays one trout on the ice beside the hole;
   day d starts with days 1…d-1's fish, so the week lands one catch
   (4 rows of 8). Practice only; never fills a graded box. */
function iceholeSVG(have, day, per) {
  var total = per * 4, W = 320, H = 210;
  var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="max-width:360px" role="img" aria-label="' +
    Math.min(have, total) + ' of ' + total + ' fish are on the ice">' +
    '<rect width="' + W + '" height="' + H + '" rx="12" fill="#DCE6F2"/>' +
    /* far bank of snow and dark pines behind the pool */
    '<path d="M0 44 Q80 30 160 40 T320 38 V62 H0 Z" fill="#FFFFFF"/>' +
    '<path d="M18 46 l9 -24 l9 24 Z M46 44 l7 -18 l7 18 Z M262 42 l9 -26 l9 26 Z M290 44 l7 -18 l7 18 Z" fill="#2E4A3A"/>' +
    /* the frozen pool: one flat sheet of dark green ice */
    '<path d="M0 62 H320 V210 H0 Z" fill="#B9CFC9"/>' +
    '<path d="M0 62 H320 V74 Q160 68 0 74 Z" fill="#A7C0B9"/>' +
    '<path d="M30 150 l40 -6 M190 96 l50 -5 M120 182 l60 -7" stroke="#D7E6E1" stroke-width="2" stroke-linecap="round"/>' +
    /* the hole Mr. Beaver keeps open with his hatchet, with a rim of chipped ice */
    '<ellipse cx="74" cy="112" rx="40" ry="14" fill="#E9F1EE"/>' +
    '<ellipse cx="74" cy="112" rx="33" ry="10" fill="#1F3B4D"/>' +
    '<ellipse cx="68" cy="110" rx="16" ry="3" fill="none" stroke="#3E6378" stroke-width="1.4"/>' +
    /* a wooden pail standing on the ice */
    '<path d="M28 150 h30 l-4 30 h-22 Z" fill="#9A6A3C" stroke="#5E3F21" stroke-width="1.6"/>' +
    '<path d="M29 158 h28 M30 170 h26" stroke="#5E3F21" stroke-width="1.4"/>' +
    '<path d="M30 151 q13 -16 26 0" fill="none" stroke="#444" stroke-width="1.6"/>';
  /* the catch, laid in rows on the ice to the right of the hole */
  var x0 = 128, y0 = 104, cw = 23, ch = 24;
  for (var k = 0; k < total; k++) {
    var row = Math.floor(k / 8), col = k % 8;
    var x = x0 + col * cw, y = y0 + row * ch;
    var today = k >= (day - 1) * per && k < day * per;
    if (k < have) {
      s += '<ellipse cx="' + (x + 9) + '" cy="' + (y + 14) + '" rx="2" ry="1.2" fill="#9AB4AD" opacity=".7"/>' +
           '<path d="M' + x + ' ' + (y + 11) + ' q9 -7 17 0 q-8 7 -17 0 Z" fill="#8A9A63" stroke="#4E5A33" stroke-width=".8"/>' +
           '<path d="M' + (x + 17) + ' ' + (y + 11) + ' l5 -4 v8 Z" fill="#7A8A55" stroke="#4E5A33" stroke-width=".8"/>' +
           '<path d="M' + (x + 3) + ' ' + (y + 11.5) + ' h11" stroke="#D98C7A" stroke-width="1.2"/>' +
           '<circle cx="' + (x + 3) + '" cy="' + (y + 10) + '" r=".9" fill="#222"/>';
    } else if (today) {
      s += '<path d="M' + x + ' ' + (y + 11) + ' q9 -7 17 0 q-8 7 -17 0 Z M' + (x + 17) + ' ' + (y + 11) + ' l5 -4 v8 Z" fill="none" stroke="#7E9A92" stroke-width=".9" stroke-dasharray="2 2"/>';
    }
  }
  if (have >= total) s += '<rect x="96" y="8" width="128" height="20" rx="10" fill="#2F5A7A"/><text x="160" y="22" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="12" fill="#fff">A fine catch of fish!</text>';
  return s + '</svg>';
}
WORDGAME.icehole = function (cfg) {
  var items = cfg.items || [], bins = cfg.bins || []; if (!items.length || bins.length < 2) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0 };
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'icehole', kind: 'icehole', title: cfg.title || 'Mr. Beaver’s Ice Hole', sub: cfg.sub || '' }, '🐟');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid"><div class="g3-icehole"></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var bx = body.querySelector('.g3-icehole'), play = body.querySelector('.g3-tw-play');
  function have() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    bx.innerHTML = iceholeSVG(have(), day, PER);
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0 }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i];
    var h = stepHead(st.i + 1, PER, cfg.stepTitle || 'Which one is right?') +
      '<div class="g3-mk-basket"><span class="g3-mk-ic" aria-hidden="true">🐟</span><span>' + it.t + '</span></div><div class="g3-stalls">';
    bins.forEach(function (b) {
      h += '<button type="button" class="g3-stall' + (tried && tried.indexOf(b.id) >= 0 ? ' tried' : '') + '" data-b="' + esc(b.id) + '">' +
           '<span class="g3-sack-ic" aria-hidden="true">' + esc(b.ic || '🪣') + '</span><span>' + esc(b.label) + '</span></button>';
    });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-stall').forEach(function (b) {
      b.onclick = function () {
        var id = b.getAttribute('data-b');
        if (id === it.bin) {
          st.i++; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) { paint(); return; }
          paint('✓ ' + esc(it.why || 'Right! The fish lands on the ice.'), true);
          var sv = bx.querySelector('svg'); if (sv) { sv.classList.remove('g3-clink'); void sv.getBoundingClientRect(); sv.classList.add('g3-clink'); }
        } else {
          st.misses++; Sparkle.set(KEY, st); wgSfx('bonk');
          paint(esc((it.miss || {})[id] || 'Not that one. Read it again, then try another.'), false, (tried || []).concat([id]));
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};

/* ── Raise the 7 Pillars: one round a day (week 32, year-end) ──
   DATA.wordgame = { type:'pillars', title, sub, todo, stepTitle, win, winWeek, names:[7 pillar names],
     bins:[ {id, label, ic} ], items:[ {t, bin, why, miss:{binId:'…'}, bins:[…] optional} ] }
   A temple with seven pillars. Each right answer raises the pillars a little more; Day d starts
   where days 1…d-1 left them, and on Day 4 the last pillar stands and the roof goes on.
   The pillar names show under the picture (never on it) once the temple is finished. */
function pillarsSVG(have, day, per) {
  var total = per * 4, W = 320, H = 210, f = Math.min(have, total) / total, done = have >= total;
  var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="max-width:360px" role="img" aria-label="' +
    (done ? 'All seven pillars stand and the roof is on' : 'The temple is ' + Math.round(f * 100) + ' percent built') + '">' +
    '<defs><linearGradient id="g3pSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + (done ? '#FFE9B0' : '#CFE3F5') + '"/><stop offset="1" stop-color="#F7F1E3"/></linearGradient></defs>' +
    '<rect width="' + W + '" height="' + H + '" rx="12" fill="url(#g3pSky)"/>' +
    '<path d="M0 176 Q80 160 160 170 T320 166 V' + H + ' H0 Z" fill="#9DBF7A"/>' +
    '<rect x="34" y="172" width="252" height="10" fill="#D9D2C2" stroke="#9A917F" stroke-width="1"/>' +
    '<rect x="42" y="164" width="236" height="9" fill="#E6E0D2" stroke="#9A917F" stroke-width="1"/>' +
    '<rect x="50" y="157" width="220" height="8" fill="#EFEADF" stroke="#9A917F" stroke-width="1"/>';
  var top = 66, base = 157, full = base - top, gap = 220 / 7;
  for (var k = 0; k < 7; k++) {
    var x = 50 + gap * k + gap / 2, part = Math.max(0, Math.min(1, f * 7 - k)), h = full * part;
    s += '<rect x="' + (x - 9).toFixed(1) + '" y="' + (base - 3) + '" width="18" height="3" fill="#CFC7B4"/>';
    if (h > 0) {
      s += '<rect x="' + (x - 7).toFixed(1) + '" y="' + (base - h).toFixed(1) + '" width="14" height="' + h.toFixed(1) + '" fill="#F4F0E6" stroke="#9A917F" stroke-width="1"/>';
      if (h > 6) s += '<line x1="' + (x - 2).toFixed(1) + '" y1="' + (base - h + 3).toFixed(1) + '" x2="' + (x - 2).toFixed(1) + '" y2="' + (base - 2) + '" stroke="#DDD5C3" stroke-width="1"/>' +
        '<line x1="' + (x + 3).toFixed(1) + '" y1="' + (base - h + 3).toFixed(1) + '" x2="' + (x + 3).toFixed(1) + '" y2="' + (base - 2) + '" stroke="#DDD5C3" stroke-width="1"/>';
      if (part >= 1) s += '<rect x="' + (x - 9).toFixed(1) + '" y="' + (top - 4) + '" width="18" height="5" fill="#E6E0D2" stroke="#9A917F" stroke-width="1"/>';
    }
  }
  if (!done) {
    var a = 50 + 220 * (day - 1) / 4, b = 50 + 220 * day / 4;
    s += '<line x1="' + a.toFixed(1) + '" y1="161" x2="' + b.toFixed(1) + '" y2="161" stroke="#D4AF37" stroke-width="2" stroke-dasharray="3 3"/>';
  } else {
    s += '<rect x="44" y="52" width="232" height="11" fill="#EFEADF" stroke="#9A917F" stroke-width="1"/>' +
      '<polygon points="40,52 160,18 280,52" fill="#F4F0E6" stroke="#9A917F" stroke-width="1.2"/>' +
      '<polygon points="70,48 160,25 250,48" fill="none" stroke="#D4AF37" stroke-width="1.5"/>' +
      '<circle cx="160" cy="38" r="6" fill="#D4AF37"/>';
    for (var g = 0; g < 7; g++) s += '<circle cx="' + (50 + gap * g + gap / 2).toFixed(1) + '" cy="192" r="4" fill="#D4AF37"/>';
  }
  return s + '</svg>';
}
WORDGAME.pillars = function (cfg) {
  var items = cfg.items || [], bins = cfg.bins || []; if (!items.length) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0 };
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'pillars', kind: 'pillars', title: cfg.title || 'Raise the 7 Pillars', sub: cfg.sub || '' }, '🏛️');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid"><div class="g3-pillgame"><div class="g3-pill-pic"></div><div class="g3-pill-names" hidden></div></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var bx = body.querySelector('.g3-pill-pic'), nm = body.querySelector('.g3-pill-names'), play = body.querySelector('.g3-tw-play');
  function have() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    bx.innerHTML = pillarsSVG(have(), day, PER);
    var fin = have() >= PER * 4;
    nm.hidden = !fin;
    if (fin) nm.innerHTML = (cfg.names || []).map(function (n) { return '<span>' + esc(n) + '</span>'; }).join('');
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">👆 Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0 }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i];
    var h = stepHead(st.i + 1, PER, cfg.stepTitle || 'Which one is right?') +
      '<div class="g3-mk-basket"><span class="g3-mk-ic" aria-hidden="true">🏛️</span><span>' + it.t + '</span></div><div class="g3-stalls">';
    (it.bins || bins).forEach(function (b) {
      h += '<button type="button" class="g3-stall' + (tried && tried.indexOf(b.id) >= 0 ? ' tried' : '') + '" data-b="' + esc(b.id) + '">' +
           '<span class="g3-sack-ic" aria-hidden="true">' + esc(b.ic || '👆') + '</span><span>' + esc(b.label) + '</span></button>';
    });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-stall').forEach(function (b) {
      b.onclick = function () {
        var id = b.getAttribute('data-b');
        if (id === it.bin) {
          st.i++; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) { paint(); return; }
          paint('✓ ' + esc(it.why || 'Right! The pillars rise.'), true);
          var sv = bx.querySelector('svg'); if (sv) { sv.classList.remove('g3-clink'); void sv.getBoundingClientRect(); sv.classList.add('g3-clink'); }
        } else {
          st.misses++; Sparkle.set(KEY, st); wgSfx('bonk');
          paint(esc((it.miss || {})[id] || 'Not that one. Read it again, then try another.'), false, (tried || []).concat([id]));
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};

/* ── Year-end cards (week 32). Taps go into My Work through one gatherAnswers wrapper per card. */
function g3OwlImage(x, y, h) {
  var u = window.__g3OwlData || artURL(ART.companions[resolveCompanion('opti')]);
  return u ? '<image href="' + u + '" x="' + x + '" y="' + y + '" height="' + h + '" width="' + Math.round(h * 0.8) + '" preserveAspectRatio="xMidYMid meet"/>' : '';
}
function g3OwlPreload() {
  if (window.__g3OwlData) return;
  try {
    var ou = artURL(ART.companions[resolveCompanion('opti')]); if (!ou) return;
    if (ou.indexOf('data:') === 0) { window.__g3OwlData = ou; return; }
    fetch(ou).then(function (r) { return r.blob(); }).then(function (bl) {
      var fr = new FileReader(); fr.onload = function () { window.__g3OwlData = fr.result; }; fr.readAsDataURL(bl);
    }).catch(function () {});
  } catch (e) {}
}
function g3AddToWork(label, fn) {
  var _orig = window.gatherAnswers;
  if (typeof _orig !== 'function') return;
  window.gatherAnswers = function () {
    var r = _orig.apply(this, arguments), out = document.getElementById('gatheredOutput');
    if (out) { var t = fn(); if (t) out.value += '\n' + label + '\n────────────────\n' + t; }
    return r;
  };
}
/* card kind 'awards': Bookshelf Awards. c.ribbons = [{id, name, ic, q, opts:[{who, book, moment}]}].
   One ribbon at a time: tap the character who wins it; the real book moment shows. Any pick is fine. */
function cardAwards(c, body) {
  var R = c.ribbons || []; if (!R.length) return;
  var KEY = 'oao.g3ela.awards', st = Sparkle.get(KEY, null) || { i: 0, picks: {} };
  if (st.i > R.length) st.i = R.length;
  body.insertAdjacentHTML('beforeend', lookCard(null, c.todo) + '<div class="g3-aw"></div>');
  var box = body.querySelector('.g3-aw');
  function save() { Sparkle.set(KEY, st); if (window.gatherAnswers) try { window.gatherAnswers(); } catch (e) {} }
  function shelf() {
    return '<div class="g3-aw-shelf">' + R.map(function (r) {
      var p = st.picks[r.id];
      return '<div class="g3-aw-won"><span class="g3-aw-rib" aria-hidden="true">' + esc(r.ic || '🏅') + '</span><b>' + esc(r.name) + '</b><span>' +
        (p ? esc(p.who) + ' <i>(' + esc(p.book) + ')</i>' : '…') + '</span></div>';
    }).join('') + '</div>';
  }
  function paint(shown) {
    if (st.i >= R.length) {
      box.innerHTML = '<div class="g3-finish">✓ ' + esc(c.win || 'Every ribbon has a winner!') + '</div>' + shelf() +
        '<button type="button" class="spk-mini-btn g3-again">👆 Give the ribbons again</button>';
      box.querySelector('.g3-again').onclick = function () { st = { i: 0, picks: {} }; save(); paint(); };
      return;
    }
    var r = R[st.i], h = stepHead(st.i + 1, R.length, 'Give the ' + r.name + ' ribbon') +
      '<div class="g3-aw-now"><span class="g3-aw-rib big" aria-hidden="true">' + esc(r.ic || '🏅') + '</span><span>' + esc(r.q || ('Who gets the ' + r.name + ' ribbon?')) + '</span></div><div class="g3-stalls">';
    r.opts.forEach(function (o, j) {
      h += '<button type="button" class="g3-stall' + (shown === j ? ' sel' : '') + '" data-j="' + j + '"><span class="g3-sack-ic" aria-hidden="true">👆</span><span>' +
        esc(o.who) + ' <i>(' + esc(o.book) + ')</i></span></button>';
    });
    h += '</div>';
    if (shown !== undefined) {
      var o = r.opts[shown];
      h += '<div class="g3-fb ok">🏅 ' + esc(o.who) + ' wins! ' + o.moment + '</div>' +
        '<button type="button" class="spk-btn g3-aw-next">👆 ' + (st.i + 1 < R.length ? 'Next ribbon' : 'See all the winners') + '</button>';
    }
    box.innerHTML = h;
    box.querySelectorAll('.g3-stall').forEach(function (b) {
      b.onclick = function () { var j = +b.getAttribute('data-j'); st.picks[r.id] = { who: r.opts[j].who, book: r.opts[j].book }; save(); wgSfx('chime'); paint(j); };
    });
    var nx = box.querySelector('.g3-aw-next');
    if (nx) nx.onclick = function () { st.i++; save(); paint(); };
  }
  paint();
  g3AddToWork('🏅 BOOKSHELF AWARDS', function () {
    return R.map(function (r) { var p = st.picks[r.id]; return p ? r.name + ': ' + p.who + ' (' + p.book + ')' : ''; }).filter(Boolean).join('\n');
  });
}
/* card kind 'lookback': the Reading Road, looked back on. c.stops = [{book, ic, color, learned}].
   Tap each stop: Opti walks there and one thing you learned shows. Then tap your favorite book. */
function cardLookback(c, body) {
  var S = c.stops || []; if (S.length < 2) return;
  var KEY = 'oao.g3ela.lookback', st = Sparkle.get(KEY, null) || { seen: [], at: -1, fav: null };
  body.insertAdjacentHTML('beforeend', lookCard(null, c.todo) + '<div class="g3-lb"><div class="g3-lb-road"></div><div class="g3-lb-play" aria-live="polite"></div></div>');
  var road = body.querySelector('.g3-lb-road'), play = body.querySelector('.g3-lb-play');
  var W = 320, H = 120, X = S.map(function (s, i) { return 34 + i * (W - 68) / (S.length - 1); }), Y = S.map(function (s, i) { return i % 2 ? 46 : 80; });
  function save() { Sparkle.set(KEY, st); if (window.gatherAnswers) try { window.gatherAnswers(); } catch (e) {} }
  function svg() {
    var p = 'M' + X[0] + ' ' + Y[0]; for (var i = 1; i < S.length; i++) p += ' Q' + ((X[i - 1] + X[i]) / 2) + ' ' + ((Y[i - 1] + Y[i]) / 2 + (i % 2 ? -14 : 14)) + ' ' + X[i] + ' ' + Y[i];
    var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="max-width:420px" role="img" aria-label="The Reading Road with ' + S.length + ' book stops">' +
      '<rect width="' + W + '" height="' + H + '" rx="12" fill="#F3EEDD"/>' +
      '<path d="' + p + '" fill="none" stroke="#C9B48A" stroke-width="12" stroke-linecap="round"/>' +
      '<path d="' + p + '" fill="none" stroke="#FFF8E6" stroke-width="2" stroke-dasharray="5 6"/>';
    S.forEach(function (o, i) {
      var seen = st.seen.indexOf(i) >= 0;
      s += '<circle cx="' + X[i] + '" cy="' + Y[i] + '" r="15" fill="' + (seen ? '#FFF6D8' : '#FFFFFF') + '" stroke="' + (o.color || '#1B7A4E') + '" stroke-width="' + (seen ? 4 : 2) + '"/>' +
        '<text x="' + X[i] + '" y="' + (Y[i] + 5) + '" text-anchor="middle" font-size="15">' + esc(o.ic || '📖') + '</text>';
      if (st.fav === i) s += '<text x="' + X[i] + '" y="' + (Y[i] - 20) + '" text-anchor="middle" font-size="14">⭐</text>';
    });
    if (st.at >= 0) s += g3OwlImage(X[st.at] + 8, Y[st.at] - 34, 32);
    return s + '</svg>';
  }
  function paint() {
    road.innerHTML = svg();
    var allSeen = st.seen.length >= S.length;
    var h = stepHead(allSeen ? 2 : 1, 2, allSeen ? 'Tap your favorite book' : 'Tap each stop on the road') + '<div class="g3-stalls g3-lb-btns">';
    S.forEach(function (o, i) {
      h += '<button type="button" class="g3-stall' + (st.seen.indexOf(i) >= 0 ? ' seen' : '') + (st.fav === i ? ' sel' : '') + '" data-i="' + i + '"><span class="g3-sack-ic" aria-hidden="true">' +
        (allSeen ? '⭐' : '👆') + '</span><span>' + esc(o.book) + '</span></button>';
    });
    h += '</div>';
    if (st.fav !== null) h += '<div class="g3-finish">⭐ ' + esc(S[st.fav].book) + ' is your favorite. ' + esc(c.win || 'What a year of reading!') + '</div>';
    else if (st.at >= 0) h += '<div class="g3-fb ok">' + esc(S[st.at].book) + ': ' + S[st.at].learned + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-stall').forEach(function (b) {
      b.onclick = function () {
        var i = +b.getAttribute('data-i');
        if (st.seen.length >= S.length) { st.fav = i; st.at = i; wgSfx('win'); }
        else { if (st.seen.indexOf(i) < 0) st.seen.push(i); st.at = i; wgSfx('chime'); }
        save(); paint();
      };
    });
  }
  paint();
  g3AddToWork('🗺️ MY READING ROAD', function () { return st.fav !== null ? 'My favorite book this year: ' + S[st.fav].book : ''; });
}
/* card kind 'cert': a year-end certificate. Name from the profile (or typed), one pillar tapped,
   saved as a picture. c.pillars = [names], c.head, c.line. */
function certSVG(name, pillar, c, w) {
  var e2 = function (t) { return String(t || '').replace(/&/g, '&amp;').replace(/</g, '&lt;'); };
  return '<svg viewBox="0 0 400 280" width="' + w + '" role="img" aria-label="Certificate">' +
    '<rect x="4" y="4" width="392" height="272" rx="14" fill="#FFFBEE" stroke="#0E1C42" stroke-width="4"/>' +
    '<rect x="14" y="14" width="372" height="252" rx="10" fill="none" stroke="#D4AF37" stroke-width="2" stroke-dasharray="6 4"/>' +
    '<text x="200" y="50" text-anchor="middle" font-family="Georgia,serif" font-size="22" font-weight="700" fill="#0E1C42">' + e2(c.head || 'Story Map Explorer') + '</text>' +
    '<text x="200" y="74" text-anchor="middle" font-family="Nunito,sans-serif" font-size="12" fill="#3A4A6B">This certificate is for</text>' +
    '<text x="200" y="108" text-anchor="middle" font-family="Georgia,serif" font-size="26" font-style="italic" fill="#1B7A4E">' + e2(name || 'A 3rd Grade Reader') + '</text>' +
    '<line x1="90" y1="116" x2="310" y2="116" stroke="#C9B48A" stroke-width="1"/>' +
    '<text x="200" y="140" text-anchor="middle" font-family="Nunito,sans-serif" font-size="12" fill="#3A4A6B">' + e2(c.line || 'who walked the whole Reading Road this year.') + '</text>' +
    '<text x="200" y="172" text-anchor="middle" font-family="Nunito,sans-serif" font-size="12" fill="#3A4A6B">The pillar I am taking to 4th grade:</text>' +
    '<text x="200" y="198" text-anchor="middle" font-family="Georgia,serif" font-size="20" font-weight="700" fill="#C7922C">' + e2(pillar || '…') + '</text>' +
    '<text x="300" y="248" text-anchor="middle" font-family="Georgia,serif" font-size="14" font-style="italic" fill="#0E1C42">Opti</text>' +
    '<line x1="250" y1="234" x2="350" y2="234" stroke="#C9B48A" stroke-width="1"/>' +
    g3OwlImage(34, 194, 66) + '</svg>';
}
function cardCert(c, body) {
  var P = c.pillars || []; if (!P.length) return;
  var KEY = 'oao.g3ela.cert', st = Sparkle.get(KEY, null) || { name: '', pillar: '' };
  var pr = profile(); if (!st.name && pr && pr.name) st.name = pr.name;
  g3OwlPreload();
  body.insertAdjacentHTML('beforeend', lookCard(null, c.todo) + '<div class="g3-cert"></div>');
  var box = body.querySelector('.g3-cert');
  function save() { Sparkle.set(KEY, st); }
  function paint() {
    box.innerHTML = stepHead(st.pillar ? 2 : 1, 2, st.pillar ? 'Check your name, then save your certificate' : 'Tap the pillar you will take to 4th grade') +
      '<div class="g3-stalls g3-cert-p">' + P.map(function (p) {
        return '<button type="button" class="g3-stall' + (st.pillar === p ? ' sel' : '') + '" data-p="' + esc(p) + '"><span class="g3-sack-ic" aria-hidden="true">👆</span><span>' + esc(p) + '</span></button>';
      }).join('') + '</div>' +
      (st.pillar ? '<label class="g3-tl">Your first name: <input class="g3-motto g3-cert-name" maxlength="16" value="' + esc(st.name) + '"></label><div class="g3-warn" hidden></div>' +
        '<div class="g3-cert-live">' + certSVG(st.name, st.pillar, c, '100%') + '</div>' +
        '<button type="button" class="spk-btn g3-dl">👆 Save my certificate as a picture</button>' : '');
    box.querySelectorAll('.g3-cert-p .g3-stall').forEach(function (b) { b.onclick = function () { st.pillar = b.getAttribute('data-p'); save(); wgSfx('win'); paint(); }; });
    var ni = box.querySelector('.g3-cert-name'), warn = box.querySelector('.g3-warn');
    if (ni) ni.oninput = function () {
      var v = ni.value.replace(/[^A-Za-z \-']/g, '');
      if (v && nameProblem(v) === 'block') { warn.hidden = false; warn.textContent = 'Please type your real first name.'; return; }
      warn.hidden = true; st.name = v; save(); box.querySelector('.g3-cert-live').innerHTML = certSVG(st.name, st.pillar, c, '100%');
    };
    var dl = box.querySelector('.g3-dl');
    if (dl) dl.onclick = function () {
      var svg = certSVG(st.name, st.pillar, c, 800).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ');
      var img = new Image();
      img.onload = function () {
        var cv = document.createElement('canvas'); cv.width = 800; cv.height = 560;
        var cx = cv.getContext('2d'); cx.fillStyle = '#FFFBEE'; cx.fillRect(0, 0, 800, 560); cx.drawImage(img, 0, 0, 800, 560);
        var a = document.createElement('a'); a.download = 'my-3rd-grade-certificate.png'; a.href = cv.toDataURL('image/png');
        document.body.appendChild(a); a.click(); a.remove();
      };
      img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
    };
  }
  paint();
}

/* ── Row to the Wreck: one round a day (week 31, Paired Texts: The Courage to Act) ──
   DATA.wordgame = { type:'row', title, sub, look, todo, stepTitle, win, winWeek,
     bins:[ {id, label, ic} ] (2-4), items:[ {t, bin, why, miss:{binId:'…'}, bins:[…] optional per-item choices} ] }
   Grace Darling's real rescue (Sept. 7, 1838): she and her father row the lighthouse
   boat out to the wrecked ship. Read the word on the boat (in the play area, never on
   the picture), tap the right answer. Each right answer is one pull on the oars: the
   boat moves across the storm toward the wreck. Day d starts where days 1…d-1 left
   the boat; the storm calms as the boat gets closer, and on Day 4 it reaches the wreck
   (nine people saved). Practice only. */
function rowSVG(have, day, per) {
  var total = per * 4, W = 320, H = 200, f = Math.min(have, total) / total;
  var sky = f < 0.34 ? '#3D4A63' : f < 0.67 ? '#6F86A6' : '#A9C6E3', sea = f < 0.34 ? '#26425E' : f < 0.67 ? '#2F5E86' : '#3D78A8';
  var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="max-width:360px" role="img" aria-label="The rowing boat is ' +
    Math.round(f * 100) + ' percent of the way to the wreck">' +
    '<rect width="' + W + '" height="' + H + '" rx="12" fill="' + sky + '"/>';
  if (f < 0.67) for (var r = 0; r < 14; r++) s += '<line x1="' + (r * 23 + 6) + '" y1="' + (8 + (r % 3) * 9) + '" x2="' + (r * 23 + 1) + '" y2="' + (22 + (r % 3) * 9) + '" stroke="#C9D4E2" stroke-width="1" opacity="' + (f < 0.34 ? 0.7 : 0.35) + '"/>';
  else s += '<circle cx="270" cy="34" r="14" fill="#FFE7A3"/>';
  /* the sea */
  s += '<rect x="0" y="112" width="' + W + '" height="' + (H - 112) + '" fill="' + sea + '"/>';
  var amp = f < 0.34 ? 7 : f < 0.67 ? 4 : 2;
  for (var w = 0; w < 4; w++) {
    var y = 122 + w * 18, p = 'M0 ' + y;
    for (var x = 0; x <= W; x += 20) p += ' Q' + (x + 10) + ' ' + (y - amp) + ' ' + (x + 20) + ' ' + y;
    s += '<path d="' + p + '" fill="none" stroke="#E6F0F8" stroke-width="1.4" opacity=".55"/>';
  }
  /* the lighthouse on its rock (left) */
  s += '<path d="M6 124 Q26 104 52 112 L58 124 Z" fill="#5A5148"/>' +
    '<polygon points="22,112 38,112 35,58 25,58" fill="#F2EEE6" stroke="#8A8378" stroke-width="1"/>' +
    '<rect x="25" y="74" width="10" height="5" fill="#B5473A"/><rect x="25" y="92" width="10" height="5" fill="#B5473A"/>' +
    '<rect x="24" y="48" width="12" height="10" fill="#FFD86B" stroke="#3B3B3B" stroke-width="1"/><polygon points="22,48 38,48 30,40" fill="#3B3B3B"/>';
  if (f < 0.67) s += '<polygon points="36,51 120,40 120,62" fill="#FFE9A0" opacity=".28"/>';
  /* the wreck on its rock (right): half a ship, people waiting until the boat arrives */
  s += '<path d="M252 126 Q276 104 316 116 L318 126 Z" fill="#4A4239"/>' +
    '<polygon points="262,112 300,104 306,118 266,122" fill="#5C3B22" stroke="#3A2414" stroke-width="1"/>' +
    '<line x1="284" y1="108" x2="280" y2="70" stroke="#3A2414" stroke-width="3"/><line x1="268" y1="82" x2="292" y2="80" stroke="#3A2414" stroke-width="2"/>';
  if (have < total) for (var m = 0; m < 5; m++) s += '<circle cx="' + (270 + m * 6) + '" cy="' + (104 - (m % 2) * 3) + '" r="2.4" fill="#F1D3B3" stroke="#3A2414" stroke-width=".6"/>';
  /* the boat: rows from x 62 (the lighthouse) to x 236 (beside the wreck) */
  var bx = 62 + f * 174, by = 128 + (have < total ? (have % 2 ? -2 : 2) : 0);
  s += '<g transform="translate(' + bx.toFixed(1) + ',' + by + ')">' +
    '<path d="M-16 0 L16 0 L11 8 L-11 8 Z" fill="#7A4A22" stroke="#3A2414" stroke-width="1"/>' +
    '<circle cx="-5" cy="-6" r="3.2" fill="#F1D3B3"/><rect x="-8" y="-3" width="6" height="4" rx="1" fill="#2B4C7E"/>' +
    '<circle cx="6" cy="-6" r="3.2" fill="#F1D3B3"/><path d="M3 -3 h6 v4 h-6 Z" fill="#7B2E3B"/>' +
    '<line x1="-6" y1="0" x2="-20" y2="9" stroke="#C9A36A" stroke-width="1.6"/><line x1="7" y1="0" x2="21" y2="9" stroke="#C9A36A" stroke-width="1.6"/>';
  if (have >= total) for (var q = 0; q < 5; q++) s += '<circle cx="' + (-12 + q * 6) + '" cy="-11" r="2.2" fill="#F1D3B3" stroke="#3A2414" stroke-width=".5"/>';
  s += '</g>';
  /* today's stretch of water, marked with a dotted line */
  var a = 62 + (day - 1) / 4 * 174, b = 62 + day / 4 * 174;
  if (have < total) s += '<line x1="' + a.toFixed(1) + '" y1="146" x2="' + b.toFixed(1) + '" y2="146" stroke="#D4AF37" stroke-width="1.6" stroke-dasharray="3 3"/>';
  if (have >= total) s += '<rect x="96" y="172" width="128" height="20" rx="10" fill="#2F8F4E"/><text x="160" y="186" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="12" fill="#fff">Nine people saved!</text>';
  return s + '</svg>';
}
WORDGAME.row = function (cfg) {
  var items = cfg.items || [], bins = cfg.bins || []; if (!items.length) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0 };
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'row', kind: 'row', title: cfg.title || 'Row to the Wreck', sub: cfg.sub || '' }, '🚣');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid"><div class="g3-rowgame"></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var bx = body.querySelector('.g3-rowgame'), play = body.querySelector('.g3-tw-play');
  function have() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    bx.innerHTML = rowSVG(have(), day, PER);
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0 }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i];
    var h = stepHead(st.i + 1, PER, cfg.stepTitle || 'Which one is right?') +
      '<div class="g3-mk-basket"><span class="g3-mk-ic" aria-hidden="true">🚣</span><span>' + it.t + '</span></div><div class="g3-stalls">';
    (it.bins || bins).forEach(function (b) {
      h += '<button type="button" class="g3-stall' + (tried && tried.indexOf(b.id) >= 0 ? ' tried' : '') + '" data-b="' + esc(b.id) + '">' +
           '<span class="g3-sack-ic" aria-hidden="true">' + esc(b.ic || '👆') + '</span><span>' + esc(b.label) + '</span></button>';
    });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-stall').forEach(function (b) {
      b.onclick = function () {
        var id = b.getAttribute('data-b');
        if (id === it.bin) {
          st.i++; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) { paint(); return; }
          paint('✓ ' + esc(it.why || 'Right! One more pull on the oars.'), true);
          var sv = bx.querySelector('svg'); if (sv) { sv.classList.remove('g3-clink'); void sv.getBoundingClientRect(); sv.classList.add('g3-clink'); }
        } else {
          st.misses++; Sparkle.set(KEY, st); wgSfx('bonk');
          paint(esc((it.miss || {})[id] || 'Not that one. Read it again, then try another.'), false, (tried || []).concat([id]));
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};

/* ── Statues Come Alive: one round a day (week 30, LWW Ch. 16-17; year-end review) ──
   DATA.wordgame = { type:'statues', title, sub, look, todo, stepTitle, win, winWeek,
     bins:[ {id, label, ic} ] (2-4), items:[ {t, bin, why, miss:{binId:'…'}, bins:[…] optional per-item choices} ] }
   The Witch's courtyard in Ch. 16, full of stone statues. Read the word on the
   statue (in the play area, never on the picture), tap the right answer. Each
   right answer is Aslan's breath on one statue: it turns from gray stone to
   full color. Day d starts with days 1…d-1's statues already alive, so by Day 4
   the courtyard "looked more like a zoo" (4 rows of 8). Practice only. */
var STATUE_COL = ['#A0522D', '#3F51B5', '#E0A21B', '#C0392B', '#2F8F4E', '#D2691E', '#8E44AD', '#1F8A9E'];
function statueFig(x, y, k, alive, today) {
  var c = alive ? STATUE_COL[k % 8] : '#B9BCC2', e = alive ? '#4A3A2A' : '#8E9299';
  var s = '<rect x="' + (x - 9) + '" y="' + (y + 9) + '" width="18" height="5" rx="1" fill="' + (alive ? '#C9B79C' : '#9EA2A8') + '"/>';
  var t = k % 3;
  if (t === 0) s += '<ellipse cx="' + x + '" cy="' + (y + 3) + '" rx="8" ry="6" fill="' + c + '" stroke="' + e + '" stroke-width=".8"/><circle cx="' + (x + 6) + '" cy="' + (y - 3) + '" r="4.5" fill="' + c + '" stroke="' + e + '" stroke-width=".8"/>';
  else if (t === 1) s += '<rect x="' + (x - 4) + '" y="' + (y - 2) + '" width="8" height="11" rx="3" fill="' + c + '" stroke="' + e + '" stroke-width=".8"/><circle cx="' + x + '" cy="' + (y - 6) + '" r="4" fill="' + (alive ? '#F1C7A0' : c) + '" stroke="' + e + '" stroke-width=".8"/>' + (alive ? '<path d="M' + (x - 4) + ' ' + (y - 8) + ' l4 -5 l4 5 Z" fill="#C0392B"/>' : '');
  else s += '<ellipse cx="' + x + '" cy="' + (y + 4) + '" rx="7" ry="5" fill="' + c + '" stroke="' + e + '" stroke-width=".8"/><ellipse cx="' + (x - 3) + '" cy="' + (y - 4) + '" rx="2" ry="6" fill="' + c + '" stroke="' + e + '" stroke-width=".8"/><ellipse cx="' + (x + 3) + '" cy="' + (y - 4) + '" rx="2" ry="6" fill="' + c + '" stroke="' + e + '" stroke-width=".8"/>';
  if (today && !alive) s += '<ellipse cx="' + x + '" cy="' + (y + 3) + '" rx="12" ry="12" fill="none" stroke="#D4AF37" stroke-width="1" stroke-dasharray="2 2"/>';
  return s;
}
function statuesSVG(have, day, per) {
  var total = per * 4, W = 320, H = 210, f = Math.min(have, total) / total;
  var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="max-width:360px" role="img" aria-label="' +
    Math.min(have, total) + ' of ' + total + ' statues have come alive">' +
    '<rect width="' + W + '" height="' + H + '" rx="12" fill="' + (f >= 0.5 ? '#BFE0F2' : '#D7DCE3') + '"/>' +
    /* the castle wall behind the courtyard, with an open gap once half the statues are alive */
    '<rect x="0" y="16" width="' + W + '" height="34" fill="#9AA0A8"/>';
  for (var b = 0; b < 16; b++) s += '<rect x="' + (b * 20 + 2) + '" y="8" width="12" height="10" fill="#9AA0A8"/>';
  if (f >= 0.5) s += '<rect x="138" y="16" width="44" height="34" fill="#7FB069"/><circle cx="160" cy="26" r="6" fill="#4E8A45"/>';
  s += '<rect x="0" y="50" width="' + W + '" height="' + (H - 50) + '" fill="' + (f >= 0.5 ? '#E8E1CF' : '#CDD1D6') + '"/>';
  var y0 = 70, rh = 36, x0 = 24, cw = 38;
  for (var k = 0; k < total; k++) {
    var row = Math.floor(k / 8), col = k % 8;
    var x = x0 + col * cw + (row % 2 ? 10 : 0), y = y0 + row * rh;
    var today = k >= (day - 1) * per && k < day * per;
    s += statueFig(x, y, k, k < have, today);
  }
  if (have >= total) s += '<rect x="86" y="182" width="148" height="20" rx="10" fill="#2F8F4E"/><text x="160" y="196" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="12" fill="#fff">More like a zoo!</text>';
  return s + '</svg>';
}
WORDGAME.statues = function (cfg) {
  var items = cfg.items || [], bins = cfg.bins || []; if (!items.length) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0 };
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'statues', kind: 'statues', title: cfg.title || 'Statues Come Alive', sub: cfg.sub || '' }, '🗿');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid"><div class="g3-statues"></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var bx = body.querySelector('.g3-statues'), play = body.querySelector('.g3-tw-play');
  function have() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    bx.innerHTML = statuesSVG(have(), day, PER);
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0 }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i];
    var h = stepHead(st.i + 1, PER, cfg.stepTitle || 'Which one is right?') +
      '<div class="g3-mk-basket"><span class="g3-mk-ic" aria-hidden="true">🗿</span><span>' + it.t + '</span></div><div class="g3-stalls">';
    (it.bins || bins).forEach(function (b) {
      h += '<button type="button" class="g3-stall' + (tried && tried.indexOf(b.id) >= 0 ? ' tried' : '') + '" data-b="' + esc(b.id) + '">' +
           '<span class="g3-sack-ic" aria-hidden="true">' + esc(b.ic || '👆') + '</span><span>' + esc(b.label) + '</span></button>';
    });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-stall').forEach(function (b) {
      b.onclick = function () {
        var id = b.getAttribute('data-b');
        if (id === it.bin) {
          st.i++; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) { paint(); return; }
          paint('✓ ' + esc(it.why || 'Right! The statue comes alive.'), true);
          var sv = bx.querySelector('svg'); if (sv) { sv.classList.remove('g3-clink'); void sv.getBoundingClientRect(); sv.classList.add('g3-clink'); }
        } else {
          st.misses++; Sparkle.set(KEY, st); wgSfx('bonk');
          paint(esc((it.miss || {})[id] || 'Not that one. Read it again, then try another.'), false, (tried || []).concat([id]));
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};

/* ── Skipping Stones: one round a day (week 29, LWW Ch. 13-15; ject = throw) ──
   DATA.wordgame = { type:'skip', title, sub, look, todo, stepTitle, win, winWeek,
     bins:[ {id, label, ic} ] (2-4), items:[ {t, bin, why, miss:{binId:'…'}, bins:[…] optional per-item choices} ] }
   The Fords of Beruna, where the river is broad and shallow. Read the word
   on the stone (in the play area, never on the picture), tap the right
   answer. Each right answer throws a stone that skips and settles in the
   river; day d starts with days 1…d-1's stones, so the week lays a path of
   stepping stones across (4 rows of 8). Nothing from later chapters is
   drawn. Practice only; never fills a graded box. */
function skipSVG(have, day, per) {
  var total = per * 4, W = 320, H = 210;
  var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="max-width:360px" role="img" aria-label="' +
    Math.min(have, total) + ' of ' + total + ' stepping stones are in the river">' +
    '<rect width="' + W + '" height="' + H + '" rx="12" fill="#CFE6F2"/>' +
    /* far bank with a few trees standing on it */
    '<path d="M0 34 Q160 26 320 34 V64 Q160 58 0 64 Z" fill="#9CC48A"/>';
  [[26, 40, 22], [58, 42, 18], [262, 40, 22], [296, 42, 18]].forEach(function (t) {
    s += '<rect x="' + (t[0] - 2) + '" y="' + (t[1] - 4) + '" width="4" height="8" fill="#5A3E2B"/>' +
      '<circle cx="' + t[0] + '" cy="' + (t[1] - 10) + '" r="' + (t[2] / 2) + '" fill="#3F7A3A"/>';
  });
  /* the river: broad and shallow, with soft current lines */
  s += '<path d="M0 64 Q160 58 320 64 V178 Q160 184 0 178 Z" fill="#7FB8D8"/>';
  for (var c = 0; c < 4; c++) s += '<path d="M' + (20 + c * 80) + ' ' + (82 + (c % 2) * 50) + ' q14 -4 28 0" stroke="#B9DCEF" stroke-width="1.5" fill="none"/>';
  /* near bank, where the reader stands */
  s += '<path d="M0 178 Q160 184 320 178 V210 H0 Z" fill="#B8D4A0"/>';
  var y0 = 160, rh = -26, x0 = 30, cw = 37;
  for (var k = 0; k < total; k++) {
    var row = Math.floor(k / 8), col = k % 8;
    var x = x0 + col * cw + (row % 2 ? 9 : 0), y = y0 + row * rh;
    var today = k >= (day - 1) * per && k < day * per;
    if (k < have) {
      s += '<ellipse cx="' + x + '" cy="' + (y + 2) + '" rx="13" ry="5" fill="#5F8FA8" opacity=".55"/>' +
        '<ellipse cx="' + x + '" cy="' + y + '" rx="11" ry="5.5" fill="#9A9A92" stroke="#6E6E66" stroke-width="1"/>' +
        '<ellipse cx="' + (x - 3) + '" cy="' + (y - 1.5) + '" rx="4" ry="1.6" fill="#C4C4BC"/>';
      if (k === have - 1) s += '<ellipse cx="' + x + '" cy="' + (y + 1) + '" rx="17" ry="7" fill="none" stroke="#FFFFFF" stroke-width="1.2" opacity=".8"/>';
    } else if (today) {
      s += '<ellipse cx="' + x + '" cy="' + y + '" rx="11" ry="5" fill="none" stroke="#E8F4FA" stroke-width="1" stroke-dasharray="2 2"/>';
    }
  }
  if (have >= total) s += '<rect x="86" y="8" width="148" height="20" rx="10" fill="#2E5E7A"/><text x="160" y="22" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="12" fill="#fff">A path across the river!</text>';
  return s + '</svg>';
}
WORDGAME.skip = function (cfg) {
  var items = cfg.items || [], bins = cfg.bins || []; if (!items.length) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0 };
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'skip', kind: 'skip', title: cfg.title || 'Skipping Stones', sub: cfg.sub || '' }, '🪨');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid"><div class="g3-skip"></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var bx = body.querySelector('.g3-skip'), play = body.querySelector('.g3-tw-play');
  function have() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    bx.innerHTML = skipSVG(have(), day, PER);
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0 }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i];
    var h = stepHead(st.i + 1, PER, cfg.stepTitle || 'Which one is right?') +
      '<div class="g3-mk-basket"><span class="g3-mk-ic" aria-hidden="true">🪨</span><span>' + it.t + '</span></div><div class="g3-stalls">';
    (it.bins || bins).forEach(function (b) {
      h += '<button type="button" class="g3-stall' + (tried && tried.indexOf(b.id) >= 0 ? ' tried' : '') + '" data-b="' + esc(b.id) + '">' +
           '<span class="g3-sack-ic" aria-hidden="true">' + esc(b.ic || '👆') + '</span><span>' + esc(b.label) + '</span></button>';
    });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-stall').forEach(function (b) {
      b.onclick = function () {
        var id = b.getAttribute('data-b');
        if (id === it.bin) {
          st.i++; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) { paint(); return; }
          paint('✓ ' + esc(it.why || 'Right! The stone skips and lands in the river.'), true);
          var sv = bx.querySelector('svg'); if (sv) { sv.classList.remove('g3-clink'); void sv.getBoundingClientRect(); sv.classList.add('g3-clink'); }
        } else {
          st.misses++; Sparkle.set(KEY, st); wgSfx('bonk');
          paint(esc((it.miss || {})[id] || 'Not that one. Read it again, then try another.'), false, (tried || []).concat([id]));
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};

/* ── The Great Thaw: one round a day (week 28, LWW Ch. 10-12) ──
   DATA.wordgame = { type:'thaw', title, sub, look, todo, stepTitle, win, winWeek,
     bins:[ {id, label, ic} ] (2-4), items:[ {t, bin, why, miss:{binId:'…'}, bins:[…] optional per-item choices} ] }
   A snowy glade in Narnia. Read the word on the snow patch (in the play
   area, never on the picture), tap the right answer. Each right answer
   melts one patch on the ground and a Ch. 11 spring flower comes up
   (snowdrop, celandine, crocus, primrose). The sky turns bluer and the
   firs drop their snow as more patches melt; day d starts with days
   1…d-1's flowers, so the week thaws the whole glade (4 rows of 8).
   Practice only; never fills a graded box. */
function thawFlower(x, y, k) {
  var t = k % 4, s = '<ellipse cx="' + x + '" cy="' + (y + 1) + '" rx="10" ry="3.4" fill="#7FB069"/>' +
    '<path d="M' + x + ' ' + y + ' v-9" stroke="#3F7A3A" stroke-width="1.4"/>' +
    '<path d="M' + x + ' ' + (y - 3) + ' q-4 -2 -5 -6 M' + x + ' ' + (y - 2) + ' q4 -2 5 -6" stroke="#4E8A45" stroke-width="1.2" fill="none"/>';
  if (t === 0) s += '<path d="M' + x + ' ' + (y - 9) + ' q3 0 3 3" stroke="#3F7A3A" stroke-width="1.1" fill="none"/><ellipse cx="' + (x + 3) + '" cy="' + (y - 4.5) + '" rx="2" ry="3" fill="#FFFFFF" stroke="#C9D3D9" stroke-width=".6"/>';
  else if (t === 1) { for (var a = 0; a < 5; a++) { var r = a * 1.2566; s += '<ellipse cx="' + (x + 2.4 * Math.cos(r)).toFixed(1) + '" cy="' + (y - 10 + 2.4 * Math.sin(r)).toFixed(1) + '" rx="1.7" ry="1.7" fill="#F4C430"/>'; } s += '<circle cx="' + x + '" cy="' + (y - 10) + '" r="1.1" fill="#B8860B"/>'; }
  else if (t === 2) s += '<path d="M' + (x - 3) + ' ' + (y - 14) + ' q3 -2 6 0 l-1 5 h-4 Z" fill="#8E5BB5" stroke="#5E3A80" stroke-width=".6"/>';
  else s += '<circle cx="' + x + '" cy="' + (y - 11) + '" r="3.2" fill="#F7E7A1"/><circle cx="' + x + '" cy="' + (y - 11) + '" r="1.1" fill="#E0A21B"/>';
  return s;
}
function thawSVG(have, day, per) {
  var total = per * 4, W = 320, H = 210, f = Math.min(have, total) / total;
  function mix(a, b) { var o = '#'; for (var i = 1; i < 7; i += 2) { var v = Math.round(parseInt(a.substr(i, 2), 16) * (1 - f) + parseInt(b.substr(i, 2), 16) * f); o += ('0' + v.toString(16)).slice(-2); } return o; }
  var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="max-width:360px" role="img" aria-label="' +
    Math.min(have, total) + ' of ' + total + ' snow patches have melted">' +
    '<rect width="' + W + '" height="' + H + '" rx="12" fill="' + mix('#C9D1DA', '#9FD0F0') + '"/>';
  if (f >= 0.5) s += '<circle cx="268" cy="30" r="14" fill="#FFE08A" opacity="' + (0.5 + f / 2).toFixed(2) + '"/>';
  /* firs standing on the far edge of the glade; their snow slides off as the thaw goes on */
  [[30, 78, 30], [64, 80, 24], [250, 78, 32], [292, 80, 24]].forEach(function (t) {
    var x = t[0], b = t[1], h = t[2];
    s += '<rect x="' + (x - 2) + '" y="' + (b - 6) + '" width="4" height="8" fill="#5A3E2B"/>' +
      '<path d="M' + x + ' ' + (b - h) + ' l' + (h * 0.4) + ' ' + (h - 6) + ' h-' + (h * 0.8) + ' Z" fill="#24503A"/>';
    if (f < 0.5) s += '<path d="M' + x + ' ' + (b - h) + ' l' + (h * 0.22) + ' ' + (h * 0.4) + ' q-' + (h * 0.22) + ' -4 -' + (h * 0.44) + ' 0 Z" fill="#FFFFFF"/>';
  });
  /* the ground: the glade floor, snow on top, green showing through where it melts */
  s += '<path d="M0 80 Q160 70 320 80 V210 H0 Z" fill="' + mix('#F4F7FA', '#CFE3B8') + '"/>';
  var y0 = 108, rh = 28, x0 = 26, cw = 38;
  for (var k = 0; k < total; k++) {
    var row = Math.floor(k / 8), col = k % 8;
    var x = x0 + col * cw + (row % 2 ? 10 : 0), y = y0 + row * rh;
    var today = k >= (day - 1) * per && k < day * per;
    if (k < have) s += thawFlower(x, y, k);
    else s += '<ellipse cx="' + x + '" cy="' + y + '" rx="12" ry="5" fill="#FFFFFF" stroke="' + (today ? '#7E9AB2' : '#DDE5EC') + '" stroke-width="1"' + (today ? ' stroke-dasharray="2 2"' : '') + '/>';
  }
  if (have >= total) s += '<rect x="96" y="8" width="128" height="20" rx="10" fill="#3F7A3A"/><text x="160" y="22" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="12" fill="#fff">Spring has come!</text>';
  return s + '</svg>';
}
WORDGAME.thaw = function (cfg) {
  var items = cfg.items || [], bins = cfg.bins || []; if (!items.length) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0 };
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'thaw', kind: 'thaw', title: cfg.title || 'The Great Thaw', sub: cfg.sub || '' }, '🌼');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid"><div class="g3-thaw"></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var bx = body.querySelector('.g3-thaw'), play = body.querySelector('.g3-tw-play');
  function have() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    bx.innerHTML = thawSVG(have(), day, PER);
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0 }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i];
    var h = stepHead(st.i + 1, PER, cfg.stepTitle || 'Which one is right?') +
      '<div class="g3-mk-basket"><span class="g3-mk-ic" aria-hidden="true">❄️</span><span>' + it.t + '</span></div><div class="g3-stalls">';
    (it.bins || bins).forEach(function (b) {
      h += '<button type="button" class="g3-stall' + (tried && tried.indexOf(b.id) >= 0 ? ' tried' : '') + '" data-b="' + esc(b.id) + '">' +
           '<span class="g3-sack-ic" aria-hidden="true">' + esc(b.ic || '🌼') + '</span><span>' + esc(b.label) + '</span></button>';
    });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-stall').forEach(function (b) {
      b.onclick = function () {
        var id = b.getAttribute('data-b');
        if (id === it.bin) {
          st.i++; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) { paint(); return; }
          paint('✓ ' + esc(it.why || 'Right! The snow melts and a flower comes up.'), true);
          var sv = bx.querySelector('svg'); if (sv) { sv.classList.remove('g3-clink'); void sv.getBoundingClientRect(); sv.classList.add('g3-clink'); }
        } else {
          st.misses++; Sparkle.set(KEY, st); wgSfx('bonk');
          paint(esc((it.miss || {})[id] || 'Not that one. Read it again, then try another.'), false, (tried || []).concat([id]));
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};

/* ── Fill the Wagon: one round a day ────────────────────────────────
   DATA.wordgame = { type:'wagon', title, sub, look, todo, win, winWeek,
     bins:[ {id, label} ], items:[ {t, bin, why, miss:{binId:'…'}} ] }
   One thing to sort at a time: read it, tap the sack it belongs in. Each
   right answer drops a coin (every fourth one a jewel) into the outlaws'
   wagon. Day d starts with days 1…d-1's coins already in, so the week
   fills one wagon. Practice only; never fills a graded box. */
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

function wagonSVG(have, day, per) {
  var total = per * 4;
  var s = '<svg viewBox="0 0 240 190" width="100%" style="max-width:250px" role="img" aria-label="The wagon has ' + have + ' of ' + total + ' coins and jewels">' +
    '<rect width="240" height="190" rx="12" fill="#EAF1E4"/>' +
    '<path d="M0 160 Q120 150 240 160 V190 H0 Z" fill="#B9CFA4"/>' +
    '<path d="M186 120 L232 104" stroke="#6B4423" stroke-width="5" stroke-linecap="round"/>';
  /* the pile, drawn before the front board so it sits inside the wagon bed */
  for (var k = 0; k < total; k++) {
    var row = Math.floor(k / 8), col = k % 8;
    var x = 44 + col * 19 + (row % 2 ? 9 : 0), y = 99 - row * 12;
    var today = k >= (day - 1) * per && k < day * per;
    if (k < have) {
      if (k % 4 === 3) {
        var jc = ['#C0392B', '#2E6FB5', '#2F8F4E', '#8E44AD'][(k >> 2) % 4];
        s += '<path d="M' + x + ' ' + (y - 8) + ' l7 7 l-7 8 l-7 -8 Z" fill="' + jc + '" stroke="#3B2A14" stroke-width="1.2"/>' +
             '<path d="M' + (x - 3) + ' ' + (y - 3) + ' l3 -3" stroke="#fff" stroke-width="1.2" opacity=".7"/>';
      } else {
        s += '<ellipse cx="' + x + '" cy="' + y + '" rx="8" ry="6" fill="#F2C14E" stroke="#9A6B12" stroke-width="1.4"/>' +
             '<ellipse cx="' + x + '" cy="' + (y - 1) + '" rx="4" ry="2.6" fill="none" stroke="#C8901E" stroke-width="1"/>';
      }
    } else if (today && row < 3) {
      s += '<ellipse cx="' + x + '" cy="' + y + '" rx="8" ry="6" fill="none" stroke="#9A8A6A" stroke-width="1" stroke-dasharray="2 2" opacity=".6"/>';
    }
  }
  s += '<path d="M30 104 H196 L186 136 H40 Z" fill="#8A5A2B" stroke="#4E3016" stroke-width="2.5"/>' +
       '<path d="M34 114 H192 M37 125 H189" stroke="#6B4423" stroke-width="1.5"/>';
  [[62, 146], [166, 146]].forEach(function (w) {
    s += '<circle cx="' + w[0] + '" cy="' + w[1] + '" r="17" fill="#5E3A1A" stroke="#3B220E" stroke-width="3"/>' +
         '<circle cx="' + w[0] + '" cy="' + w[1] + '" r="4" fill="#C7922C"/>';
    for (var a = 0; a < 6; a++) {
      var r = a * Math.PI / 3;
      s += '<path d="M' + w[0] + ' ' + w[1] + ' L' + (w[0] + 15 * Math.cos(r)).toFixed(1) + ' ' + (w[1] + 15 * Math.sin(r)).toFixed(1) + '" stroke="#C9A46A" stroke-width="2"/>';
    }
  });
  if (have >= total) s += '<text x="120" y="24" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="15" fill="#2F6B3B">A wagonload!</text>';
  return s + '</svg>';
}
WORDGAME.wagon = function (cfg) {
  var items = cfg.items || [], bins = cfg.bins || []; if (!items.length || bins.length < 2) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var day = dayNum(LESSON.day), PER = items.length;
  var KEY = 'oao.g3ela.wg.' + LID;
  var st = Sparkle.get(KEY, null) || { i: 0, misses: 0 };
  if (st.i > PER) st.i = PER;
  var card = cardShell({ id: 'wagon', kind: 'wagon', title: cfg.title || 'Fill the Wagon', sub: cfg.sub || '' }, '💰');
  var body = card.querySelector('.spk-card-body');
  body.insertAdjacentHTML('beforeend', lookCard(cfg.look, cfg.todo) +
    '<div class="g3-tw-grid"><div class="g3-wagon"></div><div class="g3-tw-play" aria-live="polite"></div></div>');
  var wagonEl = body.querySelector('.g3-wagon'), play = body.querySelector('.g3-tw-play');
  function have() { return (day - 1) * PER + st.i; }
  function paint(msg, ok, tried) {
    wagonEl.innerHTML = wagonSVG(have(), day, PER);
    if (st.i >= PER) {
      play.innerHTML = '<div class="g3-finish">✓ ' + esc(day === 4 ? (cfg.winWeek || cfg.win || '') : (cfg.win || '')) + '</div>' +
        '<button type="button" class="spk-mini-btn g3-again">Play today’s round again</button>';
      play.querySelector('.g3-again').onclick = function () { st = { i: 0, misses: 0 }; Sparkle.set(KEY, st); paint(); };
      return;
    }
    var it = items[st.i];
    var h = stepHead(st.i + 1, PER, cfg.stepTitle || 'Which sack?') +
      '<div class="g3-wg-item">' + it.t + '</div><div class="g3-sacks">';
    bins.forEach(function (b) {
      h += '<button type="button" class="g3-sack' + (tried && tried.indexOf(b.id) >= 0 ? ' tried' : '') + '" data-b="' + esc(b.id) + '">' +
           '<span class="g3-sack-ic" aria-hidden="true">💰</span><span>' + esc(b.label) + '</span></button>';
    });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    play.innerHTML = h;
    play.querySelectorAll('.g3-sack').forEach(function (b) {
      b.onclick = function () {
        var id = b.getAttribute('data-b');
        if (id === it.bin) {
          st.i++; Sparkle.set(KEY, st); wgSfx(st.i >= PER ? 'win' : 'chime');
          if (st.i >= PER) { paint(); return; }
          paint('✓ ' + (it.why || 'Into the wagon it goes.'), true);
          var pile = wagonEl.querySelector('svg'); if (pile) { pile.classList.remove('g3-clink'); void pile.getBoundingClientRect(); pile.classList.add('g3-clink'); }
        } else {
          st.misses++; Sparkle.set(KEY, st); wgSfx('bonk');
          paint((it.miss || {})[id] || 'Not that sack. Read it again, then try another.', false, (tried || []).concat([id]));
        }
      };
    });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
};

/* card kind 'backward': read a note from the last word to the first (Billy's test),
   then rebuild it the right way round by tapping the words in order. Last step: why. */
function cardBackward(c, body) {
  var notes = c.notes || [], q = c.q; if (!notes.length) return;
  var N = notes.length + (q ? 1 : 0);
  var KEY = 'oao.g3ela.card.' + LID + '.' + c.id;
  var st = Sparkle.get(KEY, null) || { step: 0 };
  if (st.step > N) st.step = N;
  body.insertAdjacentHTML('beforeend', lookCard(c.look, c.todo) + '<div class="g3-steps" aria-live="polite"></div>');
  var steps = body.querySelector('.g3-steps');
  function save() { Sparkle.set(KEY, st); }
  function finish() {
    steps.innerHTML = (q && q.why ? '<div class="g3-fb ok">' + esc(q.why) + '</div>' : '') +
      '<div class="g3-finish">✓ ' + esc(c.finish || 'All done!') + '</div>' +
      '<button type="button" class="spk-mini-btn g3-again">Start again</button>';
    steps.querySelector('.g3-again').onclick = function () { st = { step: 0 }; save(); paint(); };
  }
  function noteStep(n) {
    var back = notes[n].back, fwd = back.slice().reverse(), got = 0;
    steps.innerHTML = stepHead(n + 1, N, notes[n].title || 'Turn the note around') +
      '<p class="g3-step-p">' + esc(c.stepText || 'Read the note out loud from the last word to the first. Then tap the words in the right order.') + '</p>' +
      '<div class="g3-bk-note"><span class="g3-bk-tag">The note, read backward</span>' + back.map(esc).join(' ') + '</div>' +
      '<div class="g3-bk-line" aria-label="Your note the right way round"><span class="g3-bk-tag">The right way round</span><span class="g3-bk-built"></span></div>' +
      '<div class="g3-bk-chips"></div><div class="g3-bk-fb"></div>';
    var chips = steps.querySelector('.g3-bk-chips'), built = steps.querySelector('.g3-bk-built'), fb = steps.querySelector('.g3-bk-fb');
    back.forEach(function (w, k) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'g3-bk-chip'; b.textContent = w;
      b.onclick = function () {
        if (b.disabled) return;
        if (w === fwd[got]) {
          b.disabled = true; b.classList.add('used'); got++;
          built.textContent = fwd.slice(0, got).join(' '); fb.innerHTML = '';
          if (got === fwd.length) {
            wgSfx('chime');
            fb.innerHTML = '<div class="g3-fb ok">✓ ' + esc(notes[n].done || 'You turned it around.') + '</div>' +
              '<button type="button" class="spk-btn g3-next">' + (n + 1 < N ? 'Next →' : 'Finish ✓') + '</button>';
            fb.querySelector('.g3-next').onclick = function () { st.step = n + 1; save(); paint(); };
          }
        } else {
          wgSfx('bonk'); b.classList.remove('g3-shake'); void b.offsetWidth; b.classList.add('g3-shake');
          fb.innerHTML = '<div class="g3-fb no">' + esc(got === 0 ? (c.missFirst || 'Not that one yet. The note starts with the last word you see.') : (c.missNext || 'Not that one yet. Look for the word just before the ones you used.')) + '</div>';
        }
      };
      chips.appendChild(b);
    });
  }
  function qStep(msg, ok, tried) {
    var h = stepHead(N, N, q.title || 'Why read it backward?') + '<p class="g3-tw-q">' + q.text + '</p><div class="g3-opts">';
    q.opts.forEach(function (o, n) { h += '<button type="button" class="g3-opt-btn' + (tried && tried.indexOf(n) >= 0 ? ' tried' : '') + '" data-n="' + n + '">' + esc(o) + '</button>'; });
    h += '</div>';
    if (msg) h += '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>';
    steps.innerHTML = h;
    steps.querySelectorAll('.g3-opt-btn').forEach(function (b) {
      b.onclick = function () {
        var n = +b.getAttribute('data-n');
        if (n === q.a) {
          wgSfx('win'); st.step = N; save(); finish();
        } else {
          wgSfx('bonk'); qStep(esc((q.miss || {})[n] || 'Not that one. Read the choices again.'), false, (tried || []).concat([n]));
        }
      };
    });
  }
  function paint() {
    if (st.step >= N) { finish(); return; }
    if (st.step < notes.length) noteStep(st.step); else qStep();
  }
  paint();
}

/* ── tooltips never get cut off ─────────────────────────────────────
   The tip is placed with position:fixed against the viewport, so a
   card with overflow:hidden or the edge of the screen can't clip it.
   It sits above the word, or below when there isn't room, and the
   little arrow still points at the word. */
function placeTip(span) {
  var tip = span.querySelector('.g3-tip'); if (!tip) return;
  tip.classList.add('g3-tip-fixed');
  var r = span.querySelector('.g3-gl-w').getBoundingClientRect();
  var vw = document.documentElement.clientWidth, vh = window.innerHeight, pad = 8;
  tip.style.left = '0px'; tip.style.top = '0px'; tip.style.maxWidth = Math.min(300, vw - pad * 2) + 'px';
  var tw = tip.offsetWidth, th = tip.offsetHeight;
  var cx = r.left + r.width / 2;
  var left = Math.max(pad, Math.min(vw - pad - tw, cx - tw / 2));
  var above = r.top - th - 10 >= pad || r.bottom + th + 10 > vh;
  var top = above ? r.top - th - 10 : r.bottom + 10;
  tip.style.left = left + 'px'; tip.style.top = Math.max(pad, top) + 'px';
  tip.style.setProperty('--g3-arrow', Math.max(14, Math.min(tw - 14, cx - left)) + 'px');
  tip.classList.toggle('g3-tip-below', !above);
}
function hookTips() {
  document.querySelectorAll('.g3-gl').forEach(function (s) {
    if (s._g3tip) return; s._g3tip = true;
    ['mouseenter', 'focus', 'click'].forEach(function (ev) { s.addEventListener(ev, function () { placeTip(s); }); });
  });
  window.addEventListener('scroll', function () { document.querySelectorAll('.g3-gl.open, .g3-gl:hover, .g3-gl:focus-within').forEach(placeTip); }, { passive: true });
  window.addEventListener('resize', function () { document.querySelectorAll('.g3-gl.open').forEach(placeTip); });
}

/* ── the open book flips to today's page ────────────────────────────
   Every time the book comes into view (opening the Reading tab, or
   scrolling back to it), a few printed pages turn from right to left
   and the book settles on the page that is open now. The turning
   pages carry faint lines of print, a running head and a page number,
   so they read as pages of a book, never as blank sheets. Off with
   reduced motion. */
function bookLeafSide(back, n) {
  var h = '<div class="g3-leaf-side ' + (back ? 'g3-leaf-back' : 'g3-leaf-front') + '">' +
          '<div class="g3-leaf-head"></div>';
  var widths = [96, 100, 92, 100, 98, 88, 100, 95, 100, 70];
  for (var i = 0; i < widths.length; i++) {
    var w = widths[(i + n * 3) % widths.length];
    if (i === 4 || i === 9) w = 40 + ((n * 17 + i * 7) % 40);   /* paragraph ends */
    h += '<i style="width:' + w + '%"></i>';
  }
  return h + '<div class="g3-leaf-num">' + (back ? (n * 2) : (n * 2 + 1)) + '</div></div>';
}
function buildBookFlip() {
  var book = document.querySelector('.open-book'); if (!book || book.querySelector('.g3-flip')) return;
  var right = book.querySelector('.open-book-right'), left = book.querySelector('.open-book-left');
  if (!right || !left) return;
  var flip = document.createElement('div'); flip.className = 'g3-flip'; flip.setAttribute('aria-hidden', 'true');
  var N = 5, base = 3 + ((LESSON.week || 1) * 7) % 40;
  for (var k = 0; k < N; k++) {
    var leaf = document.createElement('div'); leaf.className = 'g3-leaf';
    leaf.style.setProperty('--d', (k * 0.16) + 's');
    leaf.style.zIndex = String(20 + N - k);
    leaf.innerHTML = bookLeafSide(false, base + k) + bookLeafSide(true, base + k + 1);
    flip.appendChild(leaf);
  }
  book.appendChild(flip);
  var playing = false;
  function play() {
    if (playing) return;
    var rm = false; try { rm = window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}
    if (rm || document.documentElement.classList.contains('spk-motion-off')) return;
    playing = true;
    book.classList.remove('g3-flipping'); void book.offsetWidth;
    book.classList.add('g3-flipping');
    var total = (N - 1) * 160 + 900 + 150;
    setTimeout(function () { book.classList.remove('g3-flipping'); playing = false; }, total);
  }
  if ('IntersectionObserver' in window) {
    var seen = false;
    new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting && e.intersectionRatio >= 0.5) { if (!seen) { seen = true; play(); } }
        else if (!e.isIntersecting) seen = false;           /* left the screen or the tab closed: play again next time */
      });
    }, { threshold: [0, 0.5] }).observe(book);
  }
}


/* ── read along with Opti ───────────────────────────────────────────
   Like G3 social studies: under each clip, "📄 Read along with Opti"
   opens Opti's words, and while the clip plays each word lights up as
   he says it (words already said go soft, the one he is on glows gold).
   Timing is shared out by word length, with a little extra for the
   pause after a comma or a full stop. */
function readAlongify(ra) {
  if (ra._g3ra) return; ra._g3ra = true;
  if (ra.classList.contains('g3-fold')) return;   // audit Nov 10: a folded card is not a clip's words (it showed a second "Read along with Opti")
  var wrap = ra.parentNode, au = wrap && wrap.querySelector('.spk-audio');
  var a = au && au._spkAudio; if (!a) return;
  var bodyEl = ra.querySelector('.spk-note-body'), sum = ra.querySelector('summary');
  var text = bodyEl.textContent, toks = text.split(/(\s+)/), html = '', weights = [], wi = 0;
  toks.forEach(function (w) {
    if (!w) return;
    if (/^\s+$/.test(w)) { html += /\n\s*\n/.test(w) ? '<br><br>' : ' '; return; }
    var wt = w.replace(/[^\w']/g, '').length + 2;
    if (/[.!?…]["”’)]*$/.test(w)) wt += 6; else if (/[,;:—–]["”’)]*$/.test(w)) wt += 3;
    weights.push(wt);
    html += '<span class="g3-w" data-w="' + (wi++) + '">' + esc(w) + '</span>';
  });
  bodyEl.innerHTML = html; bodyEl.classList.add('g3-ra-text');
  var ws = bodyEl.querySelectorAll('.g3-w'), cum = [], tot = 0;
  weights.forEach(function (x) { cum.push(tot); tot += x; });
  sum.textContent = '📄 Read along with Opti';
  ra.classList.add('g3-ra');
  var last = -2, raf = 0;
  function setWord(k) {
    if (k === last) return; last = k;
    for (var i = 0; i < ws.length; i++) { ws[i].classList.toggle('said', i < k); ws[i].classList.toggle('now', i === k); }
  }
  function frame() {
    if (a.duration) {
      var lead = 0.25, f = Math.min(1, Math.max(0, (a.currentTime - lead) / Math.max(0.5, a.duration - lead * 2))) * tot, k = 0;
      while (k + 1 < cum.length && cum[k + 1] <= f) k++;
      setWord(k);
    }
    if (!a.paused) raf = requestAnimationFrame(frame);
  }
  a.addEventListener('play', function () { ra.classList.add('g3-ra-live'); cancelAnimationFrame(raf); raf = requestAnimationFrame(frame); });
  a.addEventListener('pause', function () { cancelAnimationFrame(raf); });
  a.addEventListener('ended', function () { cancelAnimationFrame(raf); setWord(ws.length); ra.classList.remove('g3-ra-live'); });
  a.addEventListener('seeked', function () { if (a.currentTime < 0.1) setWord(-1); });
  /* tap a word to hear Opti from there */
  bodyEl.addEventListener('click', function (e) {
    var w = e.target.closest && e.target.closest('.g3-w'); if (!w || !a.duration) return;
    var k = +w.getAttribute('data-w'); a.currentTime = 0.25 + cum[k] / tot * Math.max(0.5, a.duration - 0.5);
    if (a.paused) au.querySelector('.spk-audio-btn').click();
  });
}
function buildReadAlong() {
  function scan() { document.querySelectorAll('.spk-readalong').forEach(readAlongify); }
  scan();
  if (window.MutationObserver) new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}

/* ── the Character Spotlight block gets a stage ─────────────────── */
function buildSpotlight() {
  document.querySelectorAll('.activity').forEach(function (b) {
    var t = b.querySelector('.activity-title');
    if (!t || !/^Character Spotlight/i.test(t.textContent) || b.classList.contains('g3-spot')) return;
    b.classList.add('g3-spot');
    var head = b.querySelector('.activity-head');
    if (head) head.insertAdjacentHTML('afterbegin',
      '<svg class="g3-spot-beam" viewBox="0 0 400 120" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="g3beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF1C4" stop-opacity=".75"/><stop offset="1" stop-color="#FFE9A8" stop-opacity="0"/></linearGradient></defs><path d="M338 0 L352 0 L420 120 L230 120 Z" fill="url(#g3beam)"/><ellipse cx="325" cy="118" rx="95" ry="10" fill="#FFE9A8" opacity=".22"/></svg>' +
      '<div class="g3-spot-lamp" aria-hidden="true"></div>');
  });
}

/* ── Opti reads the directions ──────────────────────────────────────
   Every "What to do:" line carries data-say="<slug>". A 🔊 in front of
   it plays Opti saying exactly those words:
   assets/audio/guide/opti/g3ela-how-<slug>.mp3 (shared by every lesson
   that uses the same words). The button stays hidden until the file is
   really there, so a line without a recording just reads as text. */
var SAY_FOR_CARD = { 'spk-copia-card': 'copia', 'g3card-tower': 'tower', 'g3card-wagon': 'wagon', 'g3card-mail': 'mail', 'g3card-chase': 'chase', 'g3card-sewer': 'sewer', 'g3card-castle': 'castle', 'g3card-illuminate': 'illuminate', 'g3card-market': 'market', 'g3card-wardrobe': 'wardrobe', 'g3card-delight': 'delight', 'g3card-icehole': 'icehole', 'g3card-thaw': 'thaw', 'g3card-skip': 'skip', 'g3card-statues': 'statues', 'g3card-row': 'row', 'g3card-pillars': 'pillars', 'g3card-awards': 'awards', 'g3card-lookback': 'lookback', 'g3card-cert': 'cert', 'g3card-backward': 'backward' };
function buildSayDo() {
  document.querySelectorAll('.g3-todo:not([data-say])').forEach(function (p) {
    for (var k in SAY_FOR_CARD) {
      if (p.closest('.' + k) || p.closest('#' + k)) { p.setAttribute('data-say', SAY_FOR_CARD[k]); break; }
    }
  });
  document.querySelectorAll('[data-say]').forEach(function (p) {
    if (p._g3say) return; p._g3say = true;
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'g3-say'; b.hidden = true;
    b.setAttribute('aria-label', 'Hear Opti read the directions');
    b.innerHTML = '<span aria-hidden="true">🔊</span>';
    var a = new Audio(); a.preload = 'metadata';
    a.addEventListener('loadedmetadata', function () { b.hidden = false; });
    a.addEventListener('play', function () { b.classList.add('on'); });
    a.addEventListener('pause', function () { b.classList.remove('on'); });
    a.addEventListener('ended', function () { b.classList.remove('on'); });
    /* Ask for the clip one tick later: a line Opti's teaching covers has lost its button by then. */
    setTimeout(function () {
      if (!b.isConnected) return;
      var slug = p.getAttribute('data-say');
      /* weeks 6-7 stamp a plain envelope, not Stanley's, so that line has its own recording */
      if (slug === 'mail' && p.textContent.indexOf('Stanley') < 0) slug = 'mail-nonfiction';
      a.src = MEDIA.audioBase + 'guide/opti/g3ela-how-' + slug + '.mp3';
    }, 0);
    b.onclick = function () {
      if (!a.paused) { a.pause(); return; }
      if (typeof audioStopAll === 'function') audioStopAll(a);
      _nowPlaying = a; a.currentTime = 0; a.play().catch(function () {});
    };
    p.insertBefore(b, p.firstChild);
  });
}

/* ══════════════════════════════════════════════════════════════
   OPTI TEACHES (pilot feedback, Nov 10 2026): fewer words on the page,
   more said out loud. Opti acts as the teacher: before each activity he
   gives the context and the instruction, then the student does it. The
   boxes he has explained fold away behind "📄 Read it instead".
     DATA.teach = {
       mods:  [ {id, find:'title regex' | sel:'css', script, fold:['css', …]} ],
       cards: { 'word': 'Opti reads the book sentence + meaning', … },
       dropTurnNotes: true      // the 3 "Opti · before …" tab notes go
     }
   Clip files: guide/opti/g3ela-W-D-teach-<id>.mp3 and -say-<word>.mp3.
   A clip that is not recorded yet keeps its row hidden, like every other
   slot (window.G3_PILOT_TTS lets a preview stand in a computer voice).
   ══════════════════════════════════════════════════════════════ */
function teachSrc(kind, id) {
  return MEDIA.audioBase + 'guide/opti/g3ela-' + LESSON.week + '-' + dayNum(LESSON.day) + '-' + kind + '-' + g3slug(id) + '.mp3';
}
function plainScript(t) { return String(t || '').replace(/\[[^\]]*\]\s*/g, '').trim(); }
var _ttsBtn = null;
function ttsSay(text, btn) {
  if (!window.speechSynthesis) return;
  speechSynthesis.cancel();
  if (_ttsBtn) _ttsBtn.classList.remove('on');
  if (_ttsBtn === btn) { _ttsBtn = null; return; }
  var u = new SpeechSynthesisUtterance(text), v = speechSynthesis.getVoices();
  u.voice = v.filter(function (x) { return /en[-_]US/i.test(x.lang) && /natural|aria|jenny|guy|google us/i.test(x.name); })[0] ||
            v.filter(function (x) { return /^en/i.test(x.lang); })[0] || null;
  u.rate = 0.95; u.pitch = 1.05;
  u.onend = function () { btn.classList.remove('on'); if (_ttsBtn === btn) _ttsBtn = null; };
  audioStopAll(); btn.classList.add('on'); _ttsBtn = btn; speechSynthesis.speak(u);
}
/* the player: Opti + one big button, real clip if it is there */
/* Opti video (Nov 13 2026, week 19 pilot): a teach mod with `video`
   shows Opti's short film (assets/video/<video>.mp4 + .jpg poster, same
   recorded clip as the button) in place of the button. If the film
   can't load, the button comes back, so nothing is lost. */
function teachVideo(m) {
  var src = (window.G3_VIDEO_SRC && window.G3_VIDEO_SRC[m.video]) || ('assets/video/' + m.video + '.mp4');
  var poster = (window.G3_VIDEO_POSTER && window.G3_VIDEO_POSTER[m.video]) || ('assets/video/' + m.video + '.jpg');
  var row = document.createElement('div'); row.className = 'g3-teach g3-teach-video';
  row.innerHTML = '<div class="g3-teach-vk"><span class="g3-teach-face" aria-hidden="true">' + owlSVG('opti', 34) + '</span>' +
    '<span><b>Watch Opti first.</b> Then do the activity.</span></div>';
  var v = document.createElement('video'); v.className = 'g3-teach-v'; v.controls = true; v.preload = 'metadata';
  v.setAttribute('playsinline', ''); v.poster = poster;
  v.addEventListener('play', function () { if (window.speechSynthesis) speechSynthesis.cancel(); if (typeof audioStopAll === 'function') audioStopAll(); });
  v.addEventListener('error', function () {
    var b = teachPlayer(m.label || 'Opti teaches this', teachSrc('teach', m.id), m.script);
    if (row.parentNode) row.parentNode.replaceChild(b, row);
  });
  v.src = src; row.appendChild(v);
  return row;
}
function teachPlayer(label, src, text, cls) {
  /* One button. It plays Opti's recorded clip when the file is there;
     until it is, the browser reads Opti's words aloud instead, so the
     live lesson works the same today as it will once the clips exist. */
  var row = document.createElement('div'); row.className = 'g3-teach ' + (cls || '');
  var secs = Math.max(5, Math.round(plainScript(text).length / 15));
  row.innerHTML = '<span class="g3-teach-face" aria-hidden="true">' + owlSVG('opti', 44) + '</span>';
  var b = document.createElement('button'); b.type = 'button'; b.className = 'g3-teach-btn';
  b.innerHTML = '<span class="g3-teach-ico">▶</span> ' + esc(label) + ' <span class="g3-teach-t">' + Math.floor(secs / 60) + ':' + ('0' + secs % 60).slice(-2) + '</span>';
  var a = null, real = false;
  if (!window.G3_PILOT_TTS) {
    a = new Audio(); a.preload = 'metadata';
    a.addEventListener('loadedmetadata', function () { real = true; });
    a.addEventListener('ended', function () { b.classList.remove('on'); });
    a.addEventListener('pause', function () { b.classList.remove('on'); });
    a.src = src;
  }
  b.onclick = function () {
    if (real && a) {
      if (!a.paused) { a.pause(); return; }
      if (window.speechSynthesis) speechSynthesis.cancel();
      audioStopAll(a); _nowPlaying = a; try { a.currentTime = 0; } catch (e) {}
      b.classList.add('on'); a.play().catch(function () { b.classList.remove('on'); });
    } else ttsSay(plainScript(text), b);
  };
  row.appendChild(b);
  return row;
}
function findMod(m) {
  if (m.sel) return document.querySelector(m.sel);
  var re = new RegExp(m.find, 'i'), t = document.querySelectorAll('.activity-title, .spk-card-title');
  for (var i = 0; i < t.length; i++) if (re.test(t[i].textContent || '')) return t[i].closest('.activity, .spk-card');
  return null;
}
/* Opti-teaches mode is on for every lesson whose DATA has `teach`
   (Bethany, Nov 10 2026: the live lesson IS the pilot). Each button
   plays the recorded clip when it exists, else the browser voice.
   ?pilot=1 / G3_PILOT_TTS forces the browser voice (previews). */
if (/[?&]pilot=1(&|$)/.test(location.search)) window.G3_PILOT_TTS = true;
function buildTeach() {
  var T = DATA.teach;
  if (!T) { if (DATA.howto) { try { buildHowTo(); } catch (e) {} } return; }
  if (document.querySelector('.g3-teach')) return;
  applyTeach(T);
}
function applyTeach(T) {
  if (document.body.classList.contains('g3-teaching')) return;
  document.body.classList.add('g3-teaching');
  /* One step at a time (Nov 11 2026): same onestep.js as G4/G5 plus the G3 rules; ?steps=0 turns it off */
  try { if (!/[?&]steps=0/.test(location.search) && !document.querySelector('script[src="onestep.js"]')) {
    var osl = document.createElement('link'); osl.rel = 'stylesheet'; osl.href = 'onestep.css'; document.head.appendChild(osl);
    var oss = document.createElement('script'); oss.src = 'onestep.js'; document.body.appendChild(oss); } } catch (e) {}
  /* the greeting rebuilds media after a name is typed, so hide by class */
  if (T.dropTurnNotes) document.body.classList.add('g3-no-turnnotes');
  (T.mods || []).forEach(function (m) {
    var mod = findMod(m); if (!mod) return;
    var body = mod.querySelector('.activity-body, .spk-card-body') || mod;
    var row = m.script ? (m.video ? teachVideo(m) : teachPlayer(m.label || 'Opti teaches this', teachSrc('teach', m.id), m.script)) : null;
    var folds = [];
    (m.fold || []).forEach(function (s) { body.querySelectorAll(s).forEach(function (e) { if (folds.indexOf(e) < 0) folds.push(e); }); });
    (m.foldText || []).forEach(function (rx) {
      var re = new RegExp(rx, 'i');
      [].forEach.call(body.children, function (e) { if (re.test(e.textContent || '') && folds.indexOf(e) < 0) folds.push(e); });
    });
    var aft = m.after && body.querySelector(m.after);
    if (row) { if (aft) aft.parentNode.insertBefore(row, aft.nextSibling); else body.insertBefore(row, body.firstChild); }
    if (row || folds.length) {
      var d = document.createElement('details'); d.className = 'spk-note spk-readalong g3-fold';
      d.innerHTML = '<summary>' + (m.script ? '📄 Read Opti’s words' : '📖 Read more about this') + '</summary>';
      var inner = document.createElement('div'); inner.className = 'spk-note-body';
      if (m.script) { var p = document.createElement('p'); p.className = 'g3-fold-words'; p.textContent = plainScript(m.script); inner.appendChild(p); }
      folds.forEach(function (e) { inner.appendChild(e); });
      d.appendChild(inner);
      var prev = row || body.querySelector(':scope > .g3-opti-row');
      body.insertBefore(d, prev ? prev.nextSibling : body.firstChild);
      /* Opti's teaching ends on the instruction, so the What to do line
         keeps its words but loses its own 🔊 */
      if (row) body.querySelectorAll('.g3-do .g3-say, .g3-todo .g3-say, .g3-do .g3-saydo, .g3-todo .g3-saydo').forEach(function (x) { x.remove(); });
      /* a shorter What to do: Opti has already explained the rest */
      var td = m.todo && body.querySelector('.g3-do, .g3-todo');
      if (td) td.innerHTML = '<b>What to do:</b> ' + m.todo;
    }
  });
  /* every vocabulary card: Opti reads the book's sentence and the meaning */
  var C = T.cards || {};
  if (Object.keys(C).length) document.body.classList.add('g3-cards-said');
  document.querySelectorAll('.vocab-decode-item').forEach(function (it) {
    var w = ((it.querySelector('.fc-word') || {}).textContent || '').trim(), s = C[w] || C[w.toLowerCase()];
    if (!s || it.querySelector('.g3-teach')) return;
    var r = teachPlayer('Opti reads it', teachSrc('say', w), s, 'g3-teach-sm');
    if (r) it.insertBefore(r, it.firstChild);
  });
  try { buildHowTo(); } catch (e) {}
}

/* ── How to use your lesson (pilot feedback, Nov 10 2026): Opti's
   1-minute tour, one video for the whole course, in a "Start here"
   drawer at the very top of the lesson, under the key line. Always shown (one course-wide
   file, committed with the layer), with a poster so the card is never
   blank before the video loads. ── */
function buildHowTo() {
  if (document.querySelector('.g3-start') || !(document.body.classList.contains('g3-teaching') || DATA.howto)) return;
  var src = window.G3_HOWTO_SRC || 'assets/video/g3ela-howto.mp4';
  var poster = window.G3_HOWTO_POSTER || 'assets/video/g3ela-howto.jpg';
  var card = document.createElement('details'); card.className = 'g3-start';
  card.innerHTML = '<summary class="g3-start-bar"><span class="g3-start-play" aria-hidden="true">▶</span>' +
    '<span class="g3-start-txt"><span class="g3-start-k">Start here</span>' +
    '<span class="g3-start-t">Watch how to use your lesson · 1 minute</span></span>' +
    '<span class="g3-start-face" aria-hidden="true">' + owlSVG('opti', 46) + '</span>' +
    '<span class="g3-start-chev" aria-hidden="true">▾</span></summary>' +
    '<div class="g3-howto"><video class="g3-howto-v" controls preload="metadata" playsinline></video></div>';
  var v = card.querySelector('video');
  v.poster = poster;
  v.addEventListener('play', function () { audioStopAll(); });
  v.src = src;
  card.addEventListener('toggle', function () { if (!card.open) { try { v.pause(); } catch (e) {} } });
  var key = document.querySelector('.g3-tapkey') || document.querySelector('.spk-hd, .header');
  if (key && key.parentNode) key.parentNode.insertBefore(card, key.nextSibling);
  else document.body.insertBefore(card, document.body.firstChild);
}

/* ══════════════════════════════════════════════════════════════
   SEED IDEAS, the Writer's Workshop brainstorm tool (Semester Refresh 1,
   Bethany Dec 16 2026). Replaces "list 4 moments, circle or star one"
   in a plain text box with a real tool, one step at a time:
     Step 1  Too big or just right?  Clara's topics, one at a time.
     Step 2  List your small moments  (6 rows, at least 4)
     Step 3  Star one                 (tap ☆ on a row)
     Step 4  Why did you pick it?     (one short box)
   Everything is written into #journal-writing (hidden, still gathered and
   still saved by the page), so My Work and Canvas get one clean block.
   The list and the pick live in one shared key, oao.g3ela.seed, so later
   lessons of the personal narrative show "Your small moment"
   (buildSeedCarry) and Plan day can start from it.
   DATA.seed = { sort:[{t, big:true|false, why}], min:4, rows:6 }
   ══════════════════════════════════════════════════════════════ */
var SEED_KEY = 'oao.g3ela.seed';
function seedState() {
  var st = Sparkle.get(SEED_KEY, null);
  if (!st || !st.ideas) st = { ideas: [], pick: -1, why: '', lid: LID };
  return st;
}
function seedText(st) {
  var out = 'My small moments:\n', n = 0;
  st.ideas.forEach(function (t) { if (t && t.trim()) { n++; out += n + '. ' + t.trim() + '\n'; } });
  if (st.pick >= 0 && st.ideas[st.pick] && st.ideas[st.pick].trim()) {
    out += '\n⭐ My pick: ' + st.ideas[st.pick].trim() + '\n';
    if (st.why && st.why.trim()) out += 'Why I picked it: ' + st.why.trim() + '\n';
  }
  return n ? out.trim() : '';
}
function buildSeed3() {
  var host = document.querySelector('.g3-seed-listhost') || document.querySelector('.g3-seed'); if (!host) return;
  var sortHost = document.querySelector('.g3-seed-sorthost');
  var box = document.getElementById('journal-writing'); if (!box) return;
  var S = DATA.seed || {}, ROWS = S.rows || 6, MIN = S.min || 4;
  var st = seedState();
  while (st.ideas.length < ROWS) st.ideas.push('');
  st.lid = LID;
  var SK = 'oao.g3ela.seedsort.' + LID, sorted = Sparkle.get(SK, null) || { i: 0 };
  var sort = S.sort || [];

  /* the plain box, its label and prompt stay in the page (saved + gathered) but out of sight */
  var act = box.closest('.activity');
  [box, box.previousElementSibling, act && act.querySelector('.textbox-prompt')].forEach(function (el) {
    if (el && (el === box || el.classList.contains('journal-label') || el.classList.contains('textbox-prompt'))) { el.hidden = true; el.classList.add('g3-seed-hidden'); }
  });

  /* two hosts in the page, each led by its own heading, so each is its own step in one-step-at-a-time */
  if (sortHost) {
    if (sort.length) sortHost.innerHTML = '<div class="g3-seed-part g3-seed-sort"><div class="g3-seed-sortplay" aria-live="polite"></div></div>';
    else { sortHost.hidden = true; var sh = sortHost.previousElementSibling; if (sh && sh.classList.contains('g3-seed-title')) sh.hidden = true; }
  }
  var who = (typeof profile === 'function' && profile() && profile().name) ? profile().name : '';
  var mine = who ? esc(who) + '’s small moments' : 'My small moments';
  var clara = (S.claraList || []).length ? '<details class="g3-seed-clara"' + (window.innerWidth > 760 ? ' open' : '') + '><summary class="g3-seed-clara-k">👀 Clara’s page</summary><ol>' +
      S.claraList.map(function (t) { var x = t.charAt(0) === '~', st0 = t.charAt(0) === '*', w = (x || st0) ? t.slice(1) : t; return '<li>' + (x ? '<s>' + esc(w) + '</s>' : st0 ? '<b>⭐ ' + esc(w) + '</b>' : esc(w)) + '</li>'; }).join('') + '</ol></details>' : '';
  host.innerHTML =
    '<div class="g3-mypage">' +
      '<div class="g3-seed-part g3-seed-list g3-mine"><div class="g3-mypage-h">✏️ ' + mine + '</div>' +
      '<p class="g3-seed-tip">One moment on each line. Small is good: one day, one place, one feeling.</p>' +
      '<ol class="g3-seed-rows"></ol><p class="g3-seed-count" aria-live="polite"></p></div>' + clara + '</div>' +
    '<div class="g3-seed-part g3-seed-whypart g3-mine" hidden><div class="g3-seed-h">Why did you pick it?</div>' +
      '<p class="g3-seed-picked"></p>' +
      '<textarea class="g3-seed-why" rows="2" maxlength="240" placeholder="I picked it because I remember how I felt..." aria-label="Why did you pick this moment?"></textarea>' +
      '<p class="g3-seed-done" aria-live="polite"></p></div>';

  var play = (sortHost || host).querySelector('.g3-seed-sortplay'), rows = host.querySelector('.g3-seed-rows'),
      count = host.querySelector('.g3-seed-count'), whyPart = host.querySelector('.g3-seed-whypart'),
      why = host.querySelector('.g3-seed-why'), picked = host.querySelector('.g3-seed-picked'),
      done = host.querySelector('.g3-seed-done');

  function save() {
    Sparkle.set(SEED_KEY, st);
    var t = seedText(st);
    if (box.value !== t) { box.value = t; box.dispatchEvent(new Event('input', { bubbles: true })); }
  }

  /* step 1: Clara's topics, one at a time */
  function paintSort(msg, ok) {
    if (!play) return;
    if (sorted.i >= sort.length) {
      play.innerHTML = '<div class="g3-finish">✓ You sorted all ' + sort.length + '. Small moments make the best stories. Now list yours.</div>';
      return;
    }
    var it = sort[sorted.i];
    play.innerHTML = '<p class="g3-seed-step">Idea ' + (sorted.i + 1) + ' of ' + sort.length + '</p>' +
      '<p class="g3-seed-topic">“' + esc(it.t) + '”</p>' +
      '<div class="g3-opts g3-seed-opts"><button type="button" class="g3-opt-btn" data-big="1">Too big</button>' +
      '<button type="button" class="g3-opt-btn" data-big="0">Just right</button></div>' +
      (msg ? '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>' : '');
    play.querySelectorAll('.g3-opt-btn').forEach(function (b) {
      b.onclick = function () {
        var big = b.getAttribute('data-big') === '1';
        if (big === !!it.big) {
          sorted.i++; Sparkle.set(SK, sorted);
          try { wgSfx(sorted.i >= sort.length ? 'win' : 'chime'); } catch (e) {}
          paintSort('✓ ' + esc(it.why), true);
        } else {
          try { wgSfx('bonk'); } catch (e) {}
          paintSort(esc(it.miss || (it.big ? 'Look again. Does this idea have lots of moments inside it?' : 'Look again. Is this one day, one place, one feeling?')), false);
        }
      };
    });
  }

  /* steps 2 and 3: the list, with a star on each row */
  function paintRows() {
    rows.innerHTML = '';
    st.ideas.forEach(function (t, i) {
      var li = document.createElement('li'); li.className = 'g3-seed-row' + (st.pick === i ? ' is-pick' : '');
      var inp = document.createElement('input');
      inp.type = 'text'; inp.className = 'g3-seed-in'; inp.maxLength = 90; inp.value = t;
      inp.placeholder = i === 0 ? 'The time I...' : (i === 1 ? 'The day my...' : '');
      inp.setAttribute('aria-label', 'Small moment ' + (i + 1));
      inp.oninput = function () { st.ideas[i] = inp.value; if (!inp.value.trim() && st.pick === i) st.pick = -1; save(); paintCount(); };
      var star = document.createElement('button');
      star.type = 'button'; star.className = 'g3-seed-star';
      star.setAttribute('aria-pressed', st.pick === i ? 'true' : 'false');
      star.setAttribute('aria-label', 'Star moment ' + (i + 1));
      star.innerHTML = st.pick === i ? '<span aria-hidden="true">⭐</span> Starred' : '<span aria-hidden="true">☆</span> Star it';
      star.disabled = !t.trim();
      star.onclick = function () {
        if (!st.ideas[i].trim()) return;
        st.pick = (st.pick === i) ? -1 : i; save(); paintRows();
        if (st.pick >= 0) setTimeout(function () { why.focus({ preventScroll: false }); }, 60);
      };
      li.appendChild(inp); li.appendChild(star); rows.appendChild(li);
    });
    paintCount();
  }
  function paintCount() {
    var n = st.ideas.filter(function (t) { return t && t.trim(); }).length;
    rows.querySelectorAll('.g3-seed-star').forEach(function (s, i) { s.disabled = !(st.ideas[i] || '').trim(); });
    if (n < MIN) count.textContent = n + ' of ' + MIN + ' moments listed. Keep going!';
    else if (st.pick < 0) count.textContent = n + ' moments listed. Now tap Star it next to the one with the most feeling.';
    else count.textContent = '⭐ You starred a moment. Now tell why below.';
    count.className = 'g3-seed-count' + (n >= MIN ? ' ok' : '');
    var showWhy = st.pick >= 0 && (st.ideas[st.pick] || '').trim();
    whyPart.hidden = !showWhy;
    if (showWhy) picked.innerHTML = '<b>⭐ Your moment:</b> ' + esc(st.ideas[st.pick].trim());
    paintDone();
  }
  var checkHost = document.querySelector('.g3-seed-checkhost');
  function paintDone() {
    var n = st.ideas.filter(function (t) { return t && t.trim(); }).length;
    done.textContent = (n >= MIN && st.pick >= 0 && st.why.trim()) ? '✓ ' + (S.doneLine || 'Your seed idea is planted.') : '';
    if (!checkHost) return;   /* step 5: the checklist ticks itself from the work above */
    var items = [[n >= MIN, 'I listed at least ' + MIN + ' small moments.'], [st.pick >= 0, 'I starred the one with the most feeling.'], [!!(st.why || '').trim(), 'I told why I picked it.']];
    var all = items.every(function (x) { return x[0]; });
    var fresh = false;
    if (all) fresh = g3NbSave({ lid: LID, title: S.pageTitle || 'My small moments', text: seedText(st) });
    checkHost.innerHTML = '<ul class="g3-seed-checks">' + items.map(function (x) { return '<li class="' + (x[0] ? 'ok' : '') + '"><span aria-hidden="true">' + (x[0] ? '✅' : '⬜') + '</span> ' + x[1] + '</li>'; }).join('') + '</ul>' +
      (all ? '<p class="g3-seed-next">' + esc(S.next || '') + '</p>' : '<p class="g3-seed-notyet">Not done yet? Tap Back to finish the step with a white box.</p>') +
      g3NbShelf(all ? LID : null, fresh);
  }
  why.value = st.why || '';
  why.oninput = function () { st.why = why.value; save(); paintDone(); };

  paintSort(); paintRows();
  if (seedText(st)) save();
}

/* layer_wk06: after the narrative (friendly letter and on), the day's earlier notebook pages come back on their own. */
function buildPageCarry(box) {
  var act = box.closest('.activity'), body = act && act.querySelector('.activity-body'); if (!body) return;
  var pages = (Sparkle.get(NB_KEY, []) || []).filter(function (p) { return p.lid !== LID && DATA.carryLids.indexOf(String(p.lid)) >= 0; });
  if (!pages.length) return;
  var c = document.createElement('div'); c.className = 'g3-seed-carry g3-page-carry';
  c.innerHTML = '<div class="g3-seed-carry-k">📒 ' + esc(DATA.carryTitle || 'Your writing so far') + '</div><div class="g3-carry-pages">' + pages.map(function (p) {
    return '<div class="g3-carry-page"><b>Lesson ' + esc(p.lid) + ' · ' + esc(p.title) + '</b><p>' + esc(p.text).replace(/\n/g, '<br>') + '</p></div>'; }).join('') + '</div>' +
    '<p class="g3-seed-carry-note">This only remembers work done on this computer.</p>';
  var hostEl = body.querySelector('.g3-carry-host'); if (hostEl) hostEl.appendChild(c); else body.insertBefore(c, body.firstChild);
}

/* Later lessons of the personal narrative: the starred moment comes back. */
function buildSeedCarry() {
  if (document.querySelector('.g3-seed')) return;
  var box = document.getElementById('journal-writing') || document.getElementById('journal-wp'); if (!box || document.querySelector('.g3-seed-carry')) return;
  var arc = writingArc(LESSON.week); if (arc && arc.weeks[0] !== 1 && DATA.carryLids && DATA.carryLids.length) return buildPageCarry(box);   /* layer_wk06 */
  if (!arc || arc.weeks[0] !== 1) return;
  var st = Sparkle.get(SEED_KEY, null); if (!st || st.pick < 0 || !st.ideas || !(st.ideas[st.pick] || '').trim()) return;
  var act = box.closest('.activity'), body = act && act.querySelector('.activity-body'); if (!body) return;
  var c = document.createElement('div'); c.className = 'g3-seed-carry';
  var others = st.ideas.filter(function (t, i) { return i !== st.pick && t && t.trim(); });
  c.innerHTML = '<div class="g3-seed-carry-k">⭐ Your small moment</div>' +
    '<p class="g3-seed-carry-t">' + esc(st.ideas[st.pick].trim()) + '</p>' +
    (st.why ? '<p class="g3-seed-carry-why"><b>Why you picked it:</b> ' + esc(st.why) + '</p>' : '') +
    (others.length ? '<details class="g3-seed-carry-more"><summary>Your other ideas (' + others.length + ')</summary><ul>' +
      others.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ul></details>' : '') +
    '<p class="g3-seed-carry-note">From Lesson ' + esc(st.lid || '') + '. This only remembers work done on this computer.</p>';
  var pages = (Sparkle.get(NB_KEY, []) || []).filter(function (p) { return p.lid !== LID && p.lid !== st.lid && (DATA.carryLids ? DATA.carryLids.indexOf(String(p.lid)) >= 0 : String(p.lid).split('.')[0] === String(LESSON.week)); });
  if (pages.length) c.innerHTML += '<div class="g3-carry-pages">' + pages.map(function (p) {
    return '<div class="g3-carry-page"><b>Lesson ' + esc(p.lid) + ' · ' + esc(p.title) + '</b><p>' + esc(p.text).replace(/\n/g, '<br>') + '</p></div>'; }).join('') + '</div>';
  var hostEl = body.querySelector('.g3-carry-host'), goal = body.querySelector('.spk-goal');
  if (hostEl) hostEl.appendChild(c); else if (goal) goal.parentNode.insertBefore(c, goal.nextSibling); else body.insertBefore(c, body.firstChild);
}

/* My Writer's Notebook: each Writer's Workshop day saves its page here (this device only), so the story
   visibly grows across the 5 weeks. g3NbSave returns true the first time a lesson's page is saved. */
var NB_KEY = 'oao.g3ela.nb';
function g3NbSave(page) {
  var L = Sparkle.get(NB_KEY, []) || [], i = L.map(function (x) { return x.lid; }).indexOf(page.lid), first = i < 0;
  page.t = Date.now(); if (first) L.push(page); else L[i] = page;
  Sparkle.set(NB_KEY, L); return first;
}
function g3NbShelf(nowLid, fresh) {
  var L = Sparkle.get(NB_KEY, []) || []; if (!L.length) return '';
  return '<div class="g3-nb' + (fresh ? ' fresh' : '') + '"><div class="g3-nb-h">📒 My Writer’s Notebook' + (fresh ? ' <span class="g3-nb-saved">Page saved!</span>' : '') + '</div><div class="g3-nb-row">' +
    L.map(function (p) {
      return '<details class="g3-nb-page' + (p.lid === nowLid ? ' now' : '') + '"><summary><span class="g3-nb-l">Lesson ' + esc(p.lid) + '</span><b>' + esc(p.title) + '</b></summary><div class="g3-nb-text">' + esc(p.text).replace(/\n/g, '<br>') + '</div></details>';
    }).join('') + '<div class="g3-nb-page next" aria-hidden="true"><span class="g3-nb-l">Next</span><b>Your next page</b></div></div>' +
    '<p class="g3-nb-note">Your notebook remembers your pages on this computer.</p></div>';
}

/* ══════════════════════════════════════════════════════════════
   SEMESTER REFRESH LOOK (Refresh 1, Dec 2026). On only when the
   lesson's DATA has "refresh": 1, so older weeks are untouched until
   they are refreshed.
     - the open activity's "What to do" line sticks under the tab bar,
       with the activity's name on it, so the direction is always on
       screen while you work a step
     - Back / Step N of M / Next sticks to the bottom of the screen
     - each activity's leading emoji moves into one round icon chip
     - a new step scrolls so its direction sits right under the tabs
   ══════════════════════════════════════════════════════════════ */
function buildRefresh() {
  if (!DATA.refresh) return;
  document.body.classList.add('g3-r1');
  /* the 5-week path (.g3-arc) replaces the older "What you are writing" card, so the card leaves the page (not just hidden: a hidden block would still be an empty step) */
  document.querySelectorAll('.tab-panel .activity').forEach(function (a) { if (a.querySelector('.g3-arc')) a.querySelectorAll('.spk-goal, .spk-write-tools, .spk-wc').forEach(function (g) { g.remove(); }); });
  var EMO = /^\s*((?:\p{Extended_Pictographic}️?‍?)+)\s*/u;
  document.querySelectorAll('.tab-panel .activity').forEach(function (a) {
    var head = a.querySelector(':scope > .activity-head'), t = head && head.querySelector('.activity-title');
    if (!t || head.querySelector('.g3-r1-ico')) return;
    var num = head.querySelector('.activity-num');
    var tn = t.firstChild, m = tn && tn.nodeType === 3 ? EMO.exec(tn.nodeValue) : null;
    var keepNum = num && !/^[0-9A-Z]{1,2}$/.test(num.textContent.trim());   /* a picture chip (✍️) stays */
    if (keepNum) { if (m) tn.nodeValue = tn.nodeValue.replace(m[0], ''); num.classList.add('g3-r1-ico'); return; }
    var ico = document.createElement('span'); ico.className = 'g3-r1-ico'; ico.setAttribute('aria-hidden', 'true');
    ico.textContent = m ? m[1] : '✦';
    if (m) tn.nodeValue = tn.nodeValue.replace(m[0], '');
    head.insertBefore(ico, head.firstChild);
  });
  /* the sticky direction says which activity it belongs to */
  document.querySelectorAll('.tab-panel .g3-do, .tab-panel .g3-todo').forEach(function (d) {
    var box = d.closest('.activity, .spk-card'), t = box && box.querySelector('.activity-title, .spk-card-title');
    /* the Reading Road gets a picture in its chip (a white ✦ on a white chip showed as an empty circle) */
  setTimeout(function () { var rn = document.querySelector('.spk-journey .spk-card-num'); if (rn && rn.textContent.trim() === '✦') rn.textContent = '🗺️'; }, 0);
  /* one activity at a time only where the tab is long: Word Study, Reading, Assignment. Warm-Up is short, so it
     shows whole (Bethany, Dec 17 2026). onestep.js skips a panel marked data-os-all. */
  var wu = document.getElementById('tab-warmup'); if (wu) wu.setAttribute('data-os-all', '1');
  /* no activity-name label on the strip: the card title sits right above it (say it once) */
  });
  function stick() {
    var tb = document.querySelector('.tab-bar'), h = 0;
    if (tb) h = (parseFloat(getComputedStyle(tb).top) || 0) + tb.offsetHeight;
    document.documentElement.style.setProperty('--g3-stick', Math.round(h) + 'px');
  }
  /* one direction per step: in an activity split by step headings (Writer's Workshop), the sticky strip shows the
     CURRENT step's own direction (the line under its heading), so the strip always says exactly what to do now */
  function stepStrips() {
    if (!document.body.classList.contains('os-on')) return;
    document.querySelectorAll('.tab-panel .activity').forEach(function (a) {
      var heads = a.querySelectorAll('.g3-seed-title'), strip = a.querySelector('.g3-do'); if (!heads.length || !strip) return;
      if (strip._def === undefined) { strip._def = strip.innerHTML; strip._lab = strip.getAttribute('data-act') || ''; }
      /* the step's heading is the last heading at or before the first thing showing (a long step can run
         on past its heading, and then the strip keeps that step's direction) */
      var first = [].filter.call(a.querySelectorAll('.activity-body > *'), function (el) { return el.classList.contains('os-part') && !el.classList.contains('os-hide') && !el.classList.contains('g3-do') && el.offsetParent && el.offsetHeight; })[0], vis = null;
      if (first) [].forEach.call(heads, function (h) { if (h === first || (h.compareDocumentPosition(first) & Node.DOCUMENT_POSITION_FOLLOWING)) vis = h; });
      var say = vis && vis.nextElementSibling && vis.nextElementSibling.classList.contains('g3-ww-say') ? vis.nextElementSibling : null;
      if (say) { strip.innerHTML = '<b>What to do:</b> ' + say.innerHTML; strip.setAttribute('data-act', vis.textContent.trim()); strip.classList.add('g3-stepdo'); }
      else { strip.innerHTML = strip._def; strip.removeAttribute('data-act'); strip.classList.remove('g3-stepdo'); }
    });
  }
  document.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('.os-next, .os-back, .tab-btn')) setTimeout(stepStrips, 150); }, true);
  setTimeout(stepStrips, 1500); window.addEventListener('load', function () { setTimeout(stepStrips, 1600); });
  /* Changing tabs always starts at the very top of the page (Bethany, Dec 17 2026): the banner, the Start here video
     and the tabs, not the middle of the page. Held for a moment so later layout shifts (steps opening, the intro
     folding) can't pull it down; a student who scrolls in that moment wins. In Canvas the frame asks Canvas to
     scroll up too. */
  var topHold = 0;
  function pageTop() {
    var my = ++topHold, moved = false;
    function stop() { moved = true; }
    window.addEventListener('wheel', stop, { once: true, passive: true });
    window.addEventListener('touchstart', stop, { once: true, passive: true });
    function go() { if (my === topHold && !moved) window.scrollTo(0, 0); }
    go(); requestAnimationFrame(go); [60, 180, 400, 800].forEach(function (t) { setTimeout(go, t); });
    try { if (window.parent && window.parent !== window) { window.parent.postMessage(JSON.stringify({ subject: 'lti.scrollToTop' }), '*'); window.parent.postMessage({ subject: 'lti.scrollToTop' }, '*'); } } catch (e) {}
  }
  window.oaoGoTabTop = function () { if (window.__oaoRestoringTab) return; pageTop(); };
  document.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('.tab-btn, .tab-next-btn, .tab-next-wrap button')) setTimeout(pageTop, 0); }, true);
  stick(); window.addEventListener('resize', stick); window.addEventListener('load', function () { setTimeout(stick, 700); });
  /* Next / Back: land with the step's direction right under the tabs */
  document.addEventListener('click', function (e) {
    var b = e.target && e.target.closest && e.target.closest('.os-next, .os-back'); if (!b) return;
    var act = b.closest('.os-act'); if (!act) return;
    setTimeout(function () {
      var open = act.classList.contains('os-open') ? act : document.querySelector('.tab-panel.active .os-open'); if (!open) return;
      var y = open.getBoundingClientRect().top + window.pageYOffset - (parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--g3-stick')) || 0) - 10;
      if (Math.abs(window.pageYOffset - y) > 40) window.scrollTo({ top: Math.max(0, y), behavior: 'smooth' });
    }, 60);
  }, true);
}

/* ── OAOFrame: what part of the lesson is on the student's screen, even inside Canvas (10 Nov 2026) ──
   Canvas can show a lesson in one tall iframe: the CANVAS page scrolls, not the lesson, so position:fixed lands at the
   bottom of the lesson and scroll events never fire. Strips of invisible markers down the page + IntersectionObserver
   (which measures against the real browser window, cross-origin too) tell us which band of the lesson is visible.
   OAOFrame.tall() is true in that case; OAOFrame.vis() = {top, bottom} of the visible band in page coordinates;
   OAOFrame.on(fn) calls fn whenever it changes. Outside a tall frame: {top: scrollY, bottom: scrollY + innerHeight}. */
window.OAOFrame = window.OAOFrame || (function () {
  var subs = [], tall = false, box = null, io = null, rects = {}, V = null, STRIP = 80, t = 0;
  function isTall() { try { if (window.top === window.self) return false; } catch (e) {} return document.documentElement.scrollHeight <= innerHeight + 8; }
  function fire() { subs.forEach(function (f) { try { f(vis()); } catch (e) {} }); }
  function vis() { return tall && V ? V : { top: window.scrollY, bottom: window.scrollY + innerHeight }; }
  function calc() { var top = 1e9, bot = -1; for (var k in rects) { var r = rects[k]; if (r) { top = Math.min(top, r[0]); bot = Math.max(bot, r[1]); } } V = bot < 0 ? null : { top: top, bottom: bot }; fire(); }
  function setup() {
    if (io) { io.disconnect(); io = null; } if (box) { box.remove(); box = null; } rects = {};   /* measure without our own markers */
    var was = tall; tall = isTall(); document.documentElement.classList.toggle('oao-tall', tall);
    if (!tall || !('IntersectionObserver' in window)) { if (was !== tall) fire(); return; }
    var H = Math.max(document.body.scrollHeight, innerHeight) - 2, n = Math.ceil(H / STRIP), th = [0, .25, .5, .75, 1];
    box = document.createElement('div'); box.setAttribute('aria-hidden', 'true');
    box.style.cssText = 'position:absolute;left:0;top:0;width:1px;height:' + H + 'px;pointer-events:none;visibility:hidden;z-index:-1';
    io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { var i = e.target._i, y0 = i * STRIP; rects[i] = e.isIntersecting ? [y0 + (e.intersectionRect.top - e.boundingClientRect.top), y0 + (e.intersectionRect.bottom - e.boundingClientRect.top)] : null; });
      calc();
    }, { threshold: th });
    for (var i = 0; i < n; i++) { var s = document.createElement('div'); s._i = i; s.style.cssText = 'position:absolute;left:0;width:1px;top:' + (i * STRIP) + 'px;height:' + Math.min(STRIP, H - i * STRIP) + 'px'; box.appendChild(s); io.observe(s); }
    document.body.appendChild(box);
    if (was !== tall) fire();
  }
  function later() { clearTimeout(t); t = setTimeout(setup, 250); }
  addEventListener('resize', later); addEventListener('load', later);
  if (window.ResizeObserver) { try { new ResizeObserver(later).observe(document.documentElement); } catch (e) {} }
  if (document.readyState !== 'loading') later(); else document.addEventListener('DOMContentLoaded', later);
  addEventListener('scroll', fire, { passive: true });
  return { tall: function () { return tall; }, vis: vis, on: function (f) { subs.push(f); } };
})();


/* ══════════════════════════════════════════════════════════════
   SEMESTER REFRESH v3 (Dec 2026). Everything here is OFF unless the
   lesson's DATA asks for it, and everything saved stays on this device
   (localStorage / IndexedDB). Nothing is sent anywhere.
     studio    Writer's Studio on a writing box (toolbar, Hear your writing,
               Say it, Opti's glasses, stronger words, before and after)
     demo      "Watch Opti show you how": an on-page presentation
     since     "Since last time" card + tap predictions + missed-word review
     pinup     Pin It Up, a sequencing minigame on the bulletin board
     record    record / play / save your reading, first vs latest
     wsprog    My Word Study Week (first tries) + one line in Copy my work
     helper    Opti floats beside the page; tap him for a hint about what is on screen
   ══════════════════════════════════════════════════════════════ */

/* ── where the student is looking, even inside Canvas's tall iframe (OAOFrame, from G5 math) ── */
function g3View() {
  var tall = !!(window.OAOFrame && OAOFrame.tall());
  if (tall) { var v = OAOFrame.vis(); return { top: v.top, h: v.bottom - v.top, tall: true }; }
  return { top: window.pageYOffset, h: window.innerHeight, tall: false };
}
function g3Speak(text, onWord, onEnd) {
  if (!('speechSynthesis' in window)) { if (onEnd) onEnd(); return null; }
  speechSynthesis.cancel();
  var u = new SpeechSynthesisUtterance(text);
  var vs = speechSynthesis.getVoices(), pref = [/Natural/i, /Aria/i, /Jenny/i, /Samantha/i, /Google US English/i, /Zira/i];
  var en = vs.filter(function (v) { return /^en(-|_)US/i.test(v.lang); });
  for (var i = 0; i < pref.length && !u.voice; i++) { var hit = en.filter(function (v) { return pref[i].test(v.name); })[0]; if (hit) u.voice = hit; }
  if (!u.voice && en[0]) u.voice = en[0];
  u.rate = 0.9; u.pitch = 1.05;
  if (onWord) u.onboundary = function (e) { if (e.name === 'word' || e.name === undefined) onWord(e.charIndex); };
  u.onend = u.onerror = function () { if (onEnd) onEnd(); };
  speechSynthesis.speak(u);
  return u;
}
function g3Words(text) { var out = [], re = /\S+/g, m; while ((m = re.exec(text))) out.push({ w: m[0], i: m.index }); return out; }

/* ═════════ Writer's Studio ═════════ */
var G3_TIRED = {
  big: [['enormous', 'an enormous bulletin board'], ['huge', 'a huge wave'], ['giant', 'a giant pancake'], ['gigantic', 'a gigantic dog']],
  small: [['tiny', 'a tiny bird'], ['little', 'a little nest'], ['teeny', 'a teeny bug']],
  good: [['great', 'a great day'], ['wonderful', 'a wonderful surprise'], ['kind', 'a kind friend'], ['tasty', 'a tasty pancake']],
  bad: [['awful', 'an awful smell'], ['terrible', 'a terrible storm'], ['scary', 'a scary noise']],
  said: [['shouted', '“Look!” he shouted.'], ['whispered', 'She whispered a secret.'], ['asked', '“Why?” I asked.'], ['laughed', '“Ha!” Dad laughed.'], ['cried', '“Help!” she cried.']],
  went: [['ran', 'I ran outside.'], ['hurried', 'We hurried home.'], ['walked', 'I walked to the door.'], ['raced', 'He raced down the hall.']],
  got: [['grabbed', 'I grabbed my coat.'], ['found', 'I found a shell.'], ['picked up', 'I picked up the bird.']],
  happy: [['glad', 'I was glad to see her.'], ['excited', 'I was excited to go.'], ['proud', 'I felt proud.'], ['thrilled', 'She was thrilled!']],
  sad: [['upset', 'I was upset.'], ['gloomy', 'a gloomy day'], ['heartbroken', 'He was heartbroken.']],
  scared: [['afraid', 'I was afraid of the dark.'], ['nervous', 'My hands felt nervous.'], ['frightened', 'The cat looked frightened.']],
  nice: [['friendly', 'a friendly neighbor'], ['kind', 'a kind nurse'], ['gentle', 'a gentle voice']],
  fun: [['exciting', 'an exciting ride'], ['silly', 'a silly game'], ['amazing', 'an amazing trip']],
  looked: [['stared', 'I stared at the bird.'], ['peeked', 'I peeked under the bed.'], ['noticed', 'I noticed a crack.']],
  very: [['really', 'really fast'], ['super', 'super loud']],
  things: [['toys', 'my toys'], ['tools', 'Dad’s tools'], ['clothes', 'my clothes']],
  stuff: [['toys', 'my toys'], ['snacks', 'our snacks'], ['books', 'my books']]
};
var G3_GLASS_Q = {
  capital: 'Does this sentence start with a capital letter?',
  endmark: 'How does this sentence end? Does it need a period, a question mark or an exclamation point?',
  i: 'When you write about yourself, how do you write the word I?',
  andthen: 'You used “and then” a lot. Could some of these start new sentences?',
  repeat: 'You used this word three times or more. Could you use a different word for one of them?',
  samestart: 'These sentences start the same way. Could you start one a different way?',
  long: 'This sentence is very long. Is it really two sentences?'
};
var G3_STOP = /^(the|and|then|that|this|with|they|were|have|from|when|what|there|their|very|just|into|your|said|went|was|for|but|she|her|his|him|you|are|had|not|all|our|one|two|got|out|saw)$/i;
function g3Glasses(text, rules) {
  var marks = [], on = {}; (rules || []).forEach(function (r) { on[r] = 1; });
  var sents = [], re = /[^.!?\n]+[.!?]*["”’]?/g, m;
  while ((m = re.exec(text))) { var s = m[0], lead = s.match(/^\s*/)[0].length; if (s.trim()) sents.push({ t: s.trim(), i: m.index + lead, end: m.index + s.replace(/\s+$/, '').length }); }
  sents.forEach(function (s, k) {
    var fw = s.t.match(/^["“‘(]*([A-Za-z]+)/);
    if (on.capital && fw && /^[a-z]/.test(fw[1])) { var off = s.t.indexOf(fw[1]); marks.push({ a: s.i + off, b: s.i + off + fw[1].length, r: 'capital' }); }
    if (on.endmark && !/[.!?]["”’]?$/.test(s.t)) { var lw = s.t.match(/(\S+)$/); if (lw) marks.push({ a: s.end - lw[1].length, b: s.end, r: 'endmark' }); }
    if (on.long && s.t.split(/\s+/).length > 25) { var f = s.t.match(/^\S+/)[0]; marks.push({ a: s.i, b: s.i + f.length, r: 'long' }); }
  });
  if (on.i) { var ri = /(^|[^A-Za-z’'])(i)(?=$|[^A-Za-z’'])/g; while ((m = ri.exec(text))) marks.push({ a: m.index + m[1].length, b: m.index + m[1].length + 1, r: 'i' }); }
  if (on.andthen) { var at = [], ra = /\band then\b/gi; while ((m = ra.exec(text))) at.push({ a: m.index, b: m.index + m[0].length, r: 'andthen' }); if (at.length >= 2) marks = marks.concat(at); }
  if (on.repeat) {
    var cnt = {}, rw = /[A-Za-z’']+/g, ws = [];
    while ((m = rw.exec(text))) { var w = m[0].toLowerCase(); if (w.length < 4 || G3_STOP.test(w)) continue; ws.push({ w: w, a: m.index, b: m.index + m[0].length }); cnt[w] = (cnt[w] || 0) + 1; }
    ws.forEach(function (x) { if (cnt[x.w] >= 3) marks.push({ a: x.a, b: x.b, r: 'repeat', w: x.w }); });
  }
  if (on.samestart) {
    for (var k = 0; k + 2 < sents.length; k++) {
      var f0 = (sents[k].t.match(/^[A-Za-z]+/) || [''])[0].toLowerCase();
      if (f0 && [1, 2].every(function (d) { return ((sents[k + d].t.match(/^[A-Za-z]+/) || [''])[0].toLowerCase() === f0); })) {
        [0, 1, 2].forEach(function (d) { marks.push({ a: sents[k + d].i, b: sents[k + d].i + f0.length, r: 'samestart' }); });
      }
    }
  }
  marks.sort(function (x, y) { return x.a - y.a || y.b - x.b; });
  var out = [], last = -1; marks.forEach(function (x) { if (x.a >= last) { out.push(x); last = x.b; } });
  return out;
}
function g3MarkHTML(text, marks, cls) {
  var h = '', p = 0;
  marks.forEach(function (x, n) { h += esc(text.slice(p, x.a)) + '<mark class="' + cls + '" data-n="' + n + '" tabindex="0" role="button">' + esc(text.slice(x.a, x.b)) + '</mark>'; p = x.b; });
  return (h + esc(text.slice(p))).replace(/\n/g, '<br>');
}
function g3Diff(a, b) {   /* word-level LCS: [{t, k:'same'|'del'|'add'}] */
  var A = a.split(/(\s+)/).filter(Boolean), B = b.split(/(\s+)/).filter(Boolean), n = A.length, m = B.length;
  if (n * m > 400000) return [{ t: a, k: 'del' }, { t: ' ', k: 'same' }, { t: b, k: 'add' }];
  var L = []; for (var i = 0; i <= n; i++) { L.push(new Array(m + 1).fill(0)); }
  for (i = n - 1; i >= 0; i--) for (var j = m - 1; j >= 0; j--) L[i][j] = A[i] === B[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
  var out = []; i = 0; j = 0;
  while (i < n && j < m) { if (A[i] === B[j]) { out.push({ t: A[i], k: 'same' }); i++; j++; } else if (L[i + 1][j] >= L[i][j + 1]) { out.push({ t: A[i++], k: 'del' }); } else { out.push({ t: B[j++], k: 'add' }); } }
  while (i < n) out.push({ t: A[i++], k: 'del' }); while (j < m) out.push({ t: B[j++], k: 'add' });
  return out;
}
function mountStudio(ta, cfg) {
  if (!ta || ta._studio) return; ta._studio = 1; cfg = cfg || {};
  var KEY = 'oao.g3ela.st.' + LID + '.' + ta.id;
  var wrap = document.createElement('div'); wrap.className = 'g3-st';
  var tools = [['bold', '<b>B</b>', 'Bold'], ['italic', '<i>I</i>', 'Italic'], ['underline', '<u>U</u>', 'Underline'], ['insertUnorderedList', '•&nbsp;List', 'Bulleted list'], ['undo', '↶', 'Undo'], ['redo', '↷', 'Redo']];
  wrap.innerHTML = '<div class="g3-st-bar" role="toolbar" aria-label="Writing tools">' +
    tools.map(function (t) { return '<button type="button" class="g3-st-b" data-cmd="' + t[0] + '" aria-label="' + t[2] + '" title="' + t[2] + '">' + t[1] + '</button>'; }).join('') +
    '<button type="button" class="g3-st-b g3-st-size" aria-label="Make the words bigger" title="Bigger words">A<span>A</span></button>' +
    '<span class="g3-st-wc" aria-live="polite">0 words</span></div>' +
    '<div class="g3-st-ed" contenteditable="true" spellcheck="true" lang="en" role="textbox" aria-multiline="true" aria-label="' + esc(cfg.label || 'Your writing') + '" data-ph="' + esc(ta.getAttribute('placeholder') || 'Start writing here...') + '"></div>' +
    '<div class="g3-st-read" hidden aria-live="off"></div>' +
    '<div class="g3-st-row">' +
      '<button type="button" class="g3-st-act g3-st-hear">🔊 Hear your writing</button>' +
      (cfg.mic !== false && (window.SpeechRecognition || window.webkitSpeechRecognition) ? '<button type="button" class="g3-st-act g3-st-mic">🎤 Say it, then fix it</button>' : '') +
      ((cfg.glasses || []).length ? '<button type="button" class="g3-st-act g3-st-gl">👓 Put on Opti’s glasses</button>' : '') +
      (cfg.stronger ? '<button type="button" class="g3-st-act g3-st-sw">💪 Stronger words</button>' : '') +
      (cfg.compare ? '<button type="button" class="g3-st-act g3-st-ba">↔ Before and after</button>' : '') +
    '</div><p class="g3-st-live" aria-live="polite"></p><div class="g3-st-panel" hidden></div>';
  ta.parentNode.insertBefore(wrap, ta); ta.classList.add('g3-seed-hidden'); ta.hidden = true;
  var ed = wrap.querySelector('.g3-st-ed'), wc = wrap.querySelector('.g3-st-wc'), rd = wrap.querySelector('.g3-st-read'),
      live = wrap.querySelector('.g3-st-live'), panel = wrap.querySelector('.g3-st-panel');
  var saved = Sparkle.get(KEY, null);
  if (saved && saved.html) ed.innerHTML = saved.html;
  else if (cfg.startHTML) ed.innerHTML = cfg.startHTML;
  else if (ta.value) ed.innerHTML = esc(ta.value).replace(/\n/g, '<br>');
  function text() {
    var c = ed.cloneNode(true);
    c.querySelectorAll('li').forEach(function (li) { li.insertBefore(document.createTextNode('• '), li.firstChild); li.appendChild(document.createTextNode('\n')); });
    c.querySelectorAll('br').forEach(function (b) { b.replaceWith('\n'); });
    c.querySelectorAll('div, p').forEach(function (d) { d.insertBefore(document.createTextNode('\n'), d.firstChild); });
    return c.textContent.replace(/\u00a0/g, ' ').replace(/\n{3,}/g, '\n\n').trim();
  }
  function sync() {
    var t = text(), n = t ? t.split(/\s+/).length : 0;
    wc.textContent = n + (n === 1 ? ' word' : ' words');
    ed.classList.toggle('empty', !t);
    Sparkle.set(KEY, { html: ed.innerHTML, text: t, t: Date.now() });
    if (ta.value !== t) { ta.value = t; ta.dispatchEvent(new Event('input', { bubbles: true })); }
    if (!panel.hidden && panel._mode) paint(panel._mode);
  }
  ed.addEventListener('input', sync);
  ed.addEventListener('paste', function (e) { e.preventDefault(); var t = (e.clipboardData || window.clipboardData).getData('text'); document.execCommand('insertText', false, t); });
  wrap.querySelectorAll('.g3-st-b[data-cmd]').forEach(function (b) {
    b.addEventListener('mousedown', function (e) { e.preventDefault(); });
    b.addEventListener('click', function () { ed.focus(); document.execCommand(b.getAttribute('data-cmd'), false, null); sync(); });
  });
  var sizes = ['', 'g3-st-big', 'g3-st-bigger'], si = 0;
  wrap.querySelector('.g3-st-size').addEventListener('click', function () { ed.classList.remove(sizes[si]); rd.classList.remove(sizes[si]); si = (si + 1) % 3; if (sizes[si]) { ed.classList.add(sizes[si]); rd.classList.add(sizes[si]); } });

  /* Hear your writing: the browser's voice, each word lights up */
  var hear = wrap.querySelector('.g3-st-hear');
  function stopHear() { if ('speechSynthesis' in window) speechSynthesis.cancel(); rd.hidden = true; ed.hidden = false; hear.textContent = '🔊 Hear your writing'; hear.classList.remove('on'); }
  hear.addEventListener('click', function () {
    if (hear.classList.contains('on')) { stopHear(); return; }
    var t = text(); if (!t) { live.textContent = 'Write something first. Then you can hear it.'; return; }
    if (!('speechSynthesis' in window)) { live.textContent = 'This browser can’t read aloud. Try reading it to yourself in a whisper.'; return; }
    var ws = g3Words(t); rd.innerHTML = ''; var p = 0;
    ws.forEach(function (x, k) { rd.appendChild(document.createTextNode(t.slice(p, x.i))); var s = document.createElement('span'); s.textContent = x.w; s.dataset.i = x.i; rd.appendChild(s); p = x.i + x.w.length; });
    rd.innerHTML = rd.innerHTML.replace(/\n/g, '<br>');
    var spans = rd.querySelectorAll('span');
    ed.hidden = true; rd.hidden = false; hear.textContent = '⏹ Stop'; hear.classList.add('on');
    g3Speak(t, function (ci) { spans.forEach(function (s) { var i = +s.dataset.i; s.classList.toggle('now', ci >= i && ci < i + s.textContent.length); }); }, stopHear);
  });

  /* Say it, then fix it: speech to text */
  var micB = wrap.querySelector('.g3-st-mic'), rec = null;
  if (micB) micB.addEventListener('click', function () {
    if (rec) { rec.stop(); return; }
    var SR = window.SpeechRecognition || window.webkitSpeechRecognition; rec = new SR();
    rec.lang = 'en-US'; rec.interimResults = true; rec.continuous = true;
    micB.textContent = '⏹ Stop talking'; micB.classList.add('on'); live.textContent = 'I’m listening. Say your sentence.';
    rec.onresult = function (e) {
      var fin = '', mid = '';
      for (var i = e.resultIndex; i < e.results.length; i++) { if (e.results[i].isFinal) fin += e.results[i][0].transcript; else mid += e.results[i][0].transcript; }
      if (mid) live.textContent = '… ' + mid;
      if (fin) {
        ed.focus(); var sel = window.getSelection();
        if (!sel.rangeCount || !ed.contains(sel.anchorNode)) { var r = document.createRange(); r.selectNodeContents(ed); r.collapse(false); sel.removeAllRanges(); sel.addRange(r); }
        var before = text(); document.execCommand('insertText', false, (before && !/\s$/.test(before) ? ' ' : '') + fin.trim());
        sync(); live.textContent = 'Got it. Now read it and fix anything that’s not right.';
      }
    };
    rec.onerror = function (e) { live.textContent = e.error === 'not-allowed' || e.error === 'service-not-allowed' ? 'The microphone is blocked. Ask a grown-up to allow it.' : 'I didn’t catch that. Try again.'; };
    rec.onend = function () { rec = null; micB.textContent = '🎤 Say it, then fix it'; micB.classList.remove('on'); };
    try { rec.start(); } catch (e) { rec = null; }
  });

  /* the three panels: glasses, stronger words, before and after */
  function paint(mode) {
    var t = text(); panel._mode = mode;
    if (mode === 'gl') {
      var mk = g3Glasses(t, cfg.glasses);
      panel.innerHTML = '<div class="g3-st-ph">👓 Opti’s glasses</div>' +
        (!t ? '<p>Write something first.</p>' : mk.length ? '<p class="g3-st-pk">Opti found <b>' + mk.length + '</b> thing' + (mk.length > 1 ? 's' : '') + ' to check. Tap each yellow part.</p><div class="g3-st-view">' + g3MarkHTML(t, mk, 'g3-gl') + '</div><p class="g3-st-q" hidden></p>'
          : '<p class="g3-st-pk">✓ Opti didn’t find anything to check. Read it out loud one more time to be sure.</p>') +
        '<button type="button" class="g3-st-close">Back to my writing</button>';
      panel.querySelectorAll('.g3-gl').forEach(function (g) {
        function show() { var x = mk[+g.dataset.n], q = panel.querySelector('.g3-st-q'); panel.querySelectorAll('.g3-gl').forEach(function (o) { o.classList.toggle('on', o === g); }); q.hidden = false; q.innerHTML = '<span class="g3-st-owl" aria-hidden="true">🦉</span> ' + esc(G3_GLASS_Q[x.r] || ''); }
        g.addEventListener('click', show); g.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); show(); } });
      });
    } else if (mode === 'sw') {
      var tired = Object.assign({}, G3_TIRED), add = cfg.addWords || {};
      Object.keys(add).forEach(function (k) { tired[k] = add[k].map(function (w) { return w; }).concat(tired[k] || []); });
      var marks = [], re = new RegExp('\\b(' + Object.keys(tired).join('|') + ')\\b', 'gi'), m;
      while ((m = re.exec(t))) marks.push({ a: m.index, b: m.index + m[0].length, w: m[0].toLowerCase(), occ: marks.filter(function (x) { return x.w === m[0].toLowerCase(); }).length });
      panel.innerHTML = '<div class="g3-st-ph">💪 Stronger words</div>' +
        (marks.length ? '<p class="g3-st-pk">Tap a dotted word to see stronger choices. You decide which word fits.</p><div class="g3-st-view">' + g3MarkHTML(t, marks, 'g3-sw') + '</div><div class="g3-st-choose" hidden></div>'
          : '<p class="g3-st-pk">No tired words found. Nice word choices!</p>') + '<button type="button" class="g3-st-close">Back to my writing</button>';
      panel.querySelectorAll('.g3-sw').forEach(function (s) {
        s.addEventListener('click', function () {
          var x = marks[+s.dataset.n], box = panel.querySelector('.g3-st-choose'), opts = tired[x.w] || [];
          box.hidden = false;
          box.innerHTML = '<p>Instead of <b>' + esc(t.slice(x.a, x.b)) + '</b>, you could try:</p><div class="g3-st-opts">' +
            opts.map(function (o, k) { var w = Array.isArray(o) ? o : [o, '']; return '<button type="button" class="g3-st-opt" data-k="' + k + '"><b>' + esc(w[0]) + '</b>' + (w[1] ? '<small>' + esc(w[1]) + '</small>' : '') + '</button>'; }).join('') +
            '<button type="button" class="g3-st-opt keep">Keep my word</button></div>';
          box.querySelectorAll('.g3-st-opt').forEach(function (b) {
            b.addEventListener('click', function () {
              if (b.classList.contains('keep')) { box.hidden = true; return; }
              var o = opts[+b.dataset.k], nw = Array.isArray(o) ? o[0] : o, orig = t.slice(x.a, x.b);
              if (/^[A-Z]/.test(orig)) nw = nw.charAt(0).toUpperCase() + nw.slice(1);
              replaceNth(x.w, x.occ, nw); sync(); paint('sw'); live.textContent = 'Swapped in “' + nw + '.” Read the sentence again to check it sounds right.';
            });
          });
        });
      });
    } else if (mode === 'ba') {
      var old = typeof cfg.compare === 'string' ? ((Sparkle.get(cfg.compare, null) || {}).text || '') : (cfg.compare.text || '');
      panel.innerHTML = '<div class="g3-st-ph">↔ Before and after</div>' +
        (!old ? '<p class="g3-st-pk">There’s no earlier draft on this computer to compare with.</p>' :
        '<p class="g3-st-pk"><span class="g3-ba-add">Green</span> words are new. <span class="g3-ba-del">Crossed-out</span> words you took away.</p><div class="g3-ba"><div><b>Before</b><div class="g3-st-view">' + esc(old).replace(/\n/g, '<br>') + '</div></div><div><b>After (now)</b><div class="g3-st-view">' +
          g3Diff(old, t).map(function (d) { return d.k === 'same' ? esc(d.t) : d.k === 'add' ? '<ins>' + esc(d.t) + '</ins>' : '<del>' + esc(d.t) + '</del>'; }).join('').replace(/\n/g, '<br>') + '</div></div></div>') +
        '<button type="button" class="g3-st-close">Back to my writing</button>';
    }
    var cl = panel.querySelector('.g3-st-close'); if (cl) cl.onclick = function () { panel.hidden = true; panel._mode = null; ed.hidden = false; ed.focus(); };
  }
  function replaceNth(word, nth, nw) {
    var walker = document.createTreeWalker(ed, NodeFilter.SHOW_TEXT), node, seen = 0, re = new RegExp('\\b' + word + '\\b', 'gi'), m;
    while ((node = walker.nextNode())) { re.lastIndex = 0; while ((m = re.exec(node.nodeValue))) { if (seen === nth) { node.nodeValue = node.nodeValue.slice(0, m.index) + nw + node.nodeValue.slice(m.index + m[0].length); return; } seen++; } }
  }
  [['.g3-st-gl', 'gl'], ['.g3-st-sw', 'sw'], ['.g3-st-ba', 'ba']].forEach(function (p) {
    var b = wrap.querySelector(p[0]); if (b) b.addEventListener('click', function () { stopHear(); panel.hidden = false; paint(p[1]); panel.scrollIntoView({ block: 'nearest' }); });
  });
  sync();
  return { text: text, ed: ed };
}
function buildStudio() {
  var S = DATA.studio; if (!S) return;
  (S.boxes || ['journal-writing']).forEach(function (id) {
    var ta = document.getElementById(id); if (!ta) return;
    var cfg = Object.assign({}, S);
    if (S.compareLid) cfg.compare = 'oao.g3ela.st.' + S.compareLid + '.' + id;
    if (S.compareNb) {   /* layer_wk04: the whole draft from notebook pages, in order */
      var nb = Sparkle.get('oao.g3ela.nb', []) || [];
      cfg.compare = { text: S.compareNb.map(function (lid) { var p = nb.filter(function (x) { return String(x.lid) === String(lid); })[0]; return p && p.text ? p.text : ''; }).filter(Boolean).join('\n\n') };
    }
    mountStudio(ta, cfg);
  });
}

/* ═════════ Watch Opti show you how: an on-page presentation ═════════
   DATA.demo = { id, title, todo, doc, moves:[ {say, act:'highlight'|'type'|'replace'|'strike'|'glasses'|'none', find, text, q} ], end } */
function demoApply(doc, mv) {
  var i = mv.find ? doc.indexOf(mv.find) : -1;
  if (mv.act === 'type') return mv.find && i >= 0 ? doc.slice(0, i + mv.find.length) + mv.text + doc.slice(i + mv.find.length) : doc + mv.text;
  if (mv.act === 'replace' && i >= 0) return doc.slice(0, i) + mv.text + doc.slice(i + mv.find.length);
  if (mv.act === 'strike' && i >= 0) return doc.slice(0, i) + doc.slice(i + mv.find.length);
  return doc;
}
/* Speakers: Opti, and Clara, the 3rd grader who shares her writing. Until their clips are recorded,
   the browser voice reads each line (Clara a little higher and quicker). */
var G3_WHO = { opti: { name: 'Opti', pitch: 1.0, rate: 0.9 }, clara: { name: 'Clara', pitch: 1.45, rate: 1.0 }, me: { name: 'You', pitch: 1, rate: 1 } };
function g3Say(text, who, done) {
  var w = G3_WHO[who] || G3_WHO.opti;
  if (!('speechSynthesis' in window)) { if (done) done(); return; }
  try { var q = speechSynthesis; q.cancel(); var u = new SpeechSynthesisUtterance(text); var v = speechSynthesis.getVoices().filter(function (x) { return /^en(-|_)US/i.test(x.lang); });
    var pick = who === 'clara' ? (v.filter(function (x) { return /Aria|Jenny|Samantha|Female|Zira/i.test(x.name); })[0] || v[0]) : (v.filter(function (x) { return /Natural|Guy|Google US English/i.test(x.name); })[0] || v[0]);
    if (pick) u.voice = pick; u.pitch = w.pitch; u.rate = w.rate; u.onend = u.onerror = function () { if (done) done(); }; q.speak(u); } catch (e) { if (done) done(); }
}
function g3Face(who, size) {
  if (who === 'clara') return '<span class="g3-face-clara" style="width:' + size + 'px;height:' + size + 'px" aria-hidden="true"><img src="' + artURL('companions/clara-face.jpg') + '" alt="" onerror="this.replaceWith(\'C\')"></span>';
  return '<span class="g3-face-opti" aria-hidden="true">' + (typeof owlSVG === 'function' ? owlSVG('opti', size) : '🦉') + '</span>';
}
function buildDemo() {
  [DATA.demo].concat(DATA.demos || []).forEach(function (D) { if (D && (D.moves || []).length) demoOne(D); });
  buildGuess(); buildClues(); buildRules(); buildWWCheck(); buildWhy();
}
function demoOne(D) {
  var host = document.querySelector(D.host || (D.id ? '.g3-demo-host[data-demo="' + D.id + '"]' : '.g3-demo-host:not([data-demo])'));
  if (!host && D.inAct) {
    var act = [].filter.call(document.querySelectorAll('.tab-panel .activity'), function (a) { var t = a.querySelector('.activity-title'); return t && t.textContent.indexOf(D.inAct) >= 0; })[0];
    var bd = act && act.querySelector('.activity-body'); if (!bd) return;
    host = document.createElement('div'); host.className = 'g3-demo-host';
    var lead = bd.querySelectorAll(':scope > .g3-teach, :scope > .g3-opti-row, :scope > details.g3-fold, :scope > .g3-do'), last = lead[lead.length - 1];
    if (last) last.parentNode.insertBefore(host, last.nextSibling); else bd.insertBefore(host, bd.firstChild);
  }
  if (!host) return;
  var states = [D.doc], crossed = [[]];
  D.moves.forEach(function (mv) {
    states.push(demoApply(states[states.length - 1], mv));
    crossed.push(crossed[crossed.length - 1].concat(mv.act === 'cross' && mv.find ? [mv.find] : []));
  });
  var N = D.moves.length, cur = -1, playing = false, timer = null, token = 0;
  var box = document.createElement('div'); box.className = 'g3-demo g3-demo-talk';
  box.innerHTML = '<div class="g3-demo-grid"><div class="g3-demo-pagewrap"><div class="g3-demo-pagek">' + esc(D.pageLabel || 'Clara’s page') + '</div><div class="g3-demo-paper" aria-live="polite"></div></div>' +
    '<div class="g3-demo-chat" aria-live="polite"></div></div>' +
    '<div class="g3-demo-ask" hidden></div>' +
    '<div class="g3-demo-ctl"><button type="button" class="g3-demo-back" aria-label="Back one part">◀ Back</button>' +
    '<button type="button" class="g3-demo-play">▶ Play</button><button type="button" class="g3-demo-next" aria-label="Next part">Next ▶</button><span class="g3-demo-step"></span></div>';
  host.appendChild(box);
  var paper = box.querySelector('.g3-demo-paper'), chat = box.querySelector('.g3-demo-chat'),
      stepL = box.querySelector('.g3-demo-step'), playB = box.querySelector('.g3-demo-play'), askB = box.querySelector('.g3-demo-ask');
  function bubble(who, text, now) {
    var w = G3_WHO[who] ? who : (who === 'me' ? 'me' : 'opti');
    var name = w === 'me' ? ((typeof profile === 'function' && profile() && profile().name) || 'You') : G3_WHO[w].name;
    return '<div class="g3-bub g3-bub-' + w + (now ? ' now' : '') + '">' + (w === 'me' ? '' : g3Face(w, 40)) + '<p><b>' + esc(name) + '</b>' + esc(text) + '</p></div>';
  }
  function paintChat(n) {
    var h = '';
    if (n < 0 && D.intro) h = '<p class="g3-demo-hint">' + esc(D.intro) + '</p>';
    for (var k = 0; k <= Math.min(n, N - 1); k++) h += bubble(D.moves[k].who || 'opti', D.moves[k].say || '', k === n);
    if (n >= N) h += bubble(D.endWho || 'opti', D.end || 'Now it’s your turn.', true);
    chat.innerHTML = h;
    var last = chat.lastElementChild; if (last) chat.scrollTop = chat.scrollHeight;
  }
  function crossHTML(html, n) { (crossed[n] || []).forEach(function (c) { var e = esc(c); html = html.split(e).join('<s class="g3-d-cross">' + e + '</s>'); }); return html; }
  function render(doc, mv, phase, n) {
    var ci = n === undefined ? cur + 1 : n;
    if (!mv || !mv.find || doc.indexOf(mv.find) < 0 || phase === 'after' && mv.act !== 'highlight' && mv.act !== 'glasses') { paper.innerHTML = crossHTML(esc(doc), ci).replace(/\n/g, '<br>'); return; }
    var i = doc.indexOf(mv.find), a = crossHTML(esc(doc.slice(0, i)), ci), f = esc(mv.find), z = crossHTML(esc(doc.slice(i + mv.find.length)), ci);
    var cls = { highlight: 'g3-d-hl', glasses: 'g3-d-gl', replace: 'g3-d-x', strike: 'g3-d-x', type: 'g3-d-at', cross: 'g3-d-hl' }[mv.act] || 'g3-d-hl';
    var inner = (crossed[ci - 1] || []).indexOf(mv.find) >= 0 ? '<s class="g3-d-cross">' + f + '</s>' : f;
    paper.innerHTML = (a + '<span class="' + cls + '">' + inner + '</span>' + (mv.act === 'glasses' && mv.q ? '<span class="g3-d-q">👓 ' + esc(mv.q) + '</span>' : '') + '<span class="g3-d-type"></span>' + z).replace(/\n/g, '<br>');
  }
  function typeIn(txt, done, my) {
    var slot = paper.querySelector('.g3-d-type'); if (!slot) { done(); return; }
    var k = 0; (function tick() { if (my !== token) return; slot.textContent = txt.slice(0, ++k); if (k < txt.length) timer = setTimeout(tick, 34); else done(); })();
  }
  function showAsk() {
    var A = D.ask; if (!A) return;
    var KEY = 'oao.g3ela.ask.' + LID + (D.id ? '.' + D.id : ''), mine = Sparkle.get(KEY, null), who = A.who || 'clara';
    askB.hidden = false;
    function paint() {
      askB.innerHTML = bubble(who, A.q, !mine) +
        '<p class="g3-demo-askk">Tap your answer. It’s just for you and ' + esc(G3_WHO[who].name) + '.</p><div class="g3-opts">' +
        A.opts.map(function (o, k) { return '<button type="button" class="g3-opt-btn' + (mine && mine.k === k ? ' picked' : '') + '" data-k="' + k + '">' + esc(o.t) + '</button>'; }).join('') + '</div>' +
        (mine ? bubble('me', A.opts[mine.k].t, false) + bubble(who, A.opts[mine.k].reply, true) : '');
      askB.querySelectorAll('.g3-opt-btn').forEach(function (b) {
        b.onclick = function () {
          var k = +b.dataset.k, o = A.opts[k]; mine = { k: k, t: o.t }; Sparkle.set(KEY, mine); paint();
          if (window.innerWidth <= 760) { var lb = askB.lastElementChild, r = lb && lb.getBoundingClientRect(); if (r && r.bottom > innerHeight - 110) scrollBy({ top: r.bottom - innerHeight + 130, behavior: 'smooth' }); }
          var clip = A.clips && A.clips[k]; if (clip) { var au = new Audio(clip); au.onerror = function () { g3Say(o.reply, who); }; au.play().catch(au.onerror); } else g3Say(o.reply, who);
        };
      });
    }
    paint();
    /* the caller speaks the question, after the demo's closing line; recorded clip only */
    return mine || !A.clip ? null : function () { if (Sparkle.get(KEY, null)) return; new Audio(A.clip).play().catch(function () {}); };
  }
  function show(n, animate) {
    token++; var my = token; clearTimeout(timer); if ('speechSynthesis' in window) speechSynthesis.cancel();
    cur = n;
    stepL.textContent = n < 0 || n >= N ? '' : 'Part ' + (n + 1) + ' of ' + N;
    box.querySelector('.g3-demo-back').disabled = n < 0; box.querySelector('.g3-demo-next').disabled = n >= N;
    if (n < N) askB.hidden = true;
    paintChat(n);
    if (n < 0) { render(states[0], null, null, 0); return; }
    if (n >= N) {
      render(states[N], null, null, N); var wasPlaying = playing; playing = false; playB.textContent = '↺ Again'; var sayAsk = showAsk();
      if (animate && wasPlaying) {
        var then = function () { if (my === token && sayAsk) sayAsk(); };
        if (!D.end) then();
        else if (D.endClip) { var ae = new Audio(D.endClip); ae.onended = then; ae.onerror = function () { g3Say(D.end, D.endWho || 'opti', then); }; ae.play().catch(ae.onerror); }
        else g3Say(D.end, D.endWho || 'opti', then);
      }
      return;
    }
    var mv = D.moves[n];
    var after = function () {
      if (my !== token) return;
      if (mv.act === 'replace' || mv.act === 'type') render(states[n + 1], mv, 'after', n + 1);
      if (mv.act === 'cross') render(states[n + 1], mv, 'show', n + 1);
      if (mv.act === 'strike') { var x = paper.querySelector('.g3-d-x'); if (x) x.classList.add('gone'); setTimeout(function () { if (my === token) render(states[n + 1], null, null, n + 1); }, 500); }
    };
    if (!animate) { if (mv.act === 'highlight' || mv.act === 'glasses') render(states[n], mv, null, n + 1); else render(states[n + 1], mv, 'after', n + 1); return; }
    render(states[n], mv.act === 'none' ? null : mv, null, n);
    var spoken = false, moved = false;
    function both() { if (spoken && moved && playing && my === token) timer = setTimeout(function () { show(cur + 1, true); }, 650); }
    var moveDone = function () { after(); moved = true; both(); };
    if (mv.act === 'type' || mv.act === 'replace') setTimeout(function () { typeIn(mv.text, moveDone, my); }, mv.act === 'replace' ? 900 : 300);
    else setTimeout(moveDone, mv.act === 'none' ? 100 : 900);
    var clip = D.clips && D.clips[n];
    if (clip) { var au = new Audio(clip); au.onended = function () { spoken = true; both(); }; au.onerror = function () { g3Say(mv.say, mv.who, function () { spoken = true; both(); }); }; au.play().catch(au.onerror); }
    else g3Say(mv.say || '', mv.who, function () { spoken = true; both(); });
  }
  playB.addEventListener('click', function () {
    if (playing) { playing = false; token++; clearTimeout(timer); if ('speechSynthesis' in window) speechSynthesis.cancel(); playB.textContent = '▶ Play'; return; }
    playing = true; playB.textContent = '⏸ Pause'; show(cur >= N - 1 ? 0 : cur + 1, true);
  });
  box.querySelector('.g3-demo-next').addEventListener('click', function () { playing = false; playB.textContent = '▶ Play'; show(Math.min(N, cur + 1), true); });
  box.querySelector('.g3-demo-back').addEventListener('click', function () { playing = false; playB.textContent = '▶ Play'; show(Math.max(-1, cur - 1), false); });
  show(-1);
}

/* ═════════ Since last time + tap predictions + missed-word review ═════════ */
var MISS_KEY = function () { return 'oao.g3ela.miss.wk' + LESSON.week; };
function g3Missed(item) {   /* {q, opts, a, why}: keep the newest 6, one per question */
  var L = Sparkle.get(MISS_KEY(), []) || []; L = L.filter(function (x) { return x.q !== item.q; });
  item.lid = LID; L.push(item); Sparkle.set(MISS_KEY(), L.slice(-6));
}
function buildPredict() {
  var P = DATA.predict; if (!P) return;
  var panel = document.getElementById('tab-reading'); if (!panel) return;
  var anchor = panel.querySelector('.tab-next-wrap');
  var card = cardShell({ id: 'predict', kind: 'predict', title: P.title || 'Make a guess', sub: P.sub || '' }, '🔮');
  var body = card.querySelector('.spk-card-body');
  var saved = Sparkle.get('oao.g3ela.pred', null);
  function paint() {
    var mine = saved && saved.lid === LID ? saved.pick : -1;
    body.innerHTML = lookCard(null, P.todo || 'Tap the guess you think is most likely. There’s no wrong answer.') +
      '<p class="g3-pred-q">' + esc(P.q) + '</p><div class="g3-opts">' + P.opts.map(function (o, k) { return '<button type="button" class="g3-opt-btn' + (k === mine ? ' picked' : '') + '" data-k="' + k + '">' + esc(o) + '</button>'; }).join('') + '</div>' +
      (mine >= 0 ? '<div class="g3-fb ok">Saved! Next lesson, Opti will show you if you were right.</div>' : '');
    body.querySelectorAll('.g3-opt-btn').forEach(function (b) { b.onclick = function () { saved = { lid: LID, q: P.q, pick: +b.dataset.k, guess: P.opts[+b.dataset.k], t: Date.now() }; Sparkle.set('oao.g3ela.pred', saved); paint(); }; });
  }
  paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
}
function buildSince() {
  var S = DATA.since || {}, panel = document.getElementById('tab-warmup'); if (!panel) return;
  var parts = [];
  var pred = Sparkle.get('oao.g3ela.pred', null);
  var rv = pred && S.reveal && S.reveal[pred.lid];
  if (rv) parts.push('<div class="g3-since-part"><div class="g3-since-k">🔮 Your guess</div><p>Last time you guessed: <b>' + esc(pred.guess) + '</b></p>' +
    '<details class="g3-since-rv"><summary>👆 See what really happened</summary><p>' + esc(rv) + '</p></details></div>');
  var seed = Sparkle.get(SEED_KEY, null);
  if (S.seed && seed && seed.pick >= 0 && seed.ideas && (seed.ideas[seed.pick] || '').trim() && seed.lid !== LID)
    parts.push('<div class="g3-since-part"><div class="g3-since-k">⭐ Your small moment</div><p><b>' + esc(seed.ideas[seed.pick].trim()) + '</b></p><p>' + esc(S.seed) + '</p></div>');
  var miss = (Sparkle.get(MISS_KEY(), []) || []).filter(function (x) { return x.lid !== LID; }).slice(-2);
  if (S.review !== false && miss.length) parts.push('<div class="g3-since-part g3-since-review"><div class="g3-since-k">🔁 Quick review: words from last time</div><div class="g3-since-play"></div></div>');
  if (!parts.length) return;
  var card = cardShell({ id: 'since', kind: 'since', title: 'Since last time', sub: 'Opti remembered this from your last lesson on this computer.' }, '🦉');
  card.querySelector('.spk-card-body').innerHTML = parts.join('');
  var first = panel.querySelector('.activity'); if (first) first.parentNode.insertBefore(card, first); else panel.insertBefore(card, panel.firstChild);
  var play = card.querySelector('.g3-since-play'); if (!play) return;
  var i = 0;
  function q(msg, ok) {
    if (i >= miss.length) { play.innerHTML = '<div class="g3-finish">✓ Review done.' + (msg ? ' ' + msg : '') + '</div>'; return; }
    var it = miss[i];
    play.innerHTML = '<p class="g3-tw-q">' + it.q + '</p><div class="g3-opts">' + it.opts.map(function (o, k) { return '<button type="button" class="g3-opt-btn" data-k="' + k + '">' + esc(o) + '</button>'; }).join('') + '</div>' +
      (msg ? '<div class="g3-fb ' + (ok ? 'ok' : 'no') + '">' + msg + '</div>' : '');
    play.querySelectorAll('.g3-opt-btn').forEach(function (b) {
      b.onclick = function () {
        if (+b.dataset.k === it.a) {
          var L = (Sparkle.get(MISS_KEY(), []) || []).filter(function (x) { return x.q !== it.q; }); Sparkle.set(MISS_KEY(), L);
          i++; try { wgSfx('chime'); } catch (e) {} q('✓ ' + esc(it.why || 'You got it this time!'), true);
        } else { try { wgSfx('bonk'); } catch (e) {} q('🤔 ' + esc((it.miss || {})[b.dataset.k] || 'Not quite. Read it again and try the other one.'), false); }
      };
    });
  }
  q();
}

/* ═════════ Pin It Up: put the chapter's events on the bulletin board in order ═════════ */
function buildPinup() {
  var P = DATA.pinup; if (!P || !(P.events || []).length) return;
  var panel = document.getElementById('tab-reading'); if (!panel) return;
  var after = panel.querySelector('.g3-virtue, #g3card-virtue') || null;
  var anchor = panel.querySelector('.tab-next-wrap');
  var KEY = 'oao.g3ela.pin.' + LID, st = Sparkle.get(KEY, null) || { n: 0 };
  var N = P.events.length, order = P.events.map(function (e, k) { return k; });
  var seedN = LID.split('').reduce(function (a, c) { return a + c.charCodeAt(0); }, 7);
  order.sort(function (a, b) { return ((a * 7 + seedN) % 11) - ((b * 7 + seedN) % 11); });
  if (order.every(function (v, k) { return v === k; })) order.reverse();
  var card = cardShell({ id: 'pinup', kind: 'pinup', title: P.title || 'Pin It Up', sub: P.sub || '' }, '📌');
  var body = card.querySelector('.spk-card-body');
  body.innerHTML = lookCard(null, P.todo || 'Tap the event that happened first. Then the next. Pin all ' + N + ' on the board in order.') +
    '<div class="g3-pin-board" aria-label="Bulletin board"></div><p class="g3-pin-fb" aria-live="polite"></p><div class="g3-pin-pool"></div>';
  var board = body.querySelector('.g3-pin-board'), pool = body.querySelector('.g3-pin-pool'), fb = body.querySelector('.g3-pin-fb');
  var tilt = [-2.5, 1.8, -1.2, 2.4, -1.8, 1.2, -2.2];
  function paint() {
    board.innerHTML = P.events.map(function (e, k) {
      return k < st.n ? '<div class="g3-pin-note on" style="--r:' + tilt[k % 7] + 'deg"><span class="g3-pin-tack" aria-hidden="true"></span><b>' + (k + 1) + '</b> ' + esc(e) + '</div>'
        : '<div class="g3-pin-note empty"><b>' + (k + 1) + '</b></div>';
    }).join('');
    pool.innerHTML = order.filter(function (k) { return k >= st.n; }).map(function (k) { return '<button type="button" class="g3-opt-btn g3-pin-card" data-k="' + k + '">' + esc(P.events[k]) + '</button>'; }).join('');
    if (st.n >= N) { fb.className = 'g3-pin-fb ok'; fb.textContent = '✓ ' + (P.done || 'All pinned up in order. That’s the whole chapter so far!'); }
    pool.querySelectorAll('.g3-pin-card').forEach(function (b) {
      b.onclick = function () {
        var k = +b.dataset.k;
        if (k === st.n) { st.n++; Sparkle.set(KEY, st); try { wgSfx(st.n >= N ? 'win' : 'chime'); } catch (e) {} fb.className = 'g3-pin-fb ok'; fb.textContent = st.n < N ? '📌 Pinned! What happened next?' : ''; paint(); }
        else { try { wgSfx('bonk'); } catch (e) {} b.classList.add('shake'); setTimeout(function () { b.classList.remove('shake'); }, 500); fb.className = 'g3-pin-fb no'; fb.textContent = (P.hints && P.hints[st.n]) || 'Not yet. Something else happened before that. Look back in your book.'; }
      };
    });
  }
  paint();
  if (after && after.nextSibling) after.parentNode.insertBefore(card, after.nextSibling);
  else if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
}

/* ═════════ Record my reading (fluency) ═════════ */
function g3RecDB(fn) {
  if (!window.indexedDB) return fn(null);
  var r = indexedDB.open('oao-g3ela-rec', 1);
  r.onupgradeneeded = function () { r.result.createObjectStore('rec', { keyPath: 'id' }); };
  r.onsuccess = function () { fn(r.result); }; r.onerror = function () { fn(null); };
}
function buildRecord() {
  var R = DATA.record; if (!R) return;
  var host = document.querySelector(R.host || '.g3-record-host') || document.querySelector('#tab-practice, .tab-panel.active, .tab-panel');
  if (!host) return;
  var card = cardShell({ id: 'record', kind: 'record', title: R.title || 'Record your reading', sub: R.sub || 'Hear yourself read. Your recordings stay on this computer.' }, '🎙️');
  var body = card.querySelector('.spk-card-body');
  body.innerHTML = lookCard(null, R.todo || 'Tap Record and read the passage out loud. Tap Stop when you finish. Then tap Play to hear yourself.') +
    '<div class="g3-rec-ctl"><button type="button" class="g3-rec-go">● Record</button><span class="g3-rec-time">0:00</span></div>' +
    '<p class="g3-rec-msg" aria-live="polite"></p><div class="g3-rec-list"></div>';
  var afterAct = R.after ? [].filter.call(document.querySelectorAll('.tab-panel .activity'), function (a) { var t = a.querySelector('.activity-title'); return t && t.textContent.indexOf(R.after) >= 0; })[0] : null;
  if (afterAct) afterAct.parentNode.insertBefore(card, afterAct.nextSibling);
  else if (host.matches('.g3-record-host')) host.appendChild(card); else host.insertBefore(card, host.firstChild);
  var go = body.querySelector('.g3-rec-go'), tm = body.querySelector('.g3-rec-time'), msg = body.querySelector('.g3-rec-msg'), list = body.querySelector('.g3-rec-list');
  if (!navigator.mediaDevices || !window.MediaRecorder) { go.disabled = true; msg.textContent = 'This browser can’t record. Try Chrome or Edge.'; return; }
  var mr = null, chunks = [], t0 = 0, tick = null, WK = R.key || ('wk' + LESSON.week);   /* layer_wk05: R.key keeps a story recorder apart from fluency */
  function fmt(s) { s = Math.round(s); return Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2); }
  function paintList() {
    g3RecDB(function (db) {
      if (!db) { list.innerHTML = ''; return; }
      var out = [], tx = db.transaction('rec', 'readonly').objectStore('rec').openCursor();
      tx.onsuccess = function (e) {
        var c = e.target.result; if (c) { if (c.value.wk === WK) out.push(c.value); c.continue(); return; }
        out.sort(function (a, b) { return a.t - b.t; });
        if (!out.length) { list.innerHTML = ''; return; }
        var pick = out.length > 1 ? [out[0], out[out.length - 1]] : [out[0]];
        list.innerHTML = '<div class="g3-rec-h">' + (out.length > 1 ? 'Your first and newest recordings this week' : 'Your recording') + '</div>' + pick.map(function (r, k) {
          var u = URL.createObjectURL(r.blob), ext = /mp4/.test(r.blob.type) ? 'm4a' : 'webm';
          var name = 'my-reading-week' + LESSON.week + '-' + new Date(r.t).toISOString().slice(0, 10) + '.' + ext;
          return '<div class="g3-rec-item"><b>' + (pick.length > 1 ? (k ? 'Newest' : 'First') : 'Today') + '</b> · ' + new Date(r.t).toLocaleDateString(undefined, { weekday: 'long' }) + ' · ' + fmt(r.secs) +
            '<audio controls preload="metadata" src="' + u + '"></audio><a class="g3-rec-save" href="' + u + '" download="' + name + '">⬇ Save this recording</a></div>';
        }).join('') + (out.length > 1 ? '<p class="g3-rec-tip">Play them both. Can you hear how much smoother you sound now?</p>' : '');
      };
    });
  }
  go.addEventListener('click', function () {
    if (mr && mr.state === 'recording') { mr.stop(); return; }
    navigator.mediaDevices.getUserMedia({ audio: true }).then(function (stream) {
      chunks = []; mr = new MediaRecorder(stream);
      mr.ondataavailable = function (e) { if (e.data.size) chunks.push(e.data); };
      mr.onstop = function () {
        clearInterval(tick); stream.getTracks().forEach(function (t) { t.stop(); });
        go.textContent = '● Record again'; go.classList.remove('on');
        var blob = new Blob(chunks, { type: mr.mimeType || 'audio/webm' }), secs = (Date.now() - t0) / 1000;
        g3RecDB(function (db) {
          if (!db) { msg.textContent = 'Recorded, but this browser can’t keep it.'; return; }
          db.transaction('rec', 'readwrite').objectStore('rec').put({ id: WK + '-' + Date.now(), wk: WK, lid: LID, t: Date.now(), secs: secs, blob: blob }).onsuccess = function () { msg.textContent = '✓ Saved on this computer. Tap play to hear yourself.'; paintList(); };
        });
      };
      mr.start(); t0 = Date.now(); go.textContent = '■ Stop'; go.classList.add('on'); msg.textContent = 'Recording… read the passage out loud.';
      tick = setInterval(function () { tm.textContent = fmt((Date.now() - t0) / 1000); }, 250);
    }).catch(function () { msg.textContent = 'The microphone is blocked. Ask a grown-up to allow it.'; });
  });
  paintList();
}

/* ═════════ My Word Study Week: first tries, kept on this device ═════════ */
var WS_STRANDS = [['morph', 'Word Parts', /Morpholog|Word part/i], ['vocab', 'Vocabulary', /Vocab/i], ['gram', 'Grammar', /Grammar/i], ['spell', 'Spelling', /Spelling/i]];
function wsKey() { return 'oao.g3ela.ws.wk' + LESSON.week; }
function wsReport(strand, act, right, total) {
  if (!total) return;
  var all = Sparkle.get(wsKey(), {}) || {}, d = String(dayNum(LESSON.day)), day = all[d] = all[d] || {}, s = day[strand] = day[strand] || { acts: {} };
  if (s.acts[act]) return;                       /* first try only */
  s.acts[act] = [Math.max(0, Math.min(right, total)), total];
  Sparkle.set(wsKey(), all);
  var card = document.getElementById('g3card-wsprog'); if (card && card._paint) card._paint();
}
function wsSum(s) { var r = 0, t = 0; if (s) Object.keys(s.acts).forEach(function (k) { r += s.acts[k][0]; t += s.acts[k][1]; }); return [r, t]; }
function wsStrandOf(el) {
  var a = el.closest('.activity'), t = a && a.querySelector('.activity-title'); if (!t) return null;
  for (var i = 0; i < WS_STRANDS.length; i++) if (WS_STRANDS[i][2].test(t.textContent)) return WS_STRANDS[i][0];
  return null;
}
function wsWatch() {
  var panel = document.getElementById('tab-words'); if (!panel) return;
  /* fill-ins: score the first Check */
  panel.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.fillin-check-btn, .dol-check-btn'); if (!b) return;
    var g = b.closest('.fillin-game'); if (!g || g._ws) return;
    setTimeout(function () {
      var ins = g.querySelectorAll('.fillin-input'), ok = g.querySelectorAll('.fillin-input.correct').length, st = wsStrandOf(g);
      if (st && ins.length) { g._ws = 1; wsReport(st, 'fill' + [].indexOf.call(panel.querySelectorAll('.fillin-game'), g), ok, ins.length); }
    }, 60);
  }, true);
  /* sorts and matches: an item is right on the first try if it never went into a wrong place */
  var groups = new Map();
  function grp(el) { var g = el.closest('.sort-game, .match-game, .match-grid, [id^="gramSort"], .gram-sort, .activity-body'); return g; }
  function bump(el, kind, label) {
    var g = grp(el); if (!g) return; var st = wsStrandOf(g); if (!st) return;
    var rec = groups.get(g); if (!rec) { rec = { st: st, miss: new Set(), right: new Set(), kind: kind }; groups.set(g, rec); }
    if (kind === 'miss') rec.miss.add(label); else rec.right.add(label);
    var total = g.querySelectorAll('.sort-bank > .sort-chip, .sort-bank > [data-group]').length || g.querySelectorAll('.is-word').length;
    var done = rec.right.size >= total && total > 0;
    if (done) wsReport(st, 'act' + [].indexOf.call(panel.querySelectorAll('.activity'), g.closest('.activity')) + (g.id || ''), total - [...rec.miss].filter(function (x) { return x; }).length, total);
  }
  new MutationObserver(function (ms) {
    ms.forEach(function (m) {
      if (m.type === 'childList') m.addedNodes.forEach(function (n) {
        if (n.nodeType !== 1 || !n.classList) return;
        var lab = (n.textContent || '').trim();
        if (n.classList.contains('wrong')) { bump(n, 'miss', lab); var game = n.closest('.sort-game') || n.closest('.activity-body');
          var drops = [].slice.call(game.querySelectorAll('.sort-col-drop[data-col]')), cols = drops.map(function (c) { return c.getAttribute('data-col'); });
          var names = drops.map(function (c) { var h = c.parentNode.querySelector('.sort-col-header'); return h ? h.textContent.trim() : c.getAttribute('data-col'); });
          var src = [].slice.call(game.querySelectorAll('.sort-bank > [data-group]')).filter(function (c) { return (c.textContent || '').trim() === lab; })[0];
          if (src && cols.length === 2) { var a = cols.indexOf(src.getAttribute('data-group')); if (a >= 0) g3Missed({ q: 'Where does <b>' + esc(lab) + '</b> go?', opts: names.map(function (c) { return c.replace(/^\w/, function (x) { return x.toUpperCase(); }); }), a: a, why: 'It goes in ' + names[a] + '.' }); } }
        else if (n.classList.contains('correct')) bump(n, 'right', lab);
      });
      if (m.type === 'attributes' && m.target.classList) {
        var t = m.target;
        if (t.classList.contains('wrong-flash') && t.classList.contains('is-word')) bump(t, 'miss', t.getAttribute('data-match') || '');
        if (t.classList.contains('matched') && t.classList.contains('is-word')) bump(t, 'right', t.getAttribute('data-match') || '');
      }
    });
  }).observe(panel, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] });
}
function buildWsProg() {
  if (!DATA.wsprog) return;
  var panel = document.getElementById('tab-words'); if (!panel) return;
  wsWatch();
  var anchor = panel.querySelector('.tab-next-wrap');
  var card = cardShell({ id: 'wsprog', kind: 'wsprog', title: 'My Word Study Week', sub: 'Your first tries, saved on this computer. Stars fill in as you go.' }, '⭐');
  var body = card.querySelector('.spk-card-body');
  card._paint = function () {
    var all = Sparkle.get(wsKey(), {}) || {}, today = dayNum(LESSON.day), lines = [];
    var h = '<div class="g3-ws-grid"><div></div>' + [1, 2, 3, 4].map(function (d) { return '<div class="g3-ws-day' + (d === today ? ' now' : '') + '">Day ' + d + '</div>'; }).join('');
    WS_STRANDS.forEach(function (s) {
      h += '<div class="g3-ws-name">' + s[1] + '</div>';
      var firstD = null, lastD = null;
      [1, 2, 3, 4].forEach(function (d) {
        var rt = wsSum((all[d] || {})[s[0]]), r = rt[0], t = rt[1];
        if (!t) { h += '<div class="g3-ws-cell empty" aria-label="Day ' + d + ': not yet"></div>'; return; }
        if (!firstD) firstD = [d, r, t]; lastD = [d, r, t];
        var p = r / t, stars = p >= 0.9 ? 3 : p >= 0.7 ? 2 : 1;
        h += '<div class="g3-ws-cell" aria-label="Day ' + d + ': ' + r + ' of ' + t + ' on the first try"><span class="g3-ws-stars">' + '★'.repeat(stars) + '<i>' + '★'.repeat(3 - stars) + '</i></span><small>' + r + ' of ' + t + '</small></div>';
      });
      if (firstD && lastD && lastD[0] > firstD[0]) {
        if (lastD[1] / lastD[2] > firstD[1] / firstD[2]) lines.push(s[1] + ' went from ' + firstD[1] + ' of ' + firstD[2] + ' to ' + lastD[1] + ' of ' + lastD[2] + '!');
        else if (lastD[1] < lastD[2]) lines.push(s[1] + ' is still tricky. That’s OK. Practice makes it stick.');
      }
    });
    h += '</div>';
    if (lines.length) h += '<p class="g3-ws-opti"><span aria-hidden="true">🦉</span> ' + esc(lines[0]) + '</p>';
    else if (!Object.keys(all).length) h += '<p class="g3-ws-opti"><span aria-hidden="true">🦉</span> Do the Word Study activities above. Your first try on each one shows up here.</p>';
    var kept = Sparkle.get('oao.g3ela.rules.wk' + LESSON.week, []) || [];
    if (kept.length) h += '<div class="g3-ws-rules"><b>📌 Rules I kept this week</b><ul>' + kept.map(function (r) { return '<li>' + esc(r.text) + '</li>'; }).join('') + '</ul></div>';
    body.innerHTML = h;
  };
  window.g3WsRepaint = function () { card._paint(); };
  card._paint();
  if (anchor) anchor.parentNode.insertBefore(card, anchor); else panel.appendChild(card);
  /* one line for the teacher in Copy my work (information only, not a graded box) */
  var orig = window.gatherAnswers;
  if (typeof orig === 'function' && !orig._ws) {
    var wrapped = function () {
      var r = orig.apply(this, arguments), out = document.getElementById('gatheredOutput'); if (!out) return r;
      var all = Sparkle.get(wsKey(), {}) || {}, parts = [];
      [1, 2, 3, 4].forEach(function (d) { var r0 = 0, t0 = 0; WS_STRANDS.forEach(function (s) { var x = wsSum((all[d] || {})[s[0]]); r0 += x[0]; t0 += x[1]; }); if (t0) parts.push('Day ' + d + ' ' + r0 + '/' + t0); });
      out.value = out.value.replace(/\n*WORD STUDY FIRST TRIES[^\n]*/g, '');
      if (parts.length) out.value += '\n\nWORD STUDY FIRST TRIES (Week ' + LESSON.week + ', this computer): ' + parts.join(' · ');
      return r;
    };
    wrapped._ws = 1; window.gatherAnswers = wrapped;
  }
}

/* ═════════ Opti the helper: floats beside the page, a hint for what's on screen ═════════
   DATA.helper = { spots:[ {sel, say, ask:[{q, a}]} ] }  (sel: a CSS selector; first match on the page) */
/* one recording per distinct hint line, named from its text (FNV-1a): guide/opti/g3ela-hint-<key>.mp3 */
function g3hintKey(t) {
  t = String(t).replace(/\s+/g, ' ').trim();
  for (var h = 2166136261, i = 0; i < t.length; i++) h = Math.imul(h ^ t.charCodeAt(i), 16777619) >>> 0;
  return ('0000000' + h.toString(16)).slice(-8);
}
function buildHelper() {
  var H = DATA.helper; if (!H || !(H.spots || []).length) return;
  document.body.classList.add('g3-has-help');
  var btn = document.createElement('div'); btn.className = 'g3-help';
  btn.innerHTML = '<button type="button" class="g3-help-who" aria-label="Ask Opti for a hint about this part">' + (typeof owlSVG === 'function' ? owlSVG('opti', 64) : '🦉') + '<span>Ask Opti</span></button>';
  var card = document.createElement('div'); card.className = 'g3-help-card'; card.setAttribute('role', 'dialog'); card.setAttribute('aria-label', 'Opti’s hint'); card.hidden = true;
  document.body.appendChild(btn); document.body.appendChild(card);
  var who = btn.querySelector('.g3-help-who'), cur = null, tmr = null, hintAudio = null;
  function hush() { if (hintAudio) hintAudio.pause(); }
  function spots() {
    return H.spots.map(function (s) { var e = null, list = s.sel ? document.querySelectorAll(s.sel) : [].filter.call(document.querySelectorAll('.tab-panel .activity, .tab-panel .spk-card'), function (a) { var t = a.querySelector('.activity-title, .spk-card-title'); return t && new RegExp(s.find, 'i').test(t.textContent); }); [].forEach.call(list, function (x) { if (!e && x.offsetParent && !x.closest('[hidden], .os-hide')) e = x; }); return { s: s, e: e }; }).filter(function (x) { return x.e; });
  }
  function inView() {
    var V = g3View(), mid = V.top + V.h * 0.45, best = null, bestD = 1e9;
    spots().forEach(function (x) {
      var r = x.e.getBoundingClientRect(), top = r.top + window.pageYOffset, bot = top + r.height;
      var d = mid < top ? top - mid : mid > bot ? mid - bot : 0;
      if (d < bestD) { bestD = d; best = x; }
    });
    return best && bestD < V.h * 0.6 ? best : null;
  }
  function place() {
    var V = g3View(), wrap = document.querySelector('.page-wrap') || document.body, r = wrap.getBoundingClientRect(), room = window.innerWidth - r.right;
    btn.classList.toggle('lane', room >= 120);
    if (V.tall) {   /* Canvas tall frame: fixed would land at the bottom of the lesson */
      btn.style.position = card.style.position = 'absolute';
      btn.style.top = (V.top + V.h - (btn.offsetHeight || 90) - 16) + 'px'; btn.style.bottom = 'auto';
      card.style.top = Math.max(V.top + 10, V.top + V.h - (card.offsetHeight || 280) - 110) + 'px'; card.style.bottom = 'auto';
    } else { btn.style.position = card.style.position = btn.style.top = card.style.top = btn.style.bottom = card.style.bottom = ''; }
    btn.classList.add('show');
  }
  function open() {
    var x = inView(); cur = x; hush();
    var s = x ? x.s : { say: H.idle || 'Scroll to an activity, then tap me. I’ll give you a hint about that part.' };
    card.innerHTML = '<div class="g3-help-hd"><span class="g3-help-f" aria-hidden="true">' + (typeof owlSVG === 'function' ? owlSVG('opti', 34) : '🦉') + '</span><b>Opti’s hint</b>' +
      '<button type="button" class="g3-help-hear" aria-label="Read the hint aloud">🔊</button><button type="button" class="g3-help-x" aria-label="Close">✕</button></div>' +
      '<p class="g3-help-tip">' + s.say + '</p>' +
      ((s.ask || []).length ? '<div class="g3-help-askk">Ask Opti</div>' + s.ask.map(function (a) { return '<details><summary>' + a.q + '</summary><p>' + a.a + '</p></details>'; }).join('') : '');
    card.hidden = false; place();
    card.querySelector('.g3-help-x').onclick = close;
    /* recorded clip only: the speaker stays hidden until the file is really there */
    var hear = card.querySelector('.g3-help-hear'), a = hintAudio = new Audio();
    hear.style.display = 'none'; a.preload = 'metadata';
    a.addEventListener('loadedmetadata', function () { hear.style.display = ''; });
    a.src = MEDIA.audioBase + 'guide/opti/g3ela-hint-' + g3hintKey(card.querySelector('.g3-help-tip').textContent) + '.mp3';
    hear.onclick = function () {
      if (!a.paused) { a.pause(); return; }
      if (typeof audioStopAll === 'function') audioStopAll(a);
      _nowPlaying = a; a.currentTime = 0; a.play().catch(function () {});
    };
    if (x) { x.e.classList.add('g3-help-glow'); setTimeout(function () { x.e.classList.remove('g3-help-glow'); }, 1600); }
  }
  function close() { card.hidden = true; hush(); who.focus({ preventScroll: true }); }
  who.addEventListener('click', function () { card.hidden ? open() : close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !card.hidden) close(); });
  function later() { clearTimeout(tmr); tmr = setTimeout(function () { place(); if (!card.hidden) { var x = inView(); if (x !== cur && (!x || !cur || x.s !== cur.s)) open(); } }, 140); }
  addEventListener('scroll', later, { passive: true }); addEventListener('resize', later);
  if (window.OAOFrame) OAOFrame.on(later);
  document.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('.tab-btn, .os-next, .os-back')) later(); });
  setTimeout(place, 600);
}

/* the sticky direction strip and step bar inside Canvas's tall frame: sticky can't work there, so
   the open activity's strip and bar are moved with a transform to stay inside the visible band */
function refreshTallFrame() {
  if (!DATA.refresh || !window.OAOFrame) return;
  function fix() {
    var V = g3View(), stick = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--g3-stick')) || 92;
    document.querySelectorAll('.g3-r1 .g3-do, .g3-r1 .g3-todo, .g3-r1 .os-bar').forEach(function (el) { el.style.transform = ''; });
    if (!V.tall) return;
    var open = document.querySelector('.tab-panel.active .os-open') || null; if (!open) return;
    var r = open.getBoundingClientRect(), top = r.top + window.pageYOffset, bot = top + r.height;
    var strip = open.querySelector('.g3-do:not(.os-hide), .g3-todo'), bar = open.querySelector('.os-bar');
    if (strip) { var sr = strip.getBoundingClientRect(), sTop = sr.top + window.pageYOffset, want = V.top + 8; if (want > sTop && want + sr.height < bot - 80) strip.style.transform = 'translateY(' + (want - sTop) + 'px)'; }
    if (bar) { var br = bar.getBoundingClientRect(), bTop = br.top + window.pageYOffset, wantB = V.top + V.h - br.height; if (wantB < bTop && wantB > top + 120) bar.style.transform = 'translateY(' + (wantB - bTop) + 'px)'; }
  }
  OAOFrame.on(fix); addEventListener('resize', fix);
  document.addEventListener('click', function () { setTimeout(fix, 120); });
}

/* ═════════ Word Study routine pieces (Refresh 1, Dec 17 2026) ═════════
   Try one together: tap your guess. Every choice gets its own "why", and then the page's own explanation
   (the old "See what was hiding" box) opens, so the explanation answers the student's pick.
   DATA.guess = [{ id, q, reveal: '#morphNotice', opts: [{ t, ok, why }] }] into .g3-guess-host[data-guess=id] */
function buildGuess() {
  (DATA.guess || []).forEach(function (G) {
    var host = document.querySelector('.g3-guess-host[data-guess="' + G.id + '"]'); if (!host || host._g) return; host._g = 1;
    if (G.kind === 'order') { g3Order(G, host); return; }
    if (G.kind === 'yesno') { g3YesNo(G, host); return; }
    if (G.kind === 'pick') { g3Pick(G, host); return; }   /* layer_wk02 */
    var KEY = 'oao.g3ela.guess.' + LID + '.' + G.id, mine = Sparkle.get(KEY, null);
    var rv = G.reveal && document.querySelector(G.reveal);
    function paint() {
      host.innerHTML = '<div class="g3-guess"><p class="g3-guess-q">' + esc(G.q) + '</p><div class="g3-opts">' +
        G.opts.map(function (o, k) {
          var cls = mine === null ? '' : (o.ok ? ' right' : (mine === k ? ' wrong' : ' dim'));
          return '<button type="button" class="g3-opt-btn g3-guess-btn' + cls + '" data-k="' + k + '"' + (mine !== null ? ' aria-pressed="' + (mine === k) + '"' : '') + '>' + esc(o.t) + '</button>';
        }).join('') + '</div>' +
        (mine !== null ? '<p class="g3-guess-why ' + (G.opts[mine].ok ? 'ok' : 'no') + '">' + (G.opts[mine].ok ? '✅ ' : '🤔 ') + esc(G.opts[mine].why) + '</p>' +
          (G.opts[mine].ok ? '' : '<p class="g3-guess-why ok">✅ ' + esc(G.opts.filter(function (o) { return o.ok; })[0].why) + '</p>') +
          (G.more ? '<p class="g3-guess-more">' + esc(G.more) + '</p>' : '') : '') + '</div>';
      host.querySelectorAll('.g3-guess-btn').forEach(function (b) {
        b.onclick = function () {
          if (mine !== null) return;
          mine = +b.dataset.k; Sparkle.set(KEY, mine); paint();
        };
      });
      if (rv) rv.classList.toggle('show', mine !== null);
      if (window.refreshTallFrame) try { refreshTallFrame(); } catch (e) {}
    }
    paint();
  });
}
/* Word detective cards (Dec 17 2026). Each vocabulary word is one tidy card: the word, its sentence, then
   1) Find the clue (the clue lights up in the sentence) 2) What does it mean? A right guess shows the meaning
   (from the page's own flip card, which is hidden) and the next word's card opens. Solved words fold to one
   line, words still to come wait, so only one card is open at a time.
   DATA.clues = { word: { clue: [{ t, ok, why }], mean: [{ t, ok, why }] } } */
function buildClues() {
  var C = DATA.clues; if (!C) return;
  var KEY = 'oao.g3ela.clue.' + LID, saved = Sparkle.get(KEY, {}) || {};
  document.querySelectorAll('#tab-words .vocab-grid').forEach(function (grid) {
    var cards = [];
    grid.querySelectorAll(':scope > .vocab-decode-item').forEach(function (item) {
      var sent = item.querySelector('.decode-sentence'), w = sent && sent.querySelector('strong');
      if (!w) return; var word = w.textContent.trim().toLowerCase(), Q = C[word]; if (!Q || !Q.clue) return;
      var fc = item.querySelector('.flip-card'), emo = item.querySelector('.fc-emoji'), def = item.querySelector('.fc-def');
      cards.push({ item: item, sent: sent, plain: sent.innerHTML, word: word, Q: Q,
        emo: emo ? emo.textContent.trim() : '🔎', def: def ? def.textContent.trim() : '' });
      if (fc) fc.style.display = 'none';
      sent.classList.add('g3-clue-sent');
      if (Q.lead) { var ld = document.createElement('p'); ld.className = 'g3-vd-lead'; ld.innerHTML = '<b>What’s happening:</b> ' + esc(Q.lead); sent.parentNode.insertBefore(ld, sent); }
      var box = document.createElement('div'); box.className = 'g3-vd-body'; item.appendChild(box);
      item.insertBefore(Object.assign(document.createElement('div'), { className: 'g3-vd-head' }), item.firstChild);
    });
    if (!cards.length) return;
    grid.classList.add('g3-vd');
    function solved(c) { var st = saved[c.word]; return !!(st && st.m !== null && st.m !== undefined && c.Q.mean[st.m] && c.Q.mean[st.m].ok); }
    function mark(c, phrase) {
      c.sent.innerHTML = c.plain; if (!phrase) return;
      var wk = document.createTreeWalker(c.sent, NodeFilter.SHOW_TEXT), n;
      while ((n = wk.nextNode())) {
        var i = n.nodeValue.indexOf(phrase); if (i < 0) continue;
        var r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + phrase.length);
        var m = document.createElement('mark'); m.className = 'g3-clue-mark'; r.surroundContents(m); break;
      }
    }
    function chips(list, pick, kind, wide) {
      var done = pick !== null && pick !== undefined && list[pick].ok;
      return '<div class="g3-vd-chips' + (wide ? ' wide' : '') + '">' + list.map(function (o, k) {
        var cls = pick === null || pick === undefined ? '' : (k === pick ? (o.ok ? ' right' : ' wrong') : (done ? ' dim' : ''));
        return '<button type="button" class="g3-vd-chip' + cls + '" data-kind="' + kind + '" data-k="' + k + '"' + (done ? ' disabled' : '') + '>' + esc(o.t) + '</button>';
      }).join('') + '</div>';
    }
    function paint() {
      var open = -1;
      cards.forEach(function (c, i) { if (open < 0 && !solved(c)) open = i; });
      cards.forEach(function (c, i) {
        var st = saved[c.word] || { c: null, m: null }, it = c.item, isDone = solved(c);
        it.classList.toggle('g3-vd-done', isDone); it.classList.toggle('g3-vd-later', !isDone && i !== open);
        it.querySelector('.g3-vd-head').innerHTML = '<span class="g3-vd-emo" aria-hidden="true">' + c.emo + '</span><span class="g3-vd-word">' + esc(c.word) + '</span>' +
          (isDone ? '<span class="g3-vd-def">' + esc(c.def) + '</span><span class="g3-vd-check" aria-label="solved">✓</span>'
                  : (cards.length > 1 ? '<span class="g3-vd-n">Word ' + (i + 1) + ' of ' + cards.length + '</span>' : ''));
        var body = it.querySelector('.g3-vd-body');
        var lead = it.querySelector('.g3-vd-lead'); if (lead) lead.hidden = isDone;
        if (isDone || i !== open) { body.innerHTML = ''; mark(c, null); return; }
        var cOK = st.c !== null && st.c !== undefined && c.Q.clue[st.c].ok, mOK = false;
        var h = '<div class="g3-vd-step"><span class="g3-vd-k">1</span><b>Find the clue</b></div>' + chips(c.Q.clue, st.c, 'c');
        if (st.c !== null && st.c !== undefined) h += '<p class="g3-vd-fb ' + (cOK ? 'ok' : 'no') + '">' + esc(c.Q.clue[st.c].why) + '</p>';
        if (cOK) {
          h += '<div class="g3-vd-step"><span class="g3-vd-k">2</span><b>What does <i>' + esc(c.word) + '</i> mean?</b></div>' + chips(c.Q.mean, st.m, 'm', true);
          if (st.m !== null && st.m !== undefined && !c.Q.mean[st.m].ok) h += '<p class="g3-vd-fb no">' + esc(c.Q.mean[st.m].why) + '</p>';
        }
        body.innerHTML = h;
        mark(c, cOK ? c.Q.clue[st.c].t : null);
        body.querySelectorAll('.g3-vd-chip').forEach(function (b) {
          b.onclick = function () {
            var k = +b.dataset.k, cur = saved[c.word] || { c: null, m: null };
            if (b.dataset.kind === 'c') { cur.c = k; cur.m = null; } else cur.m = k;
            saved[c.word] = cur; Sparkle.set(KEY, saved);
            if (b.dataset.kind === 'm' && c.Q.mean[k].ok) { b.classList.add('right'); setTimeout(paint, 650); } else paint();
          };
        });
      });
      if (window.refreshTallFrame) try { refreshTallFrame(); } catch (e) {}
    }
    paint();
  });
}
/* So the rule is…: one rule card per strand, kept in the week's Word Study card.
   DATA.rules = { morph: { rule, ex }, ... } into .g3-rule-host[data-rule=key] */
function buildRules() {
  var R = DATA.rules; if (!R) return;
  var KEY = 'oao.g3ela.rules.wk' + LESSON.week;
  Object.keys(R).forEach(function (k) {
    var host = document.querySelector('.g3-rule-host[data-rule="' + k + '"]'); if (!host || host._r) return; host._r = 1;
    var id = LID + '.' + k, text = R[k].rule + (R[k].ex ? ' ' + R[k].ex : '');
    function kept() { return (Sparkle.get(KEY, []) || []).some(function (r) { return r.id === id; }); }
    function paint() {
      var on = kept();
      host.innerHTML = '<div class="g3-rule' + (on ? ' kept' : '') + '"><div class="g3-rule-k">📌 So the rule is…</div><p class="g3-rule-t">' + esc(R[k].rule) + '</p>' +
        (R[k].ex ? '<p class="g3-rule-ex">' + esc(R[k].ex) + '</p>' : '') +
        '<button type="button" class="g3-rule-btn"' + (on ? ' disabled' : '') + '>' + (on ? '✓ Kept in My Word Study Week' : 'Keep this rule') + '</button></div>';
      var b = host.querySelector('.g3-rule-btn');
      b.onclick = function () {
        var L = Sparkle.get(KEY, []) || []; if (!kept()) L.push({ id: id, text: text }); Sparkle.set(KEY, L); paint();
        if (window.g3WsRepaint) window.g3WsRepaint();
      };
    }
    paint();
  });
}

/* Put-in-order tap activity (Writer's Workshop "try it together"). G.items are listed in story order; the
   card shows them shuffled. Tap the part that comes first, then next... A wrong tap explains (G.miss).
   DATA.guess entry: { id, kind: 'order', q, items: ['first', 'next', 'last'], miss, done } */
function g3Order(G, host) {
  var KEY = 'oao.g3ela.guess.' + LID + '.' + G.id, n = G.items.length;
  var order = G.shuffle || G.items.map(function (_, i) { return i; }).reverse();
  var got = Sparkle.get(KEY, 0) || 0, msg = '';
  function paint() {
    var done = got >= n;
    host.innerHTML = '<div class="g3-guess g3-order"><p class="g3-guess-q">' + esc(G.q) + '</p>' +
      (got ? '<ol class="g3-order-got">' + G.items.slice(0, got).map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ol>' : '') +
      (done ? '' : '<div class="g3-opts">' + order.filter(function (i) { return i >= got; }).map(function (i) {
        return '<button type="button" class="g3-opt-btn g3-guess-btn" data-i="' + i + '">' + esc(G.items[i]) + '</button>'; }).join('') + '</div>') +
      (msg ? '<p class="g3-guess-why no">🤔 ' + esc(msg) + '</p>' : '') +
      (done ? '<p class="g3-guess-why ok">✅ ' + esc(G.done || 'That’s the order.') + '</p>' : '') + '</div>';
    host.querySelectorAll('.g3-guess-btn').forEach(function (b) {
      b.onclick = function () {
        if (+b.dataset.i === got) { got++; msg = ''; Sparkle.set(KEY, got); }
        else msg = (G.miss || 'Not that one yet. What happened before that?');
        paint();
      };
    });
    if (window.refreshTallFrame) try { refreshTallFrame(); } catch (e) {}
  }
  paint();
}
/* Writer's Workshop check (days after 1.1): the student taps each line once it's true of their writing.
   When every line is tapped and the graded box has writing, the day's page drops into My Writer's Notebook.
   DATA.wwcheck = { box: 'journal-writing', title, items: [..], next, min } into .g3-wwcheck-host */
function buildWWCheck() {
  var W = DATA.wwcheck; if (!W) return;
  var host = document.querySelector('.g3-wwcheck-host'), box = document.getElementById(W.box || 'journal-writing');
  if (!host || !box || host._w) return; host._w = 1;
  var KEY = 'oao.g3ela.wwcheck.' + LID, on = Sparkle.get(KEY, []) || [];
  function paint() {
    var wrote = (box.value || '').trim().length >= (W.min || 10), all = on.length >= W.items.length && wrote;
    var fresh = false;
    if (all && typeof g3NbSave === 'function') fresh = g3NbSave({ lid: LID, title: W.title || 'My writing', text: box.value.trim() });
    host.innerHTML = '<ul class="g3-seed-checks g3-wwc">' + W.items.map(function (t, i) {
        var ok = on.indexOf(i) >= 0;
        return '<li><button type="button" class="g3-wwc-btn' + (ok ? ' ok' : '') + '" data-i="' + i + '" aria-pressed="' + ok + '"><span aria-hidden="true">' + (ok ? '✅' : '⬜') + '</span> ' + esc(t) + '</button></li>';
      }).join('') + '</ul>' +
      (!wrote ? '<p class="g3-seed-notyet">Your writing box is still empty. Tap Back and write first.</p>' : '') +
      (all ? '<p class="g3-seed-next">' + esc(W.next || '') + '</p>' : '') +
      (all && typeof g3NbShelf === 'function' ? g3NbShelf(LID, fresh) : '');
    host.querySelectorAll('.g3-wwc-btn').forEach(function (b) {
      b.onclick = function () { var i = +b.dataset.i, k = on.indexOf(i); if (k >= 0) on.splice(k, 1); else on.push(i); Sparkle.set(KEY, on); paint(); };
    });
  }
  box.addEventListener('input', function () { clearTimeout(host._t); host._t = setTimeout(paint, 400); });
  paint();
}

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
/* Yes / Not yet checks on Clara's work (Writer's Workshop "try it together").
   DATA.guess entry: { id, kind: 'yesno', q, items: [{ t, ok (true = Yes), why }] } */
function g3YesNo(G, host) {
  var KEY = 'oao.g3ela.guess.' + LID + '.' + G.id, picks = Sparkle.get(KEY, {}) || {};
  function paint() {
    host.innerHTML = '<div class="g3-guess"><p class="g3-guess-q">' + esc(G.q) + '</p>' + G.items.map(function (it, i) {
      var pk = picks[i], right = pk !== undefined && (pk === 1) === !!it.ok;
      return '<div class="g3-yn"><p class="g3-yn-t">' + esc(it.t) + '</p><div class="g3-yn-btns">' +
        ['Yes', 'Not yet'].map(function (l, v) { var val = v === 0 ? 1 : 0;
          return '<button type="button" class="g3-opt-btn g3-guess-btn' + (pk === val ? (right ? ' right' : ' wrong') : '') + '" data-i="' + i + '" data-v="' + val + '">' + l + '</button>'; }).join('') + '</div>' +
        (pk !== undefined ? '<p class="g3-guess-why ' + (right ? 'ok' : 'no') + '">' + (right ? '✅ ' : '🤔 Try again. ') + esc(it.why) + '</p>' : '') + '</div>';
    }).join('') + '</div>';
    host.querySelectorAll('.g3-guess-btn').forEach(function (b) {
      b.onclick = function () { picks[+b.dataset.i] = +b.dataset.v; Sparkle.set(KEY, picks); paint(); };
    });
  }
  paint();
}

/* Every wrong tap says WHY it's wrong (Bethany, Dec 17 2026: "it'd be better if the feedback gave a reason").
   The page's own games say "Not quite — try again!"; these wrappers swap in the reason from DATA.miss:
     spot:  { 'option text' or 'row id': reason }  for spotterPick / gramSpotFix / gramSpotAll rows
     morph: { 'long word': reason }               for morphMatchClick grids
     sort:  { 'chip text': reason }               for gramSortDrop (dropSortChip and matchClick are already covered) */
function buildWhy() {
  var M = DATA.miss || {};
  ['spotterPick', 'gramSpotFix', 'gramSpotAll'].forEach(function (n) {
    var f = window[n]; if (typeof f !== 'function' || f._why) return;
    window[n] = function (word, sid) {
      var r = f.apply(this, arguments);
      if (word && word.classList.contains('wrong-reveal')) {
        var why = (M.spot || {})[word.textContent.trim()] || (M.spot || {})[sid], res = document.getElementById(sid + '-result');
        if (why && res) {
          res.textContent = '🤔 ' + why; res.className = 'spotter-result show miss';
          clearTimeout(res._w); res._w = setTimeout(function () { res.classList.add('show'); }, 1600);   /* the page hides it after 1.5 s; a reason needs reading time */
        }
      }
      return r;
    };
    window[n]._why = 1;
  });
  var mm = window.morphMatchClick;
  if (typeof mm === 'function' && !mm._why) {
    window.morphMatchClick = function (item) {
      var g = item.closest('.match-grid'), sel = g && g.querySelector('.match-item.selected');
      var before = g ? g.querySelectorAll('.match-item.matched').length : 0;
      var r = mm.apply(this, arguments);
      if (g && sel && sel !== item && g.querySelectorAll('.match-item.matched').length === before) {
        var w = sel.classList.contains('is-word') ? sel : item;
        missLine(g.parentNode, (M.morph || {})[w.textContent.trim()]);
      }
      return r;
    };
    window.morphMatchClick._why = 1;
  }
  var gd = window.gramSortDrop;
  if (typeof gd === 'function' && !gd._why) {
    window.gramSortDrop = function (col, colName, gid) {
      var g = document.getElementById(gid), sel = g && g.querySelector('.gram-sel');
      var wrong = sel && sel.getAttribute('data-group') !== colName, label = sel ? sel.textContent.trim() : '';
      var r = gd.apply(this, arguments);
      if (wrong) missLine(g, (M.sort || {})[label]);
      return r;
    };
    window.gramSortDrop._why = 1;
  }
}
