import { StrictMode } from "react";
import { createRoot, hydrateRoot } from "react-dom/client";
import "katex/dist/katex.min.css";
import "./app/globals.css";
import { BookLibrary } from "./app/BookLibrary";
import { parseUrl, type PageRoute } from "./app/site";

const root = document.getElementById("root")!;
const data = document.getElementById("page-data")?.textContent;
const initial = data ? JSON.parse(data) as { initialPage: PageRoute; initialMarkdown: string } : undefined;
// Sem dados pré-renderizados (modo de desenvolvimento), a rota vem do endereço.
const props = initial ?? { initialPage: parseUrl(new URL(window.location.href)) };
const app = <StrictMode><BookLibrary {...props} /></StrictMode>;
if (initial) hydrateRoot(root, app);
else createRoot(root).render(app);
