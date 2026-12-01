# MCP: um protocolo para ferramentas

> “Separar o agente da ferramenta é o que permite que ela tenha dono, permissão e versão.”

> **Objetivo**
>
> Implementar um servidor e um cliente do Model Context Protocol do zero, em JSON-RPC sobre stdio, entender o handshake de três passos e usar o SDK oficial. Ao final, o leitor tem uma ferramenta que roda em outro processo e é chamada pela mesma interface de antes.

## 7.1 Por que separar ferramenta de processo

Até aqui, as ferramentas moraram no mesmo processo do agente. Isso funciona até você querer que duas pessoas usem a mesma ferramenta, ou que a ferramenta seja escrita em outra linguagem, ou que ela tenha acesso a um sistema que você não quer expor ao processo do agente.

O Model Context Protocol — MCP — resolve isso com um protocolo de mensagens (Anthropic 2024). A ideia central: o agente (cliente) e a ferramenta (servidor) são processos separados que conversam por JSON-RPC 2.0 (JSON-RPC Working Group 2013).

| **Ganho** | **Consequência prática** |
|:---|:---|
| Reuso | Uma ferramenta MCP serve a qualquer cliente: o seu agente, o editor de outra pessoa, um app de terceiros |
| Isolamento | O servidor roda com outras permissões: um servidor que só lê um diretório não pode escrever em outro |
| Linguagem | O servidor pode ser escrito em TypeScript, Go, Rust — o protocolo é JSON |
| Composição | O harness descobre ferramentas em tempo de execução, sem recompilar |

**Tabela 7.1.** O que a separação de processo compra.

## 7.2 O transporte

