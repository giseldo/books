# Resumo

Você já conversou com um modelo de linguagem. Este livro é sobre o passo seguinte: fazer com que ele *aja*.

*Construindo Agentes de IA* é a continuação natural de *Construindo Chatbots*, mas pode ser lido de forma independente. Onde o volume anterior terminava — no modelo que responde —, este começa: no laço que decide, executa, observa e repete. Em três partes, o livro constrói do zero a máquina completa de um agente em Python. A primeira parte estabelece os fundamentos e monta o núcleo: o *agent loop* e o *harness* que o cerca — validação de ferramentas, políticas de segurança, orçamento de passos e tokens, rastreamento e gestão de contexto. A segunda parte trata do que dá ao agente conhecimento e alcance: habilidades carregadas sob demanda, o protocolo MCP, e a orquestração de agentes que chamam agentes. A terceira parte é sobre o que separa um protótipo de um sistema: segurança contra injeção de prompt, avaliação baseada em propriedades do rastreamento, e a economia real dos agentes — por que o custo cresce quadraticamente e como conter isso.

Todo o código foi executado e a saída real aparece no livro. Os exemplos rodam offline, sem chave de API, porque o núcleo de um agente não depende de um modelo específico: depende do formato da conversa e da disciplina do laço. Onde um modelo real é necessário, o código está pronto e o livro diz o que acontece quando você pluga a chave.

Escrito para quem quer entender de verdade, e não apenas colar código de um tutorial, o livro trata o agente como objeto de engenharia: com contratos explícitos, barreiras que não dependem da boa vontade do modelo, e a convicção de que *explicar* por que um agente falha é mais valioso do que esconder a falha atrás de mais uma camada de abstração.

Se você já se perguntou como uma IA decide sozinha quando parar, o que acontece entre a resposta do modelo e o comando que aparece no seu terminal, ou por que sua conta de API triplicou depois de mudar um prompt — este livro foi escrito para responder.
