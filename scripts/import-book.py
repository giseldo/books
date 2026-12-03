#!/usr/bin/env python3
"""Importa os livros (LaTeX, pt e en) para o leitor do site.

Uso:  npm run import:book -- [livro] [pasta]

  livro  chatbots, agentes, modelos, discreta, regressao, fundamentos, flutter, java, javascript, pln ou arvore; sem ele, importa todos
  pasta  pasta do livro; por padrão, a pasta de origem configurada em BOOKS

A pasta do livro é apenas lida. Requer pandoc; o desenho em TikZ também requer
lualatex e pdftoppm, e os diagramas Mermaid requerem o Chrome e o Quarto (que traz
o mermaid.js; CHROME_PATH e MERMAID_JS indicam outros locais). Saídas (recriadas a cada execução, só para o livro importado):
  app/generated/content.json e quizzes.json (os outros livros são preservados)
  public/content/<livro>/  public/quizzes/<livro>/  public/assets/<livro>/
"""

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

SITE = Path(__file__).resolve().parents[1]
# Nomes de endereço iguais nas duas edições, para o botão de idioma.
ROLES = {
    "prefácio": "preface", "preface": "preface", "informações": "information", "information": "information",
    "publication-information": "information", "resumo": "overview", "overview": "overview", "abstract": "overview",
    "agradecimentos": "acknowledgments", "acknowledgments": "acknowledgments",
    "acknowledgements": "acknowledgments", "cap:gabarito": "answer-key",
    "references-web": "references",
    "answer-key": "answer-key", "authors": "authors",
    "comandos-uteis": "comandos-uteis", "respostas-sugeridas": "respostas-sugeridas", "glossario": "glossario",
    "proximos-passos": "proximos-passos",
    "informações-adicionais": "additional-information",
    "sobre-os-autores": "authors", "about-the-authors": "authors", "references": "references",
}
warnings: list[str] = []


def run(command, data=None, cwd=None):
    result = subprocess.run(command, input=data, capture_output=True, cwd=cwd)
    if result.returncode:
        raise RuntimeError(f"{command[0]} falhou:\n{result.stderr.decode(errors='replace')[-3000:]}")
    # O pandoc no Windows escreve CRLF.
    return "\n".join(result.stdout.decode("utf-8").splitlines()) + "\n"


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- LaTeX source

EN_CHAPTERS = ("front-matter", "preface", "introduction", "eliza-aiml", "nlp", "llm", "conclusion")
BOOK_HEADER = "\\documentclass{book}\n\\begin{document}\n"


def load_chatbots(root, language):
    if language == "pt":
        text = (root / "chatbots.tex").read_text(encoding="utf-8")
        # A figura referenciada está comentada na edição em português.
        return text.replace(r" (Figura~\ref{fig:jhonalan})", ""), {}
    parts = [(root / "en" / f"{name}.tex").read_text(encoding="utf-8") for name in EN_CHAPTERS]
    return BOOK_HEADER + "\n".join(parts) + "\n\\end{document}\n", {}


def mark_listing_captions(source):
    r"""O pandoc descarta \caption dentro de listing; troca-a por um ambiente que ele preserva."""
    def fix(match):
        block = match.group(0)
        start = block.find("\\caption{")
        if start < 0:
            return block
        begin = start + len("\\caption{")
        index, depth = begin, 1
        while depth:
            depth += (block[index] == "{") - (block[index] == "}")
            index += 1
        return f"{block[:start]}\\begin{{lstcap}}{block[begin:index - 1]}\\end{{lstcap}}{block[index:]}"
    return re.sub(r"\\begin\{listing\}.*?\\end\{listing\}", fix, source, flags=re.S)


def load_agentes(root, language):
    """Junta os capítulos em um só texto. O gabarito vem do capítulo final de respostas."""
    main = root / ("agentes.tex" if language == "pt" else "en/agentes-en.tex")
    text = re.sub(r"(?m)^[ \t]*%.*$", "", main.read_text(encoding="utf-8"))

    def include(match):
        name = match.group(1)
        return "" if name.endswith("00-preambulo") else (root / f"{name}.tex").read_text(encoding="utf-8")

    text = re.sub(r"\\input\{([^}]*)\}", include, text)
    # O leitor não usa partes; sem elas, \chapter continua sendo o nível 1.
    text = re.sub(r"(?m)^\\part\{[^}]*\}[ \t]*$", "", text)
    section = re.search(
        r"(?s)\\chapter\*\{(?:Respostas dos exercícios|Answers to the exercises)\}.*?(?=\\clearpage|\\bibliography\{|\\end\{document\})", text)
    if not section:
        raise RuntimeError(f"[{language}] capítulo de respostas não encontrado")
    answers = {}
    for chapter, rest in re.findall(r"\\textbf\{(?:Capítulo|Chapter) (\d+)\.\}(.*)", section.group(0)):
        pairs = re.findall(r"(\d+)\.(\d+)\s+([A-E])", rest)
        if [int(number) for _, number, _ in pairs] != list(range(1, len(pairs) + 1)):
            raise RuntimeError(f"[{language}] respostas fora de ordem no capítulo {chapter}")
        answers[chapter] = [letter for _, _, letter in pairs]
    text = text.replace(section.group(0), "")
    return BOOK_HEADER + mark_listing_captions(text) + "\n", answers


def load_discreta(root, language):
    """Lê a edição e associa as respostas do quadro aos capítulos identificados por rótulo."""
    path = root / ("main.tex" if language == "pt" else "en/main.tex")
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"\\begin\{tikzpicture\}\[remember picture,overlay\].*?\\end\{tikzpicture\}", "", text, count=1, flags=re.S)
    # Reproduz só os valores usados nos exercícios, sem os dados dos documentos.
    examples = {
        "faturas": (
            "Energia: total de R$ 146,20, com R$ 19,23 de iluminação pública. Água: total de R$ 41,21, com R$ 3,81 de PIS e COFINS.",
            "Electricity: R$ 146.20 total, including R$ 19.23 for public lighting. Water: R$ 41.21 total, including R$ 3.81 in PIS and COFINS taxes.",
        ),
        "boleto": (
            "Parcela: R$ 543,83. Vencimento: 4 de outubro de 2015. Multa após o vencimento: R$ 10,88. Juros diários de mora: R$ 2,36.",
            "Installment: R$ 543.83. Due October 4, 2015. Late fee: R$ 10.88. Daily late interest: R$ 2.36.",
        ),
    }
    for name, summaries in examples.items():
        summary = summaries[0 if language == "pt" else 1].replace("R$", "BRL")
        text = re.sub(rf"\\includegraphics\[[^\]]*\]\{{fig/{name}\.png\}}", lambda _: summary, text)
    if language == "pt":
        text = text.replace(r"\chapter*{Abstract}", r"\chapter*{Abstract}\label{abstract-en}")
    chapters = re.findall(r"(?m)^\\chapter\{[^}]+\}\\label\{([^}]+)\}", text)
    rows = re.findall(r"(?m)^(?:Capítulo|Chapter)~\\ref\{([^}]+)\}((?:\s*&\s*\([A-E]\)){5})\s*\\\\", text)
    answers = {label: re.findall(r"\(([A-E])\)", row) for label, row in rows}
    if not chapters or len(rows) != len(chapters) or set(chapters) != answers.keys():
        raise RuntimeError(f"[{language}] gabarito de matemática discreta não corresponde aos capítulos")
    title = "Referências" if language == "pt" else "References"
    text = re.sub(r"\\begin\{thebibliography\}\{[^}]*\}",
                  lambda _: rf"\chapter*{{{title}}}\label{{references-web}}\begin{{itemize}}", text)
    text = re.sub(r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}", lambda m: rf"\item \texttt{{{m[1]}}}", text)
    text = text.replace(r"\end{thebibliography}", r"\end{itemize}")
    text = re.sub(r"\\cite\{([^}]+)\}", lambda m: rf"\href{{book:references}}{{[{m[1]}]}}", text)
    text = text.replace(r"R\$", r"R\textdollar{}")
    return text, {str(index): answers[label] for index, label in enumerate(chapters, 1)}


