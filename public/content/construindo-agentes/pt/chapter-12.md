# Montando o seu agente

> “Construir na ordem certa é a diferença entre depurar um problema por vez e depurar todos de uma vez.”

> **Objetivo**
>
> Consolidar o livro em uma sequência de oito passos verificáveis, do laço com modelo falso ao agente em produção, e fechar com um checklist objetivo de prontidão.

## 12.1 A ordem que funciona

A ordem importa, porque cada peça depende da anterior e é verificável sem a seguinte. É a mesma ordem que organizou este livro.

### 12.1.1 Passo 1 — o laço, com modelo falso

Escreva o laço com um modelo roteirizado (Capítulo [2](book:chapter-02)). Sem rede, sem chave, sem custo. Faça-o funcionar com duas ferramentas. O objetivo é ter certeza de que o formato das mensagens está certo antes de gastar dinheiro.

### 12.1.2 Passo 2 — ferramentas reais, uma de cada vez

Adicione uma ferramenta de verdade (Capítulo [3](book:chapter-03)). Valide os argumentos. Faça os erros virarem observação. Só depois adicione a segunda.

### 12.1.3 Passo 3 — políticas e orçamento

Antes de conectar um modelo real, coloque as barreiras (Capítulo [4](book:chapter-04)). Allowlist, teto de passos, teto de tempo. É mais fácil testar política com modelo determinístico.

### 12.1.4 Passo 4 — rastreamento

Ligue o rastreamento antes de depurar. Você vai precisar dele no primeiro comportamento estranho, e não vai querer adicioná-lo com o bug acontecendo.

### 12.1.5 Passo 5 — modelo real

Troque o modelo falso pela API. O formato já está validado, então os erros que aparecerem serão de comportamento, não de infraestrutura.

***Lista 12.1.** Laço com modelo real (API compatível com OpenAI).*

``` python
def agent_loop(question: str, max_steps: int = 6) -> str:
    messages = [
        {"role": "system",
         "content": "Voce e um agente. Use run_shell para obter fatos reais."},
        {"role": "user", "content": question},
    ]
    for _ in range(max_steps):
        resp = client.chat.completions.create(
            model=MODEL, messages=messages, tools=TOOLS_SPEC)
        msg = resp.choices[0].message
        messages.append(msg.model_dump(exclude_none=True))
        if not msg.tool_calls:
            return msg.content or ""
        for call in msg.tool_calls:
            args = json.loads(call.function.arguments)
            result = run_shell(**args)
            messages.append({"role": "tool",
                             "tool_call_id": call.id,
                             "content": result})
    return "limite de passos atingido"
```

Dois detalhes que mordem. Primeiro, `exclude_none=True` no `model_dump`: se você reenviar campos nulos, alguns provedores rejeitam o *payload*. Segundo, `json.loads(call.function.arguments)` pode falhar — o modelo às vezes emite JSON inválido. Envolva em `try`/`except` e devolva o erro como observação.

### 12.1.6 Passo 6 — habilidades

Adicione o registro de habilidades (Capítulo [6](book:chapter-06)). Comece com uma ou duas. Escreva a seção de armadilhas com cuidado — é a que mais paga.

### 12.1.7 Passo 7 — MCP

Quando uma ferramenta precisar ser compartilhada ou isolada, mova para um servidor MCP (Capítulo [7](book:chapter-07)). O laço não muda.

### 12.1.8 Passo 8 — avaliação

Escreva a suíte antes de ter muitos casos (Capítulo [10](book:chapter-10)). Três casos bem escolhidos valem mais que trinta casos frouxos.

## 12.2 O checklist final

Antes de colocar um agente em uso, verifique:

- O laço tem teto de passos, tempo e tokens?

- Toda ferramenta valida argumentos antes de executar?

- Erros de ferramenta viram observação, nunca exceção?

- As políticas são aplicadas no código, não só no prompt?

- Comandos destrutivos exigem allowlist ou confirmação?

- O rastreamento registra cada chamada com argumentos e resultado?

- Saídas de ferramenta são truncadas na origem?

- O contexto tem compactação com teto e resumo reescrito?

- O objetivo, as restrições e o estado atual são tratados como âncoras?

- Habilidades carregam sob demanda, não no prompt de sistema?

- Existe uma suíte de avaliação que já falhou pelo menos uma vez?

- Resultados de subagentes são verificados por handle, não por relato?

- O agente roda num ambiente com o menor privilégio possível?

Se algum item está em branco, você tem um protótipo. Não é um problema — desde que você saiba disso.

## 12.3 Epílogo

O que este livro tentou mostrar é que um agente não é mágica. É um laço, um conjunto de contratos, e uma disciplina de engenharia em volta.

Como em qualquer sistema de aprendizado de máquina, o código do modelo é só uma fração do sistema total; o resto é a infraestrutura em volta (Sculley et al. 2015). O laço é pequeno o suficiente para caber numa tela e ser entendido por inteiro. Os contratos — o esquema da ferramenta, o formato da mensagem, o *handshake* do MCP — são simples o suficiente para serem escritos à mão. A disciplina — orçamento, política, rastreamento, avaliação — é chata o suficiente para ser esquecida, e é exatamente por isso que ela separa o que funciona do que parece funcionar.

Se você construir o laço com um modelo falso, depois as ferramentas com validação, depois as barreiras, depois o rastreamento, e só então plugar um modelo real, você vai ter um agente que você entende. E um agente que você entende é um agente que você consegue consertar.

O resto é iteração.
