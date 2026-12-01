# Prefácio

Existe um momento, quando você começa a escrever agentes de inteligência artificial, em que o programa deixa de ser previsível. Você não escreveu os passos. Você escreveu as ferramentas e o objetivo, e o sistema decidiu sozinho a ordem em que as coisas acontecem. É desconcertante na primeira vez e viciante na terceira.

Este livro é sobre esse momento.

Ele não é uma introdução a chatbots — esse terreno já foi coberto no volume anterior desta coleção, *Construindo Chatbots*, que vai do ELIZA e do AIML ao funcionamento dos modelos de linguagem grandes. Aqui o ponto de partida é diferente. Assumimos que você já sabe o que é um modelo de linguagem, que já viu tokens, embeddings e atenção, e que quer construir a camada que transforma um modelo que *responde* num sistema que *age*.

A premissa deste livro é simples e teimosa: um agente não é um framework. É um laço, alguns contratos e uma disciplina de engenharia em volta deles. Se você entende essas três coisas, você consegue ler qualquer biblioteca de agentes do mercado e saber exatamente o que ela está fazendo por você — e o que ela está escondendo.

Por isso todo o código aqui é escrito do zero, em Python, sem esconder decisões atrás de decoradores. Quando o modelo insiste em chamar a ferramenta errada, quando a conta dobra de tamanho, quando o agente fica em laço, quando uma habilidade não é carregada — a resposta está sempre numa dessas peças fundamentais que este livro constrói à mão.

O livro assume que você programa em Python e que já usou um modelo de linguagem por API ao menos uma vez. Não assume familiaridade com protocolos de mensagem, com arquitetura de harness nem com engenharia de contexto. Tudo isso é construído aqui, passo a passo, com o código executado e a saída real impressa ao lado.

Uma advertência sobre o que este livro não faz: ele não promete que seu agente vai funcionar. Ele promete que você vai entender por que ele funciona, ou por que não.

Boa leitura!
