// Thi thử kiểu máy thi (CBT): phần đóng sách → nghỉ (tối đa 45 phút ở chế độ thi thật) → phần mở sách.
// Mỗi màn hình một câu; được bỏ qua, cắm cờ, xem danh sách câu chưa làm / cắm cờ; phải làm hết mới nộp được
// (trừ khi hết giờ: tự nộp). Trạng thái lưu trên trình duyệt để tải lại trang vẫn làm tiếp.
(function () {
  'use strict';
  var form = document.querySelector('[data-mock]');
  var run = document.querySelector('[data-mock-run]');
  if (!form || !run) return;
  var A = { get: function (k, d) { return window.APIT ? window.APIT.get(k, d) : d; }, set: function (k, v) { if (window.APIT) window.APIT.set(k, v); } };
  var BP = JSON.parse(form.dataset.blueprint);
  var CERT = form.dataset.cert, ROOT = window.APIT_ROOT || '/', KEY = 'mockrun_' + CERT;
  var BANK = null, S = null, tick = null, clock = null;

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function rng(seed) { var a = seed >>> 0; return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  function shuffle(arr, r) { var a = arr.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function fmtT(s) { s = Math.max(0, Math.round(s)); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return (h ? h + ':' + String(m).padStart(2, '0') : m) + ':' + String(x).padStart(2, '0'); }
  function load() { return BANK ? Promise.resolve(BANK) : fetch(ROOT + 'data/' + CERT + '/questions.json').then(function (r) { return r.json(); }).then(function (b) { BANK = b; return b; }); }
  function save() { A.set(KEY, S || null); }

  function scale(quota, total) {
    var keys = Object.keys(quota), sum = keys.reduce(function (s, k) { return s + quota[k]; }, 0), out = {}, rem = [], used = 0;
    keys.forEach(function (k) { var v = quota[k] * total / sum; out[k] = Math.floor(v); used += out[k]; rem.push([k, v - out[k]]); });
    rem.sort(function (a, b) { return b[1] - a[1]; });
    for (var i = 0; used < total; i++, used++) out[rem[i % rem.length][0]]++;
    return out;
  }
  function pick(all, book, quota, formNo, r) {
    var chosen = [], ids = {};
    Object.keys(quota).forEach(function (ch) {
      var pool = all.filter(function (q) { return q.chapter === ch && q.book === book; });
      if (!pool.length) return;
      var order = formNo ? shuffle(pool, rng(5700 + ch.length * 31 + ch.charCodeAt(ch.length - 1))) : shuffle(pool, r);
      var n = Math.min(quota[ch], pool.length), start = formNo ? ((formNo - 1) * quota[ch]) % pool.length : 0;
      for (var i = 0; i < n; i++) { var q = order[(start + i) % pool.length]; chosen.push(q); ids[q.id] = 1; }
    });
    var need = Object.keys(quota).reduce(function (s, k) { return s + quota[k]; }, 0) - chosen.length;
    if (need > 0) chosen = chosen.concat(shuffle(all.filter(function (q) { return q.book === book && !ids[q.id] && BP.chapters.indexOf(q.chapter) >= 0; }), r).slice(0, need));
    return shuffle(chosen, r).map(function (q) { return q.id; });
  }

  // ---------- Lịch sử ----------
  function hist() {
    var h = A.get('mocks', []), box = document.querySelector('[data-mock-hist]');
    if (!box) return;
    if (!h.length) { box.innerHTML = '<p class="muted">Chưa làm đề thi thử nào.</p>'; return; }
    box.innerHTML = '<div class="tbl"><table><thead><tr><th>Ngày</th><th>Đề</th><th>Đóng sách</th><th>Mở sách</th><th>Tổng</th><th>Điểm quy đổi</th></tr></thead><tbody>' +
      h.slice().reverse().map(function (x) {
        function c(p) { var pc = p[1] ? Math.round(100 * p[0] / p[1]) : 0; return p[0] + '/' + p[1] + ' (' + pc + '%)'; }
        return '<tr><td>' + new Date(x.at).toLocaleDateString('vi-VN') + '</td><td>' + esc(x.label) + '</td><td>' + c(x.closed) + '</td><td>' + c(x.open) + '</td><td><b>' + c([x.closed[0] + x.open[0], x.closed[1] + x.open[1]]) + '</b></td><td>' + (x.scaled ? x.scaled + (x.scaled >= SC.pass ? ' · đạt' : '') : '—') + '</td></tr>';
      }).join('') + '</tbody></table></div>';
  }

  // ---------- Đồng hồ đếm ngược nổi ----------
  function ensureClock() {
    if (!clock) { clock = document.createElement('div'); clock.className = 'mock-clock'; document.body.appendChild(clock); }
    return clock;
  }
  function stopClock() { if (tick) clearInterval(tick); tick = null; if (clock) { clock.remove(); clock = null; } }
  function startTick() {
    if (tick) clearInterval(tick);
    var f = function () {
      if (!S) return stopClock();
      var c = ensureClock();
      var phaseName = { p0: 'Phần 1 · Đóng sách', brk: 'Nghỉ trưa', p1: 'Phần 2 · Mở sách' }[S.phase] || '';
      if (!S.endAt) { c.innerHTML = '<span>' + phaseName + '</span><b>Không bấm giờ</b>'; c.classList.remove('low'); return; }
      var left = (S.endAt - Date.now()) / 1000;
      c.innerHTML = '<span>' + phaseName + ' · còn lại</span><b>' + fmtT(left) + '</b>';
      c.classList.toggle('low', left <= 300);
      if (left <= 0) {
        if (S.phase === 'brk') startPart(1);
        else if (S.phase === 'p0' || S.phase === 'p1') { clearInterval(tick); tick = null; alert('Hết giờ ' + phaseName + '. Bài được nộp tự động; câu chưa làm tính là sai.'); submitPart(); }
      }
    };
    f(); tick = setInterval(f, 1000);
  }

  // ---------- Bắt đầu ----------
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (S && !confirm('Đang có bài thi thử dở. Bỏ bài đó và bắt đầu đề mới?')) return;
    load().then(function (all) {
      var size = form.size.value, formNo = +form.no.value, mode = form.mode.value;
      var full = BP.closed_n + BP.open_n, total = size === 'short' ? BP.short : full;
      var nC = size === 'short' ? Math.round(BP.short * BP.closed_n / full) : BP.closed_n, nO = total - nC;
      var r = rng(formNo ? formNo * 7919 : Date.now() % 2147483647);
      S = {
        v: 2, mode: mode, lang: form.lang.value, timed: mode === 'strict' || form.timed.checked,
        label: (size === 'short' ? 'Rút gọn ' : 'Đầy đủ ') + total + ' câu · ' + (formNo ? 'Đề số ' + formNo : 'Ngẫu nhiên') + ' · ' + (mode === 'strict' ? 'Thi thật' : 'Luyện tập'),
        breakSec: size === 'short' ? Math.max(10 * 60, Math.round(BP.break_min * total / full) * 60) : BP.break_min * 60,
        parts: [
          { key: 'closed', name: 'Phần 1 · Đóng sách', ids: pick(all, 'closed', scale(BP.closed, nC), formNo, r), sec: Math.round(BP.closed_min * 60 * nC / BP.closed_n) },
          { key: 'open', name: 'Phần 2 · Mở sách', ids: pick(all, 'open', scale(BP.open, nO), formNo, r), sec: Math.round(BP.open_min * 60 * nO / BP.open_n) }
        ],
        phase: 'intro', cur: 0, endAt: null
      };
      S.parts.forEach(function (p) { p.ans = p.ids.map(function () { return -1; }); p.flag = p.ids.map(function () { return 0; }); });
      save(); render();
      run.scrollIntoView({ behavior: 'smooth' });
    }).catch(function () { run.innerHTML = '<p class="muted">Không tải được ngân hàng câu hỏi.</p>'; });
  });

  function render() {
    if (!S) { run.innerHTML = ''; stopClock(); return; }
    if (S.phase === 'intro') return intro();
    if (S.phase === 'brk') return breakScreen();
    return exam();
  }

  function intro() {
    stopClock();
    var P0 = S.parts[0], P1 = S.parts[1], strict = S.mode === 'strict';
    run.innerHTML = '<div class="card pad stack mock-intro"><h3>Hướng dẫn trước khi thi · ' + esc(S.label) + '</h3><ol>' +
      '<li><b>' + esc(P0.name) + '</b>: ' + P0.ids.length + ' câu' + (S.timed ? ' trong ' + fmtT(P0.sec) : '') + '. Không dùng tài liệu.</li>' +
      '<li><b>Nghỉ trưa</b>: ' + (strict ? 'tối đa ' + Math.round(S.breakSec / 60) + ' phút, tính từ lúc bấm nộp phần đóng sách. Hết giờ nghỉ, phần mở sách tự bắt đầu; có thể vào sớm hơn, giờ nghỉ thừa không cộng vào giờ làm bài.' : 'thoải mái, bấm "Vào phần 2" khi sẵn sàng.') + '</li>' +
      '<li><b>' + esc(P1.name) + '</b>: ' + P1.ids.length + ' câu' + (S.timed ? ' trong ' + fmtT(P1.sec) : '') + '. Mở PDF tiêu chuẩn để tra.</li></ol>' +
      '<p>Mỗi màn hình một câu. Câu khó có thể <b>bỏ qua</b> sang câu sau; câu đã chọn mà còn lăn tăn thì <b>cắm cờ</b> để xem lại. Nút <b>Danh sách câu</b> cho xem riêng câu chưa làm và câu cắm cờ. Muốn nộp phải <b>làm hết tất cả các câu</b>; khi nộp sẽ báo còn bao nhiêu câu cắm cờ để xác nhận. Hết giờ thì bài tự nộp, câu chưa làm tính là sai.</p>' +
      (strict ? '<p class="muted">Chế độ thi thật: đồng hồ đếm ngược chạy liên tục, kể cả khi đóng trang; mở lại trang này vẫn làm tiếp được.</p>' : '') +
      '<p class="cta"><button type="button" class="btn pri" data-go>Bắt đầu phần 1</button> <button type="button" class="btn" data-cancel>Huỷ</button></p></div>';
    run.querySelector('[data-go]').addEventListener('click', function () { startPart(0); });
    run.querySelector('[data-cancel]').addEventListener('click', function () { S = null; save(); render(); });
  }

  // from: thời điểm phần bắt đầu (mặc định là lúc bấm). Khi giờ nghỉ đã hết lúc trang đóng,
  // phần 2 tính từ lúc hết nghỉ. Thời gian nghỉ không dùng hết KHÔNG được cộng vào giờ làm bài.
  function startPart(i, from) {
    var t = from && from < Date.now() ? from : Date.now();
    S.phase = i ? 'p1' : 'p0'; S.cur = 0;
    S.parts[i].t0 = t;
    S.endAt = S.timed ? t + S.parts[i].sec * 1000 : null;
    save(); render();
    window.scrollTo({ top: run.offsetTop - 70, behavior: 'smooth' });
  }

  function breakScreen() {
    var strict = S.mode === 'strict';
    if (strict) startTick(); else stopClock();
    run.innerHTML = '<div class="card pad stack"><h3>Đã nộp phần 1 · Đóng sách</h3>' +
      (strict ? '<p>Nghỉ trưa <b>tối đa ' + Math.round(S.breakSec / 60) + ' phút</b>. Sẵn sàng sớm thì bấm vào phần mở sách ngay. Hết giờ nghỉ, phần mở sách tự bắt đầu. Phần 2 luôn có đúng ' + Math.round(S.parts[1].sec / 60) + ' phút; thời gian nghỉ còn thừa <b>không</b> được cộng vào giờ làm bài.</p>' : '<p>Nghỉ thoải mái. Khi sẵn sàng thì vào phần 2' + (S.timed ? ' (đồng hồ phần 2 chỉ chạy khi bấm vào)' : '') + '.</p>') +
      '<p class="muted">Kết quả phần 1 chỉ hiện khi nộp xong cả bài.</p>' +
      '<p class="cta"><button type="button" class="btn pri" data-go>Vào phần 2 · Mở sách</button></p></div>';
    run.querySelector('[data-go]').addEventListener('click', function () { if (!strict || confirm('Vào phần mở sách ngay? Thời gian nghỉ còn lại sẽ bỏ, không cộng vào giờ làm bài.')) startPart(1); });
  }

  // ---------- Màn hình thi ----------
  function part() { return S.parts[S.phase === 'p1' ? 1 : 0]; }
  function exam() {
    startTick();
    var P = part(), byId = {};
    BANK.forEach(function (q) { byId[q.id] = q; });
    run.innerHTML = '<div class="mock-bar"><b>' + esc(P.name) + '</b><span data-stat></span>' +
      '<button type="button" class="btn" data-list>Danh sách câu</button><button type="button" class="btn pri" data-submit>Nộp ' + (S.phase === 'p0' ? 'phần 1' : 'bài') + '</button></div>' +
      '<div data-panel hidden></div><div data-q></div>' +
      '<div class="mock-step"><button type="button" class="btn" data-prev>← Câu trước</button><label class="flag"><input type="checkbox" data-flag> Cắm cờ xem lại</label><button type="button" class="btn pri" data-next>Câu sau →</button></div>';
    var qbox = run.querySelector('[data-q]'), panel = run.querySelector('[data-panel]');
    function counts() { return { un: P.ans.filter(function (a) { return a < 0; }).length, fl: P.flag.filter(Boolean).length }; }
    function stat() {
      var c = counts();
      run.querySelector('[data-stat]').innerHTML = 'Câu ' + (S.cur + 1) + '/' + P.ids.length + ' · đã làm ' + (P.ids.length - c.un) + ' · chưa làm <b>' + c.un + '</b> · cắm cờ <b>' + c.fl + '</b>';
    }
    function show(i) {
      S.cur = Math.max(0, Math.min(P.ids.length - 1, i)); save();
      var q = byId[P.ids[S.cur]], vi = q.options_vi || [], a = P.ans[S.cur];
      qbox.innerHTML = '<div class="q lang-' + S.lang + '"><div class="meta">Câu ' + (S.cur + 1) + ' / ' + P.ids.length + (P.flag[S.cur] ? ' · <span class="st st-draft">đã cắm cờ</span>' : '') + '</div>' +
        '<div class="stem-en" lang="en">' + q.stem + '</div>' + (q.stem_vi ? '<div class="stem-vi">' + q.stem_vi + '</div>' : '') +
        '<ol>' + q.options.map(function (o, k) {
          return '<li><button type="button" data-k="' + k + '"' + (k === a ? ' class="sel"' : '') + '><b>' + 'ABCDE'[k] + '.</b> <span class="oen" lang="en">' + o + '</span>' + (vi[k] ? '<span class="ovi">' + vi[k] + '</span>' : '') + '</button></li>';
        }).join('') + '</ol></div>';
      qbox.querySelectorAll('button[data-k]').forEach(function (b) {
        b.addEventListener('click', function () {
          P.ans[S.cur] = +b.dataset.k; save();
          qbox.querySelectorAll('button[data-k]').forEach(function (x) { x.classList.toggle('sel', x === b); });
          stat(); if (!panel.hidden) listPanel();
        });
      });
      run.querySelector('[data-flag]').checked = !!P.flag[S.cur];
      run.querySelector('[data-prev]').disabled = S.cur === 0;
      run.querySelector('[data-next]').textContent = S.cur === P.ids.length - 1 ? 'Về câu 1 →' : 'Câu sau →';
      stat();
    }
    function listPanel(filter) {
      filter = filter || panel.dataset.f || 'all'; panel.dataset.f = filter;
      var c = counts();
      var idx = P.ids.map(function (_, i) { return i; }).filter(function (i) { return filter === 'un' ? P.ans[i] < 0 : filter === 'fl' ? P.flag[i] : true; });
      function fb(k, t) { return '<button type="button" data-f="' + k + '"' + (filter === k ? ' class="on"' : '') + '>' + t + '</button>'; }
      panel.innerHTML = '<div class="card pad"><div class="mock-filter">' + fb('all', 'Tất cả (' + P.ids.length + ')') + fb('un', 'Chưa làm (' + c.un + ')') + fb('fl', 'Cắm cờ (' + c.fl + ')') + '</div>' +
        '<div class="mock-nav">' + (idx.length ? idx.map(function (i) { return '<button type="button" data-i="' + i + '" class="' + (P.ans[i] >= 0 ? 'ans' : '') + (P.flag[i] ? ' flg' : '') + (i === S.cur ? ' cur' : '') + '">' + (i + 1) + '</button>'; }).join('') : '<span class="muted">Không có câu nào.</span>') + '</div>' +
        '<p class="small muted">Nền xanh: đã làm · viền cam: cắm cờ · trắng: chưa làm. Bấm số để tới câu đó.</p></div>';
      panel.querySelectorAll('[data-f]').forEach(function (b) { b.addEventListener('click', function () { listPanel(b.dataset.f); }); });
      panel.querySelectorAll('[data-i]').forEach(function (b) { b.addEventListener('click', function () { show(+b.dataset.i); listPanel(); qbox.scrollIntoView({ behavior: 'smooth', block: 'start' }); }); });
    }
    run.querySelector('[data-prev]').addEventListener('click', function () { show(S.cur - 1); });
    run.querySelector('[data-next]').addEventListener('click', function () { show(S.cur === P.ids.length - 1 ? 0 : S.cur + 1); });
    run.querySelector('[data-flag]').addEventListener('change', function (ev) { P.flag[S.cur] = ev.target.checked ? 1 : 0; save(); show(S.cur); if (!panel.hidden) listPanel(); });
    run.querySelector('[data-list]').addEventListener('click', function () { panel.hidden = !panel.hidden; if (!panel.hidden) listPanel(); });
    run.querySelector('[data-submit]').addEventListener('click', function () {
      var c = counts();
      if (c.un) {
        alert('Còn ' + c.un + ' câu chưa làm' + (c.fl ? ' và ' + c.fl + ' câu cắm cờ' : '') + '. Phải làm hết tất cả các câu mới nộp được.');
        panel.hidden = false; listPanel('un'); show(P.ans.indexOf(-1));
        return;
      }
      var msg = 'Đã làm đủ ' + P.ids.length + '/' + P.ids.length + ' câu. Còn 0 câu chưa làm và ' + c.fl + ' câu cắm cờ.' +
        (c.fl ? '\nNộp rồi thì không xem lại được các câu cắm cờ nữa.' : '') + '\n\nXác nhận nộp ' + (S.phase === 'p0' ? 'phần 1 (đóng sách)?' : 'bài (phần mở sách)?');
      if (confirm(msg)) submitPart();
    });
    show(S.cur || 0);
  }

  function submitPart() {
    var P = part();
    P.used = Math.round((Math.min(Date.now(), S.endAt || Date.now()) - (P.t0 || Date.now())) / 1000);
    if (S.phase === 'p0') {
      S.phase = 'brk';
      S.endAt = S.mode === 'strict' ? Date.now() + S.breakSec * 1000 : null;
      save(); render();
      window.scrollTo({ top: run.offsetTop - 70, behavior: 'smooth' });
    } else finish();
  }

  // ---------- Chấm điểm quy đổi ----------
  var SC = BP.scale || { min: 200, pass: 400, max: 500, cut_pct: 70 };
  function toScaled(p, cut) {
    var x = p[1] ? 100 * p[0] / p[1] : 0, c = cut || SC.cut_pct;
    var v = x <= c ? SC.min + (SC.pass - SC.min) * x / c : SC.pass + (SC.max - SC.pass) * (x - c) / (100 - c);
    return Math.round(v);
  }
  function domainOf(q) {
    var D = BP.domains || [], k;
    for (k = 0; k < D.length; k++) if (D[k].from.indexOf(q.lesson) >= 0) return k;
    for (k = 0; k < D.length; k++) if (D[k].from.indexOf(q.chapter) >= 0) return k;
    return -1;
  }

  // ---------- Kết quả ----------
  function finish() {
    stopClock();
    var byId = {}; BANK.forEach(function (q) { byId[q.id] = q; });
    var st = A.get('qstats', {}), byCh = {}, byDom = {}, byLes = {}, res = {}, R = S;
    R.parts.forEach(function (P) {
      var ok = 0;
      P.ids.forEach(function (id, i) {
        var q = byId[id]; if (!q) return;
        var good = q.answer.indexOf(P.ans[i]) >= 0;
        if (good) ok++;
        var c = byCh[q.chapter] = byCh[q.chapter] || { n: 0, ok: 0 }; c.n++; if (good) c.ok++;
        var dm = domainOf(q); if (dm >= 0) { var d = byDom[dm] = byDom[dm] || { n: 0, ok: 0 }; d.n++; if (good) d.ok++; }
        var L = byLes[q.lesson] = byLes[q.lesson] || { n: 0, ok: 0, dm: dm }; L.n++; if (good) L.ok++;
        var s = st[q.id] || { n: 0, ok: 0, topic: q.topic, ch: q.chapter, lesson: q.lesson };
        s.n++; if (good) s.ok++; s.last = good; s.at = Date.now(); st[q.id] = s;
      });
      res[P.key] = [ok, P.ids.length];
    });
    A.set('qstats', st);
    var tot = [res.closed[0] + res.open[0], res.closed[1] + res.open[1]];
    var scaled = toScaled(tot), passed = scaled >= SC.pass, code = 'PT-' + Date.now().toString(36).toUpperCase().slice(-6);
    var h = A.get('mocks', []); h.push({ at: Date.now(), label: R.label, closed: res.closed, open: res.open, scaled: scaled, dom: (BP.domains || []).map(function (D, k) { return byDom[k] ? [byDom[k].ok, byDom[k].n] : null; }) }); A.set('mocks', h.slice(-30));
    S = null; save(); hist();
    function pc(p) { return p[1] ? Math.round(100 * p[0] / p[1]) : 0; }
    var chRows = Object.keys(byCh).sort(function (a, b) { return byCh[a].ok / byCh[a].n - byCh[b].ok / byCh[b].n; }).map(function (ch) {
      var c = byCh[ch], p = Math.round(100 * c.ok / c.n);
      return '<tr><td><a href="' + ROOT + CERT + '/' + ch.toLowerCase() + '/">' + esc(ch) + '</a> ' + esc(BP.titles[ch] || '') + '</td><td>' + c.ok + '/' + c.n + '</td><td><div class="bar" title="' + p + '%"><i style="width:' + p + '%"></i></div> ' + p + '%' + (p < 70 ? ' · <b>ôn lại</b>' : '') + '</td></tr>';
    }).join('');
    var domRows = (BP.domains || []).map(function (D, k) {
      var d = byDom[k]; if (!d) return '';
      var p = Math.round(100 * d.ok / d.n);
      return '<div class="sr-dom"><div class="sr-name">' + esc(D.vi) + '<small lang="en">' + esc(D.en) + '</small></div>' +
        '<div class="sr-track" title="' + d.ok + '/' + d.n + ' câu đúng (' + p + '%)"><i style="left:' + Math.max(2, Math.min(98, p)) + '%"></i></div>' +
        '<div class="sr-pct">' + d.ok + '/' + d.n + '</div></div>';
    }).join('');
    function advice() {
      var lo = toScaled(tot, SC.cut_pct + 5), hi = toScaled(tot, SC.cut_pct - 5), p0 = pc(tot);
      var weak = (BP.domains || []).map(function (D, k) { var d = byDom[k]; return d ? { k: k, D: D, n: d.n, ok: d.ok, p: Math.round(100 * d.ok / d.n) } : null; })
        .filter(function (x) { return x && x.p < 70; }).sort(function (a, b) { return a.p - b.p || b.n - a.n; });
      var LS = BP.lessons || {};
      var items = weak.map(function (w) {
        var les = Object.keys(byLes).filter(function (id) { var L = byLes[id]; return L.dm === w.k && L.ok < L.n; })
          .sort(function (a, b) { return (byLes[b].n - byLes[b].ok) - (byLes[a].n - byLes[a].ok); }).slice(0, 4)
          .map(function (id) { var L = byLes[id], info = LS[id]; return info ? '<a href="' + info[0] + '">' + esc(id) + ' · ' + esc(info[1]) + '</a> (sai ' + (L.n - L.ok) + '/' + L.n + ')' : esc(id) + ' (sai ' + (L.n - L.ok) + '/' + L.n + ')'; });
        return '<li><b>' + esc(w.D.vi) + '</b>: ' + w.ok + '/' + w.n + ' câu đúng (' + w.p + ' %)' + (les.length ? '. Xem lại: ' + les.join('; ') : '') + '.</li>';
      }).join('');
      var gap = scaled >= SC.pass ? '' : ' Để chạm mức ' + SC.pass + ' bạn cần đúng thêm khoảng <b>' + Math.max(1, Math.ceil(SC.cut_pct * tot[1] / 100 - tot[0])) + ' câu</b> trên đề ' + tot[1] + ' câu.';
      return '<div class="sr-advice"><h4>Nhận xét và hướng ôn tập</h4>' +
        '<p><b>Ước tính khi thi thật:</b> với kết quả ' + p0 + ' % câu đúng như lần này, nếu thi thật bạn có khả năng đạt khoảng <b>' + scaled + ' điểm</b> (dao động ' + lo + '–' + hi + ' tuỳ độ khó của đề), tức là <b>' + (scaled >= SC.pass ? 'có khả năng đỗ' : 'chưa đủ điểm đỗ') + '</b>.' + gap +
        (scaled >= SC.pass && toScaled(tot, SC.cut_pct + 5) < SC.pass ? ' Điểm còn sát ngưỡng, nên ôn thêm để có dư.' : '') + '</p>' +
        (items ? '<p><b>Phần kiến thức còn yếu</b> (dưới 70 %, yếu nhất trước) và bài nên xem lại:</p><ol>' + items + '</ol>' : '<p>Không có mảng nào dưới 70 %. Giữ phong độ bằng cách làm đề số khác sau một tuần.</p>') +
        '<p class="small muted">Ước tính dựa trên quy tắc quy đổi của PHATECO (' + SC.cut_pct + ' % đúng ≈ ' + SC.pass + ' điểm, tính trên toàn bộ câu của đề), không phải dự báo chính thức của API. Mảng có ít câu (1–3 câu) chỉ mang tính tham khảo; đề đầy đủ 170 câu cho nhận xét chính xác hơn.</p></div>';
    }
    var nm = A.get('mockname', '');
    run.innerHTML = '<div class="card pad stack score-report' + (passed ? ' pass' : ' fail') + '">' +
      '<div class="sr-head"><div><label class="sr-cand">Thí sinh: <input type="text" data-cand placeholder="Nhập họ tên để in" value="' + esc(nm) + '"></label>' +
      '<h3>API 570 · Piping Inspector · Thi thử PHATECO</h3>' +
      '<dl class="sr-meta"><dt>Ngày thi</dt><dd>' + new Date().toLocaleDateString('vi-VN') + '</dd><dt>Đề</dt><dd>' + esc(R.label) + '</dd><dt>Chế độ</dt><dd>' + (R.mode === 'strict' ? 'Thi thật (đúng giờ)' : 'Luyện tập') + '</dd><dt>Mã kết quả</dt><dd>' + code + '</dd></dl></div>' +
      '<div class="sr-badge"><span>' + (passed ? 'ĐẠT' : 'CHƯA ĐẠT') + '</span><b>' + scaled + '</b><small>thang ' + SC.min + '–' + SC.max + ', đạt từ ' + SC.pass + '</small></div></div>' +
      '<p>' + (passed ? 'Chúc mừng, điểm quy đổi của bạn đạt hoặc vượt mức đỗ ' + SC.pass + '.' : 'Điểm quy đổi của bạn chưa đạt mức đỗ ' + SC.pass + '.') + ' Bảng dưới đây cho biết bạn làm tốt đến đâu ở từng mảng kiến thức; điểm càng lệch sang trái (cam) là mảng cần ôn thêm.</p>' +
      '<div class="sr-doms"><div class="sr-scale"><span></span><span>Yếu</span><span>Khá</span><span>Tốt</span><span></span></div>' + domRows + '</div>' +
      '<div class="tbl"><table><thead><tr><th>Phần thi</th><th>Đúng / tổng</th><th>Tỷ lệ</th><th>Thời gian</th></tr></thead><tbody>' +
      '<tr><td>Phần 1 · Đóng sách</td><td>' + res.closed[0] + '/' + res.closed[1] + '</td><td>' + pc(res.closed) + '%</td><td>' + (R.parts[0].used ? fmtT(R.parts[0].used) : '—') + '</td></tr>' +
      '<tr><td>Phần 2 · Mở sách</td><td>' + res.open[0] + '/' + res.open[1] + '</td><td>' + pc(res.open) + '%</td><td>' + (R.parts[1].used ? fmtT(R.parts[1].used) : '—') + '</td></tr>' +
      '<tr><th>Toàn đề</th><th>' + tot[0] + '/' + tot[1] + '</th><th>' + pc(tot) + '%</th><th>Điểm quy đổi ' + scaled + '</th></tr></tbody></table></div>' +
      advice() +
      '<details class="muted small"><summary>Cách tính điểm quy đổi</summary><p>Tỷ lệ câu đúng trên toàn đề được đổi sang thang ' + SC.min + '–' + SC.max + ': 0 % → ' + SC.min + ', ' + SC.cut_pct + ' % → ' + SC.pass + ' (mức đỗ), 100 % → ' + SC.max + ', ở giữa nội suy thẳng. Ví dụ ' + BP.target + ' % đúng ≈ ' + toScaled([BP.target, 100]) + ' điểm. API ICP cũng báo điểm theo thang 200–500, đỗ 400, nhưng số câu đúng ứng với 400 thay đổi theo từng đề và không công bố, nên ngưỡng ' + SC.cut_pct + ' % ở đây là quy ước luyện tập của PHATECO, tính trên toàn bộ câu của đề thi thử (đề thật có 30 câu pretest không tính điểm, API chỉ chấm 140 câu). Xem phân tích ở trang <a href="' + ROOT + CERT + '/diem-yeu/">Các điểm yếu của bạn</a>. Mục tiêu an toàn của PHATECO: ≥ ' + BP.target + ' % ở mỗi phần.</p></details>' +
      '<p class="cta noprint"><button type="button" class="btn" data-print>In / lưu PDF kết quả</button></p></div>' +
      '<div class="card pad stack">' +
      '<h3>Theo chương (thấp nhất trước)</h3><div class="tbl"><table><thead><tr><th>Chương</th><th>Đúng</th><th>Tỷ lệ</th></tr></thead><tbody>' + chRows + '</tbody></table></div>' +
      '<p>Câu sai đã ghi vào thống kê: dùng <b>"Ưu tiên câu tôi hay sai"</b> ở phần luyện theo chương để làm lại.</p>' +
      '<p class="cta"><label class="chk"><input type="checkbox" data-only-wrong checked> Chỉ xem câu sai hoặc bỏ trống</label></p></div><div data-review></div>';
    var rv = run.querySelector('[data-review]');
    function review() {
      var onlyWrong = run.querySelector('[data-only-wrong]').checked, html = '';
      R.parts.forEach(function (P) {
        html += '<h3>' + esc(P.name) + '</h3>';
        P.ids.forEach(function (id, i) {
          var q = byId[id]; if (!q) return;
          var a = P.ans[i], good = q.answer.indexOf(a) >= 0;
          if (onlyWrong && good) return;
          var vi = q.options_vi || [];
          html += '<div class="q lang-' + R.lang + '"><div class="meta">Câu ' + (i + 1) + ' · ' + esc(q.chapter) + ' · ' + esc(q.ref) + (P.flag[i] ? ' · đã cắm cờ' : '') + '</div>' +
            '<div class="stem-en" lang="en">' + q.stem + '</div>' + (q.stem_vi ? '<div class="stem-vi">' + q.stem_vi + '</div>' : '') +
            '<ol>' + q.options.map(function (o, k) {
              var cls = q.answer.indexOf(k) >= 0 ? 'right' : (k === a ? 'wrong' : '');
              return '<li><button type="button" disabled class="' + cls + '"><b>' + 'ABCDE'[k] + '.</b> <span class="oen" lang="en">' + o + '</span>' + (vi[k] ? '<span class="ovi">' + vi[k] + '</span>' : '') + '</button></li>';
            }).join('') + '</ol>' +
            '<div class="exp"><b>' + (a < 0 ? 'Bỏ trống.' : good ? 'Đúng.' : 'Sai.') + ' Đáp án: ' + q.answer.map(function (x) { return 'ABCDE'[x]; }).join(', ') + '.</b> ' + q.explain_vi + '</div></div>';
        });
      });
      rv.innerHTML = html || '<p>Không có câu sai. Rất tốt!</p>';
    }
    run.querySelector('[data-only-wrong]').addEventListener('change', review);
    run.querySelector('[data-cand]').addEventListener('input', function (e) { A.set('mockname', e.target.value); });
    run.querySelector('[data-print]').addEventListener('click', function () { document.body.classList.add('print-score'); window.print(); setTimeout(function () { document.body.classList.remove('print-score'); }, 500); });
    review();
    run.scrollIntoView({ behavior: 'smooth' });
  }

  // ---------- Làm tiếp bài dở khi mở lại trang ----------
  function boot() {
    hist();
    var saved = A.get(KEY, null);
    if (!saved || saved.v !== 2) return;
    load().then(function () {
      S = saved;
      if (S.endAt && Date.now() > S.endAt) {
        if (S.phase === 'brk') { startPart(1, S.endAt); if (S.endAt && Date.now() > S.endAt) submitPart(); return; }
        if (S.phase === 'p0' || S.phase === 'p1') { submitPart(); return; }
      }
      render();
    });
  }
  if (window.APIT) boot(); else window.addEventListener('DOMContentLoaded', boot);
})();