def load_regressao(root, language):
    path = root / ("reg.tex" if language == "pt" else "en/linear-regression-with-python.tex")
    text = path.read_text(encoding="utf-8")
    rows = re.findall(r"(?m)^(?:Capítulo|Chapter) (\d+):([^\n]+)", text)
    answers = {}
    for chapter, row in rows:
        pairs = re.findall(r"(\d+)\s*([A-E])\s*;", row)
        if [int(number) for number, _ in pairs] != list(range(1, len(pairs) + 1)):
            raise RuntimeError(f"[{language}] respostas fora de ordem no capítulo {chapter}")
        answers[str(int(chapter))] = [letter for _, letter in pairs]
    if not answers:
        raise RuntimeError(f"[{language}] gabarito de regressão linear não encontrado")
    if language == "en":
        def localized_figure(match):
            prefix, target = match.groups()
            path = root / "en" / target
            if path.is_file() or path.with_suffix(".png").is_file():
                target = f"en/{target}"
            return f"{prefix}{target}}}"

        text = re.sub(r"(\\includegraphics(?:\[[^\]]*\])?\{)(figuras/[^}]+)\}", localized_figure, text)
    # Preserva o ambiente table nativo para o Pandoc ler a legenda e o rótulo.
    text = re.sub(r"\\renewenvironment\{table\}\s*\{[^\n]*\}\s*\{\\end@float\}", "", text)
    text = re.sub(r"(\\chapter\*\{(?:Gabarito dos exercícios|Exercise Answer Key)\})",
                  r"\1\\label{cap:gabarito}", text)
    return text, answers


def load_quarto(root, language, directory="sections", prepare=None, root_relative_images=False):
    """Junta os capítulos Quarto, na ordem do _quarto.yml, em um só Markdown. Não há gabarito."""
    base = root if language == "pt" else root / "en"
    order = re.findall(rf"(?m)^[ \t]*-[ \t]+({directory}/[^\n]+?\.qmd)[ \t]*$", (base / "_quarto.yml").read_text(encoding="utf-8"))
    if not order:
        raise RuntimeError(f"[{language}] nenhum capítulo em {base / '_quarto.yml'}")
    chapters = []
    for name in order:
        text = (base / name).read_text(encoding="utf-8")
        if prepare:
            text = prepare(name, text)
        if not root_relative_images:
            # As imagens são relativas ao capítulo; passam a ser relativas à pasta do livro.
            prefix = Path(name).parent.as_posix()
            if language == "en":
                prefix = f"en/{prefix}"
            text = re.sub(r"(?m)(!\[[^\]]*\]\()(?!https?:|/)(?:\./)?", rf"\1{prefix}/", text)
        # Quarto: a legenda da figura está em fig-cap; os blocos de código trazem {linguagem}.
        text = re.sub(r'!\[[^\]]*\]\(([^)]*)\)\{[^}]*?fig-cap="([^"]*)"[^}]*\}', r"![\2](\1)", text)
        text = re.sub(r"(?m)^(```+)\{(\w+)\}[ \t]*$", r"\1\2", text)
        text = re.sub(r"(?m)^%%\|.*\n", "", text)
        # O leitor numera as seções; os números escritos à mão nos títulos ("## 2. Fórmula") duplicariam.
        text = re.sub(r"(?m)^(#{2,4}) \d+(?:\.\d+)*\.?\s+", r"\1 ", text)
        # O pandoc só reconhece lista numerada depois de uma linha em branco.
        text = re.sub(r"(?m)^(?!\s*(?:\d+[.)]|[-*+])\s)(\S[^\n]*)\n(1\.\s)", r"\1\n\n\2", text)
        # "$ \cdot V$" (espaço depois do $) não é matemática para o pandoc.
        text = re.sub(r"(?<![$\w])\$ +(\\[^$\n]*?)\$", r"$\1$", text)
        chapters.append(text.strip())
    return "\n\n".join(chapters) + "\n", {}


def load_fundamentos(root, language):
    text, _ = load_quarto(root, language)
    base = root if language == "pt" else root / "en"
    overview = (base / "index.qmd").read_text(encoding="utf-8").split("---", 2)[-1]
    overview = re.sub(r"(?m)^\[[^\n]*\]\([^\n]*\.pdf\)[ \t]*$", "", overview)
    heading = "Apresentação" if language == "pt" else "Overview"
    text = re.sub(r"(?m)^# O que é um problema de aprendizado\?$",
                  "## O que é um problema de aprendizado?", text)
    text = re.sub(r"(?ms)^\$\$(?:[ \t]+\{#(eq-[\w-]+)\})?[ \t]*\n(.*?)^\$\$(?:[ \t]+\{#(eq-[\w-]+)\})?[ \t]*$",
                  lambda m: f"$$\n{m[2]}\\label{{{m[1] or m[3]}}}\n$$" if m[1] or m[3] else m[0], text)
    text = re.sub(r"(?<![\w@])@(eq-[\w-]+)", lambda m: f"[{m[1]}](#{m[1]})", text)
    return f"# {heading} {{#overview .unnumbered}}\n\n{overview.strip()}\n\n{text}", {}


def load_flutter(root, language):
    text, _ = load_quarto(root, language, "capitulos")
    overview = (root / "index.qmd").read_text(encoding="utf-8").split("---", 2)[-1]
    destinations = {
        "proximos-passos": ("Próximos passos", "proximos-passos"),
        "a-comandos": ("Comandos úteis", "comandos-uteis"),
        "b-respostas": ("Respostas sugeridas", "respostas-sugeridas"),
        "c-glossario": ("Glossário", "glossario"),
    }
    for title, key in destinations.values():
        text = re.sub(rf"(?m)^# {re.escape(title)}[ \t]*$", f"# {title} {{#{key} .unnumbered}}", text)

    def book_link(match):
        name = match[1]
        number = re.match(r"(\d+)-", name)
        key = f"chapter-{int(number[1]):02d}" if number else destinations[name][1]
        return f"](book:{key})"

    text = f"# Boas-vindas {{#overview .unnumbered}}\n\n{overview.strip()}\n\n{text}"
    return re.sub(r"\]\((?:capitulos/)?([\w-]+)\.qmd\)", book_link, text), {}


def quarto_chapter_heading(name, source):
    if not source.startswith("---\n"):
        return source
    _, front, body = source.split("---", 2)
    title = re.search(r"(?m)^title:[ \t]*(\S[^\n]*)", front)[1].strip().removeprefix('"').removesuffix('"')
    subtitle = re.search(r'(?m)^subtitle: "([^"]+)"', front)
    appendix = {
        "respostas": "answer-key", "answers": "answer-key",
        "xx-sobre": "authors", "about-the-authors": "authors",
        "12-glossario": "glossario", "13-sobre": "authors",
    }.get(Path(name).stem)
    marker = f" {{#{appendix} .unnumbered}}" if appendix else ""
    introduction = f"*{subtitle[1]}*\n\n" if subtitle else ""
    return f"# {title}{marker}\n\n{introduction}{body.strip()}\n"


