/* Trang "Các điểm yếu của bạn": so sánh nhiều lần thi theo 11 mảng kiến thức, phân loại xu hướng,
   chỉ ra vùng yếu nhất, lộ trình khắc phục và bài ôn cấp tốc. Dữ liệu chỉ nằm trên máy người học. */
(function () {
  var app = document.querySelector('[data-weak-app]');
  if (!app) return;
  var W = JSON.parse(app.dataset.weak), D = W.domains, SC = W.scale, out = app.querySelector('[data-weak-out]');
  var RKEY = 'realreports_' + W.cert;
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function get(k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }
  function set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function toScaled(x) { var c = SC.cut_pct; return Math.round(x <= c ? SC.min + (SC.pass - SC.min) * x / c : SC.pass + (SC.max - SC.pass) * (x - c) / (100 - c)); }
  function fromScaled(y) { var c = SC.cut_pct; return y <= SC.pass ? c * (y - SC.min) / (SC.pass - SC.min) : c + (100 - c) * (y - SC.pass) / (SC.max - SC.pass); }
  var ROOT = (window.APIT_ROOT || '/');

  // ----- nguồn dữ liệu -----
  function fromMocks() {
    return get('mocks', []).filter(function (m) { return m.dom; }).map(function (m, i) {
      return { label: 'Thi thử ' + (i + 1) + ' · ' + new Date(m.at).toLocaleDateString('vi-VN'), scaled: m.scaled,
        dom: m.dom.map(function (x) { return x && x[1] ? Math.round(100 * x[0] / x[1]) : null; }), n: m.dom.map(function (x) { return x ? x[1] : 0; }) };
    });
  }
  function fromReal() { return get(RKEY, []); }
  function fromExample() { return (W.example && W.example.attempts) || []; }

  // ----- phân loại xu hướng từng mảng -----
  function classify(v) {
    var s = v.filter(function (x) { return x != null; });
    if (!s.length) return { cat: 'none' };
    var last = s[s.length - 1], first = s[0], prev = s.length > 1 ? s[s.length - 2] : null;
    var mx = Math.max.apply(null, s), mn = Math.min.apply(null, s), range = mx - mn;
    var up = 0, down = 0;
    for (var i = 1; i < s.length; i++) { if (s[i] - s[i - 1] >= 5) up++; if (s[i] - s[i - 1] <= -5) down++; }
    var cat;
    if (s.length === 1) cat = last < 60 ? 'weak' : last < 70 ? 'mid' : 'ok';
    else if ((up && down && range >= 15) || (prev != null && prev >= 65 && last - prev <= -15)) cat = 'unstable'; // lên xuống thất thường, hoặc tụt mạnh từ mức khá
    else if (last - first <= -10 || (prev != null && last - prev <= -10)) cat = 'down';
    else if (last - first >= 10) cat = 'up';
    else cat = last < 65 ? 'flat-low' : 'stable';
    return { cat: cat, last: last, first: first, prev: prev, range: range, avg: s.reduce(function (a, b) { return a + b; }, 0) / s.length };
  }
  var CAT = {
    up: ['Cải thiện', 'wk-up', '↗'], down: ['Đi xuống', 'wk-down', '↘'], unstable: ['Không ổn định', 'wk-unst', '↕'],
    'flat-low': ['Dậm chân, còn thấp', 'wk-flat', '→'], stable: ['Ổn định', 'wk-ok', '→'],
    weak: ['Yếu', 'wk-down', '•'], mid: ['Trung bình', 'wk-flat', '•'], ok: ['Tốt', 'wk-ok', '•'], none: ['Chưa có dữ liệu', '', '']
  };

  function lessonLinks(k, max) {
    return D[k].lessons.slice(0, max || 99).map(function (L) {
      return '<a href="' + L.url + '">' + esc(L.id) + ' · ' + esc(L.t) + '</a>' + (L.sup ? ' <span class="st st-approved">bổ sung</span>' : '');
    }).join('; ');
  }
  function drillLink(k, n) {
    return ROOT + W.cert + '/luyen-thi/?les=' + encodeURIComponent(D[k].from.join(',')) + '&dom=' + encodeURIComponent(D[k].en) + '&n=' + (n || 20);
  }

  function render(rows, srcName) {
    if (!rows.length) {
      out.innerHTML = srcName === 'mock'
        ? '<p class="muted">Chưa có lần thi thử nào có điểm theo mảng. Hãy làm một đề ở trang <a href="' + ROOT + W.cert + '/luyen-thi/#thi-thu">Luyện thi</a> (đề đầy đủ cho kết quả chính xác nhất), hoặc nhập phiếu điểm thi thật ở trên.</p>'
        : '<p class="muted">Chưa có phiếu nào. Mở mục "Nhập phiếu điểm thi thật" ở trên.</p>';
      return;
    }
    var res = D.map(function (d, k) { var v = rows.map(function (r) { return r.dom[k]; }); var c = classify(v); c.k = k; c.v = v; return c; });
    // ----- tổng điểm -----
    var sc = rows.map(function (r) { return r.scaled || (r.dom.some(function (x) { return x != null; }) ? toScaled(avg(r.dom)) : null); });
    function avg(a) { var s = a.filter(function (x) { return x != null; }); return s.reduce(function (p, q) { return p + q; }, 0) / (s.length || 1); }
    var lastSc = sc[sc.length - 1];
    var head = '<h3>Tổng điểm quy đổi qua các lần</h3><div class="wk-trend">' + rows.map(function (r, i) {
      var y = sc[i]; return '<div class="wk-pt ' + (y >= SC.pass ? 'pass' : '') + '"><b>' + (y || '—') + '</b><span>' + esc(r.label) + (r.gap ? '<br><small>' + esc(r.gap) + '</small>' : '') + '</span></div>';
    }).join('<i>→</i>') + '</div>';
    if (lastSc) {
      if (lastSc >= SC.pass) head += '<p>Lần gần nhất <b>' + lastSc + '</b>: đạt mức ' + SC.pass + '. Giữ phong độ bằng đề thi thử đầy đủ mỗi tuần và vá các mảng dưới 65.</p>';
      else {
        var needPct = fromScaled(SC.pass) - fromScaled(lastSc), needQ = Math.max(1, Math.ceil(needPct * 170 / 100));
        head += '<p>Lần gần nhất <b>' + lastSc + '</b>: còn thiếu <b>' + (SC.pass - lastSc) + ' điểm quy đổi</b>, tương đương khoảng <b>' + needPct.toFixed(1).replace('.', ',') + ' % câu đúng ≈ ' + needQ + ' câu</b> trên đề 170 câu. Nên đặt mục tiêu dư 5 % (khoảng ' + (needQ + 8) + ' câu) để không phụ thuộc độ khó của đề.</p>';
      }
    }
    // ----- bảng so sánh -----
    var th = rows.map(function (r) { return '<th>' + esc(r.label) + '</th>'; }).join('');
    var tb = res.slice().sort(function (a, b) { return (a.last == null) - (b.last == null) || a.last - b.last; }).map(function (c) {
      var d = D[c.k], C = CAT[c.cat];
      return '<tr><td><b>' + esc(d.vi) + '</b><br><small lang="en">' + esc(d.en) + '</small></td>' +
        c.v.map(function (x, i) {
          var dl = i && x != null && c.v[i - 1] != null ? x - c.v[i - 1] : null;
          return '<td><div class="wk-cell"><span class="wk-bar"><i style="width:' + (x || 0) + '%"></i></span>' + (x == null ? '—' : x) + (dl != null && Math.abs(dl) >= 5 ? ' <small class="' + (dl > 0 ? 'wk-pos' : 'wk-neg') + '">' + (dl > 0 ? '+' : '') + dl + '</small>' : '') + '</div></td>';
        }).join('') + '<td><span class="wk-tag ' + C[1] + '">' + C[2] + ' ' + C[0] + '</span></td></tr>';
    }).join('');
    var table = '<h3>So sánh từng mảng (yếu nhất ở lần gần nhất lên đầu)</h3><div class="tbl"><table class="wk-table"><thead><tr><th>Mảng kiến thức</th>' + th + '<th>Xu hướng</th></tr></thead><tbody>' + tb + '</tbody></table></div>';
    // ----- nhóm -----
    function names(cat) { return res.filter(function (c) { return cat.indexOf(c.cat) >= 0; }).map(function (c) { return esc(D[c.k].vi) + ' (' + c.v.filter(function (x) { return x != null; }).join(' → ') + ')'; }); }
    var grp = '<div class="wk-groups">' +
      box('wk-up', '↗ Đã cải thiện', names(['up'])) + box('wk-unst', '↕ Không ổn định', names(['unstable'])) +
      box('wk-down', '↘ Đi xuống', names(['down'])) + box('wk-flat', '→ Dậm chân, còn thấp', names(['flat-low'])) + '</div>';
    function box(cls, t, a) { return '<div class="wk-box ' + cls + '"><b>' + t + '</b>' + (a.length ? '<ul><li>' + a.join('</li><li>') + '</li></ul>' : '<p class="small muted">Không có</p>') + '</div>'; }
    // ----- ưu tiên -----
    var pr = res.filter(function (c) { return c.last != null; }).map(function (c) {
      var w = (100 - c.last) + (c.cat === 'down' ? 15 : 0) + (c.cat === 'unstable' ? 12 : 0) + (c.cat === 'flat-low' ? 8 : 0) + (c.cat === 'weak' ? 10 : 0);
      return { c: c, w: w };
    }).sort(function (a, b) { return b.w - a.w; });
    var weakest = pr.filter(function (x) { return x.c.last < 70 || ['down', 'unstable', 'flat-low', 'weak'].indexOf(x.c.cat) >= 0; });
    var urgent = weakest.slice(0, 3), next = weakest.slice(3, 7), keep = pr.filter(function (x) { return weakest.indexOf(x) < 0; });
    var weakTxt = '<h3>Vùng yếu nhất</h3><ol>' + weakest.slice(0, 5).map(function (x) {
      return '<li><b>' + esc(D[x.c.k].vi) + '</b>: ' + x.c.last + ' ở lần gần nhất (' + CAT[x.c.cat][0].toLowerCase() + ')</li>';
    }).join('') + '</ol>';
    function step(x, days) {
      var k = x.c.k, why = { down: 'đang đi xuống', unstable: 'lên xuống thất thường', 'flat-low': 'dậm chân', weak: 'còn yếu' }[x.c.cat] || 'dưới 70';
      return '<li><b>' + esc(D[k].vi) + '</b> <small>(' + why + ', lần gần nhất ' + x.c.last + ')</small><br>Đọc lại: ' + lessonLinks(k, 8) +
        '<br><a class="btn" href="' + drillLink(k, days ? 40 : 20) + '">Luyện ' + (days ? 40 : 20) + ' câu cấp tốc của mảng này</a></li>';
    }
    var plan = '<h3>Lộ trình khắc phục</h3>' +
      '<div class="wk-phase"><h4>Giai đoạn 1 · Cấp tốc (7–10 ngày)</h4><p class="small">Mỗi ngày 1 mảng: sáng đọc lại bài (bản "Chuẩn mực" để bám chữ của code), chiều luyện 40 câu của mảng, tối ghi lại câu sai vào sổ. Ngày thứ 4 và thứ 8 làm lại câu sai.</p><ol>' + (urgent.map(function (x) { return step(x, 1); }).join('') || '<li>Không có mảng cần cấp tốc.</li>') + '</ol></div>' +
      (next.length ? '<div class="wk-phase"><h4>Giai đoạn 2 · Củng cố (2–3 tuần)</h4><p class="small">Mỗi mảng 2 buổi: 1 buổi đọc + làm bài tính, 1 buổi 20 câu trộn. Cuối tuần làm đề thi thử rút gọn 50 câu.</p><ol>' + next.map(function (x) { return step(x, 0); }).join('') + '</ol></div>' : '') +
      '<div class="wk-phase"><h4>Giai đoạn 3 · Giữ phong độ (tuần cuối trước ngày thi)</h4><p class="small">Làm 2 đề thi thử đầy đủ chế độ "Thi thật" cách nhau 3 ngày; mục tiêu ≥ ' + (SC.cut_pct + 8) + ' % (≈ ' + toScaled(SC.cut_pct + 8) + ' điểm). Các mảng đang tốt chỉ cần ôn nhanh câu sai: ' +
      keep.map(function (x) { return esc(D[x.c.k].vi); }).join(', ') + '.</p></div>';
    var noteN = srcName === 'mock' ? '<p class="small muted">Thi thử rút gọn có ít câu mỗi mảng nên dao động lớn; ưu tiên đề đầy đủ 170 câu khi so sánh.</p>' : '';
    out.innerHTML = head + grp + table + weakTxt + plan + noteN;
  }

  function current() { return app.querySelector('input[name=src]:checked').value; }
  function refresh() {
    var s = current();
    render(s === 'mock' ? fromMocks() : s === 'real' ? fromReal() : fromExample(), s);
  }
  Array.prototype.forEach.call(app.querySelectorAll('input[name=src]'), function (r) { r.addEventListener('change', refresh); });
  var f = app.querySelector('[data-real-form]');
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var a = fromReal(), dom = D.map(function (d, k) { var v = f['d' + k].value; return v === '' ? null : Math.max(0, Math.min(100, +v)); });
    if (!dom.some(function (x) { return x != null; })) { alert('Nhập ít nhất một mảng.'); return; }
    a.push({ label: f.label.value || ('Lần ' + (a.length + 1)), scaled: f.scaled.value ? +f.scaled.value : null, dom: dom });
    set(RKEY, a); f.reset(); app.querySelector('input[value=real]').checked = true; refresh();
  });
  app.querySelector('[data-real-clear]').addEventListener('click', function () { if (confirm('Xoá hết phiếu điểm đã nhập trên máy này?')) { set(RKEY, []); refresh(); } });
  if (!fromMocks().length) app.querySelector('input[value=' + (fromReal().length ? 'real' : 'example') + ']').checked = true;
  if (location.hash === '#vi-du-phan-tich') app.querySelector('input[value=example]').checked = true;
  refresh();
})();
