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

/* Later lessons of the personal narrative: the starred moment comes back. */
function buildSeedCarry() {
  if (document.querySelector('.g3-seed')) return;
  var box = document.getElementById('journal-writing') || document.getElementById('journal-wp'); if (!box || document.querySelector('.g3-seed-carry')) return;
  var arc = writingArc(LESSON.week); if (!arc || arc.weeks[0] !== 1) return;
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