def load_java(root, language):
    base = root if language == "pt" else root / "en"
    text, _ = load_quarto(root, language, "chapters", quarto_chapter_heading)
    if language == "pt":
        def fallback_figure(match):
            target = match[1]
            if not any((root / f"{target}{suffix}").is_file() for suffix in ("", ".png", ".jpg", ".svg")):
                if (root / "en" / f"{target}.svg").is_file():
                    return f"](en/{target})"
            return match[0]

        text = re.sub(r"\]\(chapters/\.\./(assets/illustrations/[^)]+)\)", fallback_figure, text)
    overview = (base / "index.qmd").read_text(encoding="utf-8").split("---", 2)[-1]
    overview = re.sub(r"(?m)^\[[^\n]*\]\([^\n]*\.(?:pdf|epub)\)[ \t]*$", "", overview)
    if language == "en":
        overview = overview.replace("](assets/illustrations/", "](en/assets/illustrations/")
    heading = "Apresentação" if language == "pt" else "Overview"
    text = f"# {heading} {{#overview .unnumbered}}\n\n{overview.strip()}\n\n{text}"

    asset_path = f"assets/introducao-a-programacao-em-java/{language}"
    assets = SITE / "public" / asset_path
    assets.mkdir(parents=True, exist_ok=True)
    examples = base / "examples" / "src"
    sources = sorted(examples.rglob("*.java"))
    with ZipFile(assets / "exemplos-java.zip", "w") as archive:
        for source in sources:
            relative = source.relative_to(examples).as_posix()
            archive.writestr(ZipInfo(relative), source.read_bytes(), compress_type=ZIP_DEFLATED)

    def example_link(match):
        relative = match[1]
        if not relative:
            return f"]({asset_path}/exemplos-java.zip)"
        source = examples / relative
        target = assets / "exemplos" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        return f"]({asset_path}/exemplos/{relative})"

    text = re.sub(r"\]\((?:\.\./)?examples/src/([\w./-]*\.java)?\)", example_link, text)
    stats = "ESTATISTICAS_LIVRO.md" if language == "pt" else "BOOK_STATISTICS.md"
    shutil.copyfile(base / stats, assets / stats)
    return text.replace(f"]({stats})", f"]({asset_path}/{stats})"), {}


def load_javascript(root, language):
    text, _ = load_quarto(root, language, "src", quarto_chapter_heading, root_relative_images=True)
    text = re.sub(r"(?m)^<!-- !\[[^\n]*\]\(fig/autores/[^\n]* -->[ \t]*$", "", text)
    overview = (root / "index.qmd").read_text(encoding="utf-8")
    overview = re.sub(r"(?m)^# .*?\{\.unnumbered\}[ \t]*$", "# Bem-vindo {#overview .unnumbered}", overview, count=1)
    overview = re.sub(r"(?m)^- [^\n]*\]\([^\n]*\.(?:pdf|epub)\)[ \t]*$", "", overview)
    return f"{overview.strip()}\n\n{text}", {}


def load_pln(root, language):
    text = (root / "vetorizacao.tex").read_text(encoding="utf-8")
    answers = {}
    for chapter, row in re.findall(r"(?m)^Cap (\d+):([^\n]+)", text):
        pairs = re.findall(r"(\d+)\s+([A-E])\b", row)
        if not pairs or [int(number) for number, _ in pairs] != list(range(1, len(pairs) + 1)):
            raise RuntimeError(f"[{language}] respostas fora de ordem no capítulo {chapter}")
        answers[chapter] = [letter for _, letter in pairs]
    if not answers:
        raise RuntimeError(f"[{language}] gabarito de vetorização não encontrado")
    text = text.replace(r"\chapter*{Gabarito das questões}", r"\chapter*{Gabarito das questões}\label{cap:gabarito}")
    # O original alterna o singular e o plural para as mesmas listas de múltipla escolha.
    return text.replace(r"\section*{Exercício}", r"\section*{Exercícios}"), answers


def load_arvore(root, language):
    asset_path = "assets/arvore-de-decisao"
    assets = SITE / "public" / asset_path
    assets.mkdir(parents=True, exist_ok=True)

    def chapter(name, source):
        text = quarto_chapter_heading(name, source)
        text = re.sub(r"(?m)^<!-- !\[[^\n]*\]\(fig/autores/[^\n]* -->[ \t]*$", "", text)
        stem = Path(name).stem
        frozen = root / "_freeze" / "section" / stem / "figure-html"
        plots = iter(sorted(frozen.glob("cell-*-output-*.png")))

        def add_plot(match):
            if not re.search(r"(?m)^(?:plt\.show|disp\.plot)\(", match[0]):
                return match[0]
            plot = next(plots, None)
            if plot is None:
                return match[0]
            return f"{match[0]}\n\n![Saída gráfica do exemplo]({plot.relative_to(root).as_posix()})"

        return re.sub(r"(?ms)^```\{python\}[ \t]*\n.*?^```[ \t]*$", add_plot, text)

    text, _ = load_quarto(root, language, "section", chapter, root_relative_images=True)
    overview = (root / "index.qmd").read_text(encoding="utf-8-sig")
    overview = re.sub(r"(?m)^# Árvore de decisão com Python[ \t]*$", "", overview)

    def download(match):
        source = root / "docs" / match[2]
        if not source.is_file():
            return ""
        filename = f"arvore-de-decisao{source.suffix}"
        shutil.copyfile(source, assets / filename)
        return f"{match[1]}]({asset_path}/{filename})"

    overview = re.sub(r"(?m)^(- [^\n]*\[[^\n]*?)\]\(([^)\n]+\.(?:epub|pdf))\)[ \t]*$", download, overview)
    return f"# Apresentação {{#overview .unnumbered}}\n\n{overview.strip()}\n\n{text}", {}


