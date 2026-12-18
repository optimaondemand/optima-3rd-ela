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
