import content from "./generated/content.json";
import config from "../SITE_CONFIG.json";
import { quizFor } from "./quizzes";

export type Language = "pt" | "en";
export type CourseKey = string;
export type CourseModule = typeof content.courses[number]["modules"][number];
export type Course = Omit<typeof content.courses[number], "language" | "links"> & {
  language: Language;
  links: { label: string; url: string }[];
};
export type PageSection = "quiz";
export type PageRoute = { language: Language; courseKey: CourseKey | null; moduleKey: string | null; section?: PageSection; notFound?: boolean };

export const courses = content.courses as Course[];
export const siteOrigin = config.origin;
export const basePath = config.basePath;
export const siteName = { pt: "Livros de Giseldo Neo e Alana Neo", en: "Books by Giseldo Neo and Alana Neo" } as const;
export const htmlLang = { pt: "pt-BR", en: "en" } as const;

export function buildLocation(language: Language, course: string | null = null, module: string | null = null, section?: PageSection) {
  const prefix = `${basePath}${language === "en" ? "en/" : ""}`;
  return `${prefix}${course ? `${course}/${module ? `${module}/${section ? `${section}/` : ""}` : ""}` : ""}`;
}

export function parseUrl(url: URL): PageRoute {
  const inside = url.pathname.startsWith(basePath);
  const parts = url.pathname.slice(inside ? basePath.length : 1).split("/").filter(Boolean);
  const language: Language = parts[0] === "en" ? "en" : "pt";
  if (language === "en") parts.shift();
  if (parts.at(-1) === "index.html") parts.pop();
  const missing: PageRoute = { language, courseKey: null, moduleKey: null, notFound: true };
  if (!inside) return missing;
  const [courseKey, moduleKey, section] = parts;
  if (!courseKey) return { language, courseKey: null, moduleKey: null };
  const course = courses.find(c => c.language === language && c.course_key === courseKey);
  if (!course || parts.length > 3 || moduleKey && !course.modules.some(m => m.module_key === moduleKey)
    || section && !(section === "quiz" && quizFor(courseKey, moduleKey, language))) return missing;
  return { language, courseKey, moduleKey: moduleKey ?? null, ...(section ? { section: "quiz" as const } : {}) };
}

export function pageMetadata(route: PageRoute) {
  const course = courses.find(c => c.language === route.language && c.course_key === route.courseKey);
  const chapter = course?.modules.find(m => m.module_key === route.moduleKey);
  const pt = route.language === "pt";
  const quiz = route.section === "quiz";
  const title = route.notFound ? (pt ? "Página não encontrada" : "Page not found")
    : chapter ? `${chapter.title}${quiz ? (pt ? " — exercícios" : " — exercises") : ""} · ${course!.title}`
    : course ? `${course.title} · ${course.subtitle}`
    : siteName[route.language];
  const description = chapter
    ? quiz
      ? (pt ? `Exercícios do capítulo “${chapter.title}” do livro ${course!.title}.` : `Exercises for the chapter “${chapter.title}” of ${course!.title}.`)
      : (pt ? `${chapter.title}: capítulo do livro ${course!.title}, de ${course!.authors.join(" e ")}.` : `${chapter.title}: a chapter of ${course!.title} by ${course!.authors.join(" and ")}.`)
    : course ? course.description
    : pt ? "Livros de Giseldo Neo e Alana Neo para ler on-line, com exercícios." : "Books by Giseldo Neo and Alana Neo to read online, with exercises.";
  const path = buildLocation(route.language, route.courseKey, route.moduleKey, route.section);
  const cover = course?.cover ?? courses[0].cover;
  return { title, description, path, canonical: `${siteOrigin}${path}`, language: route.language,
    pt: `${siteOrigin}${buildLocation("pt", route.courseKey, route.moduleKey, route.section)}`,
    en: `${siteOrigin}${buildLocation("en", route.courseKey, route.moduleKey, route.section)}`,
    image: `${siteOrigin}${basePath}${cover}`, notFound: Boolean(route.notFound) };
}

/** Só há tradução quando a mesma página existe no outro idioma. */
export function translationOf(route: PageRoute): PageRoute {
  const language: Language = route.language === "pt" ? "en" : "pt";
  if (route.courseKey && !courses.some(course => course.language === language && course.course_key === route.courseKey)) {
    return { language, courseKey: null, moduleKey: null };
  }
  const translated = { ...route, language };
  const url = new URL(buildLocation(language, route.courseKey, route.moduleKey, route.section), siteOrigin);
  return parseUrl(url).notFound ? { language, courseKey: route.courseKey, moduleKey: null } : translated;
}

export function updatePageMetadata(route: PageRoute) {
  const meta = pageMetadata(route);
  document.documentElement.lang = htmlLang[route.language];
  document.title = meta.title;
  const set = (selector: string, attribute: string, value: string) => document.querySelector(selector)?.setAttribute(attribute, value);
  set('meta[name="description"]', "content", meta.description);
  set('link[rel="canonical"]', "href", meta.canonical);
  for (const field of ["title", "description", "image"] as const) set(`meta[property="og:${field}"]`, "content", meta[field]);
  set('meta[property="og:url"]', "content", meta.canonical);
}