BOOKS = {
    "chatbots": {
        "key": "construindo-chatbots", "folder": "Construindo Chatbots", "load": load_chatbots,
        "code_url": "https://github.com/giseldo/chatbotLivroCodigoFonte",
        "bib": {"pt": "chatbots.bib", "en": "chatbots.bib"},
        "cover": {"pt": "capa.png", "en": "capa.png"},
        "editions": {
            "pt": {
                "title": "Construindo Chatbots",
                "subtitle": "De AIML e PLN aos modernos modelos de linguagem",
                "description": "Como nascem, evoluem e funcionam os chatbots: de ELIZA e AIML ao processamento de linguagem natural e aos grandes modelos de linguagem, com exemplos em Python.",
            },
            "en": {
                "title": "Building Chatbots",
                "subtitle": "From AIML and NLP to Modern Large Language Models",
                "description": "How chatbots are born, evolve and work: from ELIZA and AIML to natural language processing and large language models, with Python examples.",
            },
        },
    },
    "agentes": {
        "key": "construindo-agentes", "folder": "Construindo Agentes", "load": load_agentes,
        "code_url": "",
        # O capítulo de respostas do livro não confere com as perguntas (ex.: 3.3, 7.4, 10.5 e 13 capítulos
        # para 12). Mude para True depois que o autor corrigir a lista ou use comentários `% B`.
        "answer_sheet": False,
        "bib": {"pt": "referencias.bib", "en": "en/referencias-en.bib"},
        "cover": {"pt": "capa.png", "en": "en/fig/capas/capa-en.png"},
        "editions": {
            "pt": {
                "title": "Construindo Agentes de IA",
                "subtitle": "Do laço de controle ao protocolo de contexto de modelo",
                "description": "Como construir do zero, em Python, a máquina completa de um agente de IA: o laço de controle, as ferramentas, o harness, o contexto, as skills, o MCP e a orquestração, além de segurança, avaliação e custo.",
            },
            "en": {
                "title": "Building AI Agents",
                "subtitle": "From the control loop to the Model Context Protocol",
                "description": "How to build the complete machinery of an AI agent from scratch in Python: the control loop, tools, harness, context, skills, MCP and orchestration, plus security, evaluation and cost.",
            },
        },
    },
    "modelos": {
        "key": "modelos-de-linguagem", "folder": "Modelos de linguagem", "load": load_quarto, "format": "markdown",
        "code_url": "",
        "cover": {"pt": "capa.png", "en": "en/capa.png"},
        "editions": {
            "pt": {
                "title": "Modelos de Linguagem com Python",
                "subtitle": "Uma abordagem objetiva",
                "description": "Do token ao Transformer: tokenização, embeddings, atenção, o modelo GPT, treinamento, inferência, ajuste fino e avaliação, com exemplos em Python.",
            },
            "en": {
                "title": "Language Models with Python",
                "subtitle": "An Objective Approach",
                "description": "From the token to the Transformer: tokenization, embeddings, attention, the GPT model, training, inference, fine-tuning and evaluation, with Python examples.",
            },
        },
    },
    "discreta": {
        "key": "matematica-discreta", "folder": "Noçoes de matemática discreta", "load": load_discreta,
        "authors": ["Aldo Agustinho Alves", "Giseldo da Silva Neo"],
        "code_url": "",
        "answer_sheet": True,
        "quiz_preamble": True,
        "cover": {"pt": "fig/capa.jpg", "en": "en/capa.jpg"},
        "editions": {
            "pt": {
                "title": "Noções de Matemática Discreta",
                "subtitle": "Aplicada à Matemática Financeira",
                "description": "Razão, proporção, porcentagem, progressões, logaritmos e suas aplicações em juros, descontos e financiamentos.",
            },
            "en": {
                "title": "An Introduction to Discrete Mathematics",
                "subtitle": "With Applications to Financial Mathematics",
                "description": "Ratios, proportions, percentages, sequences and logarithms, with applications to interest, discounts and loans.",
            },
        },
    },
    "regressao": {
        "key": "regressao-linear-com-python", "folder": "Regressao Linear com Python", "load": load_regressao,
        "code_url": "",
        "answer_sheet": True,
        "bib": {"pt": "reg.bib", "en": "en/reg.bib"},
        "cover": {"pt": "capa.png", "en": "en/capa.png"},
        "editions": {
            "pt": {
                "title": "Regressão Linear com Python",
                "subtitle": "Uma introdução ao aprendizado de máquina",
                "description": "Fundamentos, implementação e diagnóstico de modelos de regressão linear, com exemplos em Python e scikit-learn.",
            },
            "en": {
                "title": "Linear Regression with Python",
                "subtitle": "An Introduction to Machine Learning",
                "description": "Fundamentals, implementation and diagnosis of linear regression models, with examples in Python and scikit-learn.",
            },
        },
    },
    "fundamentos": {
        "key": "fundamentos-de-matematica", "folder": "Fundamentos de Matemática para Aprendizagem de Máquina",
        "load": load_fundamentos, "format": "markdown",
        "authors": ["Giseldo Neo", "Enno Nagel"],
        "code_url": "",
        "cover": {"pt": "capa.png", "en": "en/capa.png"},
        "editions": {
            "pt": {
                "title": "Fundamentos de Matemática para Aprendizagem de Máquina",
                "subtitle": "Fundamentos Matemáticos para LLMs",
                "description": "Conceitos de aprendizagem, generalização, hipóteses e transformações lineares, redes neurais e redes recorrentes.",
            },
            "en": {
                "title": "Mathematical Foundations for Machine Learning",
                "subtitle": "Mathematical Foundations for LLMs",
                "description": "Learning, generalization, linear hypotheses and transformations, neural networks, and recurrent networks.",
            },
        },
    },
    "flutter": {
        "key": "flutter-basico", "folder": "Flutter Básico", "load": load_flutter, "format": "markdown",
        "authors": ["Guia prático"],
        "code_url": "",
        "cover": {"pt": "capa.png"},
        "editions": {
            "pt": {
                "title": "Flutter Básico",
                "subtitle": "Do primeiro widget ao primeiro aplicativo",
                "description": "Aprenda Dart e Flutter, construa interfaces e desenvolva um aplicativo de tarefas com armazenamento local.",
            },
        },
    },
    "java": {
        "key": "introducao-a-programacao-em-java", "folder": "livro-java", "load": load_java, "format": "markdown",
        "code_url": "https://github.com/giseldo/livro-java",
        "cover": {"pt": "capa.png", "en": "capa.png"},
        "editions": {
            "pt": {
                "title": "Introdução à Programação em Java",
                "subtitle": "Aprendendo com chatbots",
                "description": "Aprenda Java 21, orientação a objetos e processamento de linguagem natural enquanto desenvolve o chatbot TutorJavaBot.",
            },
            "en": {
                "title": "Introduction to Programming in Java",
                "subtitle": "Learning with Chatbots",
                "description": "Learn Java 21, object-oriented programming, and natural language processing while building the TutorJavaBot chatbot.",
            },
        },
    },
    "javascript": {
        "key": "introducao-a-javascript", "folder": "livro-javascript", "load": load_javascript, "format": "markdown",
        "authors": ["Alana Neo", "Giseldo Neo"],
        "code_url": "https://github.com/giseldo/livro-javascript",
        "cover": {"pt": "capa.png"},
        "editions": {
            "pt": {
                "title": "Introdução a JavaScript",
                "subtitle": "Uma abordagem autorregulada",
                "description": "Aprenda JavaScript no navegador e no Node.js, pratique com exercícios e construa uma aplicação de tarefas.",
            },
        },
    },
    "pln": {
        "key": "processamento-de-linguagem-natural", "folder": "Processamento de Liguagem Natural", "load": load_pln,
        "code_url": "https://github.com/giseldo/Livro-Giseldo---Processamento-de-Liguagem-Natural",
        "answer_sheet": True,
        "bib": {"pt": "ref.bib"},
        "cover": {"pt": "fig/capas/capa.png"},
        "editions": {
            "pt": {
                "title": "Processamento de Linguagem Natural",
                "subtitle": "Vetorização de Texto com Python",
                "description": "Pré-processamento, Bag of Words, TF-IDF e embeddings, com exemplos de classificação e análise de texto em Python.",
            },
        },
    },
    "arvore": {
        "key": "arvore-de-decisao", "folder": "livro-arvore-de-decisao", "load": load_arvore, "format": "markdown",
        "code_url": "https://github.com/giseldo/livro-arvore-de-decisao",
        "cover": {"pt": "capa.png"},
        "editions": {
            "pt": {
                "title": "Árvore de Decisão",
                "subtitle": "Teoria e Prática com Python",
                "description": "Aprenda a treinar, avaliar, podar e interpretar árvores de decisão para classificação e regressão com Python.",
            },
        },
    },
}
WORDS = {
    "pt": {"references": "Referências", "figure": "Figura", "listing": "Lista", "table": "Tabela", "diagram": "Diagrama"},
    "en": {"references": "References", "figure": "Figure", "listing": "Listing", "table": "Table", "diagram": "Diagram"},
}


def uncommented(line):
    return re.sub(r"(?<!\\)%.*$", "", line)


