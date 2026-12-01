# Orquestração: agentes que chamam agentes

> “O subagente mente. Não por maldade — por otimismo.”

> **Objetivo**
>
> Entender quando vale a pena hierarquizar agentes, implementar um subagente com contexto isolado, e construir o mecanismo de verificação por *handle* que impede que o pai confie no relato do filho.

## 8.1 Por que hierarquizar

Um único agente com muitas ferramentas começa a ficar confuso. A solução é hierarquia: um agente coordenador que delega partes do trabalho a subagentes, cada um com contexto isolado e ferramentas específicas.

O ganho é real. Um subagente com contexto próprio não carrega o histórico do pai, o que mantém o custo baixo e o foco alto. Um subagente com ferramentas restritas não pode fazer o que não deve.

O risco também é real, e é específico: **o subagente mente.** Não por maldade — por otimismo. Ele relata sucesso quando fez o que achou que era sucesso. Se o pai confia no relato, o sistema inteiro fica sobre uma base falsa.

## 8.2 Contexto isolado

A implementação mais simples é um processo separado com um *brief* em JSON. O subagente não vê o histórico do pai; vê apenas o que foi passado.

***Lista 8.1.** Subagente como processo isolado com brief em JSON.*

``` python
CHILD = '''
import hashlib, json, sys
from pathlib import Path

brief = json.loads(sys.argv[1])
out = Path(brief["out"])
lines = [f"item {i}: ok" for i in range(1, brief["n"] + 1)]
out.write_text("\\n".join(lines), encoding="utf-8")
digest = hashlib.sha256(out.read_bytes()).hexdigest()
print(json.dumps({"path": str(out), "sha256": digest,
                  "lines": len(lines)}))
'''

def run_subagent(brief: dict) -> dict:
    p = subprocess.run([sys.executable, "-c", CHILD, json.dumps(brief)],
                       capture_output=True, text=True, timeout=60)
    if p.returncode != 0:
        raise RuntimeError(f"subagente falhou: {p.stderr[-500:]}")
    return json.loads(p.stdout.strip().splitlines()[-1])
```

O *brief* precisa ser autocontido. Um subagente não herda o contexto do pai — isso é o ponto. Se o *brief* diz “gere o relatório” e não diz o formato, o subagente vai inventar um formato.

## 8.3 O handle verificável

A solução para o relato otimista é exigir um *handle* que o pai possa verificar de forma independente.

***Lista 8.2.** Verificação independente do resultado do subagente.*

``` python
def verify(handle: dict) -> bool:
    """O pai NÃO confia no relato: recalcula o hash do arquivo."""
    path = Path(handle["path"])
    if not path.exists():
        return False
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    n_lines = len(path.read_text(encoding="utf-8").splitlines())
    return actual == handle["sha256"] and n_lines == handle["lines"]
```

O subagente devolve caminho, hash e contagem. O pai recalcula. Rodando:

***Lista 8.3.** Saída real: verificação e prova negativa.*

```text
handle devolvido pelo subagente: {'path': '.../relatorio.txt',
  'sha256': '48221a38...', 'lines': 5}
verificacao independente do pai: PASSOU
handle forjado: rejeitado (correto)
```

A segunda linha é a que prova que a verificação funciona: um *handle* com hash inventado é rejeitado. Sem essa prova negativa, você tem uma verificação que talvez não verifique nada.

> **Verificações mais fortes que hash.** Hash garante integridade, não correção: um arquivo errado, mas consistente, passa. Para tarefas com resultado verificável de fato, prefira verificar a propriedade que importa — número de linhas válidas, soma correta, esquema respeitado — ou rodar um validador. O hash é o mínimo; a asserção semântica é o ideal.

## 8.4 Paralelismo

Subagentes independentes podem rodar ao mesmo tempo. O ganho é de latência, não de custo: os tokens são os mesmos, mas o relógio anda menos.

***Lista 8.4.** Subagentes em paralelo com verificação.*

``` python
from concurrent.futures import ThreadPoolExecutor

briefs = [{"out": f"parte_{i}.txt", "n": 5} for i in range(4)]
with ThreadPoolExecutor(max_workers=4) as pool:
    handles = list(pool.map(run_subagent, briefs))

falhas = [h for h in handles if not verify(h)]
print(f"{len(handles) - len(falhas)}/{len(handles)} verificados")
```

A verificação continua obrigatória: paralelismo aumenta a chance de um subagente falhar silenciosamente, porque você está olhando menos.

## 8.5 Quando não orquestrar

Orquestração tem custo: mais chamadas, mais latência, mais lugares para o erro se esconder. A regra prática:

- **Um agente**, quando a tarefa é uma sequência de passos com ferramentas comuns.

- **Subagentes**, quando há partes independentes que podem rodar em paralelo, ou quando o volume de contexto de uma parte poluiria o resto.

- **Orquestração profunda**, quase nunca. Três níveis de agentes é o ponto em que você perde a capacidade de depurar.

> **Armadilha comum**
>
> Criar um subagente para cada ferramenta “por organização”. Cada subagente tem overhead de contexto, de orquestração e de verificação. A conta fecha quando o subagente resolve uma parte *substancial* e independente do trabalho — não quando ele apenas encapsula uma chamada.
