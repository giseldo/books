// Confere o site gerado: links, âncoras, imagens e sobras da conversão.
import fs from "node:fs";
import path from "node:path";
import { basePath, courses, quizModules } from "../build-static/pages-render.js";

const output = "dist-pages";
const problems = [];
const manifest = JSON.parse(fs.readFileSync(`${output}/route-manifest.json`, "utf8"));
const pages = new Map([...manifest.map(page => page.path), `${basePath}404.html`].map(urlPath => {
  const relative = urlPath.slice(basePath.length);
  const file = path.join(output, relative, urlPath.endsWith("/") ? "index.html" : "");
  // O JSON embutido repete o texto do capítulo; só o HTML visível interessa aqui.
  const html = fs.readFileSync(file, "utf8").replace(/<script id="page-data"[\s\S]*?<\/script>/, "");
  return [urlPath, { html, ids: new Set([...html.matchAll(/\sid="([^"]*)"/g)].map(match => match[1])) }];
}));

let links = 0;
for (const [urlPath, { html }] of pages) {
  for (const [, raw] of html.matchAll(/\s(?:href|src)="([^"]*)"/g)) {
    if (/^(https?:|mailto:|data:)/.test(raw)) continue;
    const url = new URL(raw.replaceAll("&amp;", "&"), `https://site.test${urlPath}`);
    links++;
    const page = pages.get(url.pathname);
    if (!page) {
      if (!url.pathname.startsWith(basePath) || !fs.existsSync(path.join(output, decodeURIComponent(url.pathname.slice(basePath.length))))) {
        problems.push(`${urlPath}: destino inexistente ${raw}`);
      }
    } else if (url.hash && !page.ids.has(decodeURIComponent(url.hash.slice(1)))) {
      problems.push(`${urlPath}: âncora inexistente ${raw}`);
    }
  }
  if (html.includes("katex-error")) problems.push(`${urlPath}: fórmula inválida`);
  if ((html.match(/<h1[\s>]/g) ?? []).length !== 1) problems.push(`${urlPath}: a página deve ter um único h1`);
  if (/Kulikov|vladkulikov|G-MTQTZTSE97|leanpub|stepik/i.test(html)) problems.push(`${urlPath}: referência ao site original`);
  if (/EXERCISESMARKER|FRAGMENTSPLIT/.test(html)) problems.push(`${urlPath}: marcador interno do importador`);
}

for (const course of courses) {
  for (const module of course.modules) {
    const markdown = fs.readFileSync(path.join("public/content", module.content_file), "utf8");
    const prose = markdown.replace(/^([ >]*)(`{3,})[\s\S]*?^[ >]*\2[ \t]*$/gm, "")
      .replace(/`[^`\n]*`/g, "").replace(/\$\$[\s\S]*?\$\$/g, "")
      .replace(/(?<!\\)\$(?:\\.|[^$\\\n])+(?<!\\)\$/g, "");
    const raw = prose.match(/\\(?:ref|cite[pt]?|begin|end|textbf|textit|label|item|chapter|section)\b|<\/?(?:div|span|figure|figcaption|img|table|a|p)\b/);
    if (raw) problems.push(`${module.content_file}: sobra de LaTeX ou HTML (${raw[0]})`);
  }
}
for (const quiz of quizModules) {
  const data = JSON.parse(fs.readFileSync(path.join("public/quizzes", quiz.file), "utf8"));
  if (data.questions.length !== quiz.count) problems.push(`${quiz.file}: contagem de questões divergente`);
  for (const question of data.questions) {
    if (!question.prompt.trim()) problems.push(`${quiz.file}: questão ${question.id} sem enunciado`);
    if (question.type !== "open" && ![4, 5].includes(question.options?.length)) problems.push(`${quiz.file}: questão ${question.id} deve ter quatro ou cinco alternativas`);
    if (question.type === "single" && !question.options.some(option => option.value === question.correct)) problems.push(`${quiz.file}: questão ${question.id} com gabarito inválido`);
  }
}

if (problems.length) {
  console.error(`${problems.length} problema(s):\n${problems.slice(0, 60).join("\n")}`);
  process.exit(1);
}
console.log(`OK: ${pages.size} páginas e ${links} links e recursos internos conferidos.`);
