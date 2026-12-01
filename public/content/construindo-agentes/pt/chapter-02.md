# O ciclo do agente

> “Todo agente que funciona é um laço que alguém teve a disciplina de limitar.”

> **Objetivo**
>
> Construir o *agent loop* mínimo em Python, entender cada iteração do ciclo modelo–ação–observação, e provar que o núcleo de um agente não depende de um modelo específico — rodando o laço completo com um modelo roteirizado, sem rede e sem chave de API.

## 2.1 O núcleo em uma tela

O laço do agente é surpreendentemente pequeno. A versão mais honesta dele cabe numa tela e não tem nada de exótico: um `for`, uma chamada de função, um `append` numa lista e um `return`.

***Lista 2.1.** Laço de agente mínimo.*

``` python
def agent_loop(pergunta: str, max_steps: int = 8) -> str:
    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": pergunta},
    ]
    for _ in range(max_steps):
        resposta = modelo(messages, tools=TOOLS_SPEC)
        messages.append(resposta)
        if not resposta.tool_calls:
            return resposta.content          # o modelo decidiu terminar
        for call in resposta.tool_calls:
            resultado = executar(call.name, call.arguments)
            messages.append({"role": "tool",
                             "tool_call_id": call.id,
                             "content": resultado})
    return "limite de passos atingido"
```

Leia de novo. O que faz disso um agente não é a complexidade do código, é o fato de que a decisão de continuar ou parar está no modelo, não no `for`. O `for` apenas impede que o modelo decida continuar para sempre.

## 2.2 O ciclo, passo a passo

Vale destrinchar o que acontece em cada iteração, porque cada detalhe vira um problema de engenharia mais adiante no livro.

1.  **Montagem do contexto.** O harness pega o histórico de mensagens e envia ao modelo junto com a lista de ferramentas disponíveis. Esse envio é o ponto onde o custo acontece: tudo o que está no histórico é cobrado de novo, a cada passo.

2.  **Decisão do modelo.** O modelo devolve uma de duas coisas: texto final (terminou) ou uma lista de chamadas de ferramenta (quer agir). Alguns modelos devolvem as duas juntas — texto e chamadas — e o laço precisa saber o que fazer com isso.

3.  **Execução.** Para cada chamada, o harness valida os argumentos, aplica políticas, executa e captura o resultado. Erros não podem derrubar o laço: viram texto de resultado.

4.  **Observação.** O resultado entra no histórico como uma mensagem de papel `tool`, amarrada ao `id` da chamada. É assim que o modelo “vê” o que aconteceu.

5.  **Repetição.** Volta ao passo 1. O histórico cresceu. O custo cresceu. O contexto cresceu.

O passo 5 é onde os agentes morrem na prática. Um laço que funciona em três passos pode estourar a janela de contexto em trinta. O Capítulo [5](book:chapter-05) trata disso em detalhe.

> **O papel `tool` não é decorativo.** Na API de ferramentas, o resultado de uma chamada *precisa* voltar com o mesmo `id` da chamada que o originou. É esse vínculo que permite ao modelo saber qual resultado corresponde a qual pedido, especialmente quando ele pede três ferramentas no mesmo passo. Um resultado sem `id` — ou com `id` errado — é aceito por alguns provedores e rejeitado por outros, e o erro é difícil de diagnosticar porque o laço “funciona” mas o modelo ignora o dado.

## 2.3 Por que o laço precisa de um teto

Sem `max_steps`, um agente pode entrar em ciclo: chama a ferramenta, não gosta do resultado, chama de novo, não gosta, chama de novo. Isso não é um bug do modelo — é um comportamento esperado de um sistema que está tentando resolver algo e não encontra o que procura.

O teto é o que transforma um possível travamento em um erro tratável. E o mesmo vale para tempo e para custo. Um laço bem-feito tem pelo menos três tetos: passos, tempo de parede e tokens (ou dinheiro). O princípio entra aqui e é detalhado no Capítulo [4](book:chapter-04): **todo laço precisa de um limite externo que não depende do modelo.**

## 2.4 O laço mínimo, rodando

