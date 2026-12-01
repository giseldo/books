# Skills: dar ao agente um procedimento

> “O modelo sabe sobre o mundo. Ele não sabe como a sua empresa faz as coisas.”

> **Objetivo**
>
> Entender a diferença entre memória e conhecimento procedural, implementar um registro de habilidades com divulgação progressiva, e medir o ganho real de contexto que essa separação produz.

## 6.1 O problema que skills resolvem

Um modelo sabe muitas coisas, mas não sabe como a sua empresa faz as coisas. Ele não sabe que o relatório semanal tem um formato específico, que o deploy exige dois aprovadores, que a consulta ao banco precisa de um filtro de tenant. Esse conhecimento é procedural, é específico do seu contexto, e não está nos pesos do modelo.

A solução ingênua é colar tudo no prompt de sistema. Funciona por duas semanas e depois o prompt tem quinze mil tokens, metade irrelevante para a tarefa atual, e o modelo começa a se confundir.

Habilidades resolvem isso com uma ideia simples: **separar o índice do conteúdo.**

## 6.2 Divulgação progressiva

O agente recebe, no prompt, apenas uma lista de nomes e descrições curtas. Quando decide que precisa de uma habilidade, ele a carrega — e só então o corpo completo entra no contexto.

***Lista 6.1.** Registro de habilidades com índice e carregamento sob demanda.*

``` python
class SkillRegistry:
    def __init__(self, root: Path) -> None:
        self.root = root
        self._cache = {}
        for f in root.glob("*/SKILL.md"):
            meta, body = parse_frontmatter(f.read_text(encoding="utf-8"))
            self._cache[f.parent.name] = (meta, body)

    def index(self) -> list[dict]:
        """O que entra no prompt: apenas metadados."""
        return [{"name": n, "description": m.get("description", "")}
                for n, (m, _) in self._cache.items()]

    def load(self, name: str) -> str:
        """O corpo completo, só quando a habilidade é escolhida."""
        return self._cache[name][1]
```

O ganho é grande e mensurável. Com uma habilidade só, a diferença já é de 74%; com vinte, a diferença entre índice e conteúdo total é a diferença entre um prompt viável e um prompt que estoura.

***Lista 6.2.** Saída real: índice versus conteúdo completo.*

```text
A) todas as skills coladas no prompt: 560 chars
B) só o índice no prompt:             146 chars
   economia: 74%

carregada sob demanda: 560 chars
```

## 6.3 O formato de uma habilidade

Uma habilidade é um arquivo Markdown com *frontmatter*. Três coisas importam na estrutura: a descrição (que é o que o agente vê no índice), o procedimento (que é o que ele segue), e as armadilhas (que é o que evita que ele repita os seus erros).

***Lista 6.3.** Arquivo `relatorio-ambiente/SKILL.md`.*

``` markdown
---
name: relatorio-ambiente
description: Como inspecionar o ambiente local e produzir um
             relatorio curto.
---

# Relatorio de ambiente

## Quando usar
Quando o usuario pedir "onde estou rodando" ou um resumo do ambiente.

## Procedimento
1. Rode `python --version` para a versao do interpretador.
2. Rode `pwd` para o diretorio de trabalho.
3. Rode `ls` para inventariar o workspace.

## Formato de saida
Tres linhas: `python: <versao>`, `cwd: <path>`, `arquivos: <n>`.

## Armadilhas
- Nao rode comandos destrutivos (`rm -rf`, `format`) — o harness
  bloqueia e isso queima um passo do orcamento.
- `pwd` no git-bash devolve caminho MSYS (`/c/...`), nao Windows.
```

A seção de armadilhas é a que as pessoas esquecem e a que dá mais retorno. Um agente que sabe que `pwd` no git-bash devolve caminho MSYS não vai passar três passos tentando entender por que o caminho não existe no Windows.

> **A descrição é o que decide o carregamento.** O agente escolhe carregar uma habilidade com base apenas no nome e na descrição. Uma descrição vaga (“útil para relatórios”) nunca é escolhida; uma descrição precisa (“inspeciona o ambiente local e produz relatório de três linhas”) é escolhida no momento certo. Investir dez minutos na descrição economiza muitos passos.

## 6.4 Habilidades como memória procedural

Há uma diferença importante entre memória e habilidade, e confundi-las custa caro.

|  | **Memória** | **Habilidade** |
|:---|:---|:---|
| Conteúdo | Fatos sobre o usuário, o ambiente, o projeto | Como fazer uma tarefa |
| Quando carrega | Sempre, em todo turno | Só quando relevante |
| Tamanho | Precisa ser pequeno | Pode ser longo |
| Exemplo | “O usuário usa Windows e git-bash” | “Como gerar o relatório semanal” |

**Tabela 6.1.** Memória versus habilidade.

A regra prática: se a informação se aplica a toda sessão independentemente da tarefa, é memória. Se se aplica a um tipo de tarefa, é habilidade. Memória que cresce demais expulsa informação útil; habilidade que carrega sempre é memória disfarçada.

## 6.5 Habilidades compostas

Uma habilidade pode referenciar arquivos auxiliares — scripts, modelos de documento, listas de verificação. A convenção que escala é tratar o `SKILL.md` como índice da própria habilidade: o corpo diz *o que* fazer e *quando* usar cada arquivo de apoio, e o agente carrega só o que precisa.

***Lista 6.4.** Estrutura de uma habilidade com arquivos de apoio.*

```text
skills/relatorio-semanal/
    SKILL.md              <- indice, sempre carregado se a skill for escolhida
    references/formato.md <- carregado so se o agente for gerar o relatorio
    scripts/coletar.py    <- executado, nao lido no contexto
```

A terceira linha é a mais importante e a menos óbvia: um script não precisa passar pelo contexto do modelo. Ele é *executado* por uma ferramenta, e só a saída volta. Um script de 400 linhas em Python custa zero tokens; a mesma lógica descrita em prosa custaria milhares.

## 6.6 Quando a habilidade não é carregada

O modo de falha mais comum de um sistema de habilidades não é carregar demais — é não carregar. O agente executa a tarefa do jeito genérico, ignorando que existe um procedimento da casa.

Três causas, em ordem de frequência:

1.  **Descrição vaga.** O modelo não associa a tarefa atual à habilidade.

2.  **Índice ausente do prompt.** O agente não sabe que a habilidade existe. Acontece quando o índice é carregado só no primeiro turno e a compactação de contexto o remove.

3.  **Instrução fraca.** O prompt de sistema diz “considere usar habilidades” em vez de “antes de executar uma tarefa recorrente, verifique se existe uma habilidade aplicável”.

A segunda causa conecta este capítulo ao anterior: o índice de habilidades precisa ser tratado como âncora, não como conteúdo descartável na compactação.

> **Armadilha comum**
>
> Escrever uma habilidade gigante que cobre “tudo sobre deploy”. O agente que a carrega recebe milhares de tokens dos quais usará 10%. A divisão certa é por tarefa discreta: `deploy-de-producao`, `rollback-de-deploy`, `verificacao-pos-deploy` — cada uma carregável sozinha.
