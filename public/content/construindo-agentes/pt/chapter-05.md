# Contexto: a memória que custa dinheiro

> “O histórico de uma conversa é o único ativo de um agente que só cresce.”

> **Objetivo**
>
> Entender por que o custo de um agente cresce mais rápido que o número de passos, medir tokens de forma honesta, e implementar compactação de contexto com janela deslizante e resumo reescrito — a versão que converge em vez de crescer para sempre.

## 5.1 O custo quadrático

Toda conversa com um modelo é *stateless* do lado do provedor: você reenvia o histórico inteiro a cada passo. Isso significa que o custo de um agente cresce de forma aproximadamente quadrática com o número de passos, porque cada passo reenvia tudo o que veio antes.

Um exemplo concreto. Suponha que cada passo acrescenta $c$ tokens ao histórico. No passo 1, você envia $c$. No passo 2, envia $2c$. No passo $n$, envia $nc$. O total é:

$$
\text{total} = c\sum_{k=1}^{n} k = c\,\frac{n(n+1)}{2}
$$

Para $n = 30$ passos, isso é 465 unidades de $c$ — não 30. Um agente de trinta passos não custa trinta vezes um de um passo; custa quinze vezes mais que o linear.

Compreender isso muda o design. O objetivo deixa de ser “fazer menos chamadas” e passa a ser “fazer cada chamada carregar menos coisa”.

## 5.2 Medindo antes de otimizar

Antes de decidir como economizar, meça — com o tokenizador do próprio modelo, quando disponível (OpenAI 2023). E meça de verdade: estimativas de “4 caracteres por token” erram bastante, especialmente com código, acentos e português.

***Lista 5.1.** Contagem de tokens com fallback explícito.*

``` python
def count_tokens(text: str) -> tuple[int, str]:
    try:
        import tiktoken
        enc = tiktoken.get_encoding("cl100k_base")
        return len(enc.encode(text)), "tiktoken/cl100k"
    except Exception:
        return max(1, round(len(text) / 3.6)), \
               "heuristica ~3.6 chars/token (ESTIMATIVA)"
```

A regra que o código implementa é importante: se você não consegue medir, diga que está estimando. Nunca apresente uma estimativa como medição.

> **Sobre o fator 3.6.** Texto em português com acentuação fica próximo de 3,5 a 4 caracteres por token em vocabulários modernos; código Python tende a ficar próximo de 3,2 a 3,6, porque pontuação e indentação consomem tokens. O fator é uma média e não serve para decisões de precisão — serve para ordem de grandeza. Para precisão, use o tokenizador do modelo que você está usando.

## 5.3 Três estratégias de compactação

Quando o histórico cresce além do orçamento, há três famílias de solução.

**Truncar.** Descartar as mensagens mais antigas. Simples, barato e brutal: você perde o começo da conversa, que muitas vezes contém o objetivo.

**Janela deslizante com resumo.** Manter as $N$ mensagens mais recentes e substituir o resto por um resumo. É o que a maioria dos harnesses sérios faz.

**Sumarização hierárquica.** Resumir resumos. Útil para sessões muito longas, caro e propenso a deriva.

A implementação ingênua da janela deslizante tem um defeito sutil: se cada compactação *empilha* um novo resumo, o contexto não converge — ele vira uma pilha de resumos que cresce para sempre. A correção é reescrever o resumo, não acrescentar.

## 5.4 A versão ingênua, e o que ela revela

A Lista [5.2](#5-4-a-versão-ingênua-e-o-que-ela-revela) mostra a implementação que parece certa e não é.

***Lista 5.2.** Compactação que empilha resumos (o antipadrão).*

``` python
def compact(self) -> None:
    system = [m for m in self.messages if m.role == "system"]
    rest = [m for m in self.messages if m.role != "system"]
    if len(rest) <= self.keep_recent:
        return
    old, recent = rest[:-self.keep_recent], rest[-self.keep_recent:]
    facts = [m.content[:60] for m in old if m.role == "tool"]
    summary = f"[resumo de {len(old)} msgs] fatos: " + " | ".join(facts[-3:])
    self.summaries.append(summary)          # <- empilha
    self.messages = system + [Msg("system", summary)] + recent
```

Rodando oito passos, o histórico final é isto:

***Lista 5.3.** Saída real da compactação ingênua: a pilha de resumos cresce.*

```text
system: Voce e um agente de diagnostico.
system: [resumo de 4 msgs] fatos: resultado 1: item 1 esta ok, latencia 12ms,
system: [resumo de 2 msgs] fatos: resultado 3: item 3 esta ok, latencia 12ms,
system: [resumo de 1 msgs] fatos:
system: [resumo de 1 msgs] fatos: resultado 4: item 4 esta ok, latencia 12ms,
system: [resumo de 1 msgs] fatos:
system: [resumo de 1 msgs] fatos: resultado 5: item 5 esta ok, latencia 12ms,
...
```

Nove resumos depois de oito passos. O contexto não convergiu; ele mudou de forma. Em vez de crescer com o conteúdo original, cresce com os resumos do conteúdo original.

## 5.5 A versão que converge

A correção é reescrever o resumo e dar a ele um teto. Com o teto, o contexto converge.

***Lista 5.4.** Compactação com resumo reescrito e limitado.*

``` python
SUMMARY_CAP = 200  # chars — o resumo nunca passa disso

def compact(self) -> None:
    if len(self.recent) <= self.keep_recent:
        return
    leaving, self.recent = (self.recent[:-self.keep_recent],
                            self.recent[-self.keep_recent:])
    facts = [m.content[:40].replace("\n", " ")
             for m in leaving if m.role == "tool"]
    merged = "; ".join(filter(None, [self.summary] + facts))
    self.summary = merged[-SUMMARY_CAP:]   # teto: descarta o mais antigo
    self.compactions += 1
```

Rodando vinte passos com esse compactador:

***Lista 5.5.** Saída real: o contexto estabiliza.*

```text
passo  4: recentes=3 resumo= 82ch ~ 70 tok  compactacoes=1
passo  8: recentes=3 resumo=200ch ~100 tok  compactacoes=4
passo 12: recentes=3 resumo=200ch ~100 tok  compactacoes=8
passo 16: recentes=3 resumo=200ch ~100 tok  compactacoes=12
passo 20: recentes=3 resumo=200ch ~100 tok  compactacoes=16
```

O resumo estabiliza em 200 caracteres. O contexto para de crescer. É isso que você quer.

> **Armadilha comum**
>
> Achar que uma janela deslizante é suficiente. Sem teto no resumo e sem truncamento das saídas de ferramenta, o contexto ainda cresce — devagar, mas cresce. Duas medidas, juntas, resolvem: truncar na origem (Capítulo [3](book:chapter-03)) e limitar o resumo. Nenhuma das duas sozinha basta.

## 5.6 O que nunca pode ser compactado

Há coisas que não podem sair do contexto, por mais que ele cresça:

- **O objetivo original** — o que o usuário pediu. Sem ele, o agente perde o rumo.

- **As restrições** — o que é proibido. Sem elas, o agente pode violar uma política que estava explícita.

- **O estado atual da tarefa** — o que já foi feito, o que falta. Sem ele, o agente repete trabalho.

Um bom compactador trata esses três como âncoras e compacta só o meio. Na prática, isso significa nunca incluir na parte “descartável” as mensagens de *system* e a primeira mensagem de *user*.