Para provar que o núcleo não depende de API, o exemplo a seguir usa um “modelo” roteirizado — uma função que decide com base no histórico. É o mesmo laço, com a chamada de rede trocada por uma decisão determinística.

***Lista 2.2.** Modelo roteirizado: substitui a API por uma decisão sobre o histórico.*

``` python
def fake_model(messages):
    n_tool_msgs = sum(1 for m in messages if m.role == "tool")
    if n_tool_msgs == 0:
        return Message(role="assistant",
                       content="Vou verificar a versao do Python.",
                       tool_calls=[{"id": "c1", "name": "run_shell",
                                    "arguments": {"command": "python --version"}}])
    if n_tool_msgs == 1:
        return Message(role="assistant",
                       content="Agora o diretorio atual.",
                       tool_calls=[{"id": "c2", "name": "run_shell",
                                    "arguments": {"command": "pwd"}}])
    last = [m for m in messages if m.role == "tool"][-1].content
    return Message(role="assistant", content=f"Pronto. Ultimo dado: {last}")
```

Executando esse laço com a ferramenta `run_shell` registrada, a saída é a seguinte:

***Lista 2.3.** Saída real do laço com modelo roteirizado.*

```text
=== AGENT LOOP ===
[passo 1] assistant: Vou verificar a versao do Python.
  [tool] run_shell({'command': 'python --version'}) -> 'Python 3.14.9'
[passo 2] assistant: Agora o diretorio atual.
  [tool] run_shell({'command': 'pwd'}) -> '/c/Users/gigi/Documents/.../exemplos'
[passo 3] assistant: Pronto. Ultimo dado observado: /c/Users/gigi/...
=== FINAL ===
Pronto. Ultimo dado observado: /c/Users/gigi/Documents/.../exemplos
```

Três passos, duas ferramentas, um resultado. O histórico final tem sete mensagens: *system*, *user*, e três pares *assistant*/*tool* intercalados, terminando com o *assistant* que respondeu. (No exemplo acima, dois pares, porque as duas chamadas foram feitas em passos separados.)

Note o que o agente fez no passo 3: ele não “sabia” o diretório — ele **observou**. Essa distinção entre saber e observar é o que separa um chatbot de um agente. O modelo não tem acesso ao seu sistema de arquivos; ele tem acesso à ferramenta, e o resultado da ferramenta volta para o contexto dele como texto.

## 2.5 O que o modelo realmente vê

Uma dúvida comum de quem está começando: como o modelo sabe que a ferramenta existe? A resposta é simples e importa para o resto do livro: ele não sabe. Ele é *informado*, em cada chamada, por uma lista de especificações.

***Lista 2.4.** Especificação de ferramenta enviada ao modelo (formato compatível com OpenAI).*

``` python
TOOLS_SPEC = [{
    "type": "function",
    "function": {
        "name": "run_shell",
        "description": "Roda um comando de shell e devolve a saida.",
        "parameters": {
            "type": "object",
            "properties": {
                "command": {"type": "string",
                            "description": "comando a executar"}
            },
            "required": ["command"],
        },
    },
}]
```

O modelo nunca vê o código da função. Ele vê o nome, a descrição e o esquema — o formato padronizado pela indústria para chamada de funções (OpenAI 2024). É por isso que a descrição importa tanto quanto a implementação — e é o assunto do Capítulo [3](book:chapter-03).

## 2.6 Quando o modelo responde texto *e* pede ferramentas

Um detalhe prático que morde cedo: alguns modelos devolvem, no mesmo turno, uma mensagem de texto e uma ou mais chamadas de ferramenta. O que o laço faz com isso?

A resposta correta é: **executa as ferramentas e não devolve o texto ao usuário**. O texto é uma narração do plano, não a resposta final. Se você devolver o texto ao usuário nesse momento, o usuário recebe “Vou verificar a versão do Python” e nada mais — a resposta final nunca chega.

> **Armadilha comum**
>
> Tratar `msg.content` como resposta final sempre que ele não é vazio. A condição de parada correta é `if not msg.tool_calls`, não `if msg.content`. Um modelo que narra antes de agir produz `content` não vazio em todos os passos, e o laço termina no primeiro — antes de qualquer ferramenta rodar.
