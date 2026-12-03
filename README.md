# Livros de Giseldo Neo e Alana Neo

Site para ler on-line os livros, em português e inglês, com exercícios.
Endereço previsto: <https://giseldo.github.io/books/>.

Livros publicados:

- **Construindo Chatbots / Building Chatbots**
- **Construindo Agentes de IA / Building AI Agents**
- **Modelos de Linguagem com Python / Language Models with Python**
- **Noções de Matemática Discreta / An Introduction to Discrete Mathematics**, de Aldo Agustinho Alves e Giseldo da Silva Neo.
- **Regressão Linear com Python / Linear Regression with Python**
- **Fundamentos de Matemática para Aprendizagem de Máquina / Mathematical Foundations for Machine Learning**, de Giseldo Neo e Enno Nagel.
- **Flutter Básico**, em português.
- **Introdução à Programação em Java / Introduction to Programming in Java**
- **Introdução a JavaScript**, em português.
- **Processamento de Linguagem Natural: Vetorização de Texto com Python**, em português.
- **Árvore de Decisão: Teoria e Prática com Python**, em português.

## Desenvolvimento

Requer Node 22.13 ou superior.

```bash
npm ci
npm run dev       # http://localhost:5173/books/
npm run build     # gera e valida dist-pages/
npm run preview   # serve o site gerado
```

## Atualizar o texto do livro

Requer Python 3.11+ e pandoc 3. Para o desenho em TikZ, também `lualatex` e `pdftoppm`; para os diagramas Mermaid, o Chrome e o Quarto (que traz o `mermaid.js`).

```bash
npm run import:book                              # importa todos os livros das pastas de origem
npm run import:book -- agentes                  # só um livro (chatbots, agentes, modelos, discreta, regressao ou fundamentos)
npm run import:book -- agentes "C:/outra/pasta"  # com a pasta do livro
npm run build
```

O importador só lê a pasta do livro e recria, para o livro importado, `public/content/`,
`public/quizzes/`, `public/assets/` e a parte dele em `app/generated/`. Não edite esses arquivos à mão: altere o
livro e importe novamente. Depois, faça o commit do resultado.

- Chatbots: `chatbots.tex` (pt) e `en/*.tex` (en). Agentes: `agentes.tex` e `en/agentes-en.tex`, com os capítulos em `txt/` e `en/txt/`.
  Modelos: `sections/*.qmd` e `en/sections/*.qmd` (Quarto), na ordem de `_quarto.yml`; sem exercícios.
  Matemática Discreta: `main.tex` e `en/main.tex`, com gabarito lido do quadro de respostas.
  Regressão Linear: `reg.tex` e `en/linear-regression-with-python.tex`, com gabarito lido da lista de respostas.
  Fundamentos: capítulos Quarto na ordem de `_quarto.yml`, com exercícios e gabaritos mantidos no texto.
  Flutter Básico: `index.qmd` e os capítulos e apêndices de `_quarto.yml`, com exercícios e respostas sugeridas no texto.
  Java: `index.qmd` e os capítulos Quarto de `_quarto.yml`, com respostas no apêndice e exemplos Java para baixar.
  JavaScript: `index.qmd` e os capítulos Quarto de `_quarto.yml`, com exercícios e exemplos no texto.
  Processamento de Linguagem Natural: `vetorizacao.tex` e `ref.bib`, com gabarito lido da lista de respostas.
  Árvore de Decisão: `index.qmd` e capítulos Quarto na ordem de `_quarto.yml`, com exercícios e gabarito no texto.
- Exercícios: cada seção `\section{Exercícios}` (ou `Exercises`) vira um quiz.
- Gabarito: uma linha de comentário como `% B` logo depois das alternativas.
  Sem ela, a questão aparece sem correção. Questões sem alternativas são dissertativas.
  Em Agentes, o gabarito do fim do livro não é usado (`answer_sheet` em `scripts/import-book.py`),
  porque não confere com as perguntas; use `% B` ou corrija a lista e ative a opção.
- Links de venda ou download: preencha `links` em `scripts/import-book.py`. Novos livros entram em `BOOKS`.

## Publicação

Um push em `main` publica pelo GitHub Actions. No repositório, em
**Settings → Pages**, escolha **GitHub Actions** como origem.
O endereço e a subpasta ficam em `SITE_CONFIG.json`.

## Licença

O conteúdo dos livros tem todos os direitos reservados. O código é Apache-2.0 e
deriva do projeto de cursos abertos de Vlad Kulikov. Veja [LICENSE.md](LICENSE.md).
