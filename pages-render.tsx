import { renderToString } from "react-dom/server";
import { BookLibrary } from "./app/BookLibrary";
import { courses, type Language, type PageRoute } from "./app/site";
import { quizFor } from './app/quizzes';

export const routes: PageRoute[] = (["pt", "en"] as Language[]).flatMap(language => [
  { language, courseKey: null, moduleKey: null },
  ...courses.filter(course => course.language === language).flatMap(course => [
    { language, courseKey: course.course_key, moduleKey: null },
    ...course.modules.flatMap(module => [
      { language, courseKey: course.course_key, moduleKey: module.module_key },
      ...(quizFor(course.course_key, module.module_key, language) ? [{ language, courseKey: course.course_key, moduleKey: module.module_key, section: 'quiz' as const }] : []),
    ]),
  ]),
]);
export { courses };
export { buildLocation, parseUrl, pageMetadata, translationOf, htmlLang, siteName, siteOrigin, basePath } from "./app/site";
export { quizModules } from './app/quizzes';
export { markdownHeadings } from './app/markdown-headings';
export function renderPage(initialPage: PageRoute, initialMarkdown: string) {
  return renderToString(<BookLibrary initialPage={initialPage} initialMarkdown={initialMarkdown} />);
}