def parse_exercises(block):
    """Lê o enumerate de um bloco de exercícios. O gabarito é o comentário `% B`."""
    questions, current, depth, closed, tail = [], None, 0, False, []
    for line in block.split("\n"):
        if closed:
            tail.append(line)
            continue
        answer = re.match(r"^\s*%\s*([A-Ea-e])\s*\)?\s*$", line)
        if answer and current is not None:
            current["answer"] = answer.group(1).upper()
            continue
        code = uncommented(line)
        code = re.sub(r"\\noindent\s*\\rule\{[^}]*\}\{[^}]*\}|\\(?:par|vspace\{[^}]*\})(?![A-Za-z])", "", code)
        # Uma linha pode abrir a lista e já trazer itens.
        for token in re.split(r"(\\begin\{enumerate\}(?:\[[^\]]*\])?|\\end\{enumerate\})", code):
            if token.startswith("\\begin{enumerate}"):
                depth += 1
            elif token.startswith("\\end{enumerate}"):
                depth -= 1
                closed = closed or depth == 0
            elif token.strip():
                item = re.match(r"^\s*\\item(?![A-Za-z])\s*(.*)$", token, re.S)
                if depth == 1 and item:
                    current = {"prompt": item.group(1), "options": [], "answer": None}
                    questions.append(current)
                elif depth == 2 and item:
                    current["options"].append(item.group(1))
                elif current is not None:
                    target = current["options"] if depth == 2 and current["options"] else None
                    if target is not None:
                        target[-1] += " " + token.strip()
                    else:
                        current["prompt"] += " " + token.strip()
    # O que vem depois da lista (por exemplo, uma caixa) continua no capítulo.
    return questions, "\n".join(tail)


def extract_exercises(source):
    """Retira as seções de exercícios e devolve-as por posição do capítulo."""
    heading = re.compile(r"(?m)^[ \t]*\\section\*?\{(?:Exercícios(?: de Múltipla Escolha)?|(?:Multiple-Choice )?Exercises)\}")
    boundary = re.compile(r"(?m)^[ \t]*\\(?:chapter|section|end\{document\}|bibliography|begin\{appendices\}|end\{appendices\})")
    blocks = []
    while match := heading.search(source):
        following = boundary.search(source, match.end())
        end = following.start() if following else len(source)
        questions, tail = parse_exercises(source[match.end():end])
        blocks.append(questions)
        source = source[:match.start()] + f"\nEXERCISESMARKER{len(blocks) - 1}\n\n" + tail + "\n" + source[end:]
    return source, blocks


