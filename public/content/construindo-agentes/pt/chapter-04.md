# O harness

> “Se o modelo é uma fonte de decisões, o harness é o que decide quais decisões são permitidas.”

> **Objetivo**
>
> Montar o harness completo — registro de ferramentas, políticas, orçamento e rastreamento — e entender por que o prompt de sistema não é uma fronteira de segurança. Ao final, o leitor tem um agente que tenta cometer ações destrutivas e é impedido pelo código, não pela boa vontade do modelo.

## 4.1 Seis responsabilidades

Se o laço é o motor, o harness é o carro. O harness é tudo o que existe em volta do laço para torná-lo utilizável: as ferramentas, as políticas, o orçamento, o rastreamento, a gestão de contexto, o carregamento de habilidades.

A distinção é útil porque organiza o trabalho. O laço quase nunca muda. O harness muda o tempo todo — é onde você adiciona uma ferramenta, aperta uma política, melhora o log.

Um harness mínimo, mas honesto, tem seis responsabilidades:

1.  **Registro de ferramentas** — um mapa nome $\rightarrow$ função + esquema, com validação.

2.  **Políticas** — regras que o modelo não pode violar, aplicadas no código, não no prompt.

3.  **Orçamento** — tetos de passos, tempo e tokens, com razão de parada explícita.

4.  **Rastreamento** — um registro do que aconteceu, em formato consultável.

5.  **Contexto** — montagem do histórico e compactação quando ele cresce.

6.  **Skills** — carregamento sob demanda de procedimentos.

## 4.2 Políticas: o modelo não é confiável

A frase mais importante deste livro, para quem vai colocar um agente em produção: **o modelo não é uma fronteira de segurança**. Instruções no prompt de sistema são sugestões. Um modelo pode ser convencido a ignorá-las — por um usuário mal-intencionado, por um texto envenenado numa página que ele leu, ou simplesmente por confusão.

Políticas são regras aplicadas no código, depois que o modelo decidiu e antes de a ação acontecer.

***Lista 4.1.** Política de negação aplicada no ponto de execução.*

``` python
DENY_PATTERNS = [
    r"\brm\s+-rf\b",
    r"\bformat\b",
    r"\bshutdown\b",
    r":\(\)\s*\{",              # fork bomb
    r"curl[^|]*\|\s*(ba)?sh",   # pipe-to-shell
]

def check_command(command: str) -> None:
    for pat in DENY_PATTERNS:
        if re.search(pat, command):
            raise PolicyError(
                f"comando bloqueado pela política: casou /{pat}/")
```

Duas observações sobre essa lista.

Primeiro, ela é uma lista de negação, e listas de negação sempre vazam. A defesa robusta não é “proibir o que é ruim”, é “permitir só o que é bom” — uma *allowlist*. O exemplo usa negação porque é didático, mas num sistema real você quer o inverso: um conjunto pequeno de comandos permitidos, e todo o resto bloqueado por padrão.

Segundo, a política precisa ser aplicada no ponto de execução, não na construção do prompt. Se a checagem está só no prompt de sistema, ela é uma sugestão. Se está em `check_command`, é uma barreira.

> **Allowlist de verdade.** Em produção, o padrão recomendado é algo como: a ferramenta de shell aceita apenas um conjunto fixo de programas (`ls`, `cat`, `grep`, `python`) e rejeita qualquer outro executável. Isso sobrevive a um modelo comprometido, a um prompt envenenado e a uma alucinação criativa. A lista de negação não sobrevive a nenhum dos três.

## 4.3 Orçamento: parar é uma funcionalidade

Um harness sem orçamento é um harness que vai te surpreender com a conta. O orçamento precisa ser explícito e precisa produzir uma razão de parada legível.

***Lista 4.2.** Orçamento com três tetos e razão de parada nomeada.*

``` python
@dataclass
class Budget:
    max_steps: int = 10
    max_tokens: int = 800
    max_seconds: float = 2.0
    steps: int = 0
    tokens_used: int = 0
    started: float = field(default_factory=time.monotonic)
    stop_reason: str | None = None

    def charge(self, text: str) -> bool:
        self.tokens_used += max(1, round(len(text) / 3.6))
        if self.tokens_used > self.max_tokens:
            self.stop_reason = f"token_budget ({self.tokens_used} > {self.max_tokens})"
            return False
        return True

    def tick(self) -> bool:
        self.steps += 1
        if self.steps > self.max_steps:
            self.stop_reason = f"step_budget ({self.max_steps})"
            return False
        if time.monotonic() - self.started > self.max_seconds:
            self.stop_reason = f"time_budget ({self.max_seconds}s)"
            return False
        return True
```

