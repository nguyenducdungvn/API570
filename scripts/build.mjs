// Trình dựng trang tĩnh cho website đào tạo API (không dùng framework).
// Nội dung: content/  ·  Giao diện: scripts/templates.mjs + src/assets  ·  Kết quả: dist/
import fs from 'node:fs';
import path from 'node:path';
import { marked } from 'marked';
import * as T from './templates.mjs';

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const C = (...p) => path.join(ROOT, 'content', ...p);
const DIST = path.join(ROOT, 'dist');
const readJSON = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));

marked.setOptions({ gfm: true });

// ---------- tiện ích ----------
// Đổi đường dẫn gốc "/x" thành tương đối "../x" để trang chạy được cả ở tên miền riêng
// lẫn đường dẫn con (vd. nguyenducdungvn.github.io/API570/).
function relativize(rel, html) {
  const depth = rel.split('/').length - 1;
  const pre = depth ? '../'.repeat(depth) : './';
  return html.replace(/__ROOT__/g, pre).replace(/(href|src|action)="\/(?!\/)/g, `$1="${pre}`);
}
function write(rel, html) {
  if (rel.endsWith('.html')) html = relativize(rel, html);
  const out = path.join(DIST, rel);
  fs.mkdirSync(path.dirname(out), { recursive: true });
  fs.writeFileSync(out, html);
}
function copyDir(src, dst) {
  if (!fs.existsSync(src)) return;
  fs.mkdirSync(dst, { recursive: true });
  for (const e of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, e.name), d = path.join(dst, e.name);
    e.isDirectory() ? copyDir(s, d) : fs.copyFileSync(s, d);
  }
}

// Frontmatter đơn giản: "khoá: giá trị", danh sách ngăn bằng " | ", cặp thuật ngữ "vi = en".
function parseLesson(file) {
  const raw = fs.readFileSync(file, 'utf8').replace(/\r\n/g, '\n');
  const m = raw.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  if (!m) throw new Error('Thiếu frontmatter: ' + file);
  const meta = {};
  for (const line of m[1].split('\n')) {
    const i = line.indexOf(':');
    if (i < 1) continue;
    meta[line.slice(0, i).trim()] = line.slice(i + 1).trim();
  }
  const list = (k) => (meta[k] ? meta[k].split(' | ').map((s) => s.trim()).filter(Boolean) : []);
  meta.objectives_vi = list('objectives_vi');
  meta.objectives_en = list('objectives_en');
  meta.refs = list('refs');
  meta.terms = list('terms').map((t) => { const [vi, en] = t.split(' = '); return { vi: vi.trim(), en: (en || '').trim() }; });
  const variants = {};
  const re = /^::: (dd|cm|en)\n([\s\S]*?)^:::\s*$/gm;
  let v;
  while ((v = re.exec(m[2]))) variants[v[1]] = marked.parse(v[2]);
  for (const k of ['dd', 'cm', 'en']) if (!variants[k]) throw new Error(`Bài ${meta.id} thiếu bản "${k}"`);
  return { meta, variants };
}

// ---------- dựng ----------
fs.rmSync(DIST, { recursive: true, force: true });
fs.mkdirSync(DIST, { recursive: true });
copyDir(path.join(ROOT, 'src', 'public'), DIST);
copyDir(path.join(ROOT, 'src', 'assets'), path.join(DIST, 'assets'));
fs.mkdirSync(path.join(DIST, 'vendor'), { recursive: true });
fs.copyFileSync(path.join(ROOT, 'node_modules/three/build/three.module.min.js'), path.join(DIST, 'vendor/three.module.min.js'));
fs.writeFileSync(path.join(DIST, 'vendor/OrbitControls.js'),
  fs.readFileSync(path.join(ROOT, 'node_modules/three/examples/jsm/controls/OrbitControls.js'), 'utf8').replace(/from 'three'/g, "from './three.module.min.js'"));

const site = readJSON(C('site.json'));
const glossary = new Map();
const certsBuilt = [];

for (const certInfo of site.certs.filter((c) => c.status === 'open')) {
  const cert = readJSON(C('certs', certInfo.id, 'cert.json'));
  const lessonsDir = C('certs', cert.id, 'lessons');
  const allQuestions = [];

  for (const ch of cert.chapters) {
    const dir = path.join(lessonsDir, ch.id);
    ch.lessons = fs.existsSync(dir)
      ? fs.readdirSync(dir).filter((f) => f.endsWith('.md')).sort().map((f) => {
          const L = parseLesson(path.join(dir, f));
          L.slug = f.replace(/^\d+-/, '').replace(/\.md$/, '');
          L.url = `/${cert.id}/${ch.id.toLowerCase()}/${L.slug}/`;
          for (const t of L.meta.terms) if (!glossary.has(t.vi)) glossary.set(t.vi, { ...t, where: L.meta.id, url: L.url });
          return L;
        })
      : [];
    const qf = C('certs', cert.id, 'questions', `${ch.id}.json`);
    ch.questions = fs.existsSync(qf) ? readJSON(qf) : [];
    allQuestions.push(...ch.questions.map((q) => ({ ...q, chapter: ch.id })));
  }

  // trang lộ trình chứng chỉ
  write(`${cert.id}/index.html`, T.certPage(site, cert));
  // trang chương + bài
  for (const ch of cert.chapters) {
    if (!ch.lessons.length) continue;
    write(`${cert.id}/${ch.id.toLowerCase()}/index.html`, T.chapterPage(site, cert, ch));
    ch.lessons.forEach((L, i) => {
      write(`${L.url.slice(1)}index.html`, T.lessonPage(site, cert, ch, L, ch.lessons[i - 1], ch.lessons[i + 1]));
    });
  }
  // luyện thi, công cụ
  write(`data/${cert.id}/questions.json`, JSON.stringify(allQuestions));
  write(`${cert.id}/luyen-thi/index.html`, T.practicePage(site, cert));
  if (cert.mock?.domains) write(`${cert.id}/diem-yeu/index.html`, T.weakPage(site, cert));
  write(`${cert.id}/cong-cu/index.html`, T.toolsPage(site, cert));
  certsBuilt.push({ cert, questionCount: allQuestions.length });
}

write('index.html', T.homePage(site, certsBuilt));
write('tra-cuu/index.html', T.glossaryPage(site, [...glossary.values()].sort((a, b) => a.vi.localeCompare(b.vi, 'vi'))));
write('ho-so/index.html', T.profilePage(site));
write('gioi-thieu/index.html', T.aboutPage(site));
write('404.html', T.notFoundPage(site));

const n = certsBuilt.reduce((s, c) => s + c.cert.chapters.reduce((a, ch) => a + ch.lessons.length, 0), 0);
const q = certsBuilt.reduce((s, c) => s + c.questionCount, 0);
console.log(`Đã dựng: ${n} bài học, ${q} câu hỏi, ${glossary.size} thuật ngữ → dist/`);
