# Ferramentas: o contrato entre modelo e mundo

> “A ferramenta é a única coisa que separa uma opinião de um fato.”

> **Objetivo**
>
> Entender por que o esquema de uma ferramenta é uma interface e não documentação, implementar validação de argumentos que sobrevive a um modelo alucinado, e garantir que nenhum erro de ferramenta derrube o laço.

## 3.1 Três coisas em volta de uma função

Uma ferramenta é uma função Python com três coisas em volta: um nome, uma descrição e um esquema de argumentos. O modelo nunca vê o código. Ele vê apenas esse contrato — e é por isso que a descrição importa tanto quanto a implementação.

Há uma tentação de tratar o esquema como formalidade. Não é. O esquema é o que o modelo usa para decidir *se* chama a ferramenta e *como* preenche os argumentos. Um esquema frouxo produz chamadas erradas; um esquema apertado produz chamadas certas.

| **Esquema** | **Efeito provável** |
|:---|:---|
| `{"query": {"type": "string"}}` | O modelo inventa formatos de busca diferentes a cada passo |
| `{"query": {"type": "string", "description": "termo de busca, sem operadores"}, "limit": {"type": "integer", "minimum": 1, "maximum": 20}}` | O modelo usa um formato estável e respeita o limite |

**Tabela 3.1.** Efeito do aperto do esquema sobre o comportamento do modelo.

O segundo esquema não é “mais bonito”. Ele elimina uma classe inteira de falhas antes que elas aconteçam.

## 3.2 Validação antes da execução

O modelo é uma fonte de entrada não confiável. Ele pode omitir um campo obrigatório, mandar string onde se espera inteiro, ou inventar um campo que não existe. Validar antes de executar não é paranoia — é o que impede que uma alucinação vire um `TypeError` no meio do seu processo.

***Lista 3.1.** Validação de argumentos: rejeita faltantes *e* extras.*

``` python
def validate_args(schema: dict, args: dict) -> None:
    for req in schema.get("required", []):
        if req not in args:
            raise PolicyError(f"argumento obrigatório ausente: {req}")
    for key, value in args.items():
        spec = schema.get("properties", {}).get(key)
        if spec is None:
            raise PolicyError(f"argumento não declarado no schema: {key}")
        if spec.get("type") == "string" and not isinstance(value, str):
            raise PolicyError(f"{key} deveria ser string, "
                              f"veio {type(value).__name__}")
```

Repare na segunda checagem: rejeitar campos não declarados. Parece rígido demais, mas é uma defesa importante. Modelos às vezes “enriquecem” a chamada com campos extras que parecem inofensivos — e que, numa ferramenta mal escrita, acabam virando parâmetros de comportamento.

> **Por que não usar só `pydantic`.** Você pode, e deve, em ferramentas complexas. O exemplo acima existe para mostrar o que a biblioteca faz por você: verificar presença de obrigatórios, tipo de cada campo e ausência de campos extras. Se você usa `pydantic` sem saber o que ele valida, quando ele deixar passar algo você não saberá se é bug seu ou configuração.

## 3.3 Erros viram observação, não exceção

A regra de ouro de uma ferramenta dentro de um agente: **nunca deixe uma exceção matar o laço.**

***Lista 3.2.** Execução de ferramenta: todo erro volta como resultado.*

``` python
def execute(name: str, args: dict) -> str:
    tool = TOOLS.get(name)
    if tool is None:
        return json.dumps({"error": f"ferramenta desconhecida: {name}"})
    try:
        validate_args(tool["schema"], args)
        return tool["fn"](**args)
    except PolicyError as exc:
        return json.dumps({"error": f"policy: {exc}"})
    except Exception as exc:
        return json.dumps({"error": f"{type(exc).__name__}: {exc}"})
```

O motivo é simples e profundo: o agente pode se recuperar de um erro que ele consegue ver, mas não de um erro que derruba o processo. Se a ferramenta falha e o erro volta como observação, o modelo pode tentar outra abordagem. Se o processo morre, não há agente nenhum.

Duas escolhas de projeto embutidas nesse código merecem atenção.

Primeiro, o erro é serializado em JSON. Isso dá ao modelo uma estrutura previsível (`{"error": "..."}`) em vez de texto solto, e facilita a inspeção no rastreamento.

Segundo, o `except Exception` é amplo de propósito. Uma ferramenta pode falhar por qualquer motivo — arquivo inexistente, timeout de rede, permissão negada, bug genuíno. O laço não precisa saber qual; precisa que o erro volte para o modelo e que o processo continue.

## 3.4 Truncar a saída na origem

Há um problema silencioso que atinge todo agente que executa comandos: uma ferramenta que devolve um log inteiro de 200 KB está pagando por 200 KB *em cada passo seguinte, para sempre*. O custo não é o de uma chamada; é o de todas as chamadas futuras daquela sessão.

***Lista 3.3.** Truncamento na origem.*

``` python
def run_shell(command: str) -> str:
    p = subprocess.run(command, shell=True, capture_output=True,
                       text=True, timeout=30)
    out = (p.stdout + p.stderr).strip()
    return out[:2000] if out else f"(sem saida, exit={p.returncode})"
```

O limite de 2000 caracteres é arbitrário; o importante é que exista. Um bom truncamento diz que truncou — algo como `out[:2000] + "`\
`n...[truncado]"`[^1] — para que o modelo saiba que está vendo um fragmento e possa pedir algo mais específico.

> **Armadilha comum**
>
> Truncar no lado do harness, depois que a ferramenta já produziu a string inteira. Funciona para o contexto, mas não para a memória: uma ferramenta que lê um arquivo de 50 MB ainda aloca 50 MB antes de você cortar. Truncar na origem — com `head`, com `limit` de SQL, com leitura em blocos — é a única forma que resolve as duas coisas.

## 3.5 Nome, descrição e o que o modelo faz com eles

Vale um exercício mental. Se você tem duas ferramentas:

- `buscar(texto: str)` — “busca”

- `buscar_documentos(consulta: str, limite: int = 5)` — “Busca documentos indexados pelo título e pelo corpo. Devolve até `limite` resultados ordenados por relevância. Não busca na web.”

O segundo é escolhido com muito mais precisão, mesmo que a implementação seja parecida. Três razões:

1.  **O nome descreve o domínio.** `buscar_documentos` diz o que está sendo buscado; `buscar` não diz nada.

2.  **A descrição delimita o escopo.** “Não busca na web” evita que o modelo tente usar a ferramenta para notícias.

3.  **O padrão é explícito.** `limite=5` no esquema reduz a chance de o modelo inventar um valor.

## 3.6 Uma nota sobre ferramentas que devolvem binário

Se a ferramenta produz imagem, áudio ou PDF, o resultado não pode ser texto puro. Os protocolos modernos (incluindo o MCP, no Capítulo [7](book:chapter-07)) suportam blocos de conteúdo tipados: `text`, `image`, `resource`. A regra prática é devolver *referência* em vez de conteúdo sempre que possível — o caminho do arquivo e um resumo do que ele contém — e só embutir o binário quando o modelo precisar de fato processá-lo. Um PDF de 10 MB no histórico do agente é 10 MB reenviados em cada passo.

[^1]: Em `minted`, o texto literal dentro da string aparece como está; na ferramenta real, a sequência é a barra invertida seguida de `n`.
