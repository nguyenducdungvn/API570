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
