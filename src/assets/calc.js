// Máy tính và mô phỏng 2D cho API 570 (chương M2). Mỗi mô phỏng gắn vào <div class="sim" data-sim="...">.
// Công thức diễn giải theo API 570 §7.1.2, §7.2, §6.3.3 + Table 1, §7.5 + Annex C; ASME B31.3 §304.1.2 eq. (3a).
(function () {
  'use strict';
  var TABLE1 = { '1': { tm: 5, vx: 5 }, '2': { tm: 10, vx: 5 }, '3': { tm: 10, vx: 10 }, '4': { tm: null, vx: null }, 'inj': { tm: 3, vx: 'theo cấp' } };
  function r(x, d) { if (!isFinite(x)) return '—'; var p = Math.pow(10, d == null ? 4 : d); return String(Math.round(x * p) / p); }
  function num(form, n) { return parseFloat(String(form[n].value).replace(',', '.')); }
  function field(name, label, val, extra) { return '<label><span>' + label + '</span><input name="' + name + '" inputmode="decimal" value="' + val + '"' + (extra || '') + '></label>'; }

  var SIMS = {};

  // ---- 1. Tốc độ ăn mòn – tuổi thọ còn lại – chu kỳ đo chiều dày ----
  SIMS['cr-calc'] = function (el) {
    el.innerHTML = '<form class="calc">' +
      '<label><span>Đơn vị</span><select name="u"><option value="in">inch</option><option value="mm">mm</option></select></label>' +
      field('ti', 't<sub>initial</sub>', '0.375') + field('yLT', 'Số năm từ t<sub>initial</sub> đến t<sub>actual</sub>', '12') +
      field('tp', 't<sub>previous</sub>', '0.300') + field('yST', 'Số năm từ t<sub>previous</sub> đến t<sub>actual</sub>', '4') +
      field('ta', 't<sub>actual</sub>', '0.270') + field('tr', 't<sub>required</sub>', '0.180') +
      '<label><span>Cấp đường ống (Table 1)</span><select name="cls"><option value="1">Class 1</option><option value="2" selected>Class 2</option><option value="3">Class 3</option><option value="4">Class 4</option><option value="inj">Điểm phun (injection point)</option></select></label>' +
      '</form><div class="calc-out" aria-live="polite"></div>';
    var f = el.querySelector('form'), out = el.querySelector('.calc-out');
    function go() {
      var u = f.u.value, ti = num(f, 'ti'), tp = num(f, 'tp'), ta = num(f, 'ta'), tr = num(f, 'tr'), yL = num(f, 'yLT'), yS = num(f, 'yST');
      var lt = (ti - ta) / yL, st = (tp - ta) / yS;
      var rlL = (ta - tr) / lt, rlS = (ta - tr) / st;
      var gov = Math.min(isFinite(rlL) && lt > 0 ? rlL : Infinity, isFinite(rlS) && st > 0 ? rlS : Infinity);
      var govName = gov === rlS ? 'ST' : 'LT';
      var cls = f.cls.value, tab = TABLE1[cls];
      var steps = [];
      steps.push('CR(LT) = (t<sub>initial</sub> − t<sub>actual</sub>) / năm = (' + ti + ' − ' + ta + ') / ' + yL + ' = <b>' + r(lt, 5) + ' ' + u + '/năm</b>');
      steps.push('CR(ST) = (t<sub>previous</sub> − t<sub>actual</sub>) / năm = (' + tp + ' − ' + ta + ') / ' + yS + ' = <b>' + r(st, 5) + ' ' + u + '/năm</b>');
      steps.push('RL(LT) = (t<sub>actual</sub> − t<sub>required</sub>) / CR(LT) = (' + ta + ' − ' + tr + ') / ' + r(lt, 5) + ' = <b>' + r(rlL, 2) + ' năm</b>');
      steps.push('RL(ST) = (' + ta + ' − ' + tr + ') / ' + r(st, 5) + ' = <b>' + r(rlS, 2) + ' năm</b>');
      var msg;
      if (ta <= tr) msg = '<span class="big" style="color:#b42318">t<sub>actual</sub> ≤ t<sub>required</sub>: phải đánh giá ngay (sửa chữa, thay thế, hạ MAWP hoặc đánh giá FFS).</span>';
      else if (!isFinite(gov)) msg = 'Không có ăn mòn đo được (CR ≤ 0). Dùng chu kỳ tối đa theo Table 1 và phán đoán của inspector.';
      else {
        steps.push('Tuổi thọ ngắn nhất (thường dùng để quyết định): RL = <b>' + r(gov, 2) + ' năm</b> (theo ' + govName + '). Inspector cùng chuyên gia ăn mòn chọn tốc độ phản ánh đúng quá trình hiện tại.');
        if (cls === '4') { msg = 'Class 4: chu kỳ tối đa do owner-operator quyết định (Table 1 ghi "Optional").'; }
        else {
          var half = gov / 2, tm = tab.tm, iv = Math.min(half, tm);
          steps.push('½ RL = ' + r(half, 2) + ' năm; Table 1 (' + (cls === 'inj' ? 'điểm phun' : 'Class ' + cls) + ') tối đa ' + tm + ' năm đo chiều dày → lấy giá trị nhỏ hơn.');
          var extra = '';
          if (gov < 4) { extra = '<br>Vì RL &lt; 4 năm, API 570 §6.3.3 cho phép chu kỳ đo chiều dày bằng toàn bộ RL nhưng tối đa 2 năm → <b>' + r(Math.min(gov, 2), 2) + ' năm</b>.'; }
          msg = '<span class="big">Chu kỳ đo chiều dày tối đa: ' + r(iv, 2) + ' năm</span>' + extra + '<br>Kiểm tra bên ngoài (visual external) tối đa theo Table 1: ' + (typeof tab.vx === 'number' ? tab.vx + ' năm' : tab.vx) + '.';
        }
      }
      out.innerHTML = msg + '<ol>' + steps.map(function (s) { return '<li>' + s + '</li>'; }).join('') + '</ol>';
    }
    f.addEventListener('input', go); go();
  };

  // ---- 2. Biểu đồ chiều dày theo thời gian ----
  SIMS['cr-chart'] = function (el) {
    el.innerHTML = '<form class="calc">' +
      '<label><span>t<sub>actual</sub> hôm nay (in) </span><input name="ta" type="range" min="0.15" max="0.6" step="0.005" value="0.32"><output name="o1"></output></label>' +
      '<label><span>Tốc độ ăn mòn (in/năm) </span><input name="cr" type="range" min="0.002" max="0.04" step="0.001" value="0.01"><output name="o2"></output></label>' +
      '<label><span>t<sub>required</sub> (in) </span><input name="tr" type="range" min="0.05" max="0.3" step="0.005" value="0.18"><output name="o3"></output></label>' +
      '<label><span>Kỳ kiểm tra tới sau (năm) </span><input name="iv" type="range" min="1" max="10" step="1" value="5"><output name="o4"></output></label>' +
      '</form><svg viewBox="0 0 640 300" role="img" aria-label="Biểu đồ chiều dày theo thời gian"></svg><div class="calc-out" aria-live="polite"></div>';
    var f = el.querySelector('form'), svg = el.querySelector('svg'), out = el.querySelector('.calc-out');
    function go() {
      var ta = +f.ta.value, cr = +f.cr.value, tr = +f.tr.value, iv = +f.iv.value;
      f.o1.value = ta.toFixed(3); f.o2.value = cr.toFixed(3); f.o3.value = tr.toFixed(3); f.o4.value = iv;
      var rl = (ta - tr) / cr, H = Math.max(12, Math.ceil(rl + 2));
      var X = function (y) { return 50 + 570 * y / H; }, Y = function (t) { return 260 - 230 * t / 0.65; };
      var tNext = ta - cr * iv, tMawp = ta - 2 * cr * iv;
      var s = '';
      for (var g = 0; g <= H; g += Math.max(1, Math.round(H / 10))) s += '<line x1="' + X(g) + '" y1="30" x2="' + X(g) + '" y2="260" stroke="#e6ebf0"/><text x="' + X(g) + '" y="278" font-size="11" text-anchor="middle" fill="#4a5c6e">' + g + '</text>';
      for (var t = 0; t <= 0.6; t += 0.1) s += '<text x="44" y="' + (Y(t) + 4) + '" font-size="11" text-anchor="end" fill="#4a5c6e">' + t.toFixed(1) + '</text>';
      s += '<line x1="50" y1="' + Y(tr) + '" x2="620" y2="' + Y(tr) + '" stroke="#b42318" stroke-dasharray="6 4"/><text x="616" y="' + (Y(tr) - 6) + '" font-size="12" text-anchor="end" fill="#b42318">t required</text>';
      var yEnd = Math.min(H, rl + 1.5);
      s += '<line x1="' + X(0) + '" y1="' + Y(ta) + '" x2="' + X(yEnd) + '" y2="' + Y(ta - cr * yEnd) + '" stroke="#0b5cad" stroke-width="3"/>';
      s += '<rect x="' + X(0) + '" y="30" width="' + (X(iv) - X(0)) + '" height="230" fill="#e8772e" opacity=".08"/>';
      s += '<line x1="' + X(iv) + '" y1="30" x2="' + X(iv) + '" y2="260" stroke="#e8772e" stroke-width="2"/><text x="' + (X(iv) + 4) + '" y="44" font-size="12" fill="#b35514">kiểm tra tới</text>';
      s += '<line x1="' + X(rl / 2) + '" y1="30" x2="' + X(rl / 2) + '" y2="260" stroke="#1f7a4d" stroke-dasharray="3 3"/><text x="' + (X(rl / 2) + 4) + '" y="60" font-size="12" fill="#1f7a4d">½ RL</text>';
      s += '<circle cx="' + X(0) + '" cy="' + Y(ta) + '" r="5" fill="#0b5cad"/><circle cx="' + X(rl) + '" cy="' + Y(tr) + '" r="5" fill="#b42318"/>';
      s += '<text x="' + (X(0) + 8) + '" y="' + (Y(ta) - 8) + '" font-size="12" fill="#0b5cad">t actual (hôm nay)</text>';
      s += '<text x="335" y="296" font-size="12" text-anchor="middle" fill="#4a5c6e">Năm kể từ hôm nay</text>';
      svg.innerHTML = s;
      out.innerHTML = 'Tuổi thọ còn lại RL = (' + ta.toFixed(3) + ' − ' + tr.toFixed(3) + ') / ' + cr.toFixed(3) + ' = <b>' + rl.toFixed(1) + ' năm</b>. ½ RL = ' + (rl / 2).toFixed(1) + ' năm. ' +
        (iv <= rl / 2 ? 'Kỳ kiểm tra ' + iv + ' năm nằm trong ½ RL: <b>đạt quy tắc nửa tuổi thọ</b>.' : 'Kỳ kiểm tra ' + iv + ' năm <b>vượt ½ RL</b>: cần rút ngắn.') +
        '<br>Chiều dày dự kiến tại kỳ kiểm tra tới: ' + tNext.toFixed(3) + ' in. Chiều dày dùng tính MAWP (t<sub>actual</sub> − 2 × lượng ăn mòn dự kiến) = ' + tMawp.toFixed(3) + ' in' + (tMawp < tr ? ' (<b>dưới t required</b>).' : '.');
    }
    f.addEventListener('input', go); go();
  };

  // ---- 3. MAWP của ống ăn mòn ----
  SIMS['mawp-calc'] = function (el) {
    el.innerHTML = '<form class="calc">' +
      field('D', 'Đường kính ngoài D (in)', '16') + field('S', 'Ứng suất cho phép S (psi)', '20000') + field('E', 'Hệ số mối hàn E', '1.0') +
      field('W', 'W (B31.3, thường 1.0)', '1.0') + field('Y', 'Hệ số Y (B31.3 Table 304.1.1-1)', '0.4') +
      field('ta', 't<sub>actual</sub> đo được (in)', '0.32') + field('cr', 'Tốc độ ăn mòn (in/năm)', '0.01') + field('n', 'Năm tới kỳ kiểm tra sau', '5') + field('P', 'Áp suất vận hành/thiết kế cần giữ (psig)', '500') +
      '</form><div class="calc-out" aria-live="polite"></div>';
    var f = el.querySelector('form'), out = el.querySelector('.calc-out');
    function go() {
      var D = num(f, 'D'), S = num(f, 'S'), E = num(f, 'E'), W = num(f, 'W'), Yc = num(f, 'Y'), ta = num(f, 'ta'), cr = num(f, 'cr'), n = num(f, 'n'), P = num(f, 'P');
      var loss = cr * n, t = ta - 2 * loss;
      var pB = 2 * S * E * t / D, p3a = 2 * S * E * W * t / (D - 2 * Yc * t);
      var nMax = (ta - P * D / (2 * S * E)) / (2 * cr);
      out.innerHTML = '<ol>' +
        '<li>Lượng ăn mòn dự kiến tới kỳ sau = ' + cr + ' × ' + n + ' = ' + r(loss, 4) + ' in</li>' +
        '<li>Chiều dày dùng tính MAWP: t = t<sub>actual</sub> − 2 × ' + r(loss, 4) + ' = ' + ta + ' − ' + r(2 * loss, 4) + ' = <b>' + r(t, 4) + ' in</b> (API 570 §7.5)</li>' +
        '<li>Công thức đơn giản như ví dụ Annex C: MAWP = 2SEt / D = <b>' + r(pB, 0) + ' psig</b></li>' +
        '<li>Đầy đủ theo B31.3 eq. (3a) giải ngược: MAWP = 2SEWt / (D − 2Yt) = <b>' + r(p3a, 0) + ' psig</b></li>' +
        '</ol>' +
        '<p class="big">' + (pB >= P ? 'MAWP ≥ ' + P + ' psig: đạt cho kỳ ' + n + ' năm.' : 'MAWP < ' + P + ' psig: rút ngắn kỳ kiểm tra, xác nhận áp suất vận hành không vượt MAWP mới, hoặc thay ống trước kỳ đó.') + '</p>' +
        '<p class="small">Với công thức 2SEt/D, kỳ kiểm tra dài nhất còn giữ được ' + P + ' psig ≈ ' + r(nMax, 1) + ' năm. Đề thi có thể cho dùng một trong hai công thức: hãy đọc kỹ đề.</p>';
    }
    f.addEventListener('input', go); go();
  };

  // ---- 3b. ASME B31.3: chiều dày ống, tấm bịt, áp suất thử ----
  SIMS['b313-calc'] = function (el) {
    el.innerHTML = '<form class="calc">' +
      field('P', 'Áp suất thiết kế P (psig)', '600') + field('D', 'Đường kính ngoài D (in)', '8.625') + field('S', 'S ở nhiệt độ thiết kế (psi)', '20000') +
      field('E', 'E (E<sub>j</sub> hoặc E<sub>c</sub>)', '1.0') + field('W', 'W', '1.0') + field('Y', 'Y (Table 304.1.1-1)', '0.4') +
      field('c', 'Tổng dư c (ăn mòn + ren/rãnh, in)', '0.0625') + field('tol', 'Dung sai âm chế tạo (%)', '12.5') +
      field('dg', 'd<sub>g</sub> tấm bịt: ĐK trong gioăng (in)', '8.5') + field('ST', 'S<sub>T</sub> ở nhiệt độ thử (psi)', '20000') +
      '</form><div class="calc-out" aria-live="polite"></div>';
    var f = el.querySelector('form'), out = el.querySelector('.calc-out');
    function go() {
      var P = num(f, 'P'), D = num(f, 'D'), S = num(f, 'S'), E = num(f, 'E'), W = num(f, 'W'), Yc = num(f, 'Y'), c = num(f, 'c'), tol = num(f, 'tol'), dg = num(f, 'dg'), ST = num(f, 'ST');
      var t = P * D / (2 * (S * E * W + P * Yc)), tm = t + c, tnom = tm / (1 - tol / 100);
      var tb = dg * Math.sqrt(3 * P / (16 * S * E * W)), tbm = tb + c;
      var PT = 1.5 * P * Math.max(1, ST / S);
      var pn1 = 1.1 * P, pn2 = 1.33 * P;
      out.innerHTML = '<ol>' +
        '<li>Chiều dày thiết kế chịu áp, eq. (3a): t = PD / [2(SEW + PY)] = ' + P + ' × ' + D + ' / [2(' + S + ' × ' + E + ' × ' + W + ' + ' + P + ' × ' + Yc + ')] = <b>' + r(t, 4) + ' in</b>' + (t >= D / 6 ? ' <span class="warn">(t ≥ D/6: cần xét đặc biệt)</span>' : '') + '</li>' +
        '<li>Chiều dày tối thiểu yêu cầu, eq. (2): t<sub>m</sub> = t + c = <b>' + r(tm, 4) + ' in</b></li>' +
        '<li>Ống mua phải có chiều dày danh nghĩa ≥ t<sub>m</sub> / (1 − ' + tol + ' %) = <b>' + r(tnom, 4) + ' in</b></li>' +
        '<li>Tấm bịt cố định, eq. (15): t<sub>m</sub> = d<sub>g</sub>√(3P / 16SEW) + c = ' + r(tb, 4) + ' + ' + c + ' = <b>' + r(tbm, 4) + ' in</b></li>' +
        '<li>Thử thuỷ lực, §345.4.2: P<sub>T</sub> = 1,5 P S<sub>T</sub>/S (S<sub>T</sub>/S lấy tối thiểu 1) = <b>' + r(PT, 0) + ' psig</b></li>' +
        '<li>Thử khí nén, §345.5.4 (bản 2024): từ 1,1P = <b>' + r(pn1, 0) + '</b> tới tối đa 1,33P = <b>' + r(pn2, 0) + ' psig</b> (và không quá 90 % giới hạn §345.2.1(a)). Van an toàn đặt ≤ 110 % áp suất thử (dưới 100 psi: tới +10 psi).</li>' +
        '</ol><p class="small">Kiểm tra lại số liệu với bảng A-1, A-2/A-3 và Table 304.1.1-1 của bản B31.3 anh đang dùng. Công cụ chỉ để học.</p>';
    }
    f.addEventListener('input', go); go();
  };

  // ---- 3b. Định mức mặt bích ASME B16.5 (Table 2-1.1C, 2-1.2C, 2-2.2C, bản 2020 dùng cho kỳ thi) ----
  var B165 = {
    T: [100, 200, 300, 400, 500, 600, 650, 700, 750, 800, 850, 900, 950, 1000],
    C: [150, 300, 400, 600, 900, 1500, 2500],
    g: {
      '1.1': { n: 'Nhóm 1.1: A105, A350 LF2, A216 WCB, A515/516 Gr. 70', v: [
        [285, 740, 985, 1480, 2220, 3705, 6170], [260, 680, 905, 1360, 2035, 3395, 5655], [230, 655, 870, 1310, 1965, 3270, 5450],
        [200, 635, 845, 1265, 1900, 3170, 5280], [170, 605, 805, 1205, 1810, 3015, 5025], [140, 570, 755, 1135, 1705, 2840, 4730],
        [125, 550, 730, 1100, 1650, 2745, 4575], [110, 530, 710, 1060, 1590, 2655, 4425], [95, 505, 675, 1015, 1520, 2535, 4230],
        [80, 410, 550, 825, 1235, 2055, 3430], [65, 320, 425, 640, 955, 1595, 2655], [50, 230, 305, 460, 690, 1150, 1915],
        [35, 135, 185, 275, 410, 685, 1145], [20, 85, 115, 170, 255, 430, 715]] },
      '1.2': { n: 'Nhóm 1.2: A216 WCC, A352 LCC (tới 800 °F)', v: [
        [290, 750, 1000, 1500, 2250, 3750, 6250], [260, 750, 1000, 1500, 2250, 3750, 6250], [230, 730, 970, 1455, 2185, 3640, 6070],
        [200, 705, 940, 1405, 2110, 3520, 5865], [170, 665, 885, 1330, 1995, 3325, 5540], [140, 605, 805, 1210, 1815, 3025, 5040],
        [125, 590, 785, 1175, 1765, 2940, 4905], [110, 555, 740, 1110, 1665, 2775, 4630], [95, 505, 675, 1015, 1520, 2535, 4230],
        [80, 410, 550, 825, 1235, 2055, 3430]] },
      '2.2': { n: 'Nhóm 2.2: F316, CF8M, A240 316 (tới 800 °F)', v: [
        [275, 720, 960, 1440, 2160, 3600, 6000], [235, 620, 825, 1240, 1860, 3095, 5160], [215, 560, 745, 1120, 1680, 2795, 4660],
        [195, 515, 685, 1025, 1540, 2570, 4280], [170, 480, 635, 955, 1435, 2390, 3980], [140, 450, 600, 900, 1355, 2255, 3760],
        [125, 440, 590, 885, 1325, 2210, 3680], [110, 435, 580, 870, 1305, 2170, 3620], [95, 425, 570, 855, 1280, 2135, 3560],
        [80, 420, 565, 845, 1265, 2110, 3520]] }
    }
  };
  function b165rate(g, ci, T) {
    var v = B165.g[g].v, Ts = B165.T, t = Math.max(T, 100);
    if (t > Ts[v.length - 1]) return null;
    for (var i = 0; i < v.length - 1; i++) if (t <= Ts[i + 1]) return v[i][ci] + (v[i + 1][ci] - v[i][ci]) * (t - Ts[i]) / (Ts[i + 1] - Ts[i]);
    return v[v.length - 1][ci];
  }
  SIMS['b165-calc'] = function (el) {
    var opts = Object.keys(B165.g).map(function (k) { return '<option value="' + k + '">' + B165.g[k].n + '</option>'; }).join('');
    el.innerHTML = '<form class="calc"><label style="grid-column:span 2"><span>Nhóm vật liệu (Table 1.1-1)</span><select name="g">' + opts + '</select></label>' +
      field('T', 'Nhiệt độ thiết kế (°F)', '650') + field('P', 'Áp suất thiết kế (psig)', '600') +
      '</form><div class="calc-out" aria-live="polite"></div>';
    var f = el.querySelector('form'), out = el.querySelector('.calc-out');
    function go() {
      var g = f.g.value, T = num(f, 'T'), P = num(f, 'P'), rows = '', pick = null;
      B165.C.forEach(function (c, i) {
        var rt = b165rate(g, i, T), ok = rt !== null && rt >= P;
        if (ok && pick === null) pick = i;
        rows += '<tr><td>Class ' + c + '</td><td>' + (rt === null ? 'ngoài bảng' : r(rt, 0) + ' psig') + '</td><td>' + (ok ? '✓' : '') + '</td></tr>';
      });
      var html = '<table><thead><tr><th>Class</th><th>Định mức ở ' + T + ' °F (nội suy)</th><th>≥ P</th></tr></thead><tbody>' + rows + '</tbody></table>';
      if (pick !== null) {
        var c = B165.C[pick], v = B165.g[g].v, Tmax = null;
        for (var k = 0; k < v.length; k++) { if (v[k][pick] >= P) Tmax = B165.T[k]; else { if (k > 0) Tmax = B165.T[k - 1] + (B165.T[k] - B165.T[k - 1]) * (v[k - 1][pick] - P) / (v[k - 1][pick] - v[k][pick]); break; } }
        var r100 = v[0][pick], ht = Math.ceil(1.5 * r100 / 25) * 25;
        html += '<ol><li>Class nhỏ nhất đủ chịu ' + P + ' psig ở ' + T + ' °F: <b>Class ' + c + '</b></li>' +
          '<li>Với Class ' + c + ' ở ' + P + ' psig, nhiệt độ cao nhất (nội suy): <b>' + r(Tmax, 0) + ' °F</b></li>' +
          '<li>Định mức ở 100 °F: ' + r100 + ' psig. 1,5 lần làm tròn lên bội số 25 psi: <b>' + ht + ' psig</b> (thử vỏ phụ kiện §8.2.2 và thử thuỷ lực hệ thống §2.6 theo bản 2020). Bản 2025 §2.6 cho phép thử hệ thống tới 1,6 lần = <b>' + r(1.6 * r100, 0) + ' psig</b>.</li></ol>';
      } else html += '<p class="warn">Không class nào trong bảng đủ chịu áp suất này ở nhiệt độ này.</p>';
      out.innerHTML = html + '<p class="small">Số liệu bảng B16.5-2020, bản dùng cho kỳ thi 2027 (bản 2025 khác ở nhóm 1.2, 600 °F). Không nội suy giữa các class. Công cụ chỉ để học.</p>';
    }
    f.addEventListener('input', go); f.addEventListener('change', go); go();
  };


  // ---- ASME IX: phạm vi PQR (QW-451.1) và WPQ (QW-452, QW-461.9) ----
  var POS = {
    'p1G': ['Tấm 1G', 'F', 'F (ống ≥ 2⅞ in.)', 'F, H'], 'p2G': ['Tấm 2G', 'F, H', 'F, H (ống ≥ 2⅞ in.)', 'F, H'],
    'p3G': ['Tấm 3G', 'F, V', 'F (ống ≥ 2⅞ in.)', 'F, H, V'], 'p4G': ['Tấm 4G', 'F, O', 'F (ống ≥ 2⅞ in.)', 'F, H, O'],
    'p34G': ['Tấm 3G + 4G', 'F, V, O', 'F (ống ≥ 2⅞ in.)', 'Tất cả'], 'p234G': ['Tấm 2G + 3G + 4G', 'Tất cả', 'F, H (ống ≥ 2⅞ in.)', 'Tất cả'],
    't1G': ['Ống 1G', 'F', 'F', 'F, H'], 't2G': ['Ống 2G', 'F, H', 'F, H', 'F, H'], 't5G': ['Ống 5G', 'F, V, O', 'F, V, O', 'Tất cả'],
    't6G': ['Ống 6G', 'Tất cả', 'Tất cả', 'Tất cả'], 't25G': ['Ống 2G + 5G', 'Tất cả', 'Tất cả', 'Tất cả']
  };
  SIMS['ix-calc'] = function (el) {
    var po = Object.keys(POS).map(function (k) { return '<option value="' + k + '"' + (k === 't6G' ? ' selected' : '') + '>' + POS[k][0] + '</option>'; }).join('');
    el.innerHTML = '<form class="calc"><label style="grid-column:span 2"><span>Tính cho</span><select name="m"><option value="pqr">Quy trình: PQR → phạm vi WPS (QW-451.1)</option><option value="wpq">Thợ hàn: mẫu thi → phạm vi WPQ (QW-452, QW-461.9)</option></select></label>' +
      '<div class="pq" style="display:contents">' + field('T', 'T mẫu PQR (in.)', '0.5') + field('t', 't kim loại hàn đắp (in.)', '0.5') +
      '<label><span>Có lớp hàn dày > ½ in.? (SMAW/SAW/GMAW)</span><select name="big"><option value="0">Không</option><option value="1">Có</option></select></label></div>' +
      '<div class="wq" style="display:contents">' + field('tw', 't thợ đắp (in.)', '0.218') + field('ly', 'Số lớp', '3') + field('od', 'OD ống thi (in.; tấm nhập 0)', '2.375') +
      '<label><span>Tư thế thi</span><select name="ps">' + po + '</select></label></div>' +
      '</form><div class="calc-out" aria-live="polite"></div>';
    var f = el.querySelector('form'), out = el.querySelector('.calc-out');
    function frac(x) { return r(x, 4) + ' in. (' + r(x * 25.4, 1) + ' mm)'; }
    function go() {
      var pqr = f.m.value === 'pqr';
      el.querySelector('.pq').style.display = pqr ? 'contents' : 'none';
      el.querySelector('.wq').style.display = pqr ? 'none' : 'contents';
      var h = '';
      if (pqr) {
        var T = num(f, 'T'), t = num(f, 't'), mn, mx, tx, row, bend;
        if (!(T > 0) || !(t > 0)) { out.innerHTML = '<p class="warn">Nhập T và t dương.</p>'; return; }
        if (T < 1 / 16) { row = 'T < 1/16'; mn = T; mx = 2 * T; tx = 2 * t; bend = '2 uốn mặt + 2 uốn chân'; }
        else if (T <= 0.375) { row = '1/16 ≤ T ≤ 3/8'; mn = 1 / 16; mx = 2 * T; tx = 2 * t; bend = '2 uốn mặt + 2 uốn chân' + (T >= 0.375 ? ' (hoặc 4 uốn cạnh)' : ''); }
        else if (T < 0.75) { row = '3/8 < T < 3/4'; mn = 3 / 16; mx = 2 * T; tx = 2 * t; bend = '2 uốn mặt + 2 uốn chân (hoặc 4 uốn cạnh)'; }
        else if (T < 1.5) { row = '3/4 ≤ T < 1½'; mn = 3 / 16; mx = 2 * T; tx = t < 0.75 ? 2 * t : 2 * T; bend = '4 uốn cạnh'; }
        else if (T <= 6) { row = '1½ ≤ T ≤ 6'; mn = 3 / 16; mx = 8; tx = t < 0.75 ? 2 * t : 8; bend = '4 uốn cạnh'; }
        else { row = 'T > 6'; mn = 3 / 16; mx = 1.33 * T; tx = t < 0.75 ? 2 * t : 1.33 * T; bend = '4 uốn cạnh'; }
        var big = f.big.value === '1', mx2 = big ? Math.min(mx, 1.1 * T) : mx;
        h = '<ol><li>Dòng Table QW-451.1: <b>' + row + '</b></li>' +
          '<li>Chiều dày vật liệu cơ bản đạt: <b>' + frac(mn) + ' đến ' + frac(mx2) + '</b>' + (big ? ' (QW-403.9: lớp > ½ in. → tối đa 1,1T = ' + r(1.1 * T, 4) + ' in.)' : '') + '</li>' +
          '<li>Chiều dày kim loại mối hàn tối đa: <b>' + frac(tx) + '</b>' + (T >= 0.75 ? ' (' + (t < 0.75 ? 't < 3/4 → 2t' : 't ≥ 3/4 → theo cột T max') + ')' : '') + '</li>' +
          '<li>Mẫu thử cần có: <b>2 mẫu kéo</b> (QW-150' + (T > 1 ? ', T > 1 in. được dùng mẫu nhiều mảnh theo QW-151' : '') + ') + <b>' + bend + '</b></li></ol>' +
          '<p class="small">Đạt kéo: ≥ SMTS, hoặc ≥ 95 % SMTS nếu đứt ở vật liệu cơ bản (QW-153.1). Đạt uốn: không khuyết tật hở > 1/8 in. (QW-163).</p>';
      } else {
        var tw = num(f, 'tw'), ly = num(f, 'ly'), od = num(f, 'od'), p = POS[f.ps.value];
        if (!(tw > 0)) { out.innerHTML = '<p class="warn">Nhập t dương.</p>'; return; }
        var unl = tw >= 0.5 && ly >= 3, pipe = od > 0, odq;
        if (!pipe) odq = 'Thi trên tấm: ống theo cột tư thế bên dưới (thường cần OD ≥ 2⅞ in.)';
        else if (od < 1) odq = 'Từ ' + od + ' in. trở lên';
        else if (od <= 2.875) odq = 'Từ 1 in. trở lên';
        else odq = 'Từ 2⅞ in. (73 mm) trở lên';
        var nb = (f.ps.value === 't5G' || f.ps.value === 't6G') ? '4 mẫu uốn' : (f.ps.value === 't25G' ? '6 mẫu uốn' : '2 mẫu uốn');
        var kind = tw < 0.375 ? 'uốn mặt và uốn chân (chia đều)' : 'uốn cạnh (được thay bằng mặt + chân khi t < 3/4 in.)';
        h = '<ol><li>Chiều dày kim loại hàn được hàn: <b>' + (unl ? 'không giới hạn (t ≥ ½ in. và ≥ 3 lớp)' : 'tối đa ' + frac(2 * tw) + ' (2t)') + '</b> (QW-452.1(b))</li>' +
          '<li>Đường kính: <b>' + odq + '</b> (QW-452.3)</li>' +
          '<li>Tư thế rãnh (QW-461.9): tấm và ống > 24 in.: <b>' + p[1] + '</b>; ống ≤ 24 in.: <b>' + p[2] + '</b>; hàn góc: <b>' + p[3] + '</b></li>' +
          '<li>Thử cơ tính (QW-452.1(a)): <b>' + nb + '</b>, loại ' + kind + '; hoặc RT/UT ≥ 6 in. theo QW-191 (không dùng RT cho GMAW ngắn mạch)</li></ol>' +
          '<p class="small">Còn phải soát: bỏ tấm lót, F-No. (QW-433), hướng hàn đứng, và hiệu lực 6 tháng (QW-322.1).</p>';
      }
      out.innerHTML = h + '<p class="small">Theo ASME IX-2025 (đề 2027 dùng bản 2023). Công cụ chỉ để học.</p>';
    }
    f.addEventListener('input', go); f.addEventListener('change', go); go();
  };


  // ---- API RP 577: đương lượng cacbon, IQI, hot tap, giới hạn độ cứng ----
  SIMS['rp577-calc'] = function (el) {
    el.innerHTML = '<form class="calc"><label style="grid-column:span 2"><span>Tính cho</span><select name="m">' +
      '<option value="ce">Đương lượng cacbon CE (§10.8)</option><option value="iqi">Chọn IQI lỗ ASTM E94 và nguồn (§8.8, Table 7)</option>' +
      '<option value="hot">Hot tap: lưu lượng và que hàn (§11.2)</option><option value="hb">Độ cứng Brinell trong lọc dầu (Table 11)</option></select></label>' +
      '<div class="g ce" style="display:contents">' + field('C', 'C %', '0.22') + field('Mn', 'Mn %', '0.90') + field('Cr', 'Cr %', '0.10') + field('Mo', 'Mo %', '0.02') + field('V', 'V %', '0') + field('Ni', 'Ni %', '0.10') + field('Cu', 'Cu %', '0.15') + '</div>' +
      '<div class="g iqi" style="display:contents">' + field('tb', 'Chiều dày thành (in.)', '0.432') + field('rf', 'Phần nhô mối hàn trong + ngoài (in.)', '0.06') + field('bk', 'Tấm/vòng lót (in.)', '0.125') + '</div>' +
      '<div class="g hot" style="display:contents"><label><span>Môi chất</span><select name="fl"><option value="liq">Chất lỏng</option><option value="gas">Khí</option></select></label>' + field('v', 'Vận tốc dòng (ft/s)', '2.5') + field('ce2', 'CE của ống', '0.38') + field('wt', 'Chiều dày thành (in.)', '0.28') + '</div>' +
      '<div class="g hb" style="display:contents"><label><span>Vật liệu</span><select name="mt"><option value="200">Thép cacbon</option><option value="225">C–½Mo</option><option value="225 ">1¼Cr–½Mo</option><option value="241">2¼Cr–1Mo</option><option value="241 ">5, 7, 9Cr–Mo</option><option value="241  ">12Cr</option></select></label>' + field('hv', 'Độ cứng đo được (HB)', '215') + '</div>' +
      '</form><div class="calc-out" aria-live="polite"></div>';
    var f = el.querySelector('form'), out = el.querySelector('.calc-out');
    var IQ = [[0.25, 12, 0.025], [0.375, 15, 0.030], [0.5, 17, 0.035], [0.75, 20, 0.040], [1.0, 25, 0.050], [2.0, 30, 0.060]];
    function go() {
      var m = f.m.value, h = '';
      el.querySelectorAll('.g').forEach(function (g) { g.style.display = g.classList.contains(m) ? 'contents' : 'none'; });
      if (m === 'ce') {
        var C = num(f, 'C'), Mn = num(f, 'Mn'), Cr = num(f, 'Cr'), Mo = num(f, 'Mo'), V = num(f, 'V'), Ni = num(f, 'Ni'), Cu = num(f, 'Cu');
        var ce = C + Mn / 6 + (Cr + Mo + V) / 5 + (Ni + Cu) / 15;
        var adv = ce < 0.35 ? 'thường <b>không cần gia nhiệt</b>' : (ce <= 0.55 ? 'thường <b>cần gia nhiệt</b>' : 'cần <b>gia nhiệt và PWHT</b>');
        h = '<ol><li>CE = C + Mn/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15 = ' + r(C, 3) + ' + ' + r(Mn / 6, 4) + ' + ' + r((Cr + Mo + V) / 5, 4) + ' + ' + r((Ni + Cu) / 15, 4) + ' = <b>' + r(ce, 3) + '</b></li>' +
          '<li>Theo RP 577: ' + adv + ' (ngưỡng 0,35 và 0,55; vẫn xét hydro, độ ẩm, chiều dày).</li>' +
          '<li>Nếu hàn trên thiết bị đang vận hành: ' + (ce > 0.42 ? 'CE > 0,42 → dùng que <b>hydro cực thấp (H4)</b>' : 'CE ≤ 0,42 → que hydro thấp (E7016, E7018, E7048)') + '.</li></ol>';
      } else if (m === 'iqi') {
        var tb = num(f, 'tb'), rf = num(f, 'rf'), T = tb + rf, row = null;
        for (var i = 0; i < IQ.length; i++) { if (T <= IQ[i][0]) { row = IQ[i]; break; } }
        var src = [];
        if (tb >= 0.25 && tb <= 3) src.push('Ir-192 (0,25–3 in.)');
        if (tb >= 1.5 && tb <= 7) src.push('Co-60 (1,5–7 in.)');
        h = '<ol><li>Chiều dày chọn IQI = thành + phần nhô = ' + r(tb, 3) + ' + ' + r(rf, 3) + ' = <b>' + r(T, 3) + ' in.</b> (không cộng tấm lót ' + r(num(f, 'bk'), 3) + ' in.)</li>' +
          (row ? '<li>IQI lỗ ASTM E94: <b>No. ' + row[1] + '</b> (dày ' + r(row[1] / 1000, 3) + ' in.), lỗ cốt yếu <b>' + row[2] + ' in.</b></li>' : '<li class="warn">Ngoài bảng Table 7 (trên 2 in.).</li>') +
          '<li>Nguồn đồng vị phù hợp theo chiều dày thép: <b>' + (src.length ? src.join(', ') : 'xem máy X quang hoặc Se-75') + '</b></li>' +
          '<li>Độ đen qua IQI: 1,8–4,0 (tia X), 2,0–4,0 (gamma).</li></ol>';
      } else if (m === 'hot') {
        var liq = f.fl.value === 'liq', v = num(f, 'v'), ce2 = num(f, 'ce2'), wt = num(f, 'wt'), msg;
        if (v < 1.3) msg = '<b>Thấp hơn 1,3 ft/s</b>: không đủ tản nhiệt, nguy cơ thủng và cháy → không nên hàn';
        else if (liq && v > 4.0) msg = '<b>Cao hơn 4,0 ft/s</b> với chất lỏng: nguội quá nhanh, vùng hàn cứng → cần xem xét lại';
        else msg = '<b>Trong khoảng chấp nhận</b> (' + (liq ? '1,3–4,0 ft/s với chất lỏng' : '≥ 1,3 ft/s với khí, không giới hạn trên nếu giữ được gia nhiệt') + ')';
        h = '<ol><li>Lưu lượng: ' + msg + '.</li>' +
          '<li>Que: ' + (ce2 > 0.42 ? '<b>hydro cực thấp EXXXX-H4</b> (CE > 0,42)' : '<b>hydro thấp</b> E7016/E7018/E7048') + '; que xenlulô chỉ cho lớp chân/lớp nóng nếu được chấp thuận (dễ thủng, nhiều hydro).</li>' +
          '<li>Chiều dày ' + r(wt, 3) + ' in.: ' + (wt < 0.25 ? '<b>dưới ¼ in.</b> → nên làm <b>mẫu mô phỏng</b> kiểm tra độ ngấu' : 'từ ¼ in. trở lên; vẫn đo UT dọc đường hàn') + '.</li>' +
          '<li>Gia nhiệt tối thiểu 70 °F (20 °C) để bù mất nhiệt.</li></ol>';
      } else {
        var lim = parseFloat(f.mt.value), hv = num(f, 'hv');
        h = '<ol><li>Giới hạn Table 11: <b>' + lim + ' HB</b></li><li>Đo được ' + hv + ' HB → ' + (hv > lim ? '<b class="warn">vượt giới hạn</b>: thường cần PWHT (nguy cơ nứt do sunfua)' : '<b>đạt</b>') + '</li></ol>';
      }
      out.innerHTML = h + '<p class="small">Theo API RP 577 (bản 2025; đề 2027 dùng bản 2020). Công cụ chỉ để học.</p>';
    }
    f.addEventListener('input', go); f.addEventListener('change', go); go();
  };

  SIMS['asmev-calc'] = function (el) {
    el.innerHTML = '<form class="calc"><label style="grid-column:span 2"><span>Tính cho</span><select name="m">' +
      '<option value="iqi">RT: chọn IQI theo Table T-276</option><option value="ug">RT: độ không nét hình học Ug (T-274)</option>' +
      '<option value="den">RT: dải độ đen cho phép (T-282)</option><option value="prod">MT: dòng từ hoá kỹ thuật que (T-752)</option>' +
      '<option value="pt">PT: thời gian ngấm, nhiệt độ (T-652, T-672)</option><option value="gage">Thử kín: dải đồng hồ áp (T-1031)</option>' +
      '<option value="ut">UT đo dày: hiệu chỉnh nhiệt độ (SE-797)</option></select></label>' +
      '<div class="g iqi" style="display:contents">' + field('tw', 'Chiều dày thành danh định (in.)', '0.375') + field('rf', 'Phần nhô trong + ngoài (in.)', '0.125') + field('bk', 'Vòng/tấm lót (in.)', '0.125') + '<label><span>Vị trí IQI</span><select name="sd"><option value="s">Phía nguồn</option><option value="f">Phía phim (không đặt được phía nguồn)</option></select></label></div>' +
      '<div class="g ug" style="display:contents">' + field('F', 'Kích thước nguồn F (in.)', '0.12') + field('D', 'Nguồn tới vật D (in.)', '24') + field('d', 'Mặt phía nguồn tới phim d (in.)', '1.5') + field('tu', 'Chiều dày chọn IQI (in.)', '1.5') + '</div>' +
      '<div class="g den" style="display:contents"><label><span>Nguồn</span><select name="src"><option value="x">Tia X</option><option value="g">Gamma</option></select></label>' + field('di', 'Độ đen qua IQI', '2.6') + field('da', 'Độ đen đo ở vùng cần đọc', '3.3') + '</div>' +
      '<div class="g prod" style="display:contents">' + field('tp', 'Chiều dày (in.)', '1') + field('sp', 'Khoảng cách que (in.)', '6') + '</div>' +
      '<div class="g pt" style="display:contents"><label><span>Dạng vật</span><select name="fm"><option value="5">Mối hàn, HAZ, vật đúc (5 phút)</option><option value="10">Vật cán, rèn, tấm: chồng mép, nứt (10 phút)</option></select></label>' + field('tf', 'Nhiệt độ bề mặt (°F)', '45') + '</div>' +
      '<div class="g gage" style="display:contents">' + field('pt', 'Áp thử tối đa dự định (psi)', '150') + field('gr', 'Dải đồng hồ định dùng (psi)', '300') + '</div>' +
      '<div class="g ut" style="display:contents">' + field('rd', 'Số đọc (in.)', '0.412') + field('tc', 'Nhiệt độ khi hiệu chuẩn (°F)', '70') + field('tm', 'Nhiệt độ vật khi đo (°F)', '470') + '</div>' +
      '</form><div class="calc-out" aria-live="polite"></div>';
    var f = el.querySelector('form'), out = el.querySelector('.calc-out');
    // Table T-276: [giới hạn trên, lỗ nguồn, dây nguồn, lỗ phim, dây phim]
    var T276 = [[0.25, 12, 5, 10, 4], [0.375, 15, 6, 12, 5], [0.5, 17, 7, 15, 6], [0.75, 20, 8, 17, 7], [1.0, 25, 9, 20, 8], [1.5, 30, 10, 25, 9], [2.0, 35, 11, 30, 10], [2.5, 40, 12, 35, 11], [4.0, 50, 13, 40, 12], [6.0, 60, 14, 50, 13], [8.0, 80, 16, 60, 14], [10.0, 100, 17, 80, 16], [12.0, 120, 18, 100, 17], [16.0, 160, 20, 120, 18], [20.0, 200, 21, 160, 20]];
    function go() {
      var m = f.m.value, h = '';
      el.querySelectorAll('.g').forEach(function (g) { g.style.display = g.classList.contains(m) ? 'contents' : 'none'; });
      if (m === 'iqi') {
        var tw = num(f, 'tw'), rf = num(f, 'rf'), T = tw + rf, row = null, fs = f.sd.value === 'f';
        for (var i = 0; i < T276.length; i++) { if (T <= T276[i][0] + 1e-9) { row = T276[i]; break; } }
        h = '<ol><li>Chiều dày chọn IQI = thành + phần nhô cả hai mặt = ' + r(tw, 3) + ' + ' + r(rf, 3) + ' = <b>' + r(T, 3) + ' in.</b> (không cộng vòng lót ' + r(num(f, 'bk'), 3) + ' in.)</li>' +
          (row ? '<li>' + (fs ? 'Phía phim' : 'Phía nguồn') + ': IQI lỗ <b>' + (fs ? row[3] : row[1]) + '</b>, lỗ cốt yếu <b>2T</b> (đường kính ' + r(((fs ? row[3] : row[1]) === 17 ? 0.035 : Math.max(2 * (fs ? row[3] : row[1]) / 1000, 0.020)), 3) + ' in.); hoặc IQI dây, dây cốt yếu <b>số ' + (fs ? row[4] : row[2]) + '</b>.</li>' : '<li class="warn">Ngoài Table T-276 (trên 20 in.).</li>') +
          (fs ? '<li>Đặt phía phim phải kèm <b>chữ "F" bằng chì</b>.</li>' : '') + '</ol>';
      } else if (m === 'ug') {
        var F = num(f, 'F'), D = num(f, 'D'), d = num(f, 'd'), tu = num(f, 'tu'), ug = F * d / D;
        var lim = tu < 2 ? 0.020 : (tu <= 3 ? 0.030 : (tu <= 4 ? 0.040 : 0.070));
        h = '<ol><li>Ug = F × d / D = ' + r(F, 3) + ' × ' + r(d, 3) + ' / ' + r(D, 2) + ' = <b>' + r(ug, 4) + ' in.</b></li>' +
          '<li>Giá trị khuyến nghị tối đa T-274.2 cho chiều dày ' + r(tu, 3) + ' in.: <b>' + lim.toFixed(3) + ' in.</b> → ' + (ug <= lim ? '<b>đạt</b>' : '<b class="warn">vượt</b>: tăng D, giảm d hoặc dùng nguồn nhỏ hơn') + '</li>' +
          '<li>D nhỏ nhất để đạt: ' + r(F * d / lim, 2) + ' in.</li></ol>';
      } else if (m === 'den') {
        var mn = f.src.value === 'x' ? 1.8 : 2.0, di = num(f, 'di'), da = num(f, 'da');
        var lo = Math.max(Math.round(di * 0.85 * 10) / 10, mn), hi = Math.min(Math.round(di * 1.30 * 10) / 10, 4.0);
        var okI = di >= mn && di <= 4.0, okA = da >= lo - 1e-9 && da <= hi + 1e-9;
        h = '<ol><li>Độ đen qua IQI ' + r(di, 2) + ': ' + (okI ? '<b>đạt</b>' : '<b class="warn">không đạt</b>') + ' (tối thiểu ' + mn.toFixed(1) + ', tối đa 4,0).</li>' +
          '<li>Vùng cần đọc được phép: −15 % đến +30 % → <b>' + lo.toFixed(1) + ' đến ' + hi.toFixed(1) + '</b> (làm tròn 0,1; trong giới hạn ' + mn.toFixed(1) + '–4,0).</li>' +
          '<li>Đo được ' + r(da, 2) + ' → ' + (okA ? '<b>đạt</b>' : '<b class="warn">ngoài dải</b>: thêm IQI cho vùng ngoại lệ và chụp lại') + '.</li></ol>';
      } else if (m === 'prod') {
        var tp = num(f, 'tp'), sp = num(f, 'sp'), a = tp >= 0.75 ? [100, 125] : [90, 110];
        h = '<ol><li>Chiều dày ' + r(tp, 3) + ' in. ' + (tp >= 0.75 ? '≥ 3/4 in.' : '< 3/4 in.') + ' → ' + a[0] + '–' + a[1] + ' A/in. khoảng cách que (dòng một chiều hoặc chỉnh lưu).</li>' +
          '<li>Dòng cần: <b>' + r(a[0] * sp, 0) + ' đến ' + r(a[1] * sp, 0) + ' A</b>.</li>' +
          '<li>Khoảng cách que ' + r(sp, 2) + ' in.: ' + (sp > 8 ? '<b class="warn">vượt 8 in.</b>' : (sp < 3 ? 'dưới 3 in. thường không thực tế (bột dồn quanh que)' : 'trong giới hạn ≤ 8 in')) + '.</li></ol>';
      } else if (m === 'pt') {
        var base = parseFloat(f.fm.value), tf = num(f, 'tf'), s;
        if (tf < 40 || tf > 125) s = '<b class="warn">Ngoài 40–125 °F</b>: phải đánh giá quy trình theo Phụ lục III (khối so sánh A và B).';
        else s = 'Thời gian ngấm tối thiểu: <b>' + (tf < 50 ? 2 * base : base) + ' phút</b>' + (tf < 50 ? ' (40–50 °F: gấp đôi bảng)' : '') + '; tối đa 2 giờ, không để khô.';
        h = '<ol><li>' + s + '</li><li>Đọc kết quả cuối: 10 đến 60 phút sau khi chất hiện khô.</li></ol>';
      } else if (m === 'gage') {
        var p = num(f, 'pt'), g = num(f, 'gr'), k = g / p;
        h = '<ol><li>Dải nên dùng: khoảng <b>' + r(2 * p, 0) + ' psi</b> (gấp đôi); cho phép <b>' + r(1.5 * p, 0) + ' đến ' + r(4 * p, 0) + ' psi</b>.</li>' +
          '<li>Đồng hồ ' + r(g, 0) + ' psi = ' + r(k, 2) + ' lần áp thử → ' + (k >= 1.5 && k <= 4 ? '<b>đạt</b>' : '<b class="warn">không đạt</b>') + '.</li><li>Hiệu chuẩn ít nhất mỗi năm (T-1061).</li></ol>';
      } else {
        var rd = num(f, 'rd'), tc = num(f, 'tc'), tm = num(f, 'tm'), c = 0.01 * (tm - tc) / 100;
        h = '<ol><li>Chênh nhiệt độ ' + r(tm - tc, 0) + ' °F → số đọc cao hơn thực khoảng <b>' + r(100 * c, 2) + ' %</b>.</li>' +
          '<li>Chiều dày hiệu chỉnh ≈ ' + r(rd, 3) + ' × (1 − ' + r(c, 4) + ') = <b>' + r(rd * (1 - c), 3) + ' in.</b></li>' +
          (tm > 200 ? '<li>Trên khoảng 200 °F cần đầu dò, chất tiếp âm chuyên dụng; tối đa khoảng 1000 °F.</li>' : '') + '</ol>';
      }
      out.innerHTML = h + '<p class="small">Theo ASME V-2025 (đề 2027 dùng bản 2023); Article 10 và SE-797 cần kiểm chứng. Công cụ chỉ để học.</p>';
    }
    f.addEventListener('input', go); f.addEventListener('change', go); go();
  };

  SIMS['rp571-calc'] = function (el) {
    var env = [['ins', 'Có bảo ôn hoặc lớp chống cháy'], ['out', 'Ngoài trời, không bảo ôn'], ['soil', 'Chôn hoặc tiếp xúc đất'], ['amine', 'Dung dịch amin'], ['caus', 'Có xút (NaOH, KOH)'], ['cl', 'Nước có clorua'], ['hcl', 'Đỉnh tháp chưng cất, nước ngưng có HCl'], ['sw', 'Nước chua H2S, pH 4,5–7'], ['sul', 'Hydrocacbon chứa lưu huỳnh, không có H2'], ['stag', 'Nước đọng, dòng chậm'], ['blr', 'Nước nồi hơi, nước ngưng'], ['vel', 'Vận tốc cao, có hạt, đổi hướng dòng'], ['vib', 'Rung, búa nước, nhánh nhỏ gần máy quay'], ['dis', 'Nối hai kim loại khác nhau trong nước'], ['nopw', 'Mối hàn chưa PWHT']];
    el.innerHTML = '<form class="calc"><label><span>Vật liệu</span><select name="mat"><option value="cs">Thép cacbon</option><option value="la">Thép hợp kim thấp</option><option value="s3">Inox 300</option><option value="s4">Inox 400</option><option value="dx">Duplex</option><option value="ni">Hợp kim niken</option><option value="cu">Hợp kim đồng</option><option value="ti">Titan</option></select></label>' +
      field('T', 'Nhiệt độ kim loại (°F)', '220') +
      env.map(function (e) { return '<label style="grid-column:span 2;flex-direction:row;align-items:center;gap:.5em"><input type="checkbox" name="' + e[0] + '"' + (e[0] === 'ins' ? ' checked' : '') + '> <span>' + e[1] + '</span></label>'; }).join('') +
      '</form><div class="calc-out" aria-live="polite"></div>';
    var f = el.querySelector('form'), out = el.querySelector('.calc-out');
    function go() {
      var m = f.mat.value, T = num(f, 'T'), c = function (n) { return f[n].checked; }, L = [];
      var fe = m === 'cs' || m === 'la', st = m === 's3' || m === 's4' || m === 'dx';
      if (c('ins')) {
        if ((fe || m === 's4') && T >= 10 && T <= 350) L.push(['3.22 CUI', 'thép/inox 400 có bảo ôn trong 10–350 °F']);
        if (m === 's3' && T >= 140 && T <= 350) L.push(['3.22 CUI + 3.17 Cl SCC mặt ngoài', 'inox 300 có bảo ôn 140–350 °F']);
        if (m === 'dx' && T >= 280 && T <= 350) L.push(['3.22 CUI + 3.17 Cl SCC mặt ngoài', 'duplex có bảo ôn 280–350 °F']);
      }
      if (c('out') && fe && T < 250) L.push(['3.8 Khí quyển', 'không bảo ôn, dưới 250 °F; chú ý chỗ tựa giá đỡ']);
      if (c('soil') && fe) L.push(['3.57 Đất', 'nặng nhất ở mặt phân cách đất–không khí']);
      if (c('amine') && fe) L.push(['3.3 Amine SCC', (c('nopw') ? 'mối hàn chưa PWHT: nguy cơ cao' : 'nguy cơ thấp nếu đã PWHT 1175 ± 25 °F')]);
      if (c('caus')) {
        if (fe || m === 's3') L.push(['3.15 Caustic SCC', (c('nopw') ? 'mối hàn chưa PWHT; tăng theo nồng độ và nhiệt độ' : 'PWHT ≥ 1150 °F giảm nguy cơ') + (m === 's3' ? '; inox 300 không hơn thép cacbon' : '')]);
        if (fe || m === 's4') L.push(['3.14 Ăn mòn do xút', 'nơi xút cô đặc (truyền nhiệt, bay hơi); xút đặc > 170 °F ăn mòn đều thép']);
      }
      if (c('cl') && (m === 's3' || m === 'dx' || m === 'ni')) L.push(['3.17 Cl SCC', T > 140 ? 'trên 140 °F: nguy cơ cao' : 'dưới 140 °F: ít gặp nhưng không loại trừ']);
      if (c('cl') && fe) L.push(['(Thép cacbon không bị Cl SCC)', 'xem các cơ chế ăn mòn khác']);
      if (c('hcl') && m !== 'ti') L.push(['3.37 HCl', (fe ? 'thép ăn mòn mạnh khi pH < 4,5' : (st ? 'inox 300/400 không chịu HCl; rỗ, Cl SCC' : 'hợp kim niken chịu HCl loãng nếu không có chất oxy hoá'))]);
      if (c('sw') && m === 'cs') L.push(['3.58 Nước chua axit', 'mỏng đều; rỗ dưới cặn nếu có oxy']);
      if (c('sw') && m === 's3' && T > 140) L.push(['3.17 Cl SCC (nước chua)', 'inox 300 chỉ nên dùng dưới 140 °F']);
      if (c('sul') && T > 450 && m !== 'ti') L.push(['3.61 Lưu hoá', (T > 500 ? 'trên 500 °F: đáng lo' : '450–500 °F: bắt đầu') + (m === 'cs' ? '; chú ý ống thép Si < 0,10 %' : '') + '; nhạy: thép cacbon > hợp kim thấp > inox 400 > inox 300']);
      if (c('stag') && m !== 'ti') L.push(['3.45 MIC', 'nước đọng, 0–235 °F; giữ vận tốc ≥ 3 ft/s, diệt khuẩn liên tục']);
      if (c('blr') && fe) L.push(['3.9 Nước nồi hơi, nước ngưng', 'O2 gây rỗ, CO2 gây rãnh; FAC quanh 300 °F sau chỗ xáo trộn dòng']);
      if (c('vel')) L.push(['3.27 Xói mòn / xói mòn–ăn mòn', (m === 'cs' || m === 'cu' ? 'vật liệu hay bị nhất' : 'mọi kim loại') + '; co, tê, côn, sau van giảm áp']);
      if (c('vib')) L.push(['3.43 Mỏi cơ học', 'mối hàn lồng, nhánh nhỏ không đỡ; sửa bằng giá đỡ, gân, không phải đổi vật liệu']);
      if (c('dis')) L.push(['3.31 Galvanic', 'kim loại hoạt động hơn bị ăn mòn; tệ nhất khi cực dương nhỏ, cực âm lớn']);
      out.innerHTML = (L.length ? '<ol>' + L.map(function (x) { return '<li><b>' + x[0] + '</b>: ' + x[1] + '</li>'; }).join('') + '</ol>' : '<p>Không có cơ chế nào trong 15 cơ chế thi API 570 khớp rõ với điều kiện đã chọn.</p>') +
        '<p class="small">Gợi ý theo API RP 571 3rd Ed. 2020, chỉ trong 15 cơ chế của BOK 570. Công cụ chỉ để học, không thay cho đánh giá cơ chế hư hỏng thực tế.</p>';
    }
    f.addEventListener('input', go); f.addEventListener('change', go); go();
  };

  SIMS['rp574-calc'] = function (el) {
    el.innerHTML = '<form class="calc"><label style="grid-column:span 2"><span>Tính cho</span><select name="m">' +
      '<option value="tmin">tmin ống = lớn hơn (chịu áp, kết cấu Table D.2a/D.2c)</option><option value="valve">tmin van, bích phụ kiện (10.5.2)</option>' +
      '<option value="soil">Điện trở suất đất, Wenner bốn cọc (7.4.8.4)</option><option value="mix">Sàng lọc mỏi nhiệt điểm trộn (Table 2)</option>' +
      '<option value="cui">Phạm vi kiểm CUI (Table 4 = API 570 Table 2)</option><option value="ut">UT: nhiệt độ cao và doubling (10.4.1)</option></select></label>' +
      '<div class="g tmin valve" style="display:contents">' + field('P', 'Áp thiết kế P (psig)', '600') + field('D', 'Đường kính ngoài D (in.)', '14') + field('S', 'Ứng suất cho phép S (psi)', '20000') + field('E', 'Hệ số E', '1') + '</div>' +
      '<div class="g tmin" style="display:contents">' + field('W', 'Hệ số W', '1') + field('Y', 'Hệ số Y', '0.4') +
      '<label><span>NPS (bảng D.2)</span><select name="nps"></select></label><label><span>Class</span><select name="cls"><option>150</option><option selected>300</option><option>600</option><option>900</option><option>1500</option><option>2500</option></select></label>' +
      '<label><span>Bảng thép cacbon</span><select name="tb"><option value="a">D.2a: 400 °F</option><option value="c">D.2c: 750 °F</option></select></label></div>' +
      '<div class="g soil" style="display:contents">' + field('d', 'Khoảng cách cọc d (ft)', '5') + field('R', 'Điện trở R = sụt áp cọc trong / dòng cọc ngoài (Ω)', '10') + field('dep', 'Độ sâu cắm cọc (in.)', '2') + '</div>' +
      '<div class="g mix" style="display:contents"><label><span>Ống chính</span><select name="mm"><option value="g">Khí</option><option value="l">Lỏng</option></select></label><label><span>Ống phụ (dòng nhập)</span><select name="ms"><option value="g">Khí</option><option value="l" selected>Lỏng</option></select></label>' +
      '<label><span>Vật liệu</span><select name="mt"><option value="f">Ferit</option><option value="a">Austenit</option></select></label>' + field('dT', 'Chênh nhiệt độ hai dòng (°F)', '300') + '</div>' +
      '<div class="g cui" style="display:contents"><label><span>Class ống</span><select name="pc"><option>1</option><option selected>2</option><option>3</option></select></label>' + field('nd', 'Số vị trí bảo ôn hỏng tìm thấy', '12') + field('nu', 'Số vị trí trong dải nhạy, không thấy hỏng', '30') + '</div>' +
      '<div class="g ut" style="display:contents">' + field('rd', 'Số đọc ở nhiệt độ cao, không bù (in.)', '0.400') + field('tm', 'Nhiệt độ bề mặt khi đo (°F)', '600') + field('tc', 'Nhiệt độ khối chuẩn khi hiệu chuẩn (°F)', '70') + field('db', 'Chiều dày lá căn bắt đầu doubling (in.)', '0.040') + '</div>' +
      '</form><div class="calc-out" aria-live="polite"></div>';
    var f = el.querySelector('form'), out = el.querySelector('.calc-out');
    var NPS = ['0.5', '0.75', '1', '1.5', '2', '3', '4', '6', '8', '10', '12', '14', '16', '18', '20', '24'];
    var OD = { '0.5': 0.84, '0.75': 1.05, '1': 1.315, '1.5': 1.9, '2': 2.375, '3': 3.5, '4': 4.5, '6': 6.625, '8': 8.625, '10': 10.75, '12': 12.75, '14': 14, '16': 16, '18': 18, '20': 20, '24': 24 };
    var CL = ['150', '300', '600', '900', '1500', '2500'];
    var D2a = [[.050, .050, .050, .050, .055, .080], [.050, .050, .050, .050, .060, .090], [.050, .050, .055, .055, .070, .105], [.050, .050, .070, .070, .090, .145], [.050, .055, .080, .080, .115, .180], [.065, .095, .135, .135, .195, .295], [.060, .095, .155, .155, .225, .350], [.050, .100, .175, .190, .295, .475], [.060, .115, .215, .240, .375, .605], [.080, .130, .245, .290, .455, .745], [.090, .145, .270, .335, .530, .865], [.090, .155, .300, .365, .585, .885], [.100, .175, .330, .410, .655, 1.005], [.110, .185, .355, .455, .730, 1.125], [.120, .210, .385, .500, .805, 1.245], [.140, .245, .450, .595, .960, 1.485]];
    var D2c = [[.050, .050, .050, .055, .070, .100], [.050, .050, .055, .055, .075, .110], [.050, .050, .075, .075, .085, .130], [.050, .050, .090, .090, .110, .175], [.050, .070, .100, .100, .135, .215], [.090, .130, .180, .180, .245, .365], [.080, .125, .200, .200, .270, .420], [.060, .125, .225, .230, .350, .565], [.065, .145, .270, .290, .445, .710], [.085, .160, .305, .345, .535, .875], [.090, .175, .330, .395, .620, 1.010], [.100, .190, .365, .430, .680, 1.015], [.110, .210, .400, .480, .765, 1.150], [.110, .225, .430, .530, .850, 1.285], [.130, .250, .460, .585, .935, 1.420], [.140, .290, .535, .690, 1.110, 1.690]];
    f.nps.innerHTML = NPS.map(function (n) { return '<option' + (n === '14' ? ' selected' : '') + '>' + n + '</option>'; }).join('');
    var lastNps = f.nps.value;
    var T2 = { gg: [450, 300], ll: [450, 300], lg: [450, 300], gl: [275, 125] };
    var T4 = { '1': [75, 50], '2': [50, 33], '3': [25, 10] };
    function go(ev) {
      var m = f.m.value, h = '';
      el.querySelectorAll('.g').forEach(function (g) { g.style.display = g.classList.contains(m) ? 'contents' : 'none'; });
      if (ev && ev.target === f.nps && f.nps.value !== lastNps) { f.D.value = OD[f.nps.value]; }
      lastNps = f.nps.value;
      if (m === 'tmin') {
        var P = num(f, 'P'), D = num(f, 'D'), S = num(f, 'S'), E = num(f, 'E'), W = num(f, 'W'), Y = num(f, 'Y');
        var tb = P * D / (2 * S * E), t3 = P * D / (2 * (S * E * W + P * Y));
        var i = NPS.indexOf(f.nps.value), j = CL.indexOf(f.cls.value), ts = (f.tb.value === 'a' ? D2a : D2c)[i][j];
        var tm = Math.max(t3, ts);
        h = '<ol><li>Barlow (API 570 cho phép): t = PD/(2SE) = ' + r(P, 1) + ' × ' + r(D, 3) + ' / (2 × ' + r(S, 0) + ' × ' + r(E, 2) + ') = <b>' + r(tb, 3) + ' in.</b></li>' +
          '<li>ASME B31.3: t = PD/[2(SEW + PY)] = <b>' + r(t3, 3) + ' in.</b>' + (t3 >= D / 6 || P / (S * E) > 0.385 ? ' <span class="warn">t ≥ D/6 hoặc P/SE > 0,385: cần xem xét đặc biệt.</span>' : '') + '</li>' +
          '<li>Chiều dày kết cấu tối thiểu, Table D.2' + f.tb.value + ' (thép cacbon ' + (f.tb.value === 'a' ? '400' : '750') + ' °F), NPS ' + f.nps.value + ' Class ' + f.cls.value + ': <b>' + ts.toFixed(3) + ' in.</b></li>' +
          '<li>tmin = lớn hơn (' + r(t3, 3) + '; ' + ts.toFixed(3) + ') = <b>' + r(tm, 3) + ' in.</b> → ' + (t3 >= ts ? 'áp suất quyết định' : 'kết cấu quyết định') + '.</li>' +
          (Math.abs(D - OD[f.nps.value]) > 0.01 ? '<li class="warn">D đang khác OD chuẩn của NPS ' + f.nps.value + ' (' + OD[f.nps.value] + ' in.).</li>' : '') +
          '<li>Bảng Annex D chỉ đúng với giả thiết của nó (5 nhịp, nhịp ≤ Table D.1 và ≤ 20 ft, ống đầy nước, bảo ôn theo API 593, không giá lò xo, NPS ≤ 24); chủ sở hữu quy định chiều dày kết cấu thực tế.</li></ol>';
      } else if (m === 'valve') {
        var Pv = num(f, 'P'), Dv = num(f, 'D'), Sv = num(f, 'S'), Ev = num(f, 'E'), tv = 1.5 * Pv * Dv / (2 * Sv * Ev);
        h = '<ol><li>t = 1,5 × PD/(2SE) = 1,5 × ' + r(Pv, 1) + ' × ' + r(Dv, 3) + ' / (2 × ' + r(Sv, 0) + ' × ' + r(Ev, 2) + ') = <b>' + r(tv, 3) + ' in.</b></li>' +
          '<li>Giá trị này thường quá mỏng cho tải kết cấu: đặt tmin theo nhu cầu kết cấu. Không dùng cho phụ kiện hàn.</li>' +
          '<li>Nhắc: ASME B16.34 lấy 1,5 lần (1,35 lần cho Class 4500) chiều dày trụ đơn giản tính với 7000 psi và áp bằng số class; Table 3 của B16.34 dày hơn tính toán khoảng 0,1 in.</li></ol>';
      } else if (m === 'soil') {
        var d = num(f, 'd'), R = num(f, 'R'), dep = num(f, 'dep'), rho = 191.5 * d * R, lim = 0.04 * d * 12;
        h = '<ol><li>ρ = 191,5 × d × R = 191,5 × ' + r(d, 2) + ' × ' + r(R, 3) + ' = <b>' + r(rho, 0) + ' Ω·cm</b></li>' +
          '<li>Điện trở suất càng thấp thì đất càng ăn mòn (so sánh tương đối giữa các vị trí).</li>' +
          '<li>Độ sâu cọc phải nhỏ hơn 4 % khoảng cách = ' + r(lim, 2) + ' in. → ' + (dep < lim ? '<b>đạt</b>' : '<b class="warn">quá sâu</b>') + '. Cọc thẳng hàng, cách đều; không có kết cấu ngầm, ống song song trong vùng đo.</li></ol>';
      } else if (m === 'mix') {
        var k = f.mm.value + f.ms.value, lim2 = T2[k][f.mt.value === 'f' ? 0 : 1], dT = num(f, 'dT');
        h = '<ol><li>Table 2: ống chính ' + (f.mm.value === 'g' ? 'khí' : 'lỏng') + ', ống phụ ' + (f.ms.value === 'g' ? 'khí' : 'lỏng') + ', ' + (f.mt.value === 'f' ? 'ferit' : 'austenit') + ' → ngưỡng ΔT = <b>' + lim2 + ' °F</b>.</li>' +
          '<li>ΔT = ' + r(dT, 0) + ' °F → ' + (dT > lim2 ? '<b class="warn">vượt ngưỡng</b>: có thể cần ống bọc nhiệt (thermal sleeve), đánh giá mỏi nhiệt; kiểm bằng UT góc, PT.' : '<b>dưới ngưỡng</b> mỏi nhiệt theo bảng sàng lọc.') + '</li>' +
          '<li>Table 2 không xét ăn mòn ở điểm trộn (có thể xảy ra ở chênh nhiệt nhỏ hơn); chủ sở hữu nên có tiêu chí riêng.</li></ol>';
      } else if (m === 'cui') {
        var pc = T4[f.pc.value], nd = num(f, 'nd'), nu = num(f, 'nu');
        h = '<ol><li>Class ' + f.pc.value + ': chỗ bảo ôn hỏng khoảng <b>' + pc[0] + ' %</b>, chỗ không thấy hỏng (trong dải nhạy) khoảng <b>' + pc[1] + ' %</b>.</li>' +
          '<li>Số vị trí kiểm bằng NDE hoặc bóc bảo ôn: hỏng ' + r(nd, 0) + ' × ' + pc[0] + ' % ≈ <b>' + Math.ceil(nd * pc[0] / 100) + '</b>; không hỏng ' + r(nu, 0) + ' × ' + pc[1] + ' % ≈ <b>' + Math.ceil(nu * pc[1] / 100) + '</b>.</li>' +
          '<li>Ngoài dải nhạy CUI và không thấy hỏng: không cần kiểm thêm. Thấy CUI thì có thể mở rộng tới 100 %. Bóc xong phải lắp lại, làm kín.</li></ol>';
      } else if (m === 'ut') {
        var rd = num(f, 'rd'), tmu = num(f, 'tm'), tcu = num(f, 'tc'), db = num(f, 'db');
        var corr = rd / (1 + 0.01 * (tmu - tcu) / 100);
        h = '<ol><li>Vận tốc giảm khi nóng, số đọc tăng khoảng 1 % mỗi 100 °F: chênh ' + r(tmu - tcu, 0) + ' °F → +' + r((tmu - tcu) / 100, 2) + ' %.</li>' +
          '<li>Chiều dày ước tính ở nhiệt độ thường ≈ ' + r(rd, 3) + ' / ' + r(1 + 0.01 * (tmu - tcu) / 100, 4) + ' = <b>' + r(corr, 3) + ' in.</b> (nếu máy chưa bù; tránh bù hai lần với IDMS).</li>' +
          (tmu > 1000 ? '<li class="warn">Trên 1000 °F: cần đường trễ đặc biệt hoặc đầu dò làm mát nước (tới khoảng 1100 °F).</li>' : '<li>Để đầu dò nguội giữa các lần đo (cầm được bằng tay trần); chất tiếp âm bám mặt đứng ≥ 10 s.</li>') +
          '<li>Doubling bắt đầu ở ' + r(db, 3) + ' in. → chiều dày nhỏ nhất đo được của đầu dò = 1,5 × ' + r(db, 3) + ' = <b>' + r(1.5 * db, 3) + ' in.</b></li></ol>';
      }
      out.innerHTML = h + '<p class="small">Theo API RP 574 5th Ed. 2024 (Addendum 1, 2025). Công cụ chỉ để học.</p>';
    }
    f.addEventListener('input', go); f.addEventListener('change', go); go();
  };

  // ---- RP 576 / RP 578: áp đặt, đồng hồ, lift assist, PMI ----
  SIMS['rp576-calc'] = function (el) {
    el.innerHTML = '<form class="calc"><label style="grid-column:span 2"><span>Tính cho</span><select name="m">' +
      '<option value="pop">Kết quả thử áp đặt "như nhận" và sau chỉnh (RP 576 6.4.4.7, 6.4.4.13)</option>' +
      '<option value="gauge">Chọn dải đồng hồ thử (5.4) và áp thử kín (6.4.4.14)</option>' +
      '<option value="lift">Thử có lực nâng hỗ trợ: áp đặt (6.4.3.3)</option>' +
      '<option value="pmi">PMI: LOD, LOQ, độ lệch chuẩn tương đối (RP 578 Annex A)</option></select></label>' +
      '<div class="g pop" style="display:contents">' + field('sp', 'Áp đặt trên biển tên / CDTP (psig)', '150') + field('p1', 'Áp mở lần thử đầu (psig)', '162') + field('p2', 'Áp mở lần thử hai, nếu có (psig)', '153') +
      '<label><span>Loại van</span><select name="ug"><option value="13">Section VIII (Section XIII 3.6/3.8)</option><option value="153">UG-153(a)(3): 0 tới +10 %</option></select></label></div>' +
      '<div class="g gauge" style="display:contents">' + field('sg', 'Áp đặt cần thử (psig)', '150') + field('gr', 'Dải đồng hồ định dùng, giá trị lớn nhất (psig)', '300') + field('sim', 'Áp rỉ nhà sản xuất quy định (% CDTP)', '90') + '</div>' +
      '<div class="g lift" style="display:contents">' + field('F', 'Lực phụ tại lúc van mở (lbf)', '850') + field('A', 'Diện tích đế van (in.²)', '1.287') + field('pin', 'Áp đầu vào lúc thử (psig)', '95') + field('spl', 'Áp đặt yêu cầu (psig)', '750') + '</div>' +
      '<div class="g pmi" style="display:contents">' + field('xs', 'Các số đo lặp của một nguyên tố (%), cách nhau dấu chấm phẩy', '0.42; 0.45; 0.40; 0.44; 0.43') + field('sd0', 'Độ lệch chuẩn đo trên mẫu trắng (%)', '0.010') + '</div>' +
      '</form><div class="calc-out" aria-live="polite"></div>';
    var f = el.querySelector('form'), out = el.querySelector('.calc-out');
    function tol(sp, ug) {
      if (ug === '153') return [sp, sp * 1.10, '0 tới +10 %'];
      if (sp <= 70) return [sp - 2, sp + 2, '±2 psi (áp đặt ≤ 70 psi)'];
      return [sp * 0.97, sp * 1.03, '±3 % (áp đặt > 70 psi)'];
    }
    function go() {
      var m = f.m.value, h = '', src = 'API RP 576 5th Ed. 2024';
      el.querySelectorAll('.g').forEach(function (g) { g.style.display = g.classList.contains(m) ? 'contents' : 'none'; });
      if (m === 'pop') {
        var sp = num(f, 'sp'), p1 = num(f, 'p1'), p2 = num(f, 'p2'), t = tol(sp, f.ug.value), in1 = p1 >= t[0] - 1e-9 && p1 <= t[1] + 1e-9;
        h = '<ol><li>Dung sai ' + t[2] + ': chấp nhận từ <b>' + r(t[0], 1) + '</b> tới <b>' + r(t[1], 1) + ' psig</b>' + (sp < 15 ? ' <span class="warn">(áp đặt dưới 15 psig: chủ sở hữu tự quy định dung sai và độ chính xác đồng hồ)</span>' : '') + '.</li>' +
          '<li>Lần thử đầu ' + r(p1, 1) + ' psig = ' + r(p1 / sp * 100, 1) + ' % CDTP. Đây là kết quả <b>"như nhận"</b> được ghi và dùng để xác định chu kỳ.</li>';
        if (p1 >= 1.5 * sp) h += '<li class="warn">≥ 150 % CDTP mà không mở: nhiều chủ sở hữu coi là <b>kẹt đóng</b>, dừng thử. (API 581: không mở ở 130 % là không mở khi có yêu cầu.)</li>';
        else if (p1 >= 1.3 * sp) h += '<li class="warn">Van chưa mở khi áp đã tới 130 % CDTP: theo API 581 là <b>không mở khi có yêu cầu</b>. Điều tra nguyên nhân gốc, xem xét rút ngắn chu kỳ.</li>';
        if (in1) h += '<li><b>Đạt</b> ngay lần đầu: không cần thử thêm để xác định áp "như nhận".</li>';
        else if (p1 >= 1.5 * sp) h += '';
        else if (p1 > t[1]) h += '<li>Mở <b>cao hơn</b> dung sai: thử lần hai. Lần hai ' + r(p2, 1) + ' psig → ' + (p2 >= t[0] && p2 <= t[1] ? 'gần CDTP: lần đầu có thể bị <b>cặn</b> cản; xem xét tình trạng bẩn và chu kỳ.' : 'vẫn ngoài dung sai: áp đặt <b>sai từ đầu</b> hoặc <b>thay đổi khi vận hành</b>.') + '</li>';
        else h += '<li>Mở <b>thấp hơn</b> dung sai: lò xo yếu, đặt sai lần trước, mặt tựa hỏng hoặc áp đặt thay đổi khi vận hành.</li>';
        h += '<li>Sau đại tu: cho van bật ít nhất một lần (có nhà sản xuất khuyên ba lần), kết quả phải nằm trong dải trên; rồi thử kín ở áp rỉ (thường 90 % CDTP = ' + r(0.9 * sp, 1) + ' psig).</li></ol>';
      } else if (m === 'gauge') {
        var sg = num(f, 'sg'), gr = num(f, 'gr'), smp = num(f, 'sim'), lo = gr / 3, hi = 2 * gr / 3;
        h = '<ol><li>Áp đặt phải nằm trong <b>một phần ba giữa</b> dải đồng hồ: với đồng hồ 0–' + r(gr, 0) + ' psig là ' + r(lo, 1) + '–' + r(hi, 1) + ' psig → ' + (sg >= lo && sg <= hi ? '<b>đạt</b>' : '<b class="warn">không đạt</b>') + '.</li>' +
          '<li>Dải đồng hồ phù hợp cho áp đặt ' + r(sg, 1) + ' psig: giá trị lớn nhất từ <b>' + r(1.5 * sg, 0) + '</b> tới <b>' + r(3 * sg, 0) + ' psig</b>.</li>' +
          '<li>Đồng hồ hiệu chuẩn <b>ít nhất hằng năm</b> trên máy chuẩn quả cân; không nên dùng bộ giảm chấn (snubber); có thể dùng hai đồng hồ.</li>' +
          '<li>Áp thử kín (áp rỉ) = ' + r(smp, 0) + ' % × ' + r(sg, 1) + ' = <b>' + r(smp / 100 * sg, 1) + ' psig</b>; mức rò cho phép theo API 527.</li></ol>';
      } else if (m === 'lift') {
        var F = num(f, 'F'), A = num(f, 'A'), pin = num(f, 'pin'), spl = num(f, 'spl'), ps = F / A + pin, tl = tol(spl, '13');
        h = '<ol><li>Áp đặt = lực tại lúc mở ÷ diện tích đế + áp đầu vào = ' + r(F, 1) + ' / ' + r(A, 4) + ' + ' + r(pin, 1) + ' = <b>' + r(ps, 1) + ' psig</b>.</li>' +
          '<li>So với áp đặt yêu cầu ' + r(spl, 1) + ' psig (dung sai ' + tl[2] + ': ' + r(tl[0], 1) + '–' + r(tl[1], 1) + ') → ' + (ps >= tl[0] && ps <= tl[1] ? '<b>trong dung sai</b>' : '<b class="warn">ngoài dung sai</b>') + '.</li>' +
          '<li>Lift assist chỉ xác định áp mở: không kiểm ống vào/ra bẩn, không xác minh blowdown và độ kín ở 90 %, không thay việc tháo kiểm. Không dùng khi có tổ hợp đĩa nổ/van; cơ quan quản lý phải chấp nhận.</li></ol>';
      } else {
        src = 'API RP 578 4th Ed. 2023, Annex A';
        var xs = String(f.xs.value).split(/[;\s]+/).map(function (s) { return parseFloat(s.replace(',', '.')); }).filter(isFinite), n = xs.length;
        var mean = xs.reduce(function (a, b) { return a + b; }, 0) / n, sd = Math.sqrt(xs.reduce(function (a, b) { return a + (b - mean) * (b - mean); }, 0) / (n - 1)), sd0 = num(f, 'sd0');
        h = '<ol><li>n = ' + n + ', trung bình = <b>' + r(mean, 4) + ' %</b>, độ lệch chuẩn SD = <b>' + r(sd, 4) + ' %</b>.</li>' +
          '<li>Độ lệch chuẩn tương đối = SD / trung bình × 100 = <b>' + r(sd / mean * 100, 2) + ' %</b> (càng lớn càng nhiễu, càng ít tin cậy).</li>' +
          '<li>Khoảng chứa ~95 % số đo (±2 SD): ' + r(mean - 2 * sd, 3) + ' tới ' + r(mean + 2 * sd, 3) + ' %; ~99,7 % (±3 SD): ' + r(mean - 3 * sd, 3) + ' tới ' + r(mean + 3 * sd, 3) + ' %.</li>' +
          '<li>Từ SD mẫu trắng ' + r(sd0, 4) + ' %: LOD = 3σ = <b>' + r(3 * sd0, 4) + ' %</b>; LOQ = 10σ = 3,33 × LOD = <b>' + r(10 * sd0, 4) + ' %</b>.</li>' +
          '<li>' + (mean < 10 * sd0 ? '<span class="warn">Trung bình dưới LOQ: chỉ coi là phát hiện có mặt, không dùng như giá trị định lượng.</span>' : 'Trung bình trên LOQ: có thể dùng như giá trị định lượng (vẫn phải so với dung sai tiêu chuẩn vật liệu).') + '</li></ol>';
      }
      out.innerHTML = h + '<p class="small">Theo ' + src + '. Công cụ chỉ để học.</p>';
    }
    f.addEventListener('input', go); f.addEventListener('change', go); go();
  };

  SIMS['pcc2-calc'] = function (el) {
    el.innerHTML = '<form class="calc"><label style="grid-column:span 2"><span>Tính cho</span><select name="m">' +
      '<option value="patch">Miếng vá hàn góc: tải, Lmin, mối hàn, uốn lệch tâm (Art. 212)</option>' +
      '<option value="sleeve">Ống bọc Type A/B: chiều dày, chiều dài, mối hàn đầu (Art. 206)</option>' +
      '<option value="insert">Tấm chèn: bán kính góc, kích thước tối thiểu, khoảng cách mối hàn (Art. 201)</option>' +
      '<option value="ce">Đương lượng cacbon khi hàn đang vận hành (Art. 210)</option>' +
      '<option value="test">Áp thử thủy lực/khí khi không có bộ luật gốc, van an toàn (Art. 501)</option>' +
      '<option value="energy">Thử khí: năng lượng tích trữ, TNT, khoảng cách an toàn (Phụ lục 501-II, 501-III)</option></select></label>' +
      '<div class="g patch" style="display:contents">' + field('P', 'Áp thiết kế P (psi)', '300') + field('Do', 'Đường kính ngoài ống/vỏ (in.)', '16') + field('t', 'Chiều dày vỏ t (in.)', '0.375') + field('T', 'Chiều dày miếng vá T (in.)', '0.5') + field('Sa', 'Ứng suất cho phép Sa (psi)', '20000') + field('w', 'Kích thước chân hàn góc w (in.)', '0.375') + '</div>' +
      '<div class="g sleeve" style="display:contents">' + field('sP', 'Áp thiết kế (psi)', '600') + field('sD', 'Đường kính ngoài ống mang (in.)', '12.75') + field('sTp', 'Chiều dày danh định ống mang Tp (in.)', '0.375') + field('sS', 'Ứng suất cho phép vật liệu ống bọc (psi)', '20000') + field('sL', 'Chiều dài dọc trục khuyết tật (in.)', '3') +
      '<label><span>Mối hàn dọc ống bọc</span><select name="ut"><option value="0.8">Không 100 % UT (E = 0,8)</option><option value="1">100 % UT (E = 1,0)</option></select></label>' + field('sTs', 'Chiều dày ống bọc định dùng (in.)', '0.5') + '</div>' +
      '<div class="g insert" style="display:contents">' + field('it', 'Chiều dày vật liệu gốc t (in.)', '0.75') + field('itw', 'Chiều dày mối hàn dày hơn tw (in.)', '0.75') +
      '<label><span>Tình trạng</span><select name="sr"><option value="no">Không PWHT, NDE thông thường</option><option value="nde">Không PWHT, mài nhẵn + 100 % RT/UT + MT/PT</option><option value="yes">Đã khử ứng suất</option></select></label></div>' +
      '<div class="g ce" style="display:contents">' + field('C', 'C (%)', '0.22') + field('Mn', 'Mn (%)', '1.10') + field('Cr', 'Cr (%)', '0.05') + field('Mo', 'Mo (%)', '0.02') + field('V', 'V (%)', '0.01') + field('Ni', 'Ni (%)', '0.05') + field('Cu', 'Cu (%)', '0.10') + '</div>' +
      '<div class="g test" style="display:contents"><label><span>Đối tượng</span><select name="eq"><option value="pipe">Đường ống (P = áp thiết kế)</option><option value="vessel">Bình áp lực (P = MAWP)</option></select></label>' + field('tP', 'P (psig)', '400') + field('Sat', 'Ứng suất cho phép ở nhiệt độ thử Sat (psi)', '20000') + field('Sdt', 'Ứng suất cho phép ở nhiệt độ thiết kế Sdt (psi)', '16600') + '</div>' +
      '<div class="g energy" style="display:contents">' + field('eP', 'Áp thử khí (psig)', '150') + field('eV', 'Thể tích tính toán (ft³)', '400') + field('eD', 'Nếu là ống: đường kính trong (in.), để 0 nếu là bình', '0') + '</div>' +
      '</form><div class="calc-out" aria-live="polite"></div>';
    var f = el.querySelector('form'), out = el.querySelector('.calc-out');
    function ok(b) { return b ? '<b>đạt</b>' : '<b class="warn">không đạt</b>'; }
    function go() {
      var m = f.m.value, h = '', src = 'ASME PCC-2–2022';
      el.querySelectorAll('.g').forEach(function (g) { g.style.display = g.classList.contains(m) ? 'contents' : 'none'; });
      if (m === 'patch') {
        var P = num(f, 'P'), Do = num(f, 'Do'), t = num(f, 't'), T = num(f, 'T'), Sa = num(f, 'Sa'), w = num(f, 'w');
        var Dm = Do - t, Rm = Dm / 2, Fcp = P * Dm / 2, FLp = P * Dm / 4, Lmin = 2 * Math.sqrt(Rm * t), FA = w * 0.55 * Sa, wmax = Math.min(t, T, 1.5), e = (T + t) / 2, Sw = P * Dm / (2 * T) + 3 * P * Dm * e / (T * T);
        h = '<ol><li>Đường kính trung bình Dm = Do − t = ' + r(Dm, 3) + ' in.; Rm = ' + r(Rm, 3) + ' in.</li>' +
          '<li>Tải theo chu vi trên mối hàn Fcp = P·Dm/2 = <b>' + r(Fcp, 0) + ' lb/in.</b>; tải dọc FLp = P·Dm/4 = <b>' + r(FLp, 0) + ' lb/in.</b></li>' +
          '<li>Khoảng lùi tối thiểu tới gián đoạn kết cấu (và giữa hai miếng vá) Lmin = 2√(Rm·t) = <b>' + r(Lmin, 2) + ' in.</b></li>' +
          '<li>Tải cho phép mối hàn góc FA = w·E·Sa với E = 0,55: ' + r(w, 3) + ' × 0,55 × ' + r(Sa, 0) + ' = <b>' + r(FA, 0) + ' lb/in.</b> → so với Fcp: ' + ok(FA >= Fcp) + '.</li>' +
          '<li>Chân hàn không vượt chiều dày phần mỏng hơn và 1,5 in.: tối đa ' + r(wmax, 3) + ' in. → ' + ok(w <= wmax + 1e-9) + '.</li>' +
          '<li>Ứng suất do tải vòng lệch tâm, e = (T + t)/2 = ' + r(e, 3) + ' in.: Sw = P·Dm/(2T) + 3·P·Dm·e/T² = <b>' + r(Sw, 0) + ' psi</b>; giới hạn 1,5·Sa = ' + r(1.5 * Sa, 0) + ' psi → ' + ok(Sw <= 1.5 * Sa) + '.</li>' +
          '<li>Nhắc: nhiệt độ tối đa 650 °F; chồng lên kim loại lành ≥ 1 in.; khe lắp ≤ 3/16 in., khe ≥ 1/16 in. thì cộng khe vào tính mối hàn.</li></ol>';
        src += ', Article 212';
      } else if (m === 'sleeve') {
        var sP = num(f, 'sP'), sD = num(f, 'sD'), Tp = num(f, 'sTp'), sS = num(f, 'sS'), sL = num(f, 'sL'), E = parseFloat(f.ut.value), Ts = num(f, 'sTs');
        var tB = sP * sD / (2 * sS * E), tA = 2 / 3 * Tp, Lmin2 = Math.max(4, sL + 4);
        h = '<ol><li><b>Type A</b> (không hàn đầu, không chứa áp): dày ≥ 2/3 × Tp = <b>' + r(tA, 3) + ' in.</b> → ống bọc ' + r(Ts, 3) + ' in. ' + ok(Ts >= tA - 1e-9) + '.</li>' +
          '<li><b>Type B</b> (hàn đầu, chứa áp): chiều dày yêu cầu ước theo công thức màng mỏng P·D/(2·S·E), E = ' + r(E, 1) + ': <b>' + r(tB, 3) + ' in.</b> → ' + ok(Ts >= tB - 1e-9) + '. <span class="small">(Thiết kế thật theo bộ luật áp dụng; công thức ở đây chỉ để minh hoạ, cần kiểm chứng.)</span></li>' +
          '<li>Chiều dài: ≥ 4 in. và vượt mỗi phía khuyết tật ≥ 2 in. → tối thiểu <b>' + r(Lmin2, 2) + ' in.</b></li>' +
          '<li>Mối hàn góc đầu Type B: ống bọc ' + (Ts <= 1.4 * Tp + 1e-9 ? '≤ 1,4 × Tp (' + r(1.4 * Tp, 3) + ' in.) → hàn góc <b>đầy đủ chiều dày ống bọc</b>.' : '> 1,4 × Tp (' + r(1.4 * Tp, 3) + ' in.) → <b>vát đầu ống bọc</b>, chân hàn khoảng 1,4·Tp + khe G.') + '</li>' +
          '<li>Lắp: khe hướng kính ≤ 3/32 in.; áp khi hàn 50–80 % áp vận hành; NDE sau 24 h (48 h với hàn khi vận hành, nguy cơ hydro cao).</li></ol>';
        src += ', Article 206';
      } else if (m === 'insert') {
        var it = num(f, 'it'), tw = num(f, 'itw'), sr = f.sr.value, rad, sp, mins = Math.min(12 * it, 15);
        rad = it > 1 ? '≥ 6 in.' : (it >= 0.5 ? '≥ 3 in.' : 'có thể nhỏ hơn 3 in. (tấm < 1/2 in.)');
        if (sr === 'yes') sp = 2 * tw;
        else if (sr === 'nde' && tw <= 1.5) sp = tw <= 0.5 ? 6 : Math.min(8 * tw, 8);
        else sp = tw <= 0.5 ? 6 : Math.max(10, 8 * tw);
        h = '<ol><li>Bán kính góc tấm chữ nhật: <b>' + rad + '</b></li>' +
          '<li>Kích thước tối thiểu (thép cacbon, hợp kim thấp, không PWHT): nhỏ hơn của 12t và 15 in. = <b>' + r(mins, 2) + ' in.</b></li>' +
          '<li>Khoảng cách tối thiểu giữa mối hàn tấm chèn và mối hàn khác: <b>' + r(sp, 2) + ' in.</b> ' + (sr === 'nde' && tw > 1.5 ? '<span class="warn">(tw > 1-1/2 in.: không được giảm, dùng quy tắc thường)</span>' : '') + '</li>' +
          '<li>Mài sau hàn không làm mất quá nhỏ hơn của 1/32 in. và 10 % t = ' + r(Math.min(1 / 32, 0.1 * it), 4) + ' in.; tạo hình nguội > 5 % thì nhiệt luyện.</li></ol>';
        src += ', Article 201';
      } else if (m === 'ce') {
        var ce = num(f, 'C') + num(f, 'Mn') / 6 + (num(f, 'Cr') + num(f, 'Mo') + num(f, 'V')) / 5 + (num(f, 'Ni') + num(f, 'Cu')) / 15;
        h = '<ol><li>CE = C + Mn/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15 = <b>' + r(ce, 3) + '</b>.</li>' +
          '<li>' + (ce > 0.45 ? '<span class="warn">CE > 0,45: vật liệu dễ tạo tổ chức cứng, cần biện pháp đặc biệt (lớp ủ, gia nhiệt), quy trình chứng nhận trên CE ≥ giá trị này.</span>' : 'CE ≤ 0,45: vẫn phải dùng quy trình hydro thấp và nhiệt đầu vào đủ, vì môi chất làm nguội nhanh.') + '</li>' +
          '<li>Quy trình chứng nhận ở CE cao dùng được cho CE thấp hơn (cùng khả năng làm nguội); ngược lại chỉ khi khả năng làm nguội thực tế thấp hơn lúc chứng nhận.</li></ol>';
        src += ', Article 210';
      } else if (m === 'test') {
        var tP = num(f, 'tP'), Sat = num(f, 'Sat'), Sdt = num(f, 'Sdt'), rt = Sat / Sdt, ves = f.eq.value === 'vessel';
        var ph = (ves ? 1.3 : 1.5) * tP * rt, pp = ves ? 1.1 * tP * rt : 1.1 * tP;
        h = '<ol><li>Tỉ số Sat/Sdt = ' + r(rt, 3) + ' (nhiều vật liệu: lấy tỉ số <b>nhỏ nhất</b>).</li>' +
          '<li>Thủy lực: Pt = ' + (ves ? '1,3 × MAWP' : '1,5 × P') + ' × Sat/Sdt = <b>' + r(ph, 0) + ' psig</b>' + (ves ? ' (lấy nhỏ hơn với áp gây ứng suất màng 90 % SMYS thép cacbon; đo ở đỉnh bình)' : ' (tối thiểu; ứng suất màng ≤ 100 % SMYS; đo ở điểm cao nhất)') + '.</li>' +
          '<li>Van an toàn khi thử thủy lực: đặt ≤ nhỏ hơn của Pt + 50 psi và 110 % Pt = <b>' + r(Math.min(ph + 50, 1.1 * ph), 0) + ' psig</b>.</li>' +
          '<li>Sau giữ ≥ 10 phút, giảm về nhỏ hơn của 70 % Pt và áp thiết kế = <b>' + r(Math.min(0.7 * ph, tP), 0) + ' psig</b> để kiểm rò.</li>' +
          '<li>Khí: Pt = ' + (ves ? '1,1 × MAWP × Sat/Sdt' : '1,1 × P') + ' = <b>' + r(pp, 0) + ' psig</b>; van an toàn ≤ lớn hơn của Pt + 10 psi và 110 % Pt = <b>' + r(Math.max(pp + 10, 1.1 * pp), 0) + ' psig</b>. Bước 1: ' + r(Math.min(25, 0.25 * pp), 0) + ' psig giữ 10 phút; kiểm rò ở ' + (ves ? 'Pt/1,1 = ' + r(pp / 1.1, 0) : 'áp thiết kế ' + r(tP, 0)) + ' psig.</li>' +
          '<li>Thử kín: không quá 35 % áp thiết kế = <b>' + r(0.35 * tP, 0) + ' psig</b>, không dưới nhỏ hơn của 15 psi và 25 % = ' + r(Math.min(15, 0.25 * tP), 0) + ' psig.</li></ol>';
        src += ', Article 501';
      } else {
        var eP = num(f, 'eP'), eV = num(f, 'eV'), eD = num(f, 'eD'), V = eV, note = '';
        if (eD > 0) { V = Math.PI / 4 * Math.pow(eD / 12, 2) * 8 * eD / 12; note = '<li>Ống: thể tích tính cho một lần vỡ = 8 lần đường kính = <b>' + r(V, 2) + ' ft³</b> (có thể chưa đủ nếu gãy giòn, mối dọc kém, ống không giữ chặn).</li>'; }
        var Pat = eP + 14.7, E = 360 * Pat * V * (1 - Math.pow(14.7 / Pat, 0.286)), TNT = E / 1488617, R = E <= 6e6 ? 100 : 50 * Math.pow(2 * TNT, 1 / 3);
        h = '<ol>' + note + '<li>Pat = ' + r(Pat, 1) + ' psia. E = 360 × Pat × V × [1 − (14,7/Pat)^0,286] = <b>' + r(E, 0) + ' ft-lb</b> ' + (E > 2e8 ? '<span class="warn">vượt 200 000 000 ft-lb: chia nhỏ hệ, giữ khoảng cách, hoặc tường chắn; phân tích mối nguy</span>' : '(≤ 200 000 000 ft-lb)') + '.</li>' +
          '<li>Đương lượng TNT = E / 1 488 617 = <b>' + r(TNT, 2) + ' lb</b>.</li>' +
          '<li>Khoảng cách sóng nổ: ' + (E <= 6e6 ? 'E ≤ 6 000 000 ft-lb → <b>100 ft</b>.' : 'R = 50 × (2 × TNT)^(1/3) = <b>' + r(R, 0) + ' ft</b> (Rscaled = 50 ft/lb^1/3).') + '</li>' +
          '<li>Nếu có nguy cơ văng mảnh: tra Table 501-III-2-1 (ví dụ TNT 0–5 lb → 140 ft).</li></ol>';
        src += ', Mandatory Appendix 501-II, 501-III';
      }
      out.innerHTML = h + '<p class="small">Theo ' + src + '. Công cụ chỉ để học.</p>';
    }
    f.addEventListener('input', go); f.addEventListener('change', go); go();
  };

  // ---- 4. Mạch ống 3D (tải Three.js khi người học bấm) ----
  SIMS['circuit-3d'] = function (el) {
    el.innerHTML = '<div class="sim3d"><button type="button" class="btn pri">Mở mô phỏng 3D (≈ 700 KB)</button></div>';
    el.querySelector('button').addEventListener('click', function () {
      var box = el.querySelector('.sim3d'); box.innerHTML = '<span style="color:#dbe6f0">Đang tải…</span>';
      import((window.APIT_ROOT || '/') + 'assets/sim3d.js').then(function (m) { m.mount(box); }).catch(function (e) { box.innerHTML = '<span style="color:#fff">Không tải được 3D: ' + e.message + '</span>'; });
    });
  };

  function boot() { document.querySelectorAll('.sim[data-sim]').forEach(function (el) { var fn = SIMS[el.dataset.sim]; if (fn && !el.dataset.ready) { el.dataset.ready = 1; fn(el); } }); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
