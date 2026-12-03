import {
  ArrowRight, BookOpen, ChevronLeft, ChevronRight, Code2, ExternalLink, Home, Languages,
  PanelLeftClose, PanelLeftOpen, PanelRightClose, PanelRightOpen, Search, X,
} from "lucide-react";
import { useCallback, useEffect, useLayoutEffect, useMemo, useRef, useState } from "react";
import ReactMarkdown, { defaultUrlTransform } from "react-markdown";
import rehypeKatex from "rehype-katex";
import remarkGfm from "remark-gfm";
import remarkMath from "remark-math";
import { markdownHeadings } from "./markdown-headings";
import { captureReadingPosition, readingPositionAtAnchor, restoreReadingPosition, type ReadingPosition } from "./reading-position";
import { basePath, buildLocation, courses, parseUrl, translationOf, updatePageMetadata, type Language, type CourseKey, type CourseModule as Module, type PageRoute, type PageSection } from "./site";
import { quizFor, quizModules, type Quiz } from './quizzes';
import { QuizReader, QuizMarkdown, questionAnchor, questionLabel } from './QuizReader';

const AUTHOR_SITE = "https://giseldo.github.io/";
const SOURCE = "https://github.com/giseldo/books";

const copy = {
  pt: {
    home: "Início", eyebrow: "Livros para ler on-line", heroTitle: "Livros de Giseldo Neo e Alana Neo",
    heroText: "Leia no navegador, acompanhe os exemplos em Python e pratique com os exercícios de cada capítulo.",
    viewBooks: "Ver os livros", authorSite: "Página do autor", by: "de", library: "Biblioteca",
    read: "Ler o livro", code: "Código-fonte dos exemplos", chapters: "capítulos", illustrations: "figuras",
    questions: "exercícios", exercises: "Exercícios", text: "Texto", materials: "Material do capítulo",
    search: "Buscar capítulo", contents: "Sumário", outline: "Neste capítulo", previous: "Anterior", next: "Próximo",
    loading: "Carregando…", error: "Não foi possível abrir este capítulo.", noResults: "Nenhum capítulo encontrado",
    modulesMenu: "Capítulos", outlineMenu: "Neste capítulo", showModules: "Mostrar capítulos", hideModules: "Ocultar capítulos",
    showOutline: "Mostrar índice do capítulo", hideOutline: "Ocultar índice do capítulo", footnotes: "Notas",
    rights: "Todos os direitos reservados.", siteSource: "Código do site", otherLanguage: "EN", switchLanguage: "Read in English",
    notFound: "Página não encontrada", notFoundText: "Confira o endereço ou volte à biblioteca.",
  },
  en: {
    home: "Home", eyebrow: "Books to read online", heroTitle: "Books by Giseldo Neo and Alana Neo",
    heroText: "Read in your browser, follow the Python examples and practise with the exercises in each chapter.",
    viewBooks: "See the books", authorSite: "Author’s page", by: "by", library: "Library",
    read: "Read the book", code: "Example source code", chapters: "chapters", illustrations: "figures",
    questions: "exercises", exercises: "Exercises", text: "Text", materials: "Chapter material",
    search: "Find a chapter", contents: "Contents", outline: "On this page", previous: "Previous", next: "Next",
    loading: "Loading…", error: "This chapter could not be opened.", noResults: "No chapters found",
    modulesMenu: "Chapters", outlineMenu: "On this page", showModules: "Show chapters", hideModules: "Hide chapters",
    showOutline: "Show chapter outline", hideOutline: "Hide chapter outline", footnotes: "Footnotes",
    rights: "All rights reserved.", siteSource: "Site source", otherLanguage: "PT", switchLanguage: "Ler em português",
    notFound: "Page not found", notFoundText: "Check the address or return to the library.",
  },
} as const;

function parseLocation(fallbackLanguage: Language): PageRoute {
  return typeof window === "undefined"
    ? { language: fallbackLanguage, courseKey: null, moduleKey: null }
    : parseUrl(new URL(window.location.href));
}

function courseFor(courseKey: CourseKey, language: Language) {
  return courses.find((course) => course.course_key === courseKey && course.language === language);
}

