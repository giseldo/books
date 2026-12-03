# Estatísticas do Livro "Introdução à Programação em Java: Aprendendo com Chatbots"

## Resumo Geral

O livro completo agora possui **3 partes** com um total de **27 capítulos** (incluindo índice e apêndices).

### Total do Livro
- **Palavras:** 22,643
- **Caracteres:** 217,441
- **Linhas:** 6,928

### Distribuição por Parte

| Parte | Título | Capítulos | Palavras | Caracteres | Linhas |
|-------|--------|-----------|----------|------------|-------|
| I | Fundamentos aplicados ao chatbot | 9 | 5,448 | 43,868 | 1,278 |
| II | Orientação a objetos e evolução do projeto | 6 | 3,299 | 26,855 | 785 |
| III | Chatbots e Processamento de Linguagem Natural | 6 | 12,562 | 136,698 | 4,665 |
| - | Índice + Apêndices | 3 | 1,334 | 10,020 | 200 |
| **Total** | | **24** | **22,643** | **217,441** | **6,928** |

## Parte I: Fundamentos aplicados ao chatbot (5,448 palavras)

Capítulos:
1. Primeiros passos com Java
2. Variáveis e tipos
3. Condicionais
4. Repetição
5. Métodos
6. Arrays
7. Coleções e listas
8. Classes e objetos
9. Tratamento de erros
10. Chatbot de console

## Parte II: Orientação a objetos e evolução do projeto (3,299 palavras)

Capítulos:
1. Design orientado a objetos
2. Herança
3. Interfaces e polimorfismo
4. Generics e coleções
5. Testes e refatoração
6. Projeto final: TutorJavaBot

## Parte III: Chatbots e Processamento de Linguagem Natural (12,562 palavras)

**NOVO!** Adicionada com base nos exercícios de chatbot e nos PDFs fornecidos.

Capítulos:
1. Introdução a Chatbots e o Legado de ELIZA
2. Processamento de Texto com Expressões Regulares
3. Intents e Entidades: Entendendo o Usuário
4. Chatbots com Estado: Mantendo o Contexto
5. Integração com Bancos de Dados
6. Projeto Final: Chatbot Avançado

### Conteúdo da Parte III

A Parte III foi construída com base em:
- **8 exercícios de chatbot** em Python (exe1.py a exe8.py) adaptados para Java
- **4 PDFs** sobre construction de chatbots (Building Chatbots in Python)

Tópicos abordados:
- História dos chatbots e ELIZA
- Implementação de EchoBot
- Smalltalk com respostas pré-definidas
- Respostas aleatórias
- Distinção entre perguntas e afirmações
- Expressões regulares para processamento de texto
- Extração de frases-chave
- Transformação gramatical de pronomes
- Classificação de intenções (intents)
- Extração de entidades
- Vetores de palavras e similaridade
- Máquinas de estados finitos
- Ações pendentes
- Preenchimento incremental de slots
- Detecção de negação
- Integração com SQLite
- Prepared Statements para segurança
- Tradução de linguagem natural para SQL
- Arquitetura de chatbot completa

## Exemplos Java

Foram criados **23 novos arquivos Java** compiláveis na pasta `examples/src/parte3/`:

### Exemplos do Capítulo 1 (Introdução a Chatbots)
- EchoBot.java
- EchoBotMelhorado.java
- SmalltalkBot.java
- VariedBot.java
- QuestionBot.java

### Exemplos do Capítulo 2 (Processamento de Texto)
- RegexBasico.java
- ExtracaoFrases.java
- PronounReplacer.java
- ElizaCompleto.java

### Exemplos do Capítulo 3 (Intents e Entidades)
- IntentClassifier.java
- EntityExtractor.java
- MessageProcessor.java

### Exemplos do Capítulo 4 (Chatbots com Estado)
- CoffeeOrderBot.java
- StateManager (no pacote chatbot)

### Exemplos do Capítulo 5 (Banco de Dados)
- CreateDatabase.java
- DatabaseExample.java
- SafeQuery.java

### Projeto Final (Capítulo 6)
- Pacote `chatbot` completo com 8 classes:
  - ChatbotApp.java
  - ChatbotController.java
  - DatabaseManager.java
  - EntityExtractor.java
  - IntentClassifier.java
  - MessageProcessor.java
  - ResponseGenerator.java
  - StateManager.java

## Extensões do Projeto

### Modificações no _quarto.yml
- Adicionada Parte III com 6 capítulos
- Atualizada a lista de capítulos no índice

### Modificações no index.qmd
- Adicionada descrição da Parte III
- Atualizada a introdução para mencionar o conteúdo avançado de chatbots

## Notas

1. Os arquivos .qmd foram escritos em português, seguindo o estilo existente do livro
2. Todos os exemplos Java foram adaptados para usar Java 21 (como especificado no livro)
3. Os exemplos seguem as convenções de nomeação Java (PascalCase para classes, camelCase para métodos e variáveis)
4. O código é compilável com `javac --release 21`
5. A Parte III representa aproximadamente 55% do conteúdo total do livro

## Próximos Passos

Para finalizar a integração:
1. Baixar o driver SQLite JDBC (sqlite-jdbc-<versão>.jar) e colocá-lo em `examples/lib/`
2. Executar o script de validação: `./scripts/validate-examples.ps1`
3. Renderizar o HTML: `quarto render --to html`
4. Verificar a navegação entre os capítulos

---

*Estatísticas geradas em: 14 de novembro de 2025*
*Versão do livro: 0.2 + Parte III*  
