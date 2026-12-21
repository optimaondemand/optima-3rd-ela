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
    if (!mine && playing) { var cq = A.clip; if (cq) { var au = new Audio(cq); au.onerror = function () { g3Say(A.q, who); }; au.play().catch(au.onerror); } else g3Say(A.q, who); }
  }
  function show(n, animate) {
    token++; var my = token; clearTimeout(timer); if ('speechSynthesis' in window) speechSynthesis.cancel();
    cur = n;
    stepL.textContent = n < 0 ? '' : n >= N ? 'Done' : 'Part ' + (n + 1) + ' of ' + N;
    box.querySelector('.g3-demo-back').disabled = n < 0; box.querySelector('.g3-demo-next').disabled = n >= N;
    if (n < N) askB.hidden = true;
    paintChat(n);
    if (n < 0) { render(states[0], null, null, 0); return; }
    if (n >= N) {
      render(states[N], null, null, N); var wasPlaying = playing; playing = false; playB.textContent = '↺ Again'; showAsk();
      if (animate && wasPlaying && D.end) { if (D.endClip) { var ae = new Audio(D.endClip); ae.onerror = function () { g3Say(D.end, D.endWho || 'opti'); }; ae.play().catch(ae.onerror); } else g3Say(D.end, D.endWho || 'opti'); }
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
function buildHelper() {
  var H = DATA.helper; if (!H || !(H.spots || []).length) return;
  document.body.classList.add('g3-has-help');
  var btn = document.createElement('div'); btn.className = 'g3-help';
  btn.innerHTML = '<button type="button" class="g3-help-who" aria-label="Ask Opti for a hint about this part">' + (typeof owlSVG === 'function' ? owlSVG('opti', 64) : '🦉') + '<span>Ask Opti</span></button>';
  var card = document.createElement('div'); card.className = 'g3-help-card'; card.setAttribute('role', 'dialog'); card.setAttribute('aria-label', 'Opti’s hint'); card.hidden = true;
  document.body.appendChild(btn); document.body.appendChild(card);
  var who = btn.querySelector('.g3-help-who'), cur = null, tmr = null;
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
    var x = inView(); cur = x;
    var s = x ? x.s : { say: H.idle || 'Scroll to an activity, then tap me. I’ll give you a hint about that part.' };
    card.innerHTML = '<div class="g3-help-hd"><span class="g3-help-f" aria-hidden="true">' + (typeof owlSVG === 'function' ? owlSVG('opti', 34) : '🦉') + '</span><b>Opti’s hint</b>' +
      '<button type="button" class="g3-help-hear" aria-label="Read the hint aloud">🔊</button><button type="button" class="g3-help-x" aria-label="Close">✕</button></div>' +
      '<p class="g3-help-tip">' + s.say + '</p>' +
      ((s.ask || []).length ? '<div class="g3-help-askk">Ask Opti</div>' + s.ask.map(function (a) { return '<details><summary>' + a.q + '</summary><p>' + a.a + '</p></details>'; }).join('') : '');
    card.hidden = false; place();
    card.querySelector('.g3-help-x').onclick = close;
    card.querySelector('.g3-help-hear').onclick = function () { g3Speak(card.querySelector('.g3-help-tip').textContent); };
    if (x) { x.e.classList.add('g3-help-glow'); setTimeout(function () { x.e.classList.remove('g3-help-glow'); }, 1600); }
  }
  function close() { card.hidden = true; if ('speechSynthesis' in window) speechSynthesis.cancel(); who.focus({ preventScroll: true }); }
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
