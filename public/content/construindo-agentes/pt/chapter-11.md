# Custo e desempenho

> “A conta de um agente não cresce com o que ele faz. Cresce com o que ele lembra.”

> **Objetivo**
>
> Localizar onde o dinheiro de um agente é gasto, e apresentar as alavancas que reduzem custo e latência — com a ordem de aplicação que dá mais retorno por esforço.

## 11.1 Onde o dinheiro vai

Três lugares, em ordem de impacto:

1.  **Histórico reenviado.** Cada passo reenvia tudo. É o maior custo de um agente longo — e cresce mais rápido que linearmente, como mostra o Capítulo [5](book:chapter-05).

2.  **Saída de ferramenta.** Uma ferramenta que devolve 50 KB de log queima contexto em um passo e em todos os seguintes.

3.  **Prompt de sistema.** Habilidades coladas, exemplos longos, instruções redundantes.

É comum a intuição apontar o modelo como principal fator. Na prática, para agentes de muitos passos, o modelo é o segundo fator: o primeiro é quantas vezes você o consulta e com quanto texto.

## 11.2 As alavancas, em ordem de retorno

| **Alavanca**                             | **Efeito** | **Esforço** |
|:-----------------------------------------|:-----------|:------------|
| Truncar saída de ferramenta              | Alto       | Baixo       |
| Índice de habilidades em vez de conteúdo | Alto       | Baixo       |
| Compactação de contexto com teto         | Alto       | Médio       |
| Cache de prompt (quando disponível)      | Médio      | Baixo       |
| Modelo menor para subtarefas             | Médio      | Médio       |
| Paralelizar subagentes                   | Latência   | Alto        |

**Tabela 11.1.** Alavancas de custo, ordenadas por retorno sobre o esforço.

A primeira linha é a que quase ninguém faz e a que dá mais retorno. Uma ferramenta que devolve um log inteiro de 200 KB está pagando por 200 KB em cada passo seguinte, para sempre. Truncar em 2 KB com aviso de truncamento resolve o problema na origem.

## 11.3 Latência não é custo

Custo e latência têm soluções diferentes. Custo se resolve com menos tokens. Latência se resolve com paralelismo e com menos passos.

Menos passos vem de melhores ferramentas: uma ferramenta que faz em uma chamada o que três faziam em três. Paralelismo vem de subagentes independentes rodando ao mesmo tempo, como no Capítulo [8](book:chapter-08).

O que não funciona: pedir ao modelo que “seja mais rápido”. Ele não tem acesso ao relógio.

## 11.4 O que medir

Sem medição, otimização é adivinhação. Quatro números cobrem o essencial:

1.  **Tokens por passo** — média e máximo. Um máximo muito acima da média indica uma ferramenta tagarela.

2.  **Passos por tarefa** — quantos passos custa, em média, uma tarefa concluída. Este é o número que mais afeta o custo.

3.  **Taxa de conclusão** — percentual de tarefas que terminam por resposta final, não por orçamento.

4.  **Custo por tarefa concluída** — o número que o financeiro vai pedir. Note que ele inclui o custo das tarefas que *não* concluíram.

O terceiro número é frequentemente esquecido. Um agente que conclui 60% das tarefas mas gasta orçamento inteiro nas outras 40% pode custar mais por tarefa concluída que um agente mais “caro” por passo que conclui 95%.

> **Armadilha comum**
>
> Otimizar tokens por passo sem olhar taxa de conclusão. Reduzir o contexto ao mínimo pode fazer o agente esquecer o objetivo e gastar mais passos — ou desistir. A métrica a otimizar é **custo por tarefa concluída**, não custo por passo.
