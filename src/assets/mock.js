// Thi thử đầy đủ: phần đóng sách rồi phần mở sách, bấm giờ riêng, không hiện đáp án khi làm,
// chấm điểm theo phần và theo chương, xem lại lời giải, lưu lịch sử trên trình duyệt.
(function () {
  'use strict';
  var form = document.querySelector('[data-mock]');
  var run = document.querySelector('[data-mock-run]');
  if (!form || !run) return;
  var A = { get: function (k, d) { return window.APIT ? window.APIT.get(k, d) : d; }, set: function (k, v) { if (window.APIT) window.APIT.set(k, v); } };
  var BP = JSON.parse(form.dataset.blueprint);
  var CERT = form.dataset.cert;
  var ROOT = window.APIT_ROOT || '/';

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function rng(seed) { var a = seed >>> 0; return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  function shuffle(arr, r) { var a = arr.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function fmtT(s) { var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return (h ? h + ':' + String(m).padStart(2, '0') : m) + ':' + String(x).padStart(2, '0'); }

  // Chia hạn ngạch theo tỷ lệ (phương pháp phần dư lớn nhất)
  function scale(quota, total) {
    var keys = Object.keys(quota), sum = keys.reduce(function (s, k) { return s + quota[k]; }, 0);
    var out = {}, rem = [], used = 0;
    keys.forEach(function (k) { var v = quota[k] * total / sum; out[k] = Math.floor(v); used += out[k]; rem.push([k, v - out[k]]); });
    rem.sort(function (a, b) { return b[1] - a[1]; });
    for (var i = 0; used < total; i++, used++) out[rem[i % rem.length][0]]++;
    return out;
  }

  // Lấy câu cho một phần: đề cố định k lấy đoạn thứ k của danh sách đã xáo bằng hạt giống cố định (các đề ít trùng nhau)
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
    return shuffle(chosen, r);
  }

  function hist() {
    var h = A.get('mocks', []), box = document.querySelector('[data-mock-hist]');
    if (!box) return;
    if (!h.length) { box.innerHTML = '<p class="muted">Chưa làm đề thi thử nào.</p>'; return; }
    box.innerHTML = '<div class="tbl"><table><thead><tr><th>Ngày</th><th>Đề</th><th>Đóng sách</th><th>Mở sách</th><th>Tổng</th></tr></thead><tbody>' +
      h.slice().reverse().map(function (x) {
        function c(p) { var pc = p[1] ? Math.round(100 * p[0] / p[1]) : 0; return p[0] + '/' + p[1] + ' (' + pc + '%)'; }
        var tot = [x.closed[0] + x.open[0], x.closed[1] + x.open[1]];
        return '<tr><td>' + new Date(x.at).toLocaleDateString('vi-VN') + '</td><td>' + esc(x.label) + '</td><td>' + c(x.closed) + '</td><td>' + c(x.open) + '</td><td><b>' + c(tot) + '</b></td></tr>';
      }).join('') + '</tbody></table></div>';
  }
  if (window.APIT) hist(); else window.addEventListener('DOMContentLoaded', hist);

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (run.dataset.busy && !confirm('Đang có bài thi thử dở. Bỏ bài đó và bắt đầu đề mới?')) return;
    fetch(ROOT + 'data/' + CERT + '/questions.json').then(function (r) { return r.json(); }).then(function (all) {
      var size = form.size.value, formNo = +form.no.value, lang = form.lang.value, timed = form.timed.checked;
      var total = size === 'short' ? BP.short : BP.closed_n + BP.open_n;
      var nC = size === 'short' ? Math.round(BP.short * BP.closed_n / (BP.closed_n + BP.open_n)) : BP.closed_n, nO = total - nC;
      var r = rng(formNo ? formNo * 7919 : Date.now() % 2147483647);
      var parts = [
        { key: 'closed', name: 'Phần 1 · Đóng sách', qs: pick(all, 'closed', scale(BP.closed, nC), formNo, r), sec: Math.round(BP.closed_min * 60 * nC / BP.closed_n) },
        { key: 'open', name: 'Phần 2 · Mở sách', qs: pick(all, 'open', scale(BP.open, nO), formNo, r), sec: Math.round(BP.open_min * 60 * nO / BP.open_n) }
      ];
      var label = (size === 'short' ? 'Rút gọn ' + total : 'Đầy đủ ' + total) + ' câu · ' + (formNo ? 'Đề số ' + formNo : 'Ngẫu nhiên');
      run.dataset.busy = '1';
      doPart(parts, 0, lang, timed, label);
      run.scrollIntoView({ behavior: 'smooth' });
    }).catch(function () { run.innerHTML = '<p class="muted">Không tải được ngân hàng câu hỏi.</p>'; });
  });

  function doPart(parts, idx, lang, timed, label) {
    var P = parts[idx], ans = P.ans = new Array(P.qs.length).fill(-1), flag = new Array(P.qs.length).fill(false);
    var t0 = Date.now(), timer = null;
    run.innerHTML = '<div class="mock-bar"><b>' + esc(P.name) + '</b> · <span data-done>0</span>/' + P.qs.length + ' câu đã chọn' +
      (timed ? ' · <span class="timer" data-t></span>' : '') + ' <button type="button" class="btn pri" data-submit>Nộp phần này</button></div>' +
      '<div class="mock-nav" data-nav></div><div data-list></div>' +
      '<p class="cta"><button type="button" class="btn pri" data-submit>Nộp ' + (idx === 0 ? 'phần 1, sang phần 2' : 'bài') + '</button></p>';
    var list = run.querySelector('[data-list]'), nav = run.querySelector('[data-nav]');
    P.qs.forEach(function (q, i) {
      var el = document.createElement('div');
      el.className = 'q lang-' + lang; el.id = 'mq' + i;
      var vi = q.options_vi || [];
      el.innerHTML = '<div class="meta">Câu ' + (i + 1) + ' · ' + (q.book === 'open' ? 'Open-book' : 'Closed-book') +
        ' <label class="flag"><input type="checkbox"> Đánh dấu xem lại</label></div>' +
        '<div class="stem-en" lang="en">' + q.stem + '</div>' + (q.stem_vi ? '<div class="stem-vi">' + q.stem_vi + '</div>' : '') +
        '<ol>' + q.options.map(function (o, k) {
          return '<li><button type="button" data-k="' + k + '"><b>' + 'ABCDE'[k] + '.</b> <span class="oen" lang="en">' + o + '</span>' + (vi[k] ? '<span class="ovi">' + vi[k] + '</span>' : '') + '</button></li>';
        }).join('') + '</ol>';
      el.querySelectorAll('button[data-k]').forEach(function (b) {
        b.addEventListener('click', function () {
          ans[i] = +b.dataset.k;
          el.querySelectorAll('button[data-k]').forEach(function (x) { x.classList.toggle('sel', x === b); });
          paint();
        });
      });
      el.querySelector('.flag input').addEventListener('change', function (ev) { flag[i] = ev.target.checked; paint(); });
      list.appendChild(el);
      var nb = document.createElement('button');
      nb.type = 'button'; nb.textContent = i + 1;
      nb.addEventListener('click', function () { el.scrollIntoView({ behavior: 'smooth', block: 'start' }); });
      nav.appendChild(nb);
    });
    function paint() {
      run.querySelector('[data-done]').textContent = ans.filter(function (a) { return a >= 0; }).length;
      nav.querySelectorAll('button').forEach(function (b, i) { b.className = (ans[i] >= 0 ? 'ans' : '') + (flag[i] ? ' flg' : ''); });
    }
    paint();
    function submit(force) {
      var left = ans.filter(function (a) { return a < 0; }).length;
      if (!force && left && !confirm('Còn ' + left + ' câu chưa chọn (không trừ điểm câu sai, nên chọn hết). Vẫn nộp?')) return;
      if (timer) clearInterval(timer);
      P.used = Math.round((Date.now() - t0) / 1000);
      if (idx + 1 < parts.length) { doPart(parts, idx + 1, lang, timed, label); window.scrollTo({ top: run.offsetTop - 80, behavior: 'smooth' }); }
      else finish(parts, lang, label);
    }
    run.querySelectorAll('[data-submit]').forEach(function (b) { b.addEventListener('click', function () { submit(false); }); });
    if (timed) {
      var tEl = run.querySelector('[data-t]');
      var tick = function () {
        var left = Math.max(0, P.sec - Math.floor((Date.now() - t0) / 1000));
        tEl.textContent = 'Còn ' + fmtT(left);
        if (!left) { alert('Hết giờ ' + P.name + '. Bài được nộp tự động.'); submit(true); }
      };
      tick(); timer = setInterval(tick, 1000);
    }
  }

  function finish(parts, lang, label) {
    delete run.dataset.busy;
    var st = A.get('qstats', {}), byCh = {}, res = {};
    parts.forEach(function (P) {
      var ok = 0;
      P.qs.forEach(function (q, i) {
        var good = q.answer.indexOf(P.ans[i]) >= 0;
        if (good) ok++;
        var c = byCh[q.chapter] = byCh[q.chapter] || { n: 0, ok: 0 };
        c.n++; if (good) c.ok++;
        var s = st[q.id] || { n: 0, ok: 0, topic: q.topic, ch: q.chapter, lesson: q.lesson };
        s.n++; if (good) s.ok++; s.last = good; s.at = Date.now(); st[q.id] = s;
      });
      res[P.key] = [ok, P.qs.length];
    });
    A.set('qstats', st);
    var h = A.get('mocks', []); h.push({ at: Date.now(), label: label, closed: res.closed, open: res.open }); A.set('mocks', h.slice(-30));
    hist();
    function pc(p) { return p[1] ? Math.round(100 * p[0] / p[1]) : 0; }
    function verdict(p) { return pc(p) >= BP.target ? '<span class="st st-approved">đạt mục tiêu</span>' : '<span class="st st-draft">chưa đạt mục tiêu</span>'; }
    var tot = [res.closed[0] + res.open[0], res.closed[1] + res.open[1]];
    var chRows = Object.keys(byCh).sort(function (a, b) { return byCh[a].ok / byCh[a].n - byCh[b].ok / byCh[b].n; }).map(function (ch) {
      var c = byCh[ch], p = Math.round(100 * c.ok / c.n);
      return '<tr><td><a href="' + ROOT + CERT + '/' + ch.toLowerCase() + '/">' + esc(ch) + '</a> ' + esc(BP.titles[ch] || '') + '</td><td>' + c.ok + '/' + c.n + '</td><td><div class="bar" title="' + p + '%"><i style="width:' + p + '%"></i></div> ' + p + '%' + (p < 70 ? ' · <b>ôn lại</b>' : '') + '</td></tr>';
    }).join('');
    run.innerHTML = '<div class="card pad stack"><h3>Kết quả: ' + esc(label) + '</h3>' +
      '<p class="score">Tổng ' + tot[0] + '/' + tot[1] + ' (' + pc(tot) + '%)</p>' +
      '<p>Phần 1 đóng sách: <b>' + res.closed[0] + '/' + res.closed[1] + ' (' + pc(res.closed) + '%)</b> ' + verdict(res.closed) + (parts[0].used ? ' · ' + fmtT(parts[0].used) : '') + '<br>' +
      'Phần 2 mở sách: <b>' + res.open[0] + '/' + res.open[1] + ' (' + pc(res.open) + '%)</b> ' + verdict(res.open) + (parts[1].used ? ' · ' + fmtT(parts[1].used) : '') + '</p>' +
      '<p class="muted small">Mục tiêu luyện tập PHATECO: ≥ ' + BP.target + ' % mỗi phần. Đây không phải điểm đỗ chính thức (API dùng điểm quy đổi).</p>' +
      '<h3>Theo chương (thấp nhất trước)</h3><div class="tbl"><table><thead><tr><th>Chương</th><th>Đúng</th><th>Tỷ lệ</th></tr></thead><tbody>' + chRows + '</tbody></table></div>' +
      '<p>Câu sai đã được ghi vào thống kê: dùng <b>"Ưu tiên câu tôi hay sai"</b> ở phần luyện theo chương phía trên để làm lại.</p>' +
      '<p class="cta"><label class="chk"><input type="checkbox" data-only-wrong checked> Chỉ xem câu sai hoặc bỏ trống</label></p></div><div data-review></div>';
    var rv = run.querySelector('[data-review]');
    function review() {
      var onlyWrong = run.querySelector('[data-only-wrong]').checked, html = '';
      parts.forEach(function (P) {
        html += '<h3>' + esc(P.name) + '</h3>';
        P.qs.forEach(function (q, i) {
          var a = P.ans[i], good = q.answer.indexOf(a) >= 0;
          if (onlyWrong && good) return;
          var vi = q.options_vi || [];
          html += '<div class="q lang-' + lang + '"><div class="meta">Câu ' + (i + 1) + ' · ' + esc(q.chapter) + ' · ' + esc(q.ref) + '</div>' +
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
    review();
    run.scrollIntoView({ behavior: 'smooth' });
  }
})();
