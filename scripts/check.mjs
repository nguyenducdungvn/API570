// Kiểm tra tự động (vai "kiểm tra" chạy trước mỗi lần xuất bản): node scripts/check.mjs  (chạy sau npm run build)
import fs from 'node:fs';
import path from 'node:path';

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const DIST = path.join(ROOT, 'dist');
const errs = [], warns = [];
const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)]));

// 1. Câu hỏi
for (const f of walk(path.join(ROOT, 'content')).filter((f) => f.includes(`${path.sep}questions${path.sep}`) && f.endsWith('.json'))) {
  const qs = JSON.parse(fs.readFileSync(f, 'utf8'));
  const ids = new Set(), pos = [0, 0, 0, 0, 0];
  for (const q of qs) {
    const where = `${path.basename(f)} ${q.id}`;
    if (ids.has(q.id)) errs.push(`${where}: trùng id`); ids.add(q.id);
    for (const k of ['id', 'lesson', 'book', 'topic', 'stem', 'stem_vi', 'options', 'options_vi', 'answer', 'explain_vi', 'ref']) if (q[k] == null || q[k] === '') errs.push(`${where}: thiếu ${k}`);
    if (q.options.length !== q.options_vi.length) errs.push(`${where}: số phương án EN/VI khác nhau`);
    if (new Set(q.options).size !== q.options.length) errs.push(`${where}: phương án trùng`);
    if (q.type === 'single' && q.answer.length !== 1) errs.push(`${where}: câu một lựa chọn phải có đúng 1 đáp án`);
    for (const a of q.answer) if (a < 0 || a >= q.options.length) errs.push(`${where}: đáp án ngoài phạm vi`);
    pos[q.answer[0]]++;
    if (!['open', 'closed'].includes(q.book)) errs.push(`${where}: book phải là open/closed`);
  }
  const n = qs.length, max = Math.max(...pos.slice(0, 4)) / n;
  if (n >= 20 && max > 0.35) warns.push(`${path.basename(f)}: đáp án dồn về một vị trí (${Math.round(max * 100)}%)`);
  const longest = qs.filter((q) => { const L = q.options.map((o) => o.length); const mx = Math.max(...L); return L[q.answer[0]] === mx && L.filter((x) => x === mx).length === 1; }).length;
  if (n >= 20 && longest / n > 0.45) warns.push(`${path.basename(f)}: đáp án đúng là phương án dài nhất ở ${Math.round((100 * longest) / n)}% câu`);
  console.log(`${path.basename(f)}: ${n} câu, vị trí đáp án A–D ${pos.slice(0, 4).join('/')}, đúng = dài nhất (riêng) ${Math.round((100 * longest) / n)}%`);
}

// 2. Trang đã dựng: link nội bộ, chữ Việt, dung lượng
if (!fs.existsSync(DIST)) errs.push('Chưa có dist/: chạy npm run build trước');
else {
  const pages = walk(DIST).filter((f) => f.endsWith('.html'));
  for (const p of pages) {
    const html = fs.readFileSync(p, 'utf8');
    const rel = path.relative(DIST, p);
    if (!/<meta charset="utf-8">/.test(html)) errs.push(`${rel}: thiếu UTF-8`);
    if (/�|Ã¡|Ä‘|áº/.test(html)) errs.push(`${rel}: lỗi mã hoá tiếng Việt`);
    if (/\{\{|undefined|\[object Object\]/.test(html.replace(/<script[\s\S]*?<\/script>/g, ''))) errs.push(`${rel}: còn chỗ trống hoặc "undefined"`);
    for (const m of html.matchAll(/(?:href|src)="([^"]*)"/g)) {
      if (/^[a-z]+:/i.test(m[1]) || m[1].startsWith('#')) continue;
      const raw = m[1].split(/[#?]/)[0];
      if (!raw || raw.startsWith('//')) continue;
      if (raw.startsWith('/')) { errs.push(`${rel}: còn đường dẫn tuyệt đối ${raw}`); continue; }
      const t0 = path.join(DIST, path.dirname(rel), raw);
      const u = '/' + path.relative(DIST, t0).split(path.sep).join('/') + (raw.endsWith('/') ? '/' : '');
      if (u.startsWith('/pagefind/')) continue;
      const t = path.join(DIST, u.endsWith('/') ? u + 'index.html' : u);
      if (!fs.existsSync(t)) errs.push(`${rel}: link hỏng ${u}`);
    }
    const kb = Buffer.byteLength(html) / 1024;
    if (kb > 200) warns.push(`${rel}: HTML ${kb.toFixed(0)} KB (> 200 KB)`);
  }
  console.log(`Đã soát ${pages.length} trang.`);
}

// 3. Bản quyền: không có tệp tiêu chuẩn trong repo
const banned = walk(ROOT).filter((f) => !f.includes('node_modules') && !f.includes(`${path.sep}.git${path.sep}`) && !f.startsWith(DIST) && /\.(pdf|docx?)$/i.test(f));
for (const b of banned) errs.push(`Tệp không được đưa lên repo: ${path.relative(ROOT, b)}`);

warns.forEach((w) => console.log('CẢNH BÁO  ' + w));
errs.forEach((e) => console.log('LỖI      ' + e));
console.log(errs.length ? `Không đạt: ${errs.length} lỗi.` : 'Đạt: không có lỗi.');
process.exit(errs.length ? 1 : 0);