def render_tikz(root, source, assets):
    """Converte cada tikzpicture em PNG e troca-o por \\includegraphics."""
    preamble = (
        "\\documentclass[border=6pt]{standalone}\n\\usepackage{tikz}\n"
        "\\usetikzlibrary{backgrounds,patterns}\n\\usepackage{fontspec}\n\\begin{document}\n"
    )
    pattern = re.compile(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", re.S)

    def replace(match):
        picture = match.group(0)
        name = f"tikz-{sha(picture)[:10]}"
        target = assets / f"{name}.png"
        if not target.exists():
            with tempfile.TemporaryDirectory() as folder:
                write(Path(folder) / f"{name}.tex", preamble + picture + "\n\\end{document}\n")
                run(["lualatex", "--interaction=nonstopmode", "--halt-on-error", f"{name}.tex"], cwd=folder)
                run(["pdftoppm", "-png", "-r", "200", "-singlefile", f"{name}.pdf", name], cwd=folder)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(Path(folder) / f"{name}.png", target)
        return f"\\includegraphics{{GENERATED/{name}.png}}"

    return pattern.sub(replace, source)


def find_tool(env, names, extra=()):
    found = os.environ.get(env) or next((path for name in names if (path := shutil.which(name))), None)
    return found or next((path for path in extra if Path(path).is_file()), None)


MERMAID_PAGE = """<!doctype html><meta charset="utf-8"><body style="margin:0;background:#fff"><div id="o"></div>
<script src="mermaid.min.js"></script>
<script>
mermaid.initialize({startOnLoad: false, theme: "neutral"});
mermaid.render("d", %s).then(result => {
  document.getElementById("o").innerHTML = result.svg;
  const svg = document.querySelector("svg"), box = svg.viewBox.baseVal;
  svg.style.maxWidth = "none"; svg.setAttribute("width", box.width); svg.setAttribute("height", box.height);
  document.title = Math.ceil(box.width) + "x" + Math.ceil(box.height);
}).catch(error => { document.title = "ERRO " + error.message; });
</script>
"""


def render_mermaid(source, assets):
    """Desenha cada bloco mermaid em PNG com o Chrome e o mermaid.js que acompanha o Quarto."""
    pattern = re.compile(r"(?ms)^```mermaid[ \t]*\n(.*?)^```[ \t]*$")
    if not pattern.search(source):
        return source, 0
    chrome = find_tool("CHROME_PATH", ["chrome", "google-chrome", "chromium"], [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"])
    quarto = shutil.which("quarto")
    library = os.environ.get("MERMAID_JS") or (
        quarto and str(Path(quarto).resolve().parent.parent / "share/formats/html/mermaid/mermaid.min.js"))
    if not chrome or not library or not Path(library).is_file():
        raise RuntimeError("Os diagramas Mermaid precisam do Chrome (CHROME_PATH) e do mermaid.min.js "
                           "(vem com o Quarto, ou informe MERMAID_JS).")
    count = 0

    def replace(match):
        nonlocal count
        diagram = match.group(1)
        # Rótulos como [IDs (Inteiros)] não são válidos sem aspas no Mermaid.
        drawn = re.sub(r'\[([^\[\]"(][^\[\]"]*[()][^\[\]"]*)\]', r'["\1"]', diagram)
        name = f"mermaid-{sha(drawn)[:10]}"
        target = assets / f"{name}.png"
        count += 1
        if not target.exists():
            with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
                folder = Path(folder)
                shutil.copyfile(library, folder / "mermaid.min.js")
                write(folder / "page.html", MERMAID_PAGE % json.dumps(drawn))
                url = (folder / "page.html").as_uri()
                flags = [chrome, "--headless=new", "--disable-gpu", "--allow-file-access-from-files",
                         "--hide-scrollbars", f"--user-data-dir={folder / 'profile'}", "--virtual-time-budget=10000"]
                title = re.search(r"<title>(.*?)</title>", run([*flags, "--dump-dom", url]), re.S)
                size = re.fullmatch(r"(\d+)x(\d+)", title.group(1).strip()) if title else None
                if not size:
                    raise RuntimeError(f"Mermaid falhou ({title.group(1) if title else 'sem título'}) em:\n{diagram[:300]}")
                target.parent.mkdir(parents=True, exist_ok=True)
                run([*flags, "--force-device-scale-factor=2", f"--window-size={size.group(1)},{size.group(2)}",
                     f"--screenshot={folder / 'out.png'}", url])
                shutil.copyfile(folder / "out.png", target)
        return f"::: {{.diagram}}\n![](GENERATED/{name}.png)\n:::"

    return pattern.sub(replace, source), count


# ---------------------------------------------------------------- pandoc AST

def node(kind, content=None):
    return {"t": kind} if content is None else {"t": kind, "c": content}


def plain(inlines):
    """Texto puro de uma lista de elementos do pandoc."""
    out = []

    def walk(value):
        if isinstance(value, list):
            for item in value:
                walk(item)
        elif isinstance(value, dict):
            kind, content = value.get("t"), value.get("c")
            if kind == "Str":
                out.append(content)
            elif kind in ("Space", "SoftBreak", "LineBreak"):
                out.append(" ")
            elif kind in ("Code", "Math"):
                out.append(content[1])
            elif kind == "Quoted":
                out.append("“")
                walk(content[1])
                out.append("”")
            elif kind in ("Link", "Image", "Span"):
                walk(content[1])
            elif kind == "Cite":
                walk(content[1])
            else:
                walk(content)

    walk(inlines)
    return "".join(out).strip()


def slugify(value):
    """Precisa coincidir com slugify() de app/markdown-headings.js."""
    value = re.sub(r"[`*_()\[\]{}]", "", value.lower())
    return re.sub(r"^-|-$", "", re.sub(r"[\W_]+", "-", value))[:80]


def dollar_math(text):
    """O gfm escreve $`x`$ e blocos math; o leitor (remark-math) entende $x$ e $$."""
    text = re.sub(r"\$`([^`\n]+)`\$", r"$\1$", text)
    text = re.sub(r"\\\(([^\n]+?)\\\)", r"$\1$", text)
    return re.sub(r"(?ms)^([ >]*)(`{3,}) ?math\n(.*?)\n\1\2$", r"\1$$\n\3\n\1$$", text)


def to_markdown(api, blocks):
    document = json.dumps({"pandoc-api-version": api, "meta": {}, "blocks": blocks})
    return dollar_math(run(["pandoc", "-f", "json", "-t", "gfm-raw_html+tex_math_dollars", "--wrap=none"],
                           document.encode()))


def fragments(edition, items):
    """Converte vários trechos LaTeX em Markdown com uma única chamada ao pandoc."""
    if not items:
        return []
    body = "\n\nFRAGMENTSPLIT\n\n".join(items)
    source = (edition.quiz_preamble + "\\begin{document}\n" + body + "\n\\end{document}\n").encode()
    if edition.quiz_preamble:
        document = json.loads(run(["pandoc", "-f", "latex", "-t", "json"], source))
        text = to_markdown(edition.api, edition.blocks_of(document["blocks"], ""))
    else:
        text = dollar_math(run(["pandoc", "-f", "latex", "-t", "gfm-raw_html+tex_math_dollars", "--wrap=none"], source))
    result = [part.strip() for part in re.split(r"(?m)^FRAGMENTSPLIT$", text)]
    if len(result) != len(items):
        raise RuntimeError("Não foi possível separar os trechos dos exercícios.")
    return result


class Edition:
    def __init__(self, book, root, language):
        self.book, self.root, self.language = book, root, language
        self.slug = book["key"]
        self.words = {**WORDS[language], **book["editions"][language]}
        self.assets = SITE / "public" / "assets" / self.slug
        text, answers = book["load"](root, language)
        self.quiz_preamble = text.partition(r"\begin{document}")[0] if book.get("quiz_preamble") else ""
        # Só usa o gabarito do fim do livro quando o autor o confirmou (answer_sheet).
        self.answers = answers if book.get("answer_sheet") else {}
        lang = ["-M", f"lang={'pt-BR' if language == 'pt' else 'en-US'}"]
        if book.get("format") == "markdown":
            self.exercises = []
            figures = len(re.findall(r"(?m)^!\[", text)) + len(re.findall(r"(?m)^```mermaid", text))
            source, _ = render_mermaid(text, self.assets)
            self.source_counts = {"figures": figures, "code": len(re.findall(r"(?m)^```\w", source))}
            command = ["pandoc", "-f", "markdown-raw_html-raw_tex", "-t", "json", *lang]
        else:
            source, self.exercises = extract_exercises(text)
            source = render_tikz(root, source, self.assets)
            self.source_counts = {
                "figures": len(re.findall(r"(?m)^[^%\n]*\\includegraphics", source)),
                "code": len(re.findall(r"(?m)^[^%\n]*\\begin\{(?:minted|verbatim|lstlisting)\}", source)),
            }
            command = ["pandoc", "-f", "latex", "-t", "json", *lang]
            if "bib" in book:
                command.extend(["--citeproc", f"--bibliography={book['bib'][language]}"])
        document = json.loads(run(command, source.encode(), cwd=root))
        self.api, self.blocks = document["pandoc-api-version"], document["blocks"]
        self.chapters, self.labels, self.cites = [], {}, 0
        self.images = {}

    # -- capítulos -----------------------------------------------------------
    def split(self):
        bibliography = []

        def take_references(blocks):
            kept = []
            for block in blocks:
                if block["t"] == "Div" and block["c"][0][0] == "refs":
                    bibliography.extend(block["c"][1])
                elif block["t"] == "Div" and "appendices" in block["c"][0][1]:
                    kept.extend(take_references(block["c"][1]))
                else:
                    kept.append(block)
            return kept

        number = 0
        for block in take_references(self.blocks):
            if block["t"] == "Header" and block["c"][0] == 1:
                level, attributes, inlines = block["c"]
                numbered = "unnumbered" not in attributes[1]
                number += numbered
                self.chapters.append({"title": plain(inlines), "id": attributes[0],
                                      "number": str(number) if numbered else "", "blocks": [], "quiz": None})
            elif self.chapters:  # O que vem antes do primeiro capítulo é a folha de rosto.
                marker = re.fullmatch(r"EXERCISESMARKER(\d+)", plain(block.get("c", []))) if block["t"] == "Para" else None
                if marker:
                    self.chapters[-1]["quiz"] = self.exercises[int(marker.group(1))]
                else:
                    self.chapters[-1]["blocks"].append(block)
        if bibliography:
            self.chapters.append({"title": self.words["references"], "id": "references", "number": "",
                                  "blocks": bibliography, "quiz": None})
        for chapter in self.chapters:
            chapter["key"] = (f"chapter-{int(chapter['number']):02d}" if chapter["number"]
                              else ROLES.get(chapter["id"]) or slugify(chapter["title"]))

    # -- numeração e rótulos ---------------------------------------------------
    def number(self):
        for chapter in self.chapters:
            counters = [0, 0]
            figures = listings = tables = equations = 0
            holder = ""
            anchor, used = "", {}
            prefix = chapter["number"]
            if chapter["id"]:
                self.labels[chapter["id"]] = (prefix, chapter["key"], "")

            def walk(value):
                nonlocal anchor, figures, listings, tables, equations, holder
                if isinstance(value, list):
                    for item in value:
                        walk(item)
                    return
                if not isinstance(value, dict):
                    return
                kind, content = value.get("t"), value.get("c")
                if kind == "Header":
                    level, attributes, inlines = content
                    label = ""
                    if prefix and "unnumbered" not in attributes[1] and level in (2, 3):
                        if level == 2:
                            counters[0] += 1
                            counters[1] = 0
                            label = f"{prefix}.{counters[0]}"
                        else:
                            counters[1] += 1
                            label = f"{prefix}.{counters[0]}.{counters[1]}"
                        content[2] = [node("Str", label), node("Space"), *inlines]
                    if level <= 4:
                        base = slugify(plain(content[2])) or "section"
                        used[base] = used.get(base, 0) + 1
                        anchor = base if used[base] == 1 else f"{base}-{used[base]}"
                    if attributes[0]:
                        self.labels[attributes[0]] = (label, chapter["key"], anchor)
                elif kind == "Figure":
                    figures += 1
                    label = f"{prefix}.{figures}" if prefix else str(figures)
                    value["number"] = label
                    if content[0][0]:
                        self.labels[content[0][0]] = (label, chapter["key"], anchor)
                    # Subfiguras compartilham o número da figura principal.
                    return
                elif kind == "Table":
                    tables += 1
                    label = f"{prefix}.{tables}" if prefix else str(tables)
                    value["number"] = label
                    if content[0][0]:
                        self.labels[content[0][0]] = (label, chapter["key"], anchor)
                    return
                elif kind == "Math" and (match := re.search(r"\\label\{([^}]+)\}", content[1])):
                    equations += 1
                    label = f"{prefix}.{equations}" if prefix else str(equations)
                    self.labels[match[1]] = (f"({label})", chapter["key"], anchor)
                    content[1] = content[1].replace(match[0], "") + rf"\tag{{{label}}}"
                    return
                elif kind in ("Div", "Span"):
                    outer = holder
                    if kind == "Div" and content[0][0] and len(content[1]) == 1 and content[1][0]["t"] == "Table":
                        content[1][0]["c"][0][0] = content[0][0]
                        walk(content[1])
                        return
                    if kind == "Div" and "listing" in content[0][1]:
                        listings += 1
                        holder = value["number"] = f"{prefix}.{listings}" if prefix else str(listings)
                    if content[0][0]:
                        self.labels.setdefault(content[0][0], (holder or prefix, chapter["key"], anchor))
                    walk(content[1])
                    holder = outer
                    return
                walk(content)

            walk(chapter["blocks"])

    # -- limpeza -------------------------------------------------------------
    def image(self, target):
        if target in self.images:
            return self.images[target]
        if target.startswith("GENERATED/"):
            result = f"assets/{self.slug}/{target.split('/')[1]}"
        else:
            clean = target.removeprefix("./")
            candidates = [self.root / clean] + [self.root / f"{clean}{ext}" for ext in (".png", ".jpg", ".jpeg", ".svg")]
            if self.language == "en":
                candidates += [self.root / "en" / clean]
            found = next((path for path in candidates if path.is_file()), None)
            if not found:
                warnings.append(f"[{self.language}] imagem não encontrada: {target}")
                return None
            relative = found.relative_to(self.root).as_posix().removeprefix("fig/")
            destination = self.assets / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(found, destination)
            result = f"assets/{self.slug}/{relative}"
        self.images[target] = result
        return result

    def internal_url(self, chapter_key, module_key, anchor):
        # Caminho relativo à edição; o leitor acrescenta a base e o idioma.
        fragment = f"#{anchor}" if anchor else ""
        return fragment if chapter_key == module_key and anchor else f"book:{module_key}{fragment}"

    def inlines(self, items, current):
        result = []
        for item in items:
            kind, content = item["t"], item.get("c")
            if kind in ("Span", "Underline"):
                result.extend(self.inlines(content[1] if kind == "Span" else content, current))
            elif kind == "SmallCaps":
                result.append(node("Strong", self.inlines(content, current)))
            elif kind in ("Emph", "Strong", "Strikeout", "Superscript", "Subscript"):
                result.append(node(kind, self.inlines(content, current)))
            elif kind == "Quoted":
                quotes = "“”" if content[0]["t"] == "DoubleQuote" else "‘’"
                result.extend([node("Str", quotes[0]), *self.inlines(content[1], current), node("Str", quotes[1])])
            elif kind == "Cite":
                result.extend(self.inlines(content[1], current))
            elif kind == "RawInline":
                continue
            elif kind == "Note":
                content = self.blocks_of(content, current)
                result.append(node("Note", content))
            elif kind == "Image":
                path = self.image(content[2][0])
                if path:
                    result.append(node("Image", [["", [], []], self.inlines(content[1], current), [path, ""]]))
            elif kind == "Link":
                attributes, text, (url, title) = content
                pairs = dict(attributes[2])
                text = self.inlines(text, current)
                reference = pairs.get("reference") or (url[1:] if url.startswith("#eq-") else None)
                if reference:
                    label = self.labels.get(reference)
                    if not label:
                        warnings.append(f"[{self.language}] referência sem destino: {reference} ({current})")
                        result.extend(text)
                        continue
                    number, module, anchor = label
                    if number:
                        text = [node("Str", number)]
                    url = self.internal_url(current, module, anchor)
                    if url == "":
                        result.extend(text)
                        continue
                elif url.startswith("#"):
                    # Citações apontam para o capítulo de referências.
                    if url.startswith("#ref-"):
                        url = f"book:{self.chapters[-1]['key']}"
                    else:
                        result.extend(text)
                        continue
                elif url == "mangaba-ai.vercel.app":
                    url = "https://mangaba-ai.vercel.app"
                elif re.fullmatch(r"[^\s@/:]+@[^\s@/:]+\.[^\s@/:]+", url):
                    url = f"mailto:{url}"
                result.append(node("Link", [["", [], []], text, [url, title]]))
            else:
                result.append(item)
        return result

    def blocks_of(self, items, current, top=False):
        result = []
        for item in items:
            kind, content = item["t"], item.get("c")
            if kind in ("Para", "Plain"):
                result.append(node(kind, self.inlines(content, current)))
            elif kind == "Header":
                level, _, inlines = content
                inlines = self.inlines(inlines, current)
                if level <= 4:
                    result.append(node("Header", [max(level, 2), ["", [], []], inlines]))
                else:
                    result.append(node("Para", [node("Strong", inlines)]))
            elif kind == "CodeBlock":
                language = next((name.lower() for name in content[0][1] if name), "text")
                result.append(node("CodeBlock", [["", [language], []], content[1]]))
            elif kind == "Div" and "listing" in content[0][1]:
                result.extend(self.listing(item, current))
            elif kind == "Table":
                caption = content[1][1]
                if "number" in item and caption and caption[0]["t"] in ("Plain", "Para"):
                    heading = node("Strong", [node("Str", f"{self.words['table']} {item['number']}.")])
                    caption[0]["c"] = [heading, node("Space"), *caption[0]["c"]]
                cleaned_caption = self.blocks_of(caption, current)
                result.extend(node("Para", block["c"]) if block["t"] == "Plain" else block for block in cleaned_caption)
                caption.clear()
                head, bodies, foot = content[3:]
                rows = head[1] + [row for body in bodies for row in body[2] + body[3]] + foot[1]
                for _, cells in rows:
                    for cell in cells:
                        cell[4] = self.blocks_of(cell[4], current)
                content[0] = ["", [], []]  # sem o id, o pandoc não escreve {#tab:...} na legenda
                result.append(item)
            elif kind == "Div" and "diagram" in content[0][1]:
                for image in content[1]:
                    path = self.image(image["c"][0]["c"][2][0])
                    if path:
                        result.append(node("Para", [node("Image", [["", [], []], [node("Str", self.words["diagram"])], [path, ""]])]))
            elif kind == "Div" and any(name.startswith("callout-") for name in content[0][1]):
                title = dict(content[0][2]).get("title")
                cleaned = self.blocks_of(content[1], current)
                if title:
                    cleaned.insert(0, node("Para", [node("Strong", [node("Str", title)])]))
                result.append(node("BlockQuote", cleaned))
            elif kind == "Div":
                classes = content[0][1]
                inner = content[1]
                if {"myboxobj", "armadilha"} & set(classes) and inner and inner[0]["t"] == "Para" and inner[0]["c"][0]["t"] == "Span":
                    title, *rest = inner[0]["c"]
                    while rest and rest[0]["t"] in ("SoftBreak", "Space"):
                        rest = rest[1:]
                    inner = [node("Para", [node("Strong", title["c"][1])]), node("Para", rest), *inner[1:]]
                cleaned = self.blocks_of(inner, current)
                if {"myboxobj", "armadilha", "mdframed", "epigraph"} & set(classes):
                    result.append(node("BlockQuote", cleaned))
                else:
                    result.extend(cleaned)
            elif kind == "Figure":
                result.extend(self.figure(item, current))
            elif kind == "BlockQuote":
                result.append(node(kind, self.blocks_of(content, current)))
            elif kind == "BulletList":
                result.append(node(kind, [self.blocks_of(entry, current) for entry in content]))
            elif kind == "OrderedList":
                result.append(node(kind, [content[0], [self.blocks_of(entry, current) for entry in content[1]]]))
            elif kind in ("HorizontalRule", "RawBlock"):
                continue
            else:
                result.append(item)
        return result

    def listing(self, item, current):
        """Legenda numerada acima do código, como no livro."""
        inner = item["c"][1]
        captions = [block for block in inner if block["t"] == "Div" and "lstcap" in block["c"][0][1]]
        body = self.blocks_of([block for block in inner if block not in captions], current)
        words = [inline for block in captions for part in block["c"][1] if part["t"] in ("Para", "Plain") for inline in part["c"]]
        label = f"{self.words['listing']} {item['number']}" if "number" in item else self.words["listing"]
        if not words:
            return body
        return [node("Para", [node("Emph", [node("Strong", [node("Str", label + ".")]), node("Space"), *self.inlines(words, current)])]), *body]

    def figure(self, item, current):
        _, caption, body = item["c"]
        caption_inlines = self.inlines(
            [inline for block in caption[1] for inline in block.get("c", [])], current)
        images = []

        def find(value):
            if isinstance(value, list):
                for entry in value:
                    find(entry)
            elif isinstance(value, dict):
                if value.get("t") == "Image":
                    images.append(value)
                else:
                    find(value.get("c"))

        find(body)
        label = f"{self.words['figure']} {item['number']}" if "number" in item else self.words["figure"]
        alt = plain(caption_inlines) or label
        result = []
        for image in images:
            path = self.image(image["c"][2][0])
            if path:
                result.append(node("Para", [node("Image", [["", [], []], [node("Str", alt)], [path, ""]])]))
        if not result:
            body_blocks = self.blocks_of(body, current)
            if not body_blocks:
                warnings.append(f"[{self.language}] figura sem conteúdo em {current}: {alt}")
            result = body_blocks
        result.append(node("Para", [node("Emph", [node("Strong", [node("Str", label + ".")]), node("Space"), *caption_inlines])]))
        return result

    # -- quiz ------------------------------------------------------------------
    def quiz(self, chapter):
        parsed = chapter["quiz"]
        letters = self.answers.get(chapter["number"])
        if letters is not None:
            if len(letters) != len(parsed):
                raise RuntimeError(f"[{self.language}] {len(letters)} respostas para {len(parsed)} perguntas em {chapter['title']}")
            for question, letter in zip(parsed, letters):
                question["answer"] = question["answer"] or letter
        elif self.answers and chapter["number"]:
            raise RuntimeError(f"[{self.language}] sem respostas para {chapter['title']}")
        texts = []
        for question in parsed:
            options = [re.sub(r"^\s*[A-E]\)\s*", "", option) for option in question["options"]]
            # Um prompt em negrito no livro não precisa continuar em negrito no quiz.
            texts.append(re.sub(r"^\s*\\textbf\{(.*)\}\s*$", r"\1", question["prompt"], flags=re.S))
            texts.extend(options)
        converted = iter(fragments(self, texts))
        questions = []
        for number, question in enumerate(parsed, 1):
            prompt = next(converted)
            options = [{"value": "ABCDE"[i], "text": next(converted)} for i in range(len(question["options"]))]
            answer = question["answer"]
            if options and answer and answer not in [option["value"] for option in options]:
                raise RuntimeError(f"[{self.language}] gabarito inválido na pergunta {number} de {chapter['title']}")
            entry = {"id": str(number), "prompt": prompt,
                     "type": "open" if not options else "single" if answer else "unscored"}
            if options:
                entry["options"] = options
                if answer:
                    entry["correct"] = answer
            questions.append(entry)
        return questions

    def export(self):
        self.split()
        self.number()
        modules, quizzes = [], []
        code_blocks = 0
        for position, chapter in enumerate(self.chapters, 1):
            key = chapter["key"]
            markdown = to_markdown(self.api, self.blocks_of(chapter["blocks"], key))
            markdown = markdown.replace("[Https://", "[https://")  # o citeproc põe maiúscula no início do endereço
            title = chapter["title"]
            markdown = f"# {title}\n\n{markdown}"
            content_file = f"{self.slug}/{self.language}/{key}.md"
            write(SITE / "public" / "content" / content_file, markdown)
            code_blocks += len(re.findall(r"(?m)^[ >]*```+ ?\S", markdown))
            modules.append({
                "id": f"{self.slug}:{self.language}:{key}", "module_key": key, "position": position,
                "number": chapter["number"], "title": title, "content_file": content_file,
                "content_hash": sha(markdown), "characters": len(markdown),
                "image_count": len(re.findall(r"!\[", markdown)),
            })
            if chapter["quiz"]:
                questions = self.quiz(chapter)
                data = {"courseKey": self.slug, "moduleKey": key, "language": self.language, "questions": questions}
                text = json.dumps(data, ensure_ascii=False, indent=1)
                file = f"{self.slug}/{self.language}/{key}.json"
                write(SITE / "public" / "quizzes" / file, text)
                quizzes.append({
                    "courseKey": self.slug, "moduleKey": key, "language": self.language, "file": file,
                    "count": len(questions), "hash": sha(text),
                    "revision": sha(json.dumps(questions, ensure_ascii=False))[:12],
                    "unscored": [q["id"] for q in questions if q["type"] == "unscored"],
                    "open": [q["id"] for q in questions if q["type"] == "open"],
                })
        figures = sum(module["image_count"] for module in modules)
        print(f"[{self.language}] capítulos: {len(modules)} · figuras: {figures} (fonte: {self.source_counts['figures']}) · "
              f"blocos de código: {code_blocks} (fonte, sem os dos exercícios: {self.source_counts['code']}) · "
              f"perguntas: {sum(q['count'] for q in quizzes)} · sem gabarito: {sum(len(q['unscored']) for q in quizzes)} · "
              f"dissertativas: {sum(len(q['open']) for q in quizzes)}")
        course = {
            "course_key": self.slug, "language": self.language, "title": self.words["title"],
            "subtitle": self.words["subtitle"], "description": self.words["description"],
            "authors": self.book.get("authors", ["Giseldo Neo", "Alana Neo"]),
            "code_url": self.book["code_url"], "links": [], "module_count": len(modules),
            "characters": sum(module["characters"] for module in modules), "modules": modules,
        }
        return course, quizzes


def merge(path, key, courses_or_modules, imported):
    """Troca no catálogo as entradas dos livros importados e preserva as dos outros."""
    current = json.loads(path.read_text(encoding="utf-8"))[key] if path.exists() else []
    field = "course_key" if key == "courses" else "courseKey"
    order = [book["key"] for book in BOOKS.values()]
    kept = [entry for entry in current if entry[field] not in imported]
    return sorted(kept + courses_or_modules, key=lambda entry: order.index(entry[field]))


def main():
    arguments = sys.argv[1:]
    names = [arguments.pop(0)] if arguments and arguments[0] in BOOKS else list(BOOKS)
    if arguments and len(names) > 1:
        raise SystemExit("Informe o livro antes da pasta: import:book -- agentes \"C:/pasta\"")
    courses, quizzes = [], []
    for name in names:
        book = BOOKS[name]
        root = Path(arguments[0] if arguments else SITE.parent / book["folder"]).resolve()
        if not root.is_dir():
            raise SystemExit(f"Pasta do livro não encontrada: {root}")
        for folder in ("content", "quizzes", "assets"):
            target = SITE / "public" / folder / book["key"]
            if target.exists():
                shutil.rmtree(target)
        for language in book["editions"]:
            course, entries = Edition(book, root, language).export()
            cover = root / book["cover"][language]
            shared_cover = cover == root / book["cover"]["pt"]
            course["cover"] = f"assets/{book['key']}/cover{'' if shared_cover else '-en'}{cover.suffix}"
            if language == "en" and shared_cover:
                course["cover"] = courses[-1]["cover"]
            else:
                target = SITE / "public" / course["cover"]
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(cover, target)
            courses.append(course)
            quizzes.extend(entries)
    imported = {BOOKS[name]["key"] for name in names}
    generated = SITE / "app" / "generated"
    write(generated / "content.json", json.dumps({"courses": merge(generated / "content.json", "courses", courses, imported)}, ensure_ascii=False, indent=1) + "\n")
    write(generated / "quizzes.json", json.dumps({"modules": merge(generated / "quizzes.json", "modules", quizzes, imported)}, ensure_ascii=False, indent=1) + "\n")
    for message in dict.fromkeys(warnings):
        print("AVISO", message)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