O MCP define dois transportes principais: `stdio`, onde o servidor é um subprocesso e a conversa acontece por *stdin*/*stdout*, e HTTP, onde o servidor é um serviço de rede. O `stdio` é o mais comum para ferramentas locais, e é o que vamos construir.

O formato é uma mensagem JSON por linha:

***Lista 7.1.** Formato do transporte: JSON por linha.*

```text
{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {...}}
{"jsonrpc": "2.0", "id": 1, "result": {...}}
```

## 7.3 O handshake de três passos

Toda conversa MCP começa com um handshake. Ele existe para que cliente e servidor concordem sobre versão de protocolo e capacidades antes de trocar qualquer coisa.

1.  O cliente envia `initialize` com a versão de protocolo que suporta.

2.  O servidor responde com a versão que aceita e as capacidades que oferece (`tools`, `resources`, `prompts`).

3.  O cliente envia `notifications/initialized` — uma notificação, sem `id`, que não espera resposta.

Só depois disso o cliente pode chamar `tools/list`.

## 7.4 Um servidor MCP do zero

Sem SDK, sem dependências. Apenas JSON, *stdin* e *stdout*.

***Lista 7.2.** Roteamento de métodos de um servidor MCP mínimo.*

``` python
def handle(req: dict) -> dict | None:
    method = req.get("method")
    rid = req.get("id")
    params = req.get("params") or {}

    if method == "initialize":
        return {"jsonrpc": "2.0", "id": rid, "result": {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": "demo-mcp", "version": "0.1.0"},
        }}
    if method == "notifications/initialized":
        return None  # notificação: sem resposta
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}}
    if method == "tools/call":
        result = call_tool(params.get("name"),
                           params.get("arguments") or {})
        return {"jsonrpc": "2.0", "id": rid, "result": result}
    return {"jsonrpc": "2.0", "id": rid,
            "error": {"code": -32601,
                      "message": f"Method not found: {method}"}}
```

O laço principal é trivial: lê uma linha, faz o *parse*, chama `handle`, escreve a resposta se houver.

***Lista 7.3.** Laço principal do servidor.*

``` python
def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as exc:
            resp = {"jsonrpc": "2.0", "id": None,
                    "error": {"code": -32700, "message": str(exc)}}
        else:
            resp = handle(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()
```

O `flush()` não é opcional. Sem ele, o cliente fica esperando uma resposta que está presa no *buffer*.

> **Armadilha comum**
>
> Esquecer o `flush()` e concluir que “o MCP travou”. O sintoma é um cliente parado indefinidamente na primeira chamada, enquanto o servidor está saudável e já escreveu a resposta — no buffer. Em `stdio`, cada resposta precisa de `flush()` explícito.

## 7.5 O cliente

Do outro lado, o cliente sobe o servidor como subprocesso e conversa com ele. Este é exatamente o papel do harness.

***Lista 7.4.** Cliente MCP com tratamento de EOF.*

``` python
class MCPClient:
    def __init__(self, command: list[str]) -> None:
        self.proc = subprocess.Popen(
            command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, text=True, encoding="utf-8", bufsize=1)
        self._id = 0

    def request(self, method: str, params: dict | None = None) -> dict:
        self._id += 1
        self._send({"jsonrpc": "2.0", "id": self._id,
                    "method": method, "params": params or {}})
        line = self.proc.stdout.readline()
        if not line:
            err = self.proc.stderr.read()
            raise RuntimeError(f"servidor morreu sem responder. "
                               f"stderr={err}")
        resp = json.loads(line)
        if "error" in resp:
            raise RuntimeError(f"erro JSON-RPC {resp['error']['code']}: "
                               f"{resp['error']['message']}")
        return resp["result"]
```

A checagem `if not line` é a parte que as pessoas esquecem. Um servidor que morre no meio de uma chamada não devolve erro — devolve EOF. Se você não tratar, o cliente trava para sempre esperando uma resposta que nunca vem.

## 7.6 A conversa completa

Rodando cliente e servidor juntos:

***Lista 7.5.** Saída real: handshake, descoberta, chamada, erro e encerramento.*

```text
1. initialize -> {"protocolVersion": "2024-11-05",
                  "capabilities": {"tools": {"listChanged": false}},
                  "serverInfo": {"name": "demo-mcp", "version": "0.1.0"}}
2. notifications/initialized enviada (sem resposta esperada)
3. tools/list -> ['somar', 'listar_arquivos']
   - somar: Soma dois numeros inteiros.
   - listar_arquivos: Lista arquivos do workspace, um por linha.
4. tools/call somar -> 42 | isError = False
5. tools/call listar_arquivos -> probe_agent.py, probe_harness.py, ...
6. metodo invalido -> erro JSON-RPC -32601: Method not found: tools/nao_existe
7. servidor encerrado, exit = 0
```

Sete linhas, e todo o ciclo está coberto: handshake, descoberta, chamada, erro de método, encerramento limpo.

## 7.7 A mesma ferramenta, dois transportes

O ponto que faz o MCP valer a pena: o laço não sabe a diferença. Ele vê nome, esquema e uma função que devolve string.

***Lista 7.6.** Função local e adaptador MCP com a mesma interface.*

``` python
# Transporte A: função local no mesmo processo
def somar_local(a: int, b: int) -> str:
    return str(a + b)

# Transporte B: servidor MCP em outro processo
with MCPToolAdapter([sys.executable, "probe_mcp_server.py"]) as mcp:
    print(mcp.call("somar", {"a": 20, "b": 22}))
```

Rodando os dois:

***Lista 7.7.** Saída real: mesmo resultado, transportes diferentes.*

```text
A) tool local: 42
B) tools do MCP: ['somar', 'listar_arquivos']
B) tools/call somar: 42
B) schema traduzivel para o modelo: {"type": "object",
   "properties": {"a": {"type": "integer"}, "b": {"type": "integer"}},
   "required": ["a", "b"]}
```

Isso é o que torna MCP útil: o transporte muda, o laço não.

## 7.8 Com o SDK oficial

Escrever o protocolo na mão é didático, mas em produção você usa o SDK (Model Context Protocol 2026). Ele deriva o esquema dos *type hints* e da *docstring*.

***Lista 7.8.** Servidor MCP com o SDK (mcp 2.x).*

``` python
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("demo-sdk", version="0.1.0")

@mcp.tool()
def somar(a: int, b: int) -> int:
    """Soma dois numeros inteiros."""
    return a + b

@mcp.tool()
def contar_linhas(path: str) -> int:
    """Conta as linhas de um arquivo do workspace."""
    return len((Path(__file__).parent / path)
               .read_text(encoding="utf-8").splitlines())

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Note a mudança de API: em `mcp` 2.x, `FastMCP` foi renomeado para `MCPServer`, importado de `mcp.server.mcpserver`. Código antigo que faz `from mcp.server.fastmcp import FastMCP` falha com uma mensagem explícita pedindo a migração. Vale saber que existe, porque metade dos tutoriais na internet ainda usa a API antiga.

O esquema que o SDK gera a partir dos *type hints* é exatamente o que o modelo precisa:

***Lista 7.9.** Esquema derivado automaticamente dos type hints.*

```text
tool: somar | Soma dois numeros inteiros. |
  schema: {"properties": {"a": {"title": "A", "type": "integer"},
                          "b": {"title": "B", "type": "integer"}},
           "required": ["a", "b"], "type": "object"}
```

E a validação de entrada é automática — mandar `{"a": "x"}` devolve `is_error: True` com a mensagem do *pydantic*, em vez de estourar no seu código.

> **Armadilha comum**
>
> Publicar um servidor MCP que escreve mensagens de *log* em `stdout`. Em `stdio`, *stdout* é o canal do protocolo: um `print()` de depuração quebra o *parse* do cliente. *Log* vai para `stderr`, sempre.
