// Mẫu giao diện (HTML thuần). Mọi chuỗi từ nội dung đi qua esc() trừ HTML đã dựng từ Markdown.
export const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

const LOGO = `<svg width="32" height="32" viewBox="0 0 34 34" aria-hidden="true"><rect x="1" y="1" width="32" height="32" rx="7" fill="#e8772e"/><path d="M7 21h8v-8h12" stroke="#fff" stroke-width="3.2" fill="none" stroke-linecap="round"/><circle cx="15" cy="21" r="2.6" fill="#0f2236"/></svg>`;

const STATUS = { planned: 'Đang soạn', draft: 'Bản nháp', reviewed: 'Đã kiểm', approved: 'Đạt' };

export function layout(site, { title, desc = '', body, cert = 'api570', extraHead = '', pagefind = false, bodyClass = '' }) {
  return `<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(title)} · ${esc(site.siteName)}</title>
<meta name="description" content="${esc(desc)}">
<script>window.APIT_ROOT=new URL("__ROOT__",location.href).pathname</script>
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
${extraHead}
<script>try{document.documentElement.dataset.v=localStorage.getItem('pv')||'dd'}catch(e){}</script>
</head>
<body class="${bodyClass}">
<a class="skip" href="#main">Bỏ qua tới nội dung</a>
<header class="top">
 <div class="wrap top-in">
  <a class="brand" href="/">${LOGO}<span>${esc(site.org)} <em>· Đào tạo API</em></span></a>
  <nav aria-label="Chính" class="nav">
   <a href="/${cert}/">Lộ trình</a>
   <a href="/${cert}/luyen-thi/">Luyện thi</a>
   <a href="/${cert}/diem-yeu/">Điểm yếu</a>
   <a href="/${cert}/cong-cu/">Tính toán &amp; mô phỏng</a>
   <a href="/tra-cuu/">Tra cứu</a>
  </nav>
  <form class="search" action="/tra-cuu/" role="search">
   <label for="hq" class="sr">Tìm kiếm</label>
   <input id="hq" name="q" type="search" placeholder="Tìm: corrosion rate, tuổi thọ còn lại…">
  </form>
  <a class="me" href="/ho-so/" data-me>Hồ sơ của tôi</a>
 </div>
</header>
<main id="main"${pagefind ? ' data-pagefind-body' : ''}>
${body}
</main>
<footer class="foot">
 <div class="wrap foot-in">
  <p>Tài liệu học tập của ${esc(site.org)}, không phải tài liệu của API hay ASME và không thay thế tiêu chuẩn gốc. Người học cần dùng bản tiêu chuẩn đúng phiên bản theo Effectivity Sheet của kỳ thi. Câu hỏi luyện thi do ${esc(site.org)} tự soạn theo Body of Knowledge, không chép đề thi thật.</p>
  <p><a href="${esc(site.orgUrl)}">phateco.com</a> · <a href="/gioi-thieu/">Giới thiệu &amp; liên hệ đào tạo</a><br>${esc(site.copyright)}</p>
 </div>
</footer>
<script src="/assets/app.js" defer></script>
</body>
</html>`;
}

const variantSwitch = `<div class="vsw" role="group" aria-label="Phiên bản nội dung">
 <button type="button" data-setv="dd">VI · Dân dã</button>
 <button type="button" data-setv="cm">VI · Chuẩn mực</button>
 <button type="button" data-setv="en">EN · Standard</button>
</div>`;

