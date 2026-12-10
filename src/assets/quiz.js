// Ngân hàng câu hỏi: kiểm tra nhanh cuối bài, luyện theo chương, thống kê điểm yếu.
(function () {
  'use strict';
  // app.js nạp sau file này: gọi window.APIT lúc dùng, không chụp lúc nạp
  var A = { get: function (k, d) { return window.APIT ? window.APIT.get(k, d) : d; }, set: function (k, v) { if (window.APIT) window.APIT.set(k, v); } };
  var cache = {};
  function load(cert) {
    if (!cache[cert]) cache[cert] = fetch((window.APIT_ROOT || '/') + 'data/' + cert + '/questions.json').then(function (r) { return r.json(); });
    return cache[cert];
  }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  var TOPIC = { 'cr': 'Tốc độ ăn mòn', 'rl': 'Tuổi thọ còn lại', 'interval': 'Chu kỳ kiểm tra', 'class': 'Phân cấp đường ống', 'mawp': 'MAWP ống ăn mòn', 'tmin': 'Chiều dày yêu cầu', 'new-service': 'Ống mới / đổi môi chất', 'data': 'Dữ liệu chiều dày' };

  function record(q, ok) {
    var s = A.get('qstats', {});
    var r = s[q.id] || { n: 0, ok: 0, topic: q.topic, ch: q.chapter, lesson: q.lesson };
    r.n++; if (ok) r.ok++; r.last = ok; r.at = Date.now();
    s[q.id] = r; A.set('qstats', s);
  }

  // Vẽ một câu (stem/option có thể chứa HTML do PHATECO soạn: <sub>, <br>, <b>, <table>)
  function renderQ(q, i, lang, onAnswer) {
    var el = document.createElement('div');
    el.className = 'q lang-' + lang;
    var vi = q.options_vi || [];
    el.innerHTML =
      '<div class="meta">Câu ' + (i + 1) + ' · ' + (q.book === 'open' ? 'Open-book' : 'Closed-book') + ' · ' + esc(q.ref) + (q.verify ? ' · <span class="st st-verify">Cần kiểm chứng</span>' : '') + '</div>' +
      '<div class="stem-en" lang="en">' + q.stem + '</div>' + (q.stem_vi ? '<div class="stem-vi">' + q.stem_vi + '</div>' : '') +
      '<ol>' + q.options.map(function (o, k) {
        return '<li><button type="button" data-k="' + k + '"><b>' + 'ABCDE'[k] + '.</b> <span class="oen" lang="en">' + o + '</span>' + (vi[k] ? '<span class="ovi">' + vi[k] + '</span>' : '') + '</button></li>';
      }).join('') + '</ol>';
    var answered = false;
    el.querySelectorAll('button[data-k]').forEach(function (b) {
      b.addEventListener('click', function () {
        if (answered) return; answered = true;
        var k = +b.dataset.k, ok = q.answer.indexOf(k) >= 0;
        el.querySelectorAll('button[data-k]').forEach(function (x) {
          x.disabled = true;
          if (q.answer.indexOf(+x.dataset.k) >= 0) x.classList.add('right');
        });
        if (!ok) b.classList.add('wrong');
        el.insertAdjacentHTML('beforeend', '<div class="exp"><b>' + (ok ? 'Đúng.' : 'Chưa đúng. Đáp án: ' + q.answer.map(function (a) { return 'ABCDE'[a]; }).join(', ') + '.') + '</b> ' + q.explain_vi + '<div class="small">Căn cứ: ' + esc(q.ref) + '</div></div>');
        record(q, ok);
        onAnswer && onAnswer(ok);
      });
    });
    return el;
  }

  function runSet(box, qs, lang, opts) {
    opts = opts || {};
    box.innerHTML = '';
    var head = document.createElement('div'); head.className = 'cta between';
    box.appendChild(head);
    var right = 0, done = 0, t0 = Date.now(), timer = null;
    function paintHead() {
      head.innerHTML = '<span class="score">' + right + ' / ' + done + ' đúng · ' + qs.length + ' câu</span>' +
        (opts.limit ? '<span class="timer" data-t></span>' : '');
    }
    paintHead();
    if (opts.limit) {
      timer = setInterval(function () {
        var left = Math.max(0, opts.limit - Math.floor((Date.now() - t0) / 1000));
        var t = head.querySelector('[data-t]'); if (t) t.textContent = 'Còn ' + Math.floor(left / 60) + ':' + String(left % 60).padStart(2, '0');
        if (!left) { clearInterval(timer); box.querySelectorAll('button[data-k]').forEach(function (b) { b.disabled = true; }); head.insertAdjacentHTML('beforeend', '<b>Hết giờ</b>'); }
      }, 1000);
    }
    qs.forEach(function (q, i) {
      box.appendChild(renderQ(q, i, lang, function (ok) {
        done++; if (ok) right++; paintHead();
        if (done === qs.length) { clearInterval(timer); finish(); }
      }));
    });
    function finish() {
      var pct = Math.round(100 * right / qs.length);
      var weak = {};
      qs.forEach(function (q) { var s = A.get('qstats', {})[q.id]; if (s && !s.last) weak[q.topic] = (weak[q.topic] || 0) + 1; });
      var w = Object.keys(weak).sort(function (a, b) { return weak[b] - weak[a]; });
      var links = {};
      qs.forEach(function (q) { if (weak[q.topic] && q.lesson_url) links[q.topic] = q.lesson_url; });
      box.insertAdjacentHTML('beforeend', '<div class="card pad"><p class="score">Kết quả: ' + right + '/' + qs.length + ' (' + pct + '%)</p>' +
        (w.length ? '<p>Mảng cần ôn lại: ' + w.map(function (t) { return (links[t] ? '<a href="' + links[t] + '">' : '') + esc(TOPIC[t] || t) + (links[t] ? '</a>' : '') + ' (' + weak[t] + ' câu sai)'; }).join(', ') + '.</p>' : '<p>Không sai câu nào. Tốt lắm!</p>') + '</div>');
    }
  }

  function lessonUrl(q) { return (window.APIT_ROOT || '/') + q.cert + '/' + String(q.chapter).toLowerCase() + '/'; }

  // Kiểm tra nhanh cuối bài
  document.querySelectorAll('[data-quiz]').forEach(function (box) {
    var id = box.dataset.quiz, n = +box.dataset.n || 5;
    load(box.dataset.cert).then(function (all) {
      var qs = shuffle(all.filter(function (q) { return q.lesson === id; })).slice(0, n);
      if (!qs.length) { box.innerHTML = '<p class="muted">Bài này chưa có câu hỏi.</p>'; return; }
      runSet(box, qs, 'both');
    }).catch(function () { box.innerHTML = '<p class="muted">Không tải được câu hỏi.</p>'; });
  });

  // Luyện thi
  var form = document.querySelector('[data-practice]');
  var run = document.querySelector('[data-quiz-run]');
  if (form && run) {
    var p = new URLSearchParams(location.search);
    if (p.get('ch')) form.ch.value = p.get('ch');
    var LES = p.get('les') ? p.get('les').split(',') : null;
    if (LES) {
      var note = document.createElement('p'); note.className = 'tip';
      note.innerHTML = '<b>Luyện cấp tốc theo mảng yếu' + (p.get('dom') ? ': ' + esc(p.get('dom')) : '') + '.</b> Chỉ lấy câu của các bài ' + esc(LES.join(', ')) + '. <a href="' + location.pathname + '">Bỏ lọc</a>';
      form.parentNode.insertBefore(note, form);
      if (p.get('n') && form.n) form.n.value = p.get('n');
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      load(run.dataset.cert).then(function (all) {
        var st = A.get('qstats', {});
        var pool = all.filter(function (q) { return (!form.ch.value || q.chapter === form.ch.value) && (!form.book.value || q.book === form.book.value) && (!LES || LES.indexOf(q.lesson) >= 0 || LES.indexOf(q.chapter) >= 0); });
        pool = shuffle(pool);
        if (form.weak.checked) pool.sort(function (a, b) { var sa = st[a.id], sb = st[b.id]; var wa = sa ? (sa.n - sa.ok) / sa.n : 0.5, wb = sb ? (sb.n - sb.ok) / sb.n : 0.5; return wb - wa; });
        var qs = pool.slice(0, +form.n.value);
        qs.forEach(function (q) { q.cert = run.dataset.cert; q.lesson_url = lessonUrl(q); });
        if (!qs.length) { run.innerHTML = '<p class="muted">Không có câu phù hợp.</p>'; return; }
        var limit = form.timed.checked ? Math.round(qs.reduce(function (s, q) { return s + (q.book === 'open' ? 225 : 90); }, 0)) : 0;
        runSet(run, qs, form.lang.value, { limit: limit });
        run.scrollIntoView({ behavior: 'smooth' });
      });
    });
  }

  // Thống kê điểm yếu theo chủ đề (chạy sau khi app.js sẵn sàng)
  function weakStats() {
  var ws = document.querySelector('[data-weak-stats]');
  if (ws) {
    var s = A.get('qstats', {}), agg = {};
    Object.keys(s).forEach(function (k) { var r = s[k], t = (r.ch ? r.ch + ' · ' : '') + (TOPIC[r.topic] || r.topic || 'khác'); agg[t] = agg[t] || { n: 0, ok: 0 }; agg[t].n += r.n; agg[t].ok += r.ok; });
    var keys = Object.keys(agg);
    if (keys.length) ws.innerHTML = '<div class="tbl"><table><thead><tr><th>Chương · chủ đề</th><th>Lượt làm</th><th>Tỷ lệ đúng</th></tr></thead><tbody>' +
      keys.sort(function (a, b) { return agg[a].ok / agg[a].n - agg[b].ok / agg[b].n; }).map(function (t) {
        var pc = Math.round(100 * agg[t].ok / agg[t].n);
        return '<tr><td>' + esc(t) + '</td><td>' + agg[t].n + '</td><td><div class="bar" title="' + pc + '%"><i style="width:' + pc + '%"></i></div> ' + pc + '%</td></tr>';
      }).join('') + '</tbody></table></div>';
  }
  }
  if (window.APIT) weakStats(); else window.addEventListener('DOMContentLoaded', weakStats);
})();
