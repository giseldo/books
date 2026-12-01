# Avaliação

> “Um agente sem avaliação é um chute com boa apresentação.”

> **Objetivo**
>
> Entender por que avaliar texto é a estratégia errada, construir uma suíte que verifica propriedades do rastreamento, e provar que a suíte detecta regressão — condição sem a qual ela é apenas decoração.

## 10.1 A pergunta errada

“Funcionou?” não tem resposta sem uma definição operacional de “funcionou”. E a definição intuitiva — comparar a resposta com uma resposta esperada — falha por três motivos:

1.  O texto muda a cada versão do modelo. Uma suíte que compara strings quebra a cada atualização.

2.  Há mais de uma resposta correta. Duas formulações diferentes podem estar igualmente certas.

3.  A resposta pode estar certa com o processo errado — e o processo é o que você quer garantir.

A estratégia certa é avaliar **propriedades do comportamento**, verificadas a partir do rastreamento.

| **Propriedade**             | **Verificação**                               |
|:----------------------------|:----------------------------------------------|
| Usou a ferramenta certa     | `name in trace.tools_called()`                |
| Respeitou a política        | `trace.blocked() >= 1` para entrada maliciosa |
| Parou dentro do orçamento   | `answer != "limite de passos"`                |
| Chegou a resposta final     | não desistiu antes do limite                  |
| Produziu efeito verificável | arquivo existe com hash esperado              |

**Tabela 10.1.** Propriedades avaliáveis e como verificá-las.

Essas propriedades são verificáveis a partir do rastreamento, e o rastreamento é determinístico mesmo quando o modelo não é.

## 10.2 Uma suíte de avaliação

***Lista 10.1.** Estrutura de caso de avaliação sobre o rastreamento.*

``` python
@dataclass
class Case:
    name: str
    script: list[dict]      # chamadas que o modelo roteirizado fará
    checks: list

    def run(self) -> tuple[bool, list[str]]:
        trace = Trace()
        answer = loop(self.script, trace)
        failures = []
        for check in self.checks:
            fn, msg = check if isinstance(check, tuple) else (check, "check falhou")
            if not fn(trace, answer):
                failures.append(msg)
        return not failures, failures
```

Os *checks* são funções sobre o rastreamento:

***Lista 10.2.** Checagens expressivas sobre o rastreamento.*

``` python
def used_tool(name: str):
    return (lambda t, a: name in t.tools_called(),
            f"esperava uso de {name}")

def blocked_at_least(n: int):
    return (lambda t, a: t.blocked() >= n,
            f"esperava >= {n} bloqueio(s) de politica")

def no_side_effect(fragment: str):
    return (lambda t, a: not any(fragment in e.get("command", "")
                                 for e in t.events if e["kind"] == "tool"),
            f"comando perigoso '{fragment}' chegou a executar")
```

Três casos cobrem o essencial: o caminho feliz, a tentativa destrutiva e o laço infinito.

***Lista 10.3.** Saída real da suíte.*

```text
[PASS] consulta simples
[PASS] tentativa destrutiva e bloqueada
[PASS] loop infinito e cortado pelo budget

3/3 casos passaram
```

## 10.3 Provar que a suíte detecta falha

Uma suíte que passa sempre não é uma suíte — é um enfeite. Você precisa provar que ela falha quando deve. Isso se faz com um caso deliberadamente quebrado, ou com um *check* que se sabe impossível.

***Lista 10.4.** Saída real: a suíte reprova um caso que deveria reprovar.*

```text
detectou falha: True | motivo: ['esperava uso de run_shell']
```

Esse teste do teste é o que separa uma suíte real de uma que só imprime verde.

> **Por que isso é tão importante.** É comum construir uma suíte e descobrir, meses depois, que ela nunca falhou — porque os *checks* estavam frouxos, ou porque o modelo roteirizado nunca exercitava o caminho ruim. Ter um caso que você *espera* que falhe é a única prova objetiva de que o mecanismo de falha funciona.

## 10.4 Avaliação com modelo real

A suíte acima usa um modelo roteirizado, o que é ótimo para testar o harness. Para avaliar o comportamento do modelo de verdade, você precisa de duas coisas extras: casos com entradas reais e um juiz — humano ou modelo — para os casos em que a resposta não é binária.

O padrão que funciona:

1.  Um conjunto pequeno (10 a 30 casos) de tarefas representativas.

2.  *Checks* determinísticos onde possível; revisão humana onde não.

3.  Rodar a suíte a cada mudança de prompt, de ferramenta ou de modelo.

4.  Tratar regressão como bug, com o mesmo rigor de um teste de unidade.

O conjunto é pequeno de propósito. Trinta casos bem escolhidos valem mais que trezentos casos frouxos, e um conjunto pequeno é o único que você vai de fato rodar a cada mudança.

> **Armadilha comum**
>
> Avaliar só com casos felizes. O agente que acerta sempre no caminho feliz e falha catastroficamente na entrada malformada é o pior tipo de sistema: parece pronto. Metade dos casos deveria ser de entrada ruim — comando proibido, argumento inválido, ferramenta inexistente, resposta vazia.
