# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A static site for reading Giseldo Neo and Alana Neo's books online, in Portuguese and English, with exercises. It is built with Vite and React, prerendered, and served from GitHub Pages at `https://giseldo.github.io/books/`. It currently holds "Construindo Chatbots / Building Chatbots", "Construindo Agentes de IA / Building AI Agents" and "Modelos de Linguagem com Python / Language Models with Python". UI text, README, script messages and code comments are in Portuguese.

It was forked from Vlad Kulikov's open-courses site (git remote `upstream`), so in the code a **course is a book** and a **module is a chapter** (`course_key`, `module_key`).

## Commands

Node 22.13+.

```bash
npm ci
npm run dev        # http://localhost:5173/books/
npm run build      # client build + SSR build + prerender + site validation
npm run preview    # serve dist-pages/
npm run lint
npm run typecheck
```

There is no unit test suite. `scripts/validate-site.mjs` is the check: it verifies internal links, anchors and assets, one `<h1>` per page, KaTeX errors, leftover LaTeX or HTML in chapters, quiz integrity, and traces of the original site (its author's name, GA ID, Leanpub and Stepik, matched anywhere in the rendered HTML). After a full build, rerun it alone with `node scripts/validate-site.mjs`.

CI (`.github/workflows/pages.yml`) runs lint, typecheck and build, and deploys on pushes to `main`.

Importing the books requires Python 3.11+, pandoc 3, `lualatex` plus `pdftoppm` for the TikZ drawings, and Chrome plus Quarto for the Mermaid diagrams:

```bash
npm run import:book                         # all books, from the sibling folders
npm run import:book -- agentes              # one book (chatbots, agentes or modelos)
npm run import:book -- agentes "C:/folder"  # with its folder
```

CI has none of these tools, so imported output must be committed.

## Architecture

**Content pipeline.** `scripts/import-book.py` reads each book's LaTeX sources and never writes to them (`chatbots.tex` and `en/*.tex`; `agentes.tex` and `en/agentes-en.tex`, which `\input` chapters from `txt/` and `en/txt/`; the Agentes loader flattens them and drops `\part`). It pulls out the exercise sections, turns TikZ pictures into PNGs, converts to a pandoc JSON AST, rewrites that AST (numbering, cross-references, figures, boxes), and emits GFM. For the book being imported it deletes and recreates `public/{content,quizzes,assets}/<book>/` and replaces that book's entries in `app/generated/{content,quizzes}.json`, keeping the other books. **Never hand-edit these outputs**: change the importer or the book source, then re-import. Books are configured in `BOOKS` (loader, bibliography, cover, titles); adding one means a new entry and loader. Modelos is Quarto Markdown (`format: "markdown"`): `load_modelos` joins `sections/*.qmd` in `_quarto.yml` order, strips hand-typed heading numbers, and `render_mermaid` draws each Mermaid block to PNG with headless Chrome and the `mermaid.min.js` bundled in Quarto (env `CHROME_PATH`, `MERMAID_JS`); labels like `[A (b)]` are auto-quoted. Callouts become blockquotes; it has no exercises. Listing captions (`\caption` inside `listing`) are rescued with a `lstcap` marker because pandoc drops them. Store and download links go in each course's `links`, set in `Edition.export`.

**Catalog and routing.** The two generated JSON files are bundled into the app and drive everything. Chapter Markdown and quiz JSON are fetched at runtime, with the content hash as a cache buster. `app/site.ts` owns routing (there is no router library): `pt` lives at the base path, `en` under `en/`, followed by `<book>/<chapter>/[quiz/]`. `app/BookLibrary.tsx` renders every view and intercepts same-origin link clicks, keeping the reading position across language switches (`app/reading-position.ts`, which depends on the `.lecture-prose` DOM structure and shared section numbers). Origin and base path come from `SITE_CONFIG.json`. The root `index.html`, used by dev mode, hardcodes its own canonical and Open Graph URLs.

**Build.** `vite.pages.config.ts` builds the client into `dist-pages/`, and `vite.prerender.config.ts` builds `pages-render.tsx` into `build-static/`. `scripts/prerender.mjs` then writes an HTML file for every route, plus the 404, sitemap and robots.txt. Each page embeds `#page-data`, which `pages-main.tsx` uses to hydrate. The first client render must therefore match the server render; this is why quiz progress is read through `useSyncExternalStore` with an empty server snapshot. The prerendered head is assembled in `prerender.mjs`, and client-side navigation updates it through `updatePageMetadata`, so metadata changes may affect both.

## Contracts that span files

- `slugify` in `import-book.py` must match the one in `app/markdown-headings.js`, or cross-reference anchors break.
- `markdownHeadings` assigns heading IDs by source line number, after `BookLibrary` strips the leading H1.
- The importer writes internal cross-references as `book:<chapter>#anchor` and asset paths relative to the base path. `BookLibrary` resolves both.
- Chapter keys must match between the pt and en editions (`ROLES`, `chapter-NN`). The language switch and `hreflang` depend on it.
- In the LaTeX, each `\section{Exercícios}` or `\section{Exercises}` becomes a quiz. A comment line such as `% B` after the options is the answer key. A question with options but no key is `unscored`, and one without options is `open`. The validator requires exactly four options on non-open questions.
- Agentes has no answer key on purpose: its end-of-book answer chapter does not match the questions (e.g. 3.3, 7.4, 10.5; 13 chapters listed for 12). `answer_sheet` stays `False` until the authors fix it.
- Saved quiz answers are keyed by a `revision` hash of the questions, so changing a chapter's questions resets readers' progress for it.

## Project constraints

- Never invent missing answer keys; they need the authors' review.
- The site does not host PDF or EPUB files, only external links.
- Book content is all rights reserved, while the code stays Apache-2.0 as a derivative work. Keep the attribution in `NOTICE`, `LICENSE.md` and `LICENSE-CODE`, and update `THIRD_PARTY_NOTICES.md` when runtime dependencies change.