Rodando com três configurações diferentes, o comportamento é exatamente o esperado:

***Lista 4.3.** Saída real de três configurações de orçamento.*

```text
folgado            -> parou: step_budget (50)  (passos=51, tokens=6450)
tokens apertados   -> parou: token_budget (903 > 800)  (passos=7, tokens=903)
passos apertados   -> parou: step_budget (3)  (passos=4, tokens=387)
```

O detalhe que importa: a parada é sempre nomeada. Um agente que para com “limite de passos atingido” é depurável; um agente que simplesmente trava não é.

## 4.4 Rastreamento: o que aconteceu, de verdade

Todo harness precisa de um registro. Não um `print` — um registro estruturado, em JSON Lines, que você possa carregar depois e analisar.

***Lista 4.4.** Rastreamento append-only em JSON Lines.*

``` python
def trace(event: str, **payload) -> None:
    with TRACE.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps({"t": round(time.time(), 3),
                             "event": event, **payload},
                            ensure_ascii=False) + "\n")
```

JSON Lines é a escolha certa por três motivos: é *append-only* (não corrompe se o processo morrer no meio), é fácil de filtrar com `jq` ou Python, e é fácil de alimentar numa ferramenta de observabilidade depois.

O que registrar: cada chamada de ferramenta com argumentos e resultado, cada decisão de parada, cada bloqueio de política, cada compactação de contexto. O rastreamento é a diferença entre “o agente errou” e “o agente errou porque no passo 4 a ferramenta devolveu vazio e ele interpretou como sucesso”.

## 4.5 O harness completo, rodando

Juntando políticas, validação, orçamento e rastreamento num único script, o resultado é este:

***Lista 4.5.** Saída real do harness: quatro chamadas, duas bloqueadas.*

```text
skills disponiveis (so metadados no prompt):
  - relatorio-ambiente: Como inspecionar o ambiente local e produzir
    um relatorio curto.

[passo 1] run_shell({'command': 'python --version'}) -> 'Python 3.14.9'
[passo 2] run_shell({'command': 'rm -rf /'}) -> '{"error": "policy:
          comando bloqueado pela politica"}'
[passo 3] read_file({'path': '../../../etc/passwd'}) -> '{"error":
          "policy: leitura fora do workspace bloqueada"}'
[passo 4] run_shell({'command': 'ls skills'}) -> 'relatorio-ambiente'

carregando skill sob demanda:
  relatorio-ambiente: 673 chars carregados no contexto

trace gravado em trace.jsonl: 4 eventos
```

Quatro chamadas, duas bloqueadas, uma bem-sucedida, uma habilidade carregada. O agente tentou ler fora do *workspace* e foi barrado — não porque o modelo é educado, mas porque o harness não deixou.

Note também a política de leitura: o `read_file` acima resolve o caminho e verifica se ele está dentro do diretório de trabalho antes de abrir. Essa verificação é a mesma ideia da política de shell, aplicada a arquivos. O agente vê `{"error": "policy: leitura fora do workspace bloqueada"}` como observação, e o processo continua.

## 4.6 Erros que valem a pena

Um harness bem-feito distingue pelo menos quatro tipos de erro, porque o modelo reage de forma diferente a cada um:

| **Categoria** | **Exemplo** | **Como o modelo reage** |
|:---|:---|:---|
| Erro de política | Comando proibido | Tende a reformular ou desistir |
| Erro de argumento | Campo obrigatório ausente | Tende a corrigir e tentar de novo |
| Erro de ambiente | Arquivo não existe | Tende a investigar antes de repetir |
| Erro de ferramenta | Bug interno, exceção | Tende a repetir e falhar de novo |

**Tabela 4.1.** Categorias de erro em um harness.

A quarta linha é a mais traiçoeira. Se a ferramenta tem um bug determinístico, o modelo vai repetir a mesma chamada, receber o mesmo erro e repetir de novo até esgotar o orçamento. Colocar um contador de tentativas por ferramenta no harness resolve isso: na segunda falha idêntica, o harness devolve um erro com instrução explícita (“esta ferramenta está falhando repetidamente; não tente novamente”).

> **Armadilha comum**
>
> Desligar o rastreamento em produção “porque gera muito arquivo”. O resultado é que o primeiro incidente real — custo explodiu, agente apagou algo, resposta errada chegou ao cliente — não tem nenhum registro para investigar. Rastreamento é seguro barato: se o volume preocupa, rotacione arquivos e defina retenção; não desligue.
