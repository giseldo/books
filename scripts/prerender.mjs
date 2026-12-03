import fs from "node:fs";
import path from "node:path";
import { routes, buildLocation, pageMetadata, translationOf, renderPage, quizModules, courses, htmlLang, siteName, siteOrigin, basePath } from "../build-static/pages-render.js";

const output = "dist-pages";
const shell = fs.readFileSync(`${output}/index.html`, "utf8");
const assets = shell.match(/<(?:script|link)\b[^>]*(?:src|href)="[^"]*\/assets\/index-[^>]+>(?:<\/script>)?/g)?.join("\n") ?? "";
if (!assets.includes(".js") || !assets.includes(".css")) throw new Error("Missing compiled reader assets");
const escape = value => String(value).replaceAll("&", "&amp;").replaceAll('"', "&quot;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");
const json = value => JSON.stringify(value).replaceAll("<", "\\u003c").replaceAll("\u2028", "\\u2028").replaceAll("\u2029", "\\u2029");
const fileFor = urlPath => path.join(output, urlPath.slice(basePath.length), "index.html");
const manifest = [];

function writePage(route) {
  const course = courses.find(c => c.language === route.language && c.course_key === route.courseKey);
  const chapter = course?.modules.find(m => m.module_key === route.moduleKey);
  const quiz = route.section && quizModules.find(q => q.courseKey === route.courseKey && q.moduleKey === route.moduleKey && q.language === route.language);
  const markdown = quiz ? fs.readFileSync(path.join("public/quizzes", quiz.file), "utf8")
    : chapter ? fs.readFileSync(path.join("public/content", chapter.content_file), "utf8") : "";
  const meta = pageMetadata(route);
  const translation = translationOf(route);
  const translated = pageMetadata(translation);
  // Só declara hreflang quando a outra edição tem a página equivalente.
  const equivalent = translation.courseKey === route.courseKey && translation.moduleKey === route.moduleKey && translation.section === route.section;
  const head = [
    '<meta charset="UTF-8">', '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
    `<link rel="icon" href="${basePath}favicon.svg" type="image/svg+xml">`,
    `<title>${escape(meta.title)}</title>`, `<meta name="description" content="${escape(meta.description)}">`,
    '<meta name="author" content="Giseldo Neo, Alana Neo">',
    '<noscript><style>.desktop-left-toggle,.desktop-right-toggle,.mobile-menu,.mobile-right-toggle,.module-search,.drawer-close,.js-only{display:none!important}</style></noscript>',
    ...(route.notFound ? ['<meta name="robots" content="noindex">'] : [
      `<link rel="canonical" href="${meta.canonical}">`,
      ...(equivalent ? [route, translation].map(entry => {
        const target = entry === route ? meta : translated;
        return `<link rel="alternate" hreflang="${htmlLang[target.language]}" href="${target.canonical}">`;
      }) : []),
    ]),
    ...["title", "description", "image"].map(key => `<meta property="og:${key}" content="${escape(meta[key])}">`),
    `<meta property="og:site_name" content="${escape(siteName[route.language])}">`,
    '<meta property="og:type" content="website">', `<meta property="og:url" content="${meta.canonical}">`,
    assets,
  ];
  const html = `<!doctype html>\n<html lang="${htmlLang[route.language]}"><head>\n${head.join("\n")}\n</head><body><div id="root">${renderPage(route, markdown)}</div><script id="page-data" type="application/json">${json({ initialPage: route, initialMarkdown: markdown })}</script></body></html>\n`;
  const file = route.notFound ? `${output}/404.html` : fileFor(meta.path);
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, html);
  if (!route.notFound) manifest.push({ ...route, path: meta.path, title: meta.title });
}

for (const route of routes) writePage(route);
writePage({ language: "pt", courseKey: null, moduleKey: null, notFound: true });
fs.writeFileSync(`${output}/sitemap.xml`, `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${manifest.map(page => `<url><loc>${siteOrigin}${page.path}</loc></url>`).join("\n")}\n</urlset>\n`);
fs.writeFileSync(`${output}/robots.txt`, `User-agent: *\nAllow: /\n\nSitemap: ${siteOrigin}${buildLocation("pt")}sitemap.xml\n`);
fs.writeFileSync(`${output}/.nojekyll`, "");
fs.writeFileSync(`${output}/route-manifest.json`, JSON.stringify(manifest, null, 2));
console.log(`Generated ${manifest.length} pages, 404, sitemap and robots.txt.`);
