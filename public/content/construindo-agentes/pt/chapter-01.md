# Do chatbot ao agente

> “Um programa que decide sozinho o próximo passo é um programa em que você precisa confiar mais do que gostaria.”

> **Objetivo**
>
> Estabelecer a diferença técnica entre um chatbot e um agente, definir o vocabulário usado no livro inteiro — laço, harness, ferramenta, skill, protocolo — e apresentar o itinerário de construção que será seguido, capítulo a capítulo.

## 1.1 Onde o volume anterior parou

No livro *Construindo Chatbots* (Silva Neo e Silva Neo 2026), o leitor termina com um sistema que recebe uma mensagem e devolve uma mensagem. Pode ser um modelo de linguagem grande ajustado, pode ser um BERT para classificação de intenção, pode ser um LLaMA em execução local. O padrão é sempre o mesmo: entrada de texto, saída de texto.

Esse padrão tem um nome informal na prática: *request–response*. O programa faz uma pergunta ao modelo, recebe uma resposta e a apresenta. O controle do fluxo está inteiramente no seu código. Você escreveu o `if` que decide se a resposta é boa, o `for` que percorre uma lista de clientes, a sequência de chamadas que compõe uma tarefa maior.

Um agente quebra essa premissa. Ele não recebe apenas uma pergunta; recebe um objetivo e as ferramentas com as quais pode persegui-lo. E então decide, por conta própria, quais ferramentas usar, em que ordem, quantas vezes, e quando parar.

A diferença parece filosófica, mas é técnica e tem consequências concretas de engenharia:

- **O caminho é imprevisível.** Duas execuções do mesmo agente com a mesma pergunta podem tomar rotas diferentes. Você não testa o caminho; testa propriedades do comportamento.

- **O erro é normal.** Um agente que nunca erra é um agente que não está fazendo nada interessante. O sistema precisa tolerar, detectar e corrigir erro, não supor que ele não acontece.

- **O custo é variável.** Cada passo é uma chamada ao modelo, que custa dinheiro e tempo. Um laço sem limite é uma conta sem limite.

- **A superfície de ataque cresce.** Se o agente pode executar comandos, ele pode executar o comando errado. Se ele lê conteúdo da web, esse conteúdo pode tentar instruí-lo.

## 1.2 Uma definição operacional

Há muitas definições de “agente” na literatura, da filosofia à engenharia de software. Neste livro usamos uma definição operacional, escolhida porque é a que se traduz diretamente em código:

> Um agente é um laço que conversa com um modelo, executa as ações que o modelo pede, devolve os resultados ao modelo e repete até que o modelo declare que terminou — ou até que um limite externo o interrompa.

Repare no que essa definição *não* diz. Não diz que o agente é autônomo no sentido forte; não diz que ele aprende; não diz que tem consciência ou planejamento simbólico. Diz apenas que existe um laço, que o modelo está dentro dele, e que há um limite.

Tudo o mais neste livro — memória, habilidades, protocolos, orquestração — são extensões desse núcleo. Se você entendeu a frase acima, entendeu a espinha dorsal do livro inteiro.

> **A palavra “agente” é usada hoje para coisas muito diferentes.** Um “agente de atendimento” num site comercial costuma ser uma árvore de decisão. Um “agente autônomo” na imprensa costuma ser um sistema com dezenas de laços aninhados. A definição deste livro cobre o caso técnico mínimo e comum: um laço com um modelo e ferramentas. Nada mais é necessário para começar a construir, e nada menos é suficiente para entender o que se está construindo.

## 1.3 Três camadas que costumam ser confundidas

É comum ver “agente”, “harness” e “framework” usados como sinônimos. Não são, e a confusão custa caro na hora de depurar. A Tabela [1.1](#1-3-três-camadas-que-costumam-ser-confundidas) fixa o vocabulário.

| **Camada** | **O que é** | **Quem escreve** |
|:---|:---|:---|
| Laço (*agent loop*) | O ciclo modelo $\rightarrow$ ação $\rightarrow$ observação $\rightarrow$ modelo | Você, em cerca de 80 linhas |
| Harness | Tudo em volta do laço: ferramentas, políticas, orçamento, rastreamento, contexto | Você, em algumas centenas de linhas |
| Framework | Uma biblioteca que já traz laço e harness prontos | Outra pessoa |

**Tabela 1.1.** As três camadas de um agente.

O framework não substitui o entendimento das duas camadas de baixo. Ele apenas empacota. Quando algo dá errado — e vai dar —, você vai precisar abrir o pacote. É exatamente isso que a primeira parte deste livro ensina a fazer.

## 1.4 O que o leitor vai construir

O livro é um itinerário, não uma coletânea. A ordem importa porque cada peça é verificável sem a seguinte, e construir na ordem errada significa depurar problemas de infraestrutura e problemas de comportamento ao mesmo tempo.

1.  **O laço, com um modelo roteirizado** (Capítulo [2](book:chapter-02)). Sem rede, sem chave, sem custo. Confirma que o formato das mensagens está correto.

2.  **Ferramentas com contrato** (Capítulo [3](book:chapter-03)). Validação de argumentos, erros que não matam o processo.

3.  **O harness** (Capítulo [4](book:chapter-04)). Políticas, orçamento, rastreamento.

4.  **Gestão de contexto** (Capítulo [5](book:chapter-05)). O custo quadrático e como conter.

5.  **Skills** (Capítulo [6](book:chapter-06)). Conhecimento procedural sob demanda.

6.  **MCP** (Capítulo [7](book:chapter-07)). O protocolo que separa agente, ferramenta e processo.

7.  **Orquestração** (Capítulo [8](book:chapter-08)). Agentes que chamam agentes.

8.  **Segurança** (Capítulo [9](book:chapter-09)). Injeção, exfiltração, ações destrutivas.

9.  **Avaliação** (Capítulo [10](book:chapter-10)). O que testar quando o comportamento varia.

10. **Custo e desempenho** (Capítulo [11](book:chapter-11)). Onde o dinheiro vai e como contê-lo.

Cada capítulo termina com exercícios no mesmo formato do volume anterior, e as respostas estão no final do livro.

## 1.5 Pensando com a metáfora certa

Há duas metáforas ruins e uma boa para pensar em agentes.

A primeira metáfora ruim é o *assistente*. Assistente sugere alguém que entende o que você quer e cuida disso. Um agente não entende; ele completa padrões e escolhe entre alternativas. Tratá-lo como assistente leva a confiar demais nele.

A segunda metáfora ruim é o *programa*. Programa sugere determinismo. Um agente não é determinístico; a mesma entrada pode produzir caminhos diferentes. Tratá-lo como programa leva a escrever testes que quebram sem motivo.

A metáfora boa é o *aprendiz rápido com pouca supervisão*. Ele conhece muitos assuntos, executa bem tarefas que já viu e erra de formas que você não previu. Você não o deixa sozinho com o cofre aberto, mas também não fica olhando cada passo. Você desenha o ambiente para que o erro seja barato e o sucesso seja verificável.

Esse é o espírito do livro: projetar o ambiente, não programar o comportamento.

> **Armadilha comum**
>
> Um erro frequente no primeiro agente é começar pelo framework. A tentação é real: em cinco minutos você tem um “agente” respondendo. O problema é que, quando ele se comporta de forma estranha — e a primeira vez acontece cedo —, você não sabe se o problema está no seu prompt, na sua ferramenta, na política de retentativa do framework ou no modelo. Construir o laço à mão primeiro custa um dia e economiza semanas.