// ---------- Trang chủ ----------
export function homePage(site, built) {
  const { cert } = built[0];
  const chapters = cert.chapters.map((c) => `
   <a class="card ch" href="${c.lessons?.length ? `/${cert.id}/${c.id.toLowerCase()}/` : `/${cert.id}/#${c.id}`}">
    <span class="k">${esc(c.id)} · ${esc(c.bok)}</span>
    <span class="t">${esc(c.title_vi)}</span>
    <span class="d">${esc(c.docs)}</span>
    <span class="st st-${c.status}">${STATUS[c.status]}</span>
   </a>`).join('');
  const others = site.certs.filter((c) => c.status !== 'open').map((c) => `<div class="cert soon"><b>${esc(c.code)}</b><span>${esc(c.name_vi)} · Sắp có</span></div>`).join('');
  const body = `
<section class="hero">
 <div class="wrap hero-in">
  <div class="hero-txt">
   <span class="eyebrow">${esc(cert.code)} · Piping Inspector</span>
   <h1>Học hiểu, nắm chắc, thi đạt chứng chỉ kiểm tra viên đường ống ${esc(cert.code)}</h1>
   <p class="lead">Lộ trình bám sát Body of Knowledge, bài học 3 phiên bản, bài tính có lời giải từng bước, mô phỏng tương tác và luyện thi closed-book / open-book. Tự chọn ngày thi, học theo nhịp của bạn.</p>
   <p class="small">Chọn giọng văn khi đọc bài (lưu cho mọi trang):</p>
   ${variantSwitch}
   <div class="vsample">
    <p data-only="dd">Ống mỗi năm mỏng đi một chút, như lốp xe mòn dần. Biết mỗi năm mòn bao nhiêu (tốc độ ăn mòn – <i>corrosion rate</i>) là tính được ống còn dùng được mấy năm (tuổi thọ còn lại – <i>remaining life</i>).</p>
    <p data-only="cm">Tốc độ ăn mòn (<i>corrosion rate</i>) là lượng chiều dày mất đi giữa hai lần đo chia cho khoảng thời gian giữa chúng; từ đó tính tuổi thọ còn lại (<i>remaining life</i>) theo API 570 mục 7.1.2 và 7.2.</p>
    <p data-only="en">The corrosion rate is the wall loss between two thickness readings divided by the time between them; the remaining life follows from it (API 570, 7.1.2 and 7.2).</p>
   </div>
   <div class="cta">
    <a class="btn pri" href="/${cert.id}/">Xem lộ trình 14 chương</a>
    <a class="btn ghost" href="/${cert.id}/m2/">Học thử chương mẫu M2</a>
   </div>
  </div>
  <div class="hero-art">
   <svg viewBox="0 0 460 320" role="img" aria-label="Minh hoạ mạch đường ống với các điểm đo chiều dày CML">
    <rect width="460" height="320" rx="18" fill="#17304a"/>
    <g stroke="#5c7a99" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M40 250H180V110H330V60"/><path d="M180 180H300V250H420"/></g>
    <g fill="#e8772e"><circle cx="110" cy="250" r="9"/><circle cx="180" cy="150" r="9"/><circle cx="255" cy="110" r="9"/><circle cx="380" cy="250" r="9"/></g>
    <circle cx="300" cy="215" r="9" fill="#f6c343"/>
    <g font-family="Be Vietnam Pro,sans-serif" font-size="12" font-weight="600" fill="#f3a56f"><text x="92" y="280">CML-01</text><text x="196" y="154">CML-02 · co</text><text x="232" y="92">CML-03</text><text x="362" y="282">CML-04</text><text x="316" y="210" fill="#f6c343">Điểm phun</text></g>
    <text x="24" y="34" fill="#dbe6f0" font-family="Be Vietnam Pro,sans-serif" font-size="13" font-weight="600">Mạch ống, CML và điểm phun hoá chất</text>
   </svg>
  </div>
 </div>
</section>
<div class="wrap stack">
 <section class="row2">
  <div class="card pad" data-continue>
   <h2>Tiếp tục học</h2>
   <p class="muted" data-continue-text>Bạn chưa học bài nào. Bắt đầu với chương mẫu M2: tốc độ ăn mòn và chu kỳ kiểm tra.</p>
   <div class="cta"><a class="btn pri" data-continue-link href="/${cert.id}/m2/">Bắt đầu</a><a class="btn line" href="/${cert.id}/luyen-thi/">Luyện câu hỏi</a></div>
  </div>
  <div class="card pad">
   <h2>Ngày thi của bạn</h2>
   <label for="examdate" class="muted">Ngày dự kiến thi (để gợi ý nhịp học)</label>
   <input id="examdate" type="date" data-examdate>
   <p class="small" data-examhint>Chưa chọn ngày thi. Bạn có thể học theo nhịp riêng.</p>
  </div>
 </section>
 <section>
  <div class="sec-h"><h2>Lộ trình ${esc(cert.code)} · 14 chương theo BOK</h2><a href="/${cert.id}/#bok">Bảng đối chiếu BOK ↔ bài học</a></div>
  <div class="grid">${chapters}</div>
 </section>
 <section>
  <h2>Luyện tập và công cụ</h2>
  <div class="grid">
   <a class="card pad" href="/${cert.id}/luyen-thi/"><b class="t">Ngân hàng câu hỏi</b><span class="d">Luyện theo chương, closed-book / open-book, đề tiếng Anh kèm bản dịch và giải thích tiếng Việt.</span></a>
   <a class="card pad" href="/${cert.id}/luyen-thi/#thi-thu"><b class="t">Thi thử bấm giờ</b><span class="d">Chấm điểm, chỉ ra mảng kiến thức yếu và bài cần ôn lại.</span></a>
   <a class="card pad" href="/${cert.id}/cong-cu/"><b class="t">Máy tính &amp; mô phỏng</b><span class="d">Corrosion rate, remaining life, chu kỳ, MAWP; mô phỏng 2D và mạch ống 3D.</span></a>
   <a class="card pad" href="/tra-cuu/"><b class="t">Tra cứu Việt–Anh</b><span class="d">Tìm kiếm toàn site, thuật ngữ đối chiếu, công thức.</span></a>
  </div>
 </section>
 <section>
  <h2>Các chứng chỉ</h2>
  <div class="certs"><a class="cert on" href="/${cert.id}/"><b>${esc(cert.code)}</b><span>Đường ống · Đang mở</span></a>${others}</div>
 </section>
</div>`;
  return layout(site, { title: 'Trang chủ', desc: 'Website học và luyện thi chứng chỉ API 570 của PHATECO', body, cert: cert.id });
}

// ---------- Lộ trình chứng chỉ ----------
export function certPage(site, cert) {
  const rows = cert.chapters.map((c) => `
   <tr id="${c.id}"><td><b>${esc(c.id)}</b></td><td>${c.lessons.length ? `<a href="/${cert.id}/${c.id.toLowerCase()}/">${esc(c.title_vi)}</a>` : esc(c.title_vi)}<br><span class="muted en">${esc(c.title_en)}</span></td>
   <td>${esc(c.bok)}</td><td>${esc(c.docs)}</td><td>${c.lessons.length || '—'}</td><td>${c.questions.length || '—'}</td><td><span class="st st-${c.status}">${STATUS[c.status]}</span></td></tr>`).join('');
  const bokMap = cert.chapters.flatMap((c) => c.lessons.map((L) => `<tr><td>${esc(L.meta.bok)}</td><td><a href="${L.url}">${esc(L.meta.id)} · ${esc(L.meta.title_vi)}</a></td><td>${esc(L.meta.refs.join('; '))}</td><td><span class="st st-${L.meta.status}">${STATUS[L.meta.status] || L.meta.status}</span></td></tr>`)).join('');
  const body = `
<div class="wrap stack">
 <nav class="crumbs" aria-label="Đường dẫn"><a href="/">Trang chủ</a> › ${esc(cert.code)}</nav>
 <header><h1>${esc(cert.title_vi)}</h1><p class="lead2">${esc(cert.intro_vi)}</p></header>
 <section><h2>14 chương</h2><div class="tbl"><table><thead><tr><th>Mã</th><th>Chương</th><th>Mảng BOK</th><th>Tài liệu</th><th>Bài</th><th>Câu hỏi</th><th>Tình trạng</th></tr></thead><tbody>${rows}</tbody></table></div></section>
 <section id="bok"><h2>Đối chiếu BOK ↔ bài học</h2><p class="muted">Căn cứ: ${esc(cert.bokSource)}. Bảng tự cập nhật khi thêm bài.</p>
  <div class="tbl"><table><thead><tr><th>Mục BOK</th><th>Bài học</th><th>Căn cứ</th><th>Tình trạng</th></tr></thead><tbody>${bokMap || '<tr><td colspan="4">Chưa có bài.</td></tr>'}</tbody></table></div></section>
 <section><h2>Phiên bản tài liệu dùng trên website</h2><ul>${cert.editionsUsed.map((e) => `<li>${esc(e)}</li>`).join('')}</ul><p class="note">${esc(cert.editionNote_vi)}</p></section>
</div>`;
  return layout(site, { title: cert.code, desc: cert.intro_vi, body, cert: cert.id });
}

// ---------- Trang chương ----------
export function chapterPage(site, cert, ch) {
  const items = ch.lessons.map((L) => `<li><a class="card pad lesson-link" href="${L.url}" data-lesson="${esc(L.meta.id)}"><span class="k">${esc(L.meta.id)} · BOK ${esc(L.meta.bok)}</span><b class="t">${esc(L.meta.title_vi)}</b><span class="d en">${esc(L.meta.title_en)}</span><span class="done-mark" aria-hidden="true"></span></a></li>`).join('');
  const body = `
<div class="wrap stack">
 <nav class="crumbs" aria-label="Đường dẫn"><a href="/">Trang chủ</a> › <a href="/${cert.id}/">${esc(cert.code)}</a> › ${esc(ch.id)}</nav>
 <header><span class="eyebrow dark">${esc(ch.id)} · BOK ${esc(ch.bok)}</span><h1>${esc(ch.title_vi)}</h1><p class="muted en">${esc(ch.title_en)}</p><p>Tài liệu: ${esc(ch.docs)}</p></header>
 <ol class="lessons">${items}</ol>
 <div class="cta"><a class="btn pri" href="/${cert.id}/luyen-thi/?ch=${ch.id}">Luyện ${ch.questions.length} câu hỏi của chương</a><a class="btn line" href="/${cert.id}/cong-cu/">Máy tính &amp; mô phỏng</a></div>
</div>`;
  return layout(site, { title: `${ch.id} · ${ch.title_vi}`, body, cert: cert.id, pagefind: true });
}

// ---------- Trang bài học ----------
export function lessonPage(site, cert, ch, L, prev, next) {
  const m = L.meta;
  const terms = m.terms.map((t) => `<li><b>${esc(t.vi)}</b> — <i>${esc(t.en)}</i></li>`).join('');
  const q = ch.questions.filter((x) => x.lesson === m.id).length;
  const body = `
<div class="wrap lesson">
 <nav class="crumbs" aria-label="Đường dẫn"><a href="/">Trang chủ</a> › <a href="/${cert.id}/">${esc(cert.code)}</a> › <a href="/${cert.id}/${ch.id.toLowerCase()}/">${esc(ch.id)}</a> › ${esc(m.id)}</nav>
 <article data-lesson-id="${esc(m.id)}">
  <header class="l-head">
   <span class="eyebrow dark">${esc(m.id)} · BOK ${esc(m.bok)}</span>
   <h1><span data-only-not="en">${esc(m.title_vi)}</span><span data-only="en">${esc(m.title_en)}</span></h1>
   ${variantSwitch}
  </header>
  <section class="box obj"><h2 class="h3">Mục tiêu</h2>
   <ul data-only-not="en">${m.objectives_vi.map((o) => `<li>${esc(o)}</li>`).join('')}</ul>
   <ul data-only="en">${m.objectives_en.map((o) => `<li>${esc(o)}</li>`).join('')}</ul>
  </section>
  <div class="content" data-only="dd">${L.variants.dd}</div>
  <div class="content" data-only="cm">${L.variants.cm}</div>
  <div class="content" data-only="en" lang="en">${L.variants.en}</div>
  <section class="box"><h2 class="h3">Thuật ngữ Việt–Anh</h2><ul class="terms">${terms}</ul></section>
  <section class="box ref"><h2 class="h3">Căn cứ</h2><ul>${m.refs.map((r) => `<li>${esc(r)}</li>`).join('')}</ul>
   <p class="small">Cập nhật: ${esc(m.updated)} · Tình trạng: <span class="st st-${m.status}">${STATUS[m.status] || esc(m.status)}</span>. Bài diễn giải bằng lời của ${esc(site.org)}; hãy mở tiêu chuẩn gốc đúng phiên bản để đối chiếu.</p></section>
  <section class="box quiz-box"><h2 class="h3">Kiểm tra nhanh</h2><div data-quiz="${esc(m.id)}" data-cert="${cert.id}" data-n="5"><p class="muted">Đang tải ${q} câu hỏi…</p></div></section>
  <div class="cta between">
   ${prev ? `<a class="btn line" href="${prev.url}">← ${esc(prev.meta.id)}</a>` : '<span></span>'}
   <button type="button" class="btn ok" data-mark-done="${esc(m.id)}">Đánh dấu đã học</button>
   ${next ? `<a class="btn pri" href="${next.url}">${esc(next.meta.id)} →</a>` : `<a class="btn pri" href="/${cert.id}/luyen-thi/?ch=${ch.id}">Luyện cả chương →</a>`}
  </div>
 </article>
</div>`;
  return layout(site, { title: `${m.id} · ${m.title_vi}`, desc: m.objectives_vi[0] || '', body, cert: cert.id, pagefind: true,
    extraHead: `<script src="/assets/calc.js" defer></script><script src="/assets/quiz.js" defer></script>` });
}

// ---------- Luyện thi ----------
export function practicePage(site, cert) {
  const opts = cert.chapters.filter((c) => c.questions.length).map((c) => `<option value="${c.id}">${esc(c.id)} · ${esc(c.title_vi)} (${c.questions.length})</option>`).join('');
  const body = `
<div class="wrap stack">
 <nav class="crumbs" aria-label="Đường dẫn"><a href="/">Trang chủ</a> › <a href="/${cert.id}/">${esc(cert.code)}</a> › Luyện thi</nav>
 <h1>Luyện thi ${esc(cert.code)}</h1>
 <form class="card pad practice-form" data-practice>
  <div class="fields">
   <label>Chương<select name="ch"><option value="">Tất cả chương</option>${opts}</select></label>
   <label>Chế độ<select name="book"><option value="">Cả closed-book và open-book</option><option value="closed">Closed-book</option><option value="open">Open-book</option></select></label>
   <label>Số câu<select name="n"><option>10</option><option selected>20</option><option>40</option><option value="999">Tất cả</option></select></label>
   <label>Ngôn ngữ đề<select name="lang"><option value="en">EN</option><option value="vi">VI</option><option value="both" selected>EN + VI</option></select></label>
   <label class="chk"><input type="checkbox" name="timed"> Bấm giờ (≈ 1,5 phút/câu closed, 3,75 phút/câu open)</label>
   <label class="chk"><input type="checkbox" name="weak"> Ưu tiên câu tôi hay sai</label>
  </div>
  <button class="btn pri" type="submit">Bắt đầu</button>
 </form>
 <div data-quiz-run data-cert="${cert.id}"></div>
 <section id="thi-thu" class="card pad stack"><h2>Thi thử đầy đủ</h2>
  ${cert.mock ? `<p>Đề ${cert.mock.closed_n + cert.mock.open_n} câu như ngày thi thật: <b>phần 1 đóng sách ${cert.mock.closed_n} câu (${String(cert.mock.closed_min / 60).replace(".", ",")} giờ)</b> → <b>nghỉ trưa tối đa ${cert.mock.break_min} phút</b> sau khi nộp phần 1 → <b>phần 2 mở sách ${cert.mock.open_n} câu (${String(cert.mock.open_min / 60).replace(".", ",")} giờ)</b>. Mỗi màn hình một câu; được bỏ qua, cắm cờ, xem danh sách câu chưa làm và câu cắm cờ; phải làm hết mới nộp được.</p>
  <ul class="muted small"><li><b>Luyện tập</b>: nghỉ giữa hai phần thoải mái, bấm giờ tuỳ chọn.</li><li><b>Thi thật</b>: giữ đúng thời gian từng phần và giờ nghỉ, có đồng hồ đếm ngược; đóng trang rồi mở lại vẫn làm tiếp.</li><li>Mục tiêu luyện tập: ≥ ${cert.mock.target} % mỗi phần (không phải điểm đỗ chính thức).</li></ul>
  <form class="practice-form" data-mock data-cert="${cert.id}" data-blueprint='${esc(JSON.stringify({ ...cert.mock, chapters: Object.keys({ ...cert.mock.closed, ...cert.mock.open }), titles: Object.fromEntries(cert.chapters.map((c) => [c.id, c.title_vi])), lessons: Object.fromEntries(cert.chapters.flatMap((c) => c.lessons.map((L) => [L.meta.id, [L.url, L.meta.title_vi]]))) }))}'>
   <div class="fields">
    <label>Chế độ<select name="mode"><option value="practice">Luyện tập (nghỉ thoải mái)</option><option value="strict">Thi thật (đúng giờ, đếm ngược)</option></select></label>
    <label>Loại đề<select name="size"><option value="full">Đầy đủ ${cert.mock.closed_n + cert.mock.open_n} câu</option><option value="short">Rút gọn ${cert.mock.short} câu</option></select></label>
    <label>Đề<select name="no"><option value="1">Đề số 1</option><option value="2">Đề số 2</option><option value="3">Đề số 3</option><option value="0">Ngẫu nhiên</option></select></label>
    <label>Ngôn ngữ đề<select name="lang"><option value="en">EN (như đề thật)</option><option value="both" selected>EN + VI</option><option value="vi">VI</option></select></label>
    <label class="chk"><input type="checkbox" name="timed" checked> Bấm giờ từng phần (chế độ luyện tập)</label>
   </div>
   <button class="btn pri" type="submit">Bắt đầu thi thử</button>
  </form>
  <div data-mock-run></div>
  <h3>Lịch sử thi thử</h3><div data-mock-hist><p class="muted">Chưa làm đề thi thử nào.</p></div>` : '<p class="muted">Chưa có khung đề thi thử cho chứng chỉ này.</p>'}
 </section>
 <section class="card pad"><h2>Thống kê điểm yếu</h2><div data-weak-stats data-cert="${cert.id}"><p class="muted">Chưa có dữ liệu.</p></div></section>
</div>`;
  return layout(site, { title: `Luyện thi ${cert.code}`, body, cert: cert.id, extraHead: `<script src="/assets/quiz.js" defer></script><script src="/assets/mock.js" defer></script>` });
}

// ---------- Các điểm yếu của bạn ----------
export function weakPage(site, cert) {
  const byId = Object.fromEntries(cert.chapters.flatMap((c) => c.lessons.map((L) => [L.meta.id, L])));
  const explicit = new Set((cert.mock.domains || []).flatMap((D) => D.from.filter((f) => f.includes('.'))));
  const doms = (cert.mock.domains || []).map((D) => ({ vi: D.vi, en: D.en, from: D.from,
    lessons: D.from.flatMap((f) => f.includes('.') ? (byId[f] ? [byId[f]] : []) : (cert.chapters.find((c) => c.id === f)?.lessons || []).filter((L) => !explicit.has(L.meta.id)))
      .map((L) => ({ id: L.meta.id, url: L.url, t: L.meta.title_vi, sup: /Bổ sung/i.test(L.meta.title_vi) })) }));
  const data = { cert: cert.id, scale: cert.mock.scale, calib: cert.mock.calib, domains: doms, example: cert.weakcase };
  const sc = cert.mock.scale;
  const calRows = (cert.mock.calib?.points || []).map(([x, y], i) => {
    const est = x <= sc.cut_pct ? 200 + 200 * x / sc.cut_pct : 400 + 100 * (x - sc.cut_pct) / (100 - sc.cut_pct);
    const old = x <= 70 ? 200 + 200 * x / 70 : 400 + 100 * (x - 70) / 30;
    return `<tr><td>Phiếu ${i + 1}</td><td>${String(x).replace('.', ',')} %</td><td><b>${y}</b> ${y >= 400 ? '(đỗ)' : ''}</td><td>${Math.round(old)}</td><td>${Math.round(est)}</td></tr>`;
  }).join('');
  const body = `
<div class="wrap stack">
 <nav class="crumbs" aria-label="Đường dẫn"><a href="/">Trang chủ</a> › <a href="/${cert.id}/">${esc(cert.code)}</a> › Các điểm yếu của bạn</nav>
 <h1>Các điểm yếu của bạn</h1>
 <p class="lead">So sánh kết quả qua các lần thi (thi thật hoặc thi thử trên web): mảng nào đã cải thiện, mảng nào không ổn định, mảng nào đi xuống, mảng nào yếu nhất; kèm lộ trình khắc phục và bài cần ôn cấp tốc.</p>
 <section class="card pad stack" data-weak-app data-weak='${esc(JSON.stringify(data))}'>
  <h2>1. Dữ liệu của bạn</h2>
  <div class="weak-src">
   <label class="chk"><input type="radio" name="src" value="mock" checked> Các lần thi thử trên web này</label>
   <label class="chk"><input type="radio" name="src" value="real"> Phiếu điểm thi thật bạn tự nhập</label>
   <label class="chk"><input type="radio" name="src" value="example"> Ví dụ: ${esc(cert.weakcase?.name || 'Học viên A')} (3 lần thi thật, ẩn danh)</label>
  </div>
  <details class="weak-entry" data-entry><summary><b>Nhập phiếu điểm thi thật</b> (mỗi lần thi một phiếu)</summary>
   <p class="small muted">Trên phiếu điểm API, mỗi mảng có một thanh màu với một chấm tròn. Ước lượng vị trí chấm: 0 = đầu trái (cam), 50 = giữa (vàng), 100 = đầu phải (xanh). Dữ liệu chỉ lưu trên máy của bạn.</p>
   <form data-real-form class="stack"><div class="fields"><label>Tên lần thi<input name="label" placeholder="Lần 1"></label><label>Điểm quy đổi trên phiếu<input name="scaled" type="number" min="200" max="500" placeholder="vd 381"></label></div>
   <div class="weak-grid">${doms.map((D, k) => `<label>${esc(D.en)}<input type="number" min="0" max="100" step="1" name="d${k}" placeholder="0–100"></label>`).join('')}</div>
   <p><button class="btn pri" type="submit">Lưu phiếu</button> <button class="btn" type="button" data-real-clear>Xoá hết phiếu đã nhập</button></p></form>
  </details>
  <div data-weak-out><p class="muted">Đang tải…</p></div>
 </section>
 <section class="card pad stack" id="vi-du">
  <h2>2. Phân tích mẫu: ${esc(cert.weakcase?.name || 'Học viên A')} (ẩn danh), suýt đạt ở lần 3</h2>
  <p>${esc(cert.weakcase?.note || '')}</p>
  <ul>
   <li><b>Tổng điểm đi lên đều</b>: 366 → 381 → 398. Lần 3 chỉ thiếu 2 điểm quy đổi, tương đương <b>1–2 câu đúng</b> trên đề 170 câu (khoảng 0,7 % câu đúng). Hướng ôn đúng, chỉ cần vá các lỗ hổng còn lại.</li>
   <li><b>Cải thiện rõ</b>: Damage Mechanisms (34 → 69), Inspection and Testing Practices (28 → 64), NDE (58 → 76), Pressure-Relief Devices (52 → 98), Repairs and Alterations (65 → 80), Scope (59 → 84). Đây là kết quả của việc học kỹ RP 571, RP 574, ASME V, RP 576 và API 570 §8.</li>
   <li><b>Không ổn định</b>: Inspection Planning (65 → 69 → <b>46</b>) và Roles and Responsibilities (76 → 77 → <b>52</b>). Hai mảng từng khá lại tụt mạnh ở lần 3: dấu hiệu "học bù chỗ khác, bỏ quên chỗ đã biết". Đề hỏi kiểu "ai được làm gì", "chu kỳ bao lâu", rất dễ nhầm nếu không ôn lại sát ngày thi.</li>
   <li><b>Đi xuống</b>: Welding (52 → 41 → 41) và Piping Design Issues (73 → 73 → 62). Welding là mảng thấp nhất cả ba lần gần đây và có nhiều câu (ASME IX + RP 577).</li>
   <li><b>Dậm chân</b>: Data Evaluation (54 → 53 → 60): tính tốc độ ăn mòn, tuổi thọ còn lại, MAWP còn chậm hoặc sai bước.</li>
   <li><b>Vùng yếu nhất lần 3</b>: Welding 41, Inspection Planning 46, Roles and Responsibilities 52, Data Evaluation 60, Piping Design 62.</li>
  </ul>
  <p>Lộ trình và danh sách bài ôn cấp tốc chi tiết cho ví dụ này được tạo tự động ở mục 1 khi chọn <b>"Ví dụ: ${esc(cert.weakcase?.name || 'Học viên A')}"</b>.</p>
  <div class="tip"><b>Bổ sung chương trình (10/12/2026):</b> mảng Roles and Responsibilities trước đây chỉ có 1 bài và 14 câu đóng sách. Đã thêm bài <a href="${byId['M1.5']?.url || '#'}">M1.5 · Ma trận trách nhiệm xuyên suốt API 570</a> và 21 câu hỏi "ai được làm gì" (gắn nhãn <b>[Bổ sung]</b>).</div>
 </section>
 <section class="card pad stack">
  <h2>3. Kiểm tra lại cách quy đổi điểm</h2>
  <p>Đối chiếu ${cert.mock.calib?.points?.length || 0} phiếu điểm API 570 thật (ẩn danh): lấy trung bình vị trí chấm của 11 mảng làm tỷ lệ đúng gần đúng, so với điểm quy đổi in trên phiếu. Với mốc cũ 70 % = 400, web <b>chấm thấp hơn thực tế 6–12 điểm</b>. Mốc <b>${sc.cut_pct} % = 400</b> khớp thực tế trong khoảng ±4 điểm nên đã được dùng từ 10/12/2026.</p>
  <div class="tbl"><table><thead><tr><th>Phiếu</th><th>Trung bình vị trí chấm</th><th>Điểm thật</th><th>Ước tính mốc cũ (70 %)</th><th>Ước tính mốc mới (${sc.cut_pct} %)</th></tr></thead><tbody>${calRows}</tbody></table></div>
  <p class="small muted">Giới hạn: vị trí chấm chỉ gần đúng với tỷ lệ đúng của mảng; các mảng có số câu khác nhau nhưng ở đây lấy trung bình đều; API thay đổi ngưỡng theo từng đề. Thêm phiếu điểm thật thì phép hiệu chỉnh càng chắc.</p>
 </section>
</div>`;
  return layout(site, { title: `Các điểm yếu của bạn · ${cert.code}`, body, cert: cert.id, extraHead: `<script src="/assets/weak.js" defer></script>` });
}

// ---------- Công cụ ----------
export function toolsPage(site, cert) {
  const body = `
<div class="wrap stack">
 <nav class="crumbs" aria-label="Đường dẫn"><a href="/">Trang chủ</a> › <a href="/${cert.id}/">${esc(cert.code)}</a> › Tính toán &amp; mô phỏng</nav>
 <h1>Tính toán &amp; mô phỏng</h1>
 <p class="muted">Công cụ học tập; kết quả có lời giải từng bước. Không dùng thay cho đánh giá kỹ thuật chính thức.</p>
 <section class="card pad"><h2>Tốc độ ăn mòn – tuổi thọ còn lại – chu kỳ đo chiều dày</h2><div class="sim" data-sim="cr-calc"></div></section>
 <section class="card pad"><h2>Biểu đồ chiều dày theo thời gian</h2><div class="sim" data-sim="cr-chart"></div></section>
 <section class="card pad"><h2>MAWP của ống đã ăn mòn tới kỳ kiểm tra sau</h2><div class="sim" data-sim="mawp-calc"></div></section>
 <section class="card pad"><h2>ASME B31.3: chiều dày ống, tấm bịt, áp suất thử</h2><div class="sim" data-sim="b313-calc"></div></section>
 <section class="card pad"><h2>ASME B16.5: định mức áp suất–nhiệt độ mặt bích</h2><div class="sim" data-sim="b165-calc"></div></section>
 <section class="card pad"><h2>ASME IX: phạm vi PQR và chứng chỉ thợ hàn</h2><div class="sim" data-sim="ix-calc"></div></section>
 <section class="card pad"><h2>API RP 577: đương lượng cacbon, IQI, hot tap, độ cứng</h2><div class="sim" data-sim="rp577-calc"></div></section>
 <section class="card pad"><h2>ASME V: IQI, Ug, độ đen, dòng que MT, PT, đồng hồ thử kín, đo dày UT</h2><div class="sim" data-sim="asmev-calc"></div></section>
 <section class="card pad"><h2>API RP 571: gợi ý cơ chế hư hỏng (15 cơ chế của đề 570)</h2><div class="sim" data-sim="rp571-calc"></div></section>
 <section class="card pad"><h2>API RP 574: tmin ống và van, điện trở suất đất, điểm trộn, phạm vi CUI, UT nhiệt độ cao</h2><div class="sim" data-sim="rp574-calc"></div></section>
 <section class="card pad"><h2>API RP 576 và RP 578: thử áp đặt van an toàn, đồng hồ thử, lift assist, thống kê PMI</h2><div class="sim" data-sim="rp576-calc"></div></section>
 <section class="card pad"><h2>ASME PCC-2: miếng vá, ống bọc, tấm chèn, CE hàn khi vận hành, áp thử, năng lượng thử khí</h2><div class="sim" data-sim="pcc2-calc"></div></section>
 <section class="card pad"><h2>Mạch ống 3D: CML, điểm phun, vùng cần chú ý</h2><div class="sim" data-sim="circuit-3d"></div></section>
</div>`;
  return layout(site, { title: 'Tính toán & mô phỏng', body, cert: cert.id, extraHead: `<script src="/assets/calc.js" defer></script>` });
}

// ---------- Tra cứu ----------
export function glossaryPage(site, terms) {
  const rows = terms.map((t) => `<tr><td>${esc(t.vi)}</td><td><i>${esc(t.en)}</i></td><td><a href="${t.url}">${esc(t.where)}</a></td></tr>`).join('');
  const body = `
<div class="wrap stack">
 <h1>Tra cứu</h1>
 <section class="card pad"><h2>Tìm kiếm toàn site</h2><div id="pf"></div></section>
 <section><h2>Thuật ngữ Việt–Anh (${terms.length})</h2>
  <label for="gf" class="sr">Lọc thuật ngữ</label><input id="gf" type="search" placeholder="Lọc thuật ngữ (gõ có dấu hoặc không dấu)…" data-gloss-filter>
  <div class="tbl"><table data-gloss><thead><tr><th>Tiếng Việt</th><th>English</th><th>Bài</th></tr></thead><tbody>${rows}</tbody></table></div></section>
</div>`;
  return layout(site, { title: 'Tra cứu', body,
    extraHead: `<link href="/pagefind/pagefind-ui.css" rel="stylesheet"><script src="/pagefind/pagefind-ui.js" defer></script>` });
}

export function profilePage(site) {
  const body = `
<div class="wrap stack narrow">
 <h1>Hồ sơ của tôi</h1>
 <form class="card pad" data-profile>
  <p class="muted">Không cần mật khẩu. Tên và email chỉ lưu trên trình duyệt của bạn để ghi tiến độ và điểm.</p>
  <label>Họ tên<input name="name" autocomplete="name" required></label>
  <label>Email<input name="email" type="email" autocomplete="email" required></label>
  <button class="btn pri" type="submit">Lưu</button>
 </form>
 <section class="card pad"><h2>Tiến độ</h2><div data-progress><p class="muted">Chưa có dữ liệu.</p></div></section>
 <section class="card pad"><h2>Sao lưu dữ liệu học</h2><p class="muted">Chuyển sang máy khác: tải tệp xuống rồi nạp lại ở máy mới.</p>
  <div class="cta"><button type="button" class="btn line" data-export>Tải dữ liệu (.json)</button><label class="btn line">Nạp dữ liệu<input type="file" accept=".json" data-import hidden></label><button type="button" class="btn line" data-reset>Xoá dữ liệu trên máy này</button></div></section>
</div>`;
  return layout(site, { title: 'Hồ sơ của tôi', body });
}

export function aboutPage(site) {
  const body = `
<div class="wrap stack narrow">
 <h1>Giới thiệu</h1>
 <p>Website học tập do ${esc(site.org)} biên soạn, giúp kỹ sư và kỹ thuật viên đã có nền NDT và giám sát học hiểu và luyện thi các chứng chỉ kiểm tra viên của API (API Individual Certification Programs).</p>
 <h2>Điều cần biết</h2>
 <ul>
  <li>Đây <b>không phải</b> tài liệu của API hay ASME và không thay thế tiêu chuẩn gốc. Nội dung được diễn giải bằng lời riêng, kèm dẫn chiếu điều khoản để bạn tự mở tài liệu gốc.</li>
  <li>Bạn cần mua và dùng bản tiêu chuẩn đúng phiên bản theo Publications Effectivity Sheet của kỳ thi.</li>
  <li>Câu hỏi luyện thi do ${esc(site.org)} tự soạn theo Body of Knowledge, không chép đề thi thật.</li>
  <li>Mục nào chưa kiểm chứng xong được gắn nhãn <span class="st st-verify">Cần kiểm chứng</span>.</li>
 </ul>
 <h2>Liên hệ đào tạo</h2>
 <p>Đăng ký lớp có giảng viên hoặc đào tạo nội bộ: <a href="${esc(site.contact)}">${esc(site.contact.replace('https://', ''))}</a>.</p>
</div>`;
  return layout(site, { title: 'Giới thiệu', body });
}

export function notFoundPage(site) {
  return layout(site, { title: 'Không tìm thấy trang', body: `<div class="wrap stack narrow"><h1>Không tìm thấy trang</h1><p><a href="/">Về trang chủ</a></p></div>` });
}
