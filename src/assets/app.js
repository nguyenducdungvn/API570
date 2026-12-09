// Chức năng chung: đổi phiên bản nội dung, hồ sơ đơn giản, tiến độ, tra cứu.
(function () {
  'use strict';
  var LS = window.localStorage;
  // Gốc của site (đường dẫn có dấu / cuối), suy ra từ vị trí file app.js.
  if (!window.APIT_ROOT) window.APIT_ROOT = '/';
  function get(k, d) { try { var v = LS.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }
  function set(k, v) { try { LS.setItem(k, JSON.stringify(v)); } catch (e) {} }
  window.APIT = { get: get, set: set };
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  function fold(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd'); }
  window.APIT.fold = fold;

  // 1. Phiên bản nội dung: dd (VI dân dã) · cm (VI chuẩn mực) · en (EN standard)
  $$('[data-setv]').forEach(function (b) {
    b.setAttribute('aria-pressed', String(document.documentElement.dataset.v === b.dataset.setv));
    b.addEventListener('click', function () {
      var v = b.dataset.setv;
      document.documentElement.dataset.v = v;
      try { LS.setItem('pv', v); } catch (e) {}
      $$('[data-setv]').forEach(function (x) { x.setAttribute('aria-pressed', String(x.dataset.setv === v)); });
    });
  });

  // 2. Hồ sơ
  var prof = get('profile', null);
  var me = $('[data-me]');
  if (me && prof && prof.name) me.textContent = prof.name.split(' ').slice(-1)[0];
  var pf = $('[data-profile]');
  if (pf) {
    if (prof) { pf.name.value = prof.name || ''; pf.email.value = prof.email || ''; }
    pf.addEventListener('submit', function (e) {
      e.preventDefault();
      set('profile', { name: pf.name.value.trim(), email: pf.email.value.trim(), since: (prof && prof.since) || new Date().toISOString() });
      pf.insertAdjacentHTML('beforeend', '<p class="small" role="status">Đã lưu.</p>');
    });
  }

  // 3. Tiến độ bài học
  var done = get('done', {});
  $$('[data-mark-done]').forEach(function (b) {
    var id = b.dataset.markDone;
    function paint() { b.textContent = done[id] ? 'Đã học ✓ (bấm để bỏ)' : 'Đánh dấu đã học'; }
    paint();
    b.addEventListener('click', function () {
      if (done[id]) delete done[id]; else done[id] = new Date().toISOString();
      set('done', done); paint();
    });
  });
  var art = $('[data-lesson-id]');
  if (art) set('last', { id: art.dataset.lessonId, url: location.pathname, title: document.title.split(' · ').slice(0, 2).join(' · ') });
  $$('[data-lesson]').forEach(function (a) { if (done[a.dataset.lesson]) a.classList.add('done'); });
  var last = get('last', null);
  if (last && $('[data-continue-text]')) {
    $('[data-continue-text]').textContent = 'Bài gần nhất: ' + last.title;
    $('[data-continue-link]').href = last.url;
    $('[data-continue-link]').textContent = 'Học tiếp';
  }

  // 4. Ngày thi
  var ed = $('[data-examdate]');
  if (ed) {
    var hint = $('[data-examhint]');
    function showHint() {
      var d = ed.value ? new Date(ed.value) : null;
      if (!d) { hint.textContent = 'Chưa chọn ngày thi. Bạn có thể học theo nhịp riêng.'; return; }
      var days = Math.ceil((d - new Date()) / 86400000);
      hint.textContent = days > 0
        ? 'Còn ' + days + ' ngày. Gợi ý: khoảng ' + Math.max(1, Math.round(days / 14)) + ' ngày cho mỗi chương, dành 2 tuần cuối để thi thử.'
        : 'Ngày thi đã qua, hãy chọn ngày mới.';
    }
    ed.value = get('examdate', '') || '';
    showHint();
    ed.addEventListener('change', function () { set('examdate', ed.value); showHint(); });
  }

  // 5. Trang hồ sơ: tiến độ, sao lưu
  var pg = $('[data-progress]');
  if (pg) {
    var ids = Object.keys(done).sort();
    var stats = get('qstats', {});
    var att = Object.keys(stats).length, ok = 0;
    Object.keys(stats).forEach(function (k) { if (stats[k].last) ok++; });
    pg.innerHTML = '<p>Đã học <b>' + ids.length + '</b> bài' + (ids.length ? ': ' + ids.join(', ') : '') + '.</p>' +
      '<p>Đã làm <b>' + att + '</b> câu hỏi khác nhau, lần gần nhất đúng <b>' + ok + '</b> câu.</p>';
  }
  var ex = $('[data-export]');
  if (ex) ex.addEventListener('click', function () {
    var data = {}; for (var i = 0; i < LS.length; i++) { var k = LS.key(i); data[k] = LS.getItem(k); }
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([JSON.stringify(data, null, 1)], { type: 'application/json' }));
    a.download = 'du-lieu-hoc-api.json'; a.click();
  });
  var im = $('[data-import]');
  if (im) im.addEventListener('change', function () {
    var f = im.files[0]; if (!f) return;
    f.text().then(function (t) { var d = JSON.parse(t); Object.keys(d).forEach(function (k) { LS.setItem(k, d[k]); }); location.reload(); });
  });
  var rs = $('[data-reset]');
  if (rs) rs.addEventListener('click', function () { if (confirm('Xoá toàn bộ tiến độ và điểm trên máy này?')) { LS.clear(); location.reload(); } });

  // 6. Tra cứu
  var gf = $('[data-gloss-filter]');
  if (gf) gf.addEventListener('input', function () {
    var q = fold(gf.value);
    $$('[data-gloss] tbody tr').forEach(function (tr) { tr.hidden = q && fold(tr.textContent).indexOf(q) < 0; });
  });
  if ($('#pf')) {
    window.addEventListener('DOMContentLoaded', function () {
      if (!window.PagefindUI) { $('#pf').innerHTML = '<p class="muted">Bộ tìm kiếm chỉ có sau khi dựng site (npm run build).</p>'; return; }
      var ui = new window.PagefindUI({ element: '#pf', baseUrl: window.APIT_ROOT, showSubResults: true, translations: { placeholder: 'Tìm trong bài học…', zero_results: 'Không thấy kết quả cho [SEARCH_TERM]' } });
      var q = new URLSearchParams(location.search).get('q');
      if (q) ui.triggerSearch(q);
    });
  }
})();