export function BookLibrary({ initialLanguage = "pt", initialPage, initialMarkdown = "" }: {
  initialLanguage?: Language; initialPage?: PageRoute; initialMarkdown?: string;
}) {
  const initial = initialPage ?? parseLocation(initialLanguage);
  const [language, setLanguage] = useState<Language>(initial.language);
  const [courseKey, setCourseKey] = useState<CourseKey | null>(initial.courseKey);
  const [moduleKey, setModuleKey] = useState<string | null>(initial.moduleKey);
  const [section, setSection] = useState<PageSection | undefined>(initial.section);
  const [notFound, setNotFound] = useState(Boolean(initial.notFound));
  const [markdown, setMarkdown] = useState(initialMarkdown);
  const markdownCache = useRef(new Map<string, string>(initial.moduleKey ? [[`${initial.courseKey}:${initial.language}:${initial.moduleKey}:${initial.section ?? 'lecture'}`, initialMarkdown]] : []));
  const [loading, setLoading] = useState(Boolean(initial.moduleKey && !initialMarkdown));
  const [loadError, setLoadError] = useState(false);
  const [query, setQuery] = useState("");
  const [drawerOpen, setDrawerOpen] = useState(false);
  const [sidebarHidden, setSidebarHidden] = useState(false);
  const [tocHidden, setTocHidden] = useState(false);
  const [tocDrawerOpen, setTocDrawerOpen] = useState(false);
  const [anchorKey, setAnchorKey] = useState("");
  const pendingReadingPosition = useRef<ReadingPosition | null>(null);
  const pendingScroll = useRef<number | null>(null);
  const currentHistoryKey = useRef("");
  const currentHistoryUrl = useRef("");
  const historyPositions = useRef(new Map<string, { readingPosition: ReadingPosition | null; scrollY: number }>());
  const t = copy[language];

  const activeCourse = useMemo(
    () => (courseKey ? courseFor(courseKey, language) : undefined),
    [courseKey, language],
  );
  const activeModule = useMemo(
    () => activeCourse?.modules.find((module) => module.module_key === moduleKey),
    [activeCourse, moduleKey],
  );
  const activeQuiz = quizFor(courseKey, moduleKey, language);
  const quiz = useMemo(() => section === 'quiz' && markdown ? JSON.parse(markdown) as Quiz : null, [section, markdown]);
  const moduleSection = (key: string) => section && quizFor(courseKey, key, language) ? section : undefined;

  useEffect(() => {
    const previous = window.history.scrollRestoration;
    window.history.scrollRestoration = "manual";
    const readerKey = window.history.state?.readerKey ?? window.crypto.randomUUID();
    window.history.replaceState({ ...window.history.state, readerKey }, "");
    currentHistoryKey.current = readerKey;
    currentHistoryUrl.current = window.location.href;
    const onHashChange = () => {
      setAnchorKey(window.location.hash);
      if (currentHistoryUrl.current === window.location.href) return;
      const readerKey = window.crypto.randomUUID();
      window.history.replaceState({ readerKey }, "");
      currentHistoryKey.current = readerKey;
      currentHistoryUrl.current = window.location.href;
    };
    window.addEventListener("hashchange", onHashChange);
    return () => {
      window.history.scrollRestoration = previous;
      window.removeEventListener("hashchange", onHashChange);
    };
  }, []);

  useEffect(() => {
    updatePageMetadata({ language, courseKey, moduleKey, section, notFound });
  }, [language, courseKey, moduleKey, section, notFound]);

  useEffect(() => {
    if (!drawerOpen && !tocDrawerOpen) return;
    const closeOnEscape = (event: KeyboardEvent) => {
      if (event.key === "Escape") {
        setDrawerOpen(false);
        setTocDrawerOpen(false);
      }
    };
    window.addEventListener("keydown", closeOnEscape);
    return () => window.removeEventListener("keydown", closeOnEscape);
  }, [drawerOpen, tocDrawerOpen]);

  useEffect(() => {
    if (!drawerOpen && !tocDrawerOpen) return;
    const modulesScreen = window.matchMedia("(max-width: 900px)");
    const outlineScreen = window.matchMedia("(max-width: 1180px)");
    const previousOverflow = document.body.style.overflow;
    const previousPaddingRight = document.body.style.paddingRight;
    const update = () => {
      const overlayOpen = (drawerOpen && modulesScreen.matches) || (tocDrawerOpen && outlineScreen.matches);
      document.body.style.overflow = previousOverflow;
      document.body.style.paddingRight = previousPaddingRight;
      if (overlayOpen) {
        // Keep the reading column unchanged when a classic scrollbar disappears.
        // Mobile browsers with overlay scrollbars need no compensation.
        const viewportWidth = document.documentElement.getBoundingClientRect().width;
        const paddingRight = parseFloat(window.getComputedStyle(document.body).paddingRight) || 0;
        document.body.style.overflow = "hidden";
        const scrollbarWidth = document.documentElement.getBoundingClientRect().width - viewportWidth;
        if (scrollbarWidth > 0) document.body.style.paddingRight = `${paddingRight + scrollbarWidth}px`;
      }
    };
    update();
    modulesScreen.addEventListener("change", update);
    outlineScreen.addEventListener("change", update);
    return () => {
      document.body.style.overflow = previousOverflow;
      document.body.style.paddingRight = previousPaddingRight;
      modulesScreen.removeEventListener("change", update);
      outlineScreen.removeEventListener("change", update);
    };
  }, [drawerOpen, tocDrawerOpen]);

  const updateLocation = useCallback(
    (nextLanguage: Language, nextCourse: CourseKey | null, nextModule: string | null, push = true, nextSection?: PageSection) => {
      if (typeof window === "undefined") return;
      const url = buildLocation(nextLanguage, nextCourse, nextModule, nextSection);
      const readerKey = window.crypto.randomUUID();
      window.history[push ? "pushState" : "replaceState"]({ readerKey }, "", url);
      currentHistoryKey.current = readerKey;
      currentHistoryUrl.current = window.location.href;
    },
    [],
  );

  const preparePage = useCallback((next: PageRoute) => {
    const cached = markdownCache.current.get(`${next.courseKey}:${next.language}:${next.moduleKey}:${next.section ?? 'lecture'}`);
    setLoadError(false);
    if (!next.moduleKey) {
      setMarkdown("");
      setLoading(false);
    } else if (cached) {
      setMarkdown(cached);
      setLoading(false);
    } else {
      // The route (including language) changes before its content arrives.
      // Do not render the outgoing text with the destination's math or reader.
      // Its reading position has already been captured by navigate/popstate.
      setMarkdown("");
      setLoading(true);
    }
  }, []);

  const navigate = useCallback((next: PageRoute, push = true, hash = "") => {
    const translated = next.language !== language && next.courseKey === courseKey && next.moduleKey === moduleKey && next.section === section;
    const bookmark = captureReadingPosition();
    historyPositions.current.set(currentHistoryKey.current, { readingPosition: bookmark, scrollY: window.scrollY });
    if (push) window.history.replaceState({ ...window.history.state, readingPosition: bookmark, scrollY: window.scrollY }, "");
    pendingReadingPosition.current = translated ? bookmark : null;
    pendingScroll.current = translated ? null : 0;
    if (!translated) {
      if (next.courseKey !== courseKey || next.moduleKey !== moduleKey || next.section !== section) setMarkdown("");
      setDrawerOpen(false);
      setTocDrawerOpen(false);
    }
    setLanguage(next.language);
    setCourseKey(next.courseKey);
    setModuleKey(next.moduleKey);
    setSection(next.section);
    setNotFound(Boolean(next.notFound));
    preparePage(next);
    updateLocation(next.language, next.courseKey, next.moduleKey, push, next.section);
    if (hash) window.history.replaceState(window.history.state, "", `${buildLocation(next.language, next.courseKey, next.moduleKey, next.section)}${hash}`);
    currentHistoryUrl.current = window.location.href;
    if (!translated) window.scrollTo({ top: 0, behavior: "instant" });
  }, [language, courseKey, moduleKey, section, updateLocation, preparePage]);

  useEffect(() => {
    const onPopState = () => {
      const next = parseLocation(initialLanguage);
      // Capture the outgoing entry before replacing its DOM, including entries
      // left using the browser's Back/Forward controls rather than a site link.
      historyPositions.current.set(currentHistoryKey.current, { readingPosition: captureReadingPosition(), scrollY: window.scrollY });
      const readerKey = window.history.state?.readerKey ?? window.crypto.randomUUID();
      const saved = historyPositions.current.get(readerKey) ?? window.history.state;
      currentHistoryKey.current = readerKey;
      currentHistoryUrl.current = window.location.href;
      window.history.replaceState({ ...window.history.state, readerKey }, "");
      pendingReadingPosition.current = saved?.readingPosition ?? null;
      pendingScroll.current = pendingReadingPosition.current || window.location.hash ? null : saved?.scrollY ?? 0;
      if (next.courseKey !== courseKey || next.moduleKey !== moduleKey || next.section !== section) setMarkdown("");
      setLanguage(next.language);
      setCourseKey(next.courseKey);
      setModuleKey(next.moduleKey);
      setSection(next.section);
      setNotFound(Boolean(next.notFound));
      preparePage(next);
    };
    window.addEventListener("popstate", onPopState);
    return () => window.removeEventListener("popstate", onPopState);
  }, [initialLanguage, language, courseKey, moduleKey, section, preparePage]);

  useLayoutEffect(() => {
    if (pendingScroll.current === null || pendingReadingPosition.current || loading || activeModule && !markdown) return;
    window.scrollTo({ top: pendingScroll.current, behavior: "instant" });
    pendingScroll.current = null;
  }, [language, courseKey, moduleKey, markdown, loading, activeModule]);

  useEffect(() => {
    if (!activeModule) return;
    const cacheKey = `${courseKey}:${language}:${moduleKey}:${section ?? 'lecture'}`;
    const cached = markdownCache.current.get(cacheKey);
    if (cached) return;
    const controller = new AbortController();
    const file = section === 'quiz' && activeQuiz ? `quizzes/${activeQuiz.file}?v=${activeQuiz.hash}` : `content/${activeModule.content_file}?v=${activeModule.content_hash}`;
    fetch(`${basePath}${file}`, { signal: controller.signal })
      .then((response) => {
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        return response.text();
      })
      .then((value) => {
        if (!controller.signal.aborted) {
          markdownCache.current.set(cacheKey, value);
          setMarkdown(value);
        }
      })
      .catch((error) => {
        if (!controller.signal.aborted && error.name !== "AbortError") setLoadError(true);
      })
      .finally(() => {
        if (!controller.signal.aborted) setLoading(false);
      });
    return () => controller.abort();
  }, [activeModule, activeQuiz, courseKey, language, moduleKey, section]);

  useLayoutEffect(() => {
    const prose = document.querySelector(".lecture-prose");
    if (loading || loadError || !markdown || !prose) return;
    let anchor: HTMLElement | null = null;
    if (!pendingReadingPosition.current && window.location.hash) {
      try { anchor = document.getElementById(decodeURIComponent(window.location.hash.slice(1))); } catch { /* Malformed old anchor. */ }
    }
    const position = pendingReadingPosition.current ?? (anchor ? readingPositionAtAnchor(anchor) : null);
    if (!position) return;
    pendingReadingPosition.current = position;
    let stopped = false;
    let frame: number | undefined;
    const restore = () => {
      if (!stopped && pendingReadingPosition.current === position) restoreReadingPosition(position);
    };
    const observer = new ResizeObserver(restore);
    const stop = () => {
      if (stopped) return;
      stopped = true;
      if (pendingReadingPosition.current === position) pendingReadingPosition.current = null;
      observer.disconnect();
      window.clearTimeout(timeout);
      if (frame !== undefined) window.cancelAnimationFrame(frame);
      for (const event of ["wheel", "touchstart", "pointerdown", "keydown"]) window.removeEventListener(event, stop);
    };
    restore();
    observer.observe(prose);
    // Load pictures above the reading position before the final adjustment.
    // Stop correcting as soon as the reader interacts with the page.
    const pictures = Array.from(prose.querySelectorAll("img"))
      .filter((picture) => picture.getBoundingClientRect().top < window.innerHeight);
    for (const picture of pictures) picture.loading = "eager";
    for (const event of ["wheel", "touchstart", "pointerdown", "keydown"]) window.addEventListener(event, stop, { passive: true });
    const timeout = window.setTimeout(stop, 5000);
    void Promise.allSettled([...pictures.map((picture) => picture.decode()), document.fonts.ready]).then(() => {
      if (stopped) return;
      frame = window.requestAnimationFrame(() => {
        restore();
        stop();
      });
    });
    return stop;
  }, [markdown, loading, loadError, anchorKey]);

  useEffect(() => {
    if (loading || !markdown || pendingReadingPosition.current || !window.location.hash) return;
    try { document.getElementById(decodeURIComponent(window.location.hash.slice(1)))?.scrollIntoView(); } catch { /* Malformed old anchor. */ }
  }, [loading, markdown]);

  const visibleModules = useMemo(() => {
    if (!activeCourse) return [];
    const needle = query.trim().toLocaleLowerCase(language);
    if (!needle) return activeCourse.modules;
    return activeCourse.modules.filter(
      (module) =>
        module.title.toLocaleLowerCase(language).includes(needle) ||
        module.module_key.includes(needle),
    );
  }, [activeCourse, language, query]);

  const moduleIndex = activeCourse && activeModule ? activeCourse.modules.indexOf(activeModule) : -1;
  const previousModule = moduleIndex > 0 ? activeCourse?.modules[moduleIndex - 1] : undefined;
  const nextModule =
    activeCourse && moduleIndex >= 0 && moduleIndex < activeCourse.modules.length - 1
      ? activeCourse.modules[moduleIndex + 1]
      : undefined;
  const displayMarkdown = section ? '' : markdown.replace(/^#\s+.+?\r?\n+/, "");
  const headingIndex = useMemo(
    () => quiz ? quiz.questions.map((q, index) => ({ line: index + 1, depth: 2, label: questionLabel(q, language === 'pt'), id: questionAnchor(q) })) : markdownHeadings(displayMarkdown),
    [displayMarkdown, quiz, language],
  );
  const semanticHeadings = useMemo(() => {
    let previous = 1;
    const result = new Map<number, number>();
    for (const heading of headingIndex) {
      const depth = Math.min(heading.depth, previous + 1);
      result.set(heading.line, depth);
      previous = depth;
    }
    return result;
  }, [headingIndex]);
  const headingIds = useMemo(() => new Map(headingIndex.map((heading) => [heading.line, heading.id])), [headingIndex]);
  const headings = headingIndex.filter((heading) => heading.depth === 2);

  useEffect(() => {
    const followLink = (event: MouseEvent) => {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const anchor = (event.target as Element).closest("a[href]") as HTMLAnchorElement | null;
    if (!anchor || anchor.target || anchor.hasAttribute("download")) return;
    const url = new URL(anchor.href);
    if (url.origin !== window.location.origin) return;
    if (url.pathname === window.location.pathname && url.hash && !url.search) {
      const saved = { readingPosition: captureReadingPosition(), scrollY: window.scrollY };
      historyPositions.current.set(currentHistoryKey.current, saved);
      window.history.replaceState({ ...window.history.state, ...saved }, "");
      return;
    }
    const next = parseUrl(url);
    if (next.notFound) return;
    event.preventDefault();
    if (loading && anchor.classList.contains("language-toggle")) return;
    navigate(next, true, url.hash);
    };
    document.addEventListener("click", followLink);
    return () => document.removeEventListener("click", followLink);
  }, [navigate, loading]);

  const translation = translationOf({ language, courseKey, moduleKey, section });
  const chapterLabel = (module: Module) => module.number ? module.number.padStart(2, "0") : "·";

  return (
    <div className="site-shell" data-course={courseKey ?? "home"}>
      <header className="topbar">
        <a className="brand" href={buildLocation(language)} aria-label={t.home}>
          <span className="brand-mark">GN</span>
          <span>
            <strong>{language === "pt" ? "Giseldo Neo e Alana Neo" : "Giseldo Neo and Alana Neo"}</strong>
            <small>{language === "pt" ? "Livros" : "Books"}</small>
          </span>
        </a>
        <nav className="top-actions" aria-label="Site">
          {activeCourse && activeModule && (
            <>
              <button className="desktop-left-toggle" onClick={() => setSidebarHidden((hidden) => !hidden)}
                aria-label={sidebarHidden ? t.showModules : t.hideModules} title={sidebarHidden ? t.showModules : t.hideModules}
                aria-controls="course-menu" aria-expanded={!sidebarHidden}>
                {sidebarHidden ? <PanelLeftOpen size={19} /> : <PanelLeftClose size={19} />}
              </button>
              <button className="mobile-menu" onClick={() => { setDrawerOpen((open) => !open); setTocDrawerOpen(false); }}
                aria-label={drawerOpen ? t.hideModules : t.showModules} title={drawerOpen ? t.hideModules : t.showModules}
                aria-controls="course-menu" aria-expanded={drawerOpen}>
                {drawerOpen ? <PanelLeftClose size={19} /> : <PanelLeftOpen size={19} />}
              </button>
              <button className="desktop-right-toggle" onClick={() => setTocHidden((hidden) => !hidden)}
                aria-label={tocHidden ? t.showOutline : t.hideOutline} title={tocHidden ? t.showOutline : t.hideOutline}
                aria-controls="lecture-outline" aria-expanded={!tocHidden}>
                {tocHidden ? <PanelRightOpen size={19} /> : <PanelRightClose size={19} />}
              </button>
              <button className="mobile-right-toggle" onClick={() => { setTocDrawerOpen((open) => !open); setDrawerOpen(false); }}
                aria-label={tocDrawerOpen ? t.hideOutline : t.showOutline} title={tocDrawerOpen ? t.hideOutline : t.showOutline}
                aria-controls="lecture-outline" aria-expanded={tocDrawerOpen}>
                {tocDrawerOpen ? <PanelRightClose size={19} /> : <PanelRightOpen size={19} />}
              </button>
            </>
          )}
          <a href={SOURCE} target="_blank" rel="noreferrer">
            <Code2 size={17} />
            <span className="desktop-label">GitHub</span>
          </a>
          {translation.courseKey === courseKey && <a className="language-toggle" href={buildLocation(translation.language, translation.courseKey, translation.moduleKey, translation.section)}
            hrefLang={translation.language} aria-label={t.switchLanguage} aria-disabled={loading}>
            <Languages size={17} />
            {t.otherLanguage}
          </a>}
        </nav>
      </header>

      {activeCourse && activeModule && <noscript>
        <style>{`.desktop-left-toggle,.desktop-right-toggle,.mobile-menu,.mobile-right-toggle,.module-search,.drawer-close,.js-only{display:none!important}`}</style>
        <nav className="static-navigation" aria-label={t.contents}>
          <details><summary>{t.modulesMenu}</summary>{activeCourse.modules.map(module => <a key={module.id} href={buildLocation(language, courseKey, module.module_key, moduleSection(module.module_key))}>{chapterLabel(module)} {module.title}</a>)}</details>
          <details><summary>{t.outlineMenu}</summary>{headings.map(heading => <a key={heading.id} href={`#${heading.id}`}>{heading.label}</a>)}</details>
        </nav>
      </noscript>}

      {notFound ? (
        <main className="course-overview reading-column"><h1 className="reading-title">404 · {t.notFound}</h1>
          <p>{t.notFoundText}</p>
          <p><a href={buildLocation("pt")}>Biblioteca em português</a> · <a href={buildLocation("en")}>English library</a></p>
        </main>
      ) : activeCourse && !activeModule ? (
        <main className="course-overview reading-column">
          <p className="eyebrow"><a href={buildLocation(language)}>{t.library}</a></p>
          <h1 className="reading-title">{activeCourse.title}</h1>
          <p className="book-subtitle">{activeCourse.subtitle} · {t.by} {activeCourse.authors.join(language === "pt" ? " e " : " and ")}</p>
          <img className="book-cover" src={`${basePath}${activeCourse.cover}`} alt={activeCourse.title} />
          <div className="lecture-prose"><p>{activeCourse.description}</p></div>
          <p><a className="primary-link" href={buildLocation(language, courseKey, activeCourse.modules[0].module_key)}>{t.read} <ArrowRight size={18} /></a></p>
          <h2>{t.contents}</h2>
          <ol className="course-contents">{activeCourse.modules.map(module => <li key={module.id}><a href={buildLocation(language, courseKey, module.module_key)}>{module.number ? `${module.number}. ` : ""}{module.title}</a>{quizFor(courseKey, module.module_key, language) && <> · <a className="course-quiz-link" href={buildLocation(language, courseKey, module.module_key, 'quiz')}>{t.exercises}</a></>}</li>)}</ol>
          <p>{activeCourse.code_url && <a href={activeCourse.code_url} target="_blank" rel="noreferrer">{t.code}</a>}{activeCourse.links.map(link => <span key={link.url}> · <a href={link.url} target="_blank" rel="noreferrer">{link.label}</a></span>)}</p>
        </main>
      ) : !activeCourse || !activeModule ? (
        <main className="home-view">
          <section className="hero">
            <div className="hero-copy">
              <p className="eyebrow">{t.eyebrow}</p>
              <h1>{t.heroTitle}</h1>
              <p className="hero-lead">{t.heroText}</p>
              <div className="hero-actions">
                <a className="primary-link" href="#books">{t.viewBooks}<ArrowRight size={18} /></a>
                <a href={AUTHOR_SITE} target="_blank" rel="noreferrer">{t.authorSite}<ExternalLink size={16} /></a>
              </div>
            </div>
          </section>
          <section id="books" className="catalog" aria-label={t.library}>
            <div className="course-grid">
              {courses.filter((course) => course.language === language).map((course) => {
                const figures = course.modules.reduce((sum, module) => sum + module.image_count, 0);
                const questions = quizModules.filter(q => q.courseKey === course.course_key && q.language === language).reduce((sum, q) => sum + q.count, 0);
                return (
                  <article className="course-card" key={course.course_key}>
                    <div className="course-card-top"><span className="book-authors">{course.authors.join(" · ")}</span><BookOpen size={22} /></div>
                    <img className="book-cover" src={`${basePath}${course.cover}`} alt="" />
                    <h2><a href={buildLocation(language, course.course_key)}>{course.title}</a></h2>
                    <p>{course.description}</p>
                    <ul className="course-volume">
                      <li><strong>{course.modules.filter(module => module.number).length}</strong> {t.chapters}</li>
                      {figures > 0 && <li><strong>{figures}</strong> {t.illustrations}</li>}
                      <li><strong>{questions}</strong> {t.questions}</li>
                    </ul>
                    <a className="course-open" href={buildLocation(language, course.course_key)}><span>{t.read}</span><ArrowRight size={18} /></a>
                  </article>
                );
              })}
            </div>
          </section>
        </main>
      ) : (
        <main className={`reader-layout ${sidebarHidden ? "left-menu-hidden" : ""} ${tocHidden ? "right-menu-hidden" : ""}`}>
          <aside id="course-menu" aria-label={t.modulesMenu} className={`course-sidebar ${drawerOpen ? "is-open" : ""}`}>
            <div className="sidebar-head">
              <a className="back-home" href={buildLocation(language)}><Home size={16} />{t.home}</a>
              <button className="drawer-close" onClick={() => setDrawerOpen(false)} aria-label={t.hideModules}><X size={20} /></button>
              <p className="sidebar-title"><a href={buildLocation(language, courseKey)}>{activeCourse.title}</a></p>
              {activeCourse.code_url && <div className="sidebar-course-links">
                <a href={activeCourse.code_url} target="_blank" rel="noreferrer">{t.code}<ExternalLink size={14} /></a>
              </div>}
            </div>
            <label className="module-search">
              <Search size={16} />
              <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder={t.search} />
            </label>
            <nav className="module-list" aria-label={t.contents}>
              {visibleModules.length ? visibleModules.map((module) => (
                <a key={module.id} className={module.id === activeModule.id ? "active" : ""}
                  aria-current={module.id === activeModule.id ? "page" : undefined}
                  href={buildLocation(language, activeCourse.course_key, module.module_key, moduleSection(module.module_key))}>
                  <span>{chapterLabel(module)}</span>
                  <strong>{module.title}</strong>
                </a>
              )) : <p className="empty-search">{t.noResults}</p>}
            </nav>
          </aside>
          {(drawerOpen || tocDrawerOpen) && (
            <button className={`drawer-scrim ${tocDrawerOpen ? "toc-scrim" : "module-scrim"}`}
              onClick={() => { setDrawerOpen(false); setTocDrawerOpen(false); }}
              aria-label={tocDrawerOpen ? t.hideOutline : t.hideModules} />
          )}

          <article className="reading-column">
            <div className="reading-meta">
              <span>{activeCourse.title}</span>
              <span>{moduleIndex + 1} / {activeCourse.modules.length}</span>
            </div>
            <h1 className="reading-title">{activeModule.title}</h1>
            <div className="reading-rule"><span style={{ width: `${((moduleIndex + 1) / activeCourse.modules.length) * 100}%` }} /></div>

            {activeQuiz && <nav className="material-tabs" aria-label={t.materials}>
              <a href={buildLocation(language, courseKey, moduleKey)} aria-current={!section ? 'page' : undefined}>{t.text}</a>
              <a href={buildLocation(language, courseKey, moduleKey, 'quiz')} aria-current={section ? 'page' : undefined}>{t.exercises} <span>{activeQuiz.count}</span></a>
            </nav>}

            {loading && !markdown && <div className="lecture-state">{t.loading}</div>}
            {loadError && <div className="lecture-state error">{t.error}</div>}
            {quiz && activeQuiz && !loadError && <QuizReader key={`${courseKey}:${moduleKey}`} quiz={quiz} revision={activeQuiz.revision} />}
            {markdown && !loadError && !section && (
              <div className="lecture-prose" aria-busy={loading}>
                <ReactMarkdown
                  remarkPlugins={[remarkGfm, remarkMath]}
                  rehypePlugins={[rehypeKatex]}
                  remarkRehypeOptions={{ footnoteLabel: t.footnotes }}
                  urlTransform={(url) => url.startsWith("book:") ? url : defaultUrlTransform(url)}
                  components={{
                    h2: ({ children, node, ...props }) => {
                      const line = node?.position?.start.line;
                      if (!line) return <h2 {...props}>{children}</h2>;
                      const Tag = `h${semanticHeadings.get(line) ?? 2}` as "h2" | "h3" | "h4";
                      return <Tag className="markdown-h2" id={headingIds.get(line)}>{children}</Tag>;
                    },
                    h3: ({ children, node }) => {
                      const Tag = `h${node?.position ? semanticHeadings.get(node.position.start.line) ?? 3 : 3}` as "h2" | "h3" | "h4";
                      return <Tag className="markdown-h3" id={node?.position ? headingIds.get(node.position.start.line) : undefined}>{children}</Tag>;
                    },
                    h4: ({ children, node }) => {
                      const Tag = `h${node?.position ? semanticHeadings.get(node.position.start.line) ?? 4 : 4}` as "h2" | "h3" | "h4";
                      return <Tag className="markdown-h4" id={node?.position ? headingIds.get(node.position.start.line) : undefined}>{children}</Tag>;
                    },
                    // "node" não é um atributo HTML; o restante preserva o id das notas de rodapé.
                    // eslint-disable-next-line @typescript-eslint/no-unused-vars
                    a: ({ href, children, node, ...props }) => {
                      const internal = href?.match(/^book:([a-z0-9-]+)(#.*)?$/);
                      if (internal) {
                        return <a {...props} href={`${buildLocation(language, courseKey, internal[1])}${internal[2] ?? ""}`}>{children}</a>;
                      }
                      if (href?.startsWith("assets/")) {
                        return <a {...props} href={`${basePath}${href}`}>{children}</a>;
                      }
                      const external = Boolean(href && /^https?:/.test(href));
                      return <a {...props} href={href} target={external ? "_blank" : undefined} rel={external ? "noreferrer" : undefined}>{children}</a>;
                    },
                    img: ({ src, alt }) => {
                      const value = String(src ?? "");
                      const resolved = /^https?:|^data:/.test(value) ? value : `${basePath}${value.replace(/^\.\//, "")}`;
                      return <img src={resolved} alt={alt || activeModule.title} loading="lazy" />;
                    },
                    table: ({ children }) => <div className="table-scroll"><table>{children}</table></div>,
                  }}
                >
                  {displayMarkdown}
                </ReactMarkdown>
              </div>
            )}

            <nav className="module-pagination" aria-label={t.contents}>
              {previousModule ? (
                <a href={buildLocation(language, activeCourse.course_key, previousModule.module_key, moduleSection(previousModule.module_key))}>
                  <ChevronLeft size={18} />
                  <span><small>{t.previous}</small>{previousModule.title}</span>
                </a>
              ) : <span />}
              {nextModule && (
                <a href={buildLocation(language, activeCourse.course_key, nextModule.module_key, moduleSection(nextModule.module_key))}>
                  <span><small>{t.next}</small>{nextModule.title}</span>
                  <ChevronRight size={18} />
                </a>
              )}
            </nav>
          </article>

          <aside id="lecture-outline" aria-label={t.outlineMenu} className={`toc-rail ${tocDrawerOpen ? "is-open" : ""}`}>
            <button className="drawer-close" onClick={() => setTocDrawerOpen(false)} aria-label={t.hideOutline}><X size={20} /></button>
            <p>{t.outline}</p>
            <nav>
              {headings.map((heading) => (
                <a key={heading.id} href={`#${heading.id}`} onClick={() => setTocDrawerOpen(false)}>
                  {section ? heading.label : <QuizMarkdown inline>{heading.label}</QuizMarkdown>}
                </a>
              ))}
            </nav>
          </aside>
        </main>
      )}

      <footer className="site-footer">
        <span>© 2026 Giseldo Neo, Alana Neo. {t.rights}</span>
        <nav aria-label="GitHub">
          <a href={SOURCE} target="_blank" rel="noreferrer">{t.siteSource}<ExternalLink size={13} /></a>
        </nav>
      </footer>
    </div>
  );
}
