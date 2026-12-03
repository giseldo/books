# Introdução a Chatbots e o Legado de ELIZA

*Construindo o primeiro chatbot em Java*

## 17.1 Objetivos de aprendizagem

Ao concluir este capítulo, você deverá ser capaz de:

- explicar a história e evolução dos chatbots, desde ELIZA até os dias atuais;

- implementar um chatbot básico do tipo EchoBot em Java;

- usar estruturas de dados como Map para armazenar respostas pré-definidas;

- aplicar conceitos de entrada e saída para criar interações no console;

- entender a importância da personalidade em um chatbot.

## 17.2 Uma breve história dos chatbots

![Linha do tempo: dos primeiros chatbots à IA moderna.](assets/introducao-a-programacao-em-java/en/assets/illustrations/chatbot-historia.svg)

***Figura 17.1.** Linha do tempo: dos primeiros chatbots à IA moderna.*

Os chatbots não são uma ideia nova! A história do software conversacional remonta a pelo menos a década de 1960:

- **1966**: ELIZA, criado por Joseph Weizenbaum no MIT, foi um dos primeiros chatbots a simular uma conversa humana. ELIZA usava padronização de texto e substituição de pronomes para criar respostas que pareciam inteligentes.

- **Década de 1970-80**: Aplicativos de linha de comando simples que processavam entradas de texto.

- **Anos 2000**: Assistentes virtuais mais sofisticados começam a aparecer.

- **Atualidade**: Chatbots modernos que usam machine learning e NLP para entender e gerar linguagem natural.

O que torna um chatbot diferente de um simples aplicativo de linha de comando é a **personalidade**. Um bom chatbot não apenas processa comandos, mas também oferece uma experiência de interação mais natural e engajadora.

## 17.3 EchoBot: O chatbot mais simples

Vamos começar com o chatbot mais básico possível: o EchoBot. Ele simplesmente repete de volta o que o usuário digita, adicionando uma confirmação.

### 17.3.1 Exemplo 1: Função respond()

Crie um arquivo chamado `EchoBot.java`:

``` java

public class EchoBot {
    private static final String BOT_TEMPLATE = "BOT: %s";
    private static final String USER_TEMPLATE = "USUÁRIO: %s";
    
    public static String respond(String message) {
        // Concatena a mensagem do usuário com uma resposta padrão
        String botMessage = "Eu posso te ouvir! Você disse: " + message;
        return botMessage;
    }
    
    public static void main(String[] args) {
        String userMessage = "Olá!";
        String response = respond(userMessage);
        System.out.println(String.format(USER_TEMPLATE, userMessage));
        System.out.println(String.format(BOT_TEMPLATE, response));
    }
}
```

Compile e execute:

``` powershell

cd examples/src

javac EchoBot.java

java EchoBot
```

Saída esperada:

``` text

USUÁRIO: Olá!

BOT: Eu posso te ouvir! Você disse: Olá!
```

### 17.3.2 Exemplo 2: Função send_message()

Agora vamos melhorar nosso EchoBot adicionando uma função que gerencia todo o fluxo de mensagem:

``` java

import java.util.Scanner;

public class EchoBotMelhorado {
    private static final String BOT_TEMPLATE = "BOT: %s";
    private static final String USER_TEMPLATE = "USUÁRIO: %s";
    
    public static String respond(String message) {
        return "Eu posso te ouvir! Você disse: " + message;
    }
    
    public static void sendMessage(String message) {
        // Exibe a mensagem do usuário
        System.out.println(String.format(USER_TEMPLATE, message));
        
        // Obtém a resposta do bot
        String response = respond(message);
        
        // Exibe a resposta do bot
        System.out.println(String.format(BOT_TEMPLATE, response));
    }
    
    public static void main(String[] args) {
        sendMessage("Olá!");
        sendMessage("Como você está?");
    }
}
```

## 17.4 Adicionando personalidade: Smalltalk

Agora vamos evoluir do EchoBot para um chatbot que pode responder a perguntas específicas. Usaremos um `Map` para armazenar respostas pré-definidas.

### 17.4.1 Exemplo 3: Chatbot com respostas pré-definidas

``` java

import java.util.HashMap;

import java.util.Map;



public class SmalltalkBot {
    private static final String BOT_TEMPLATE = "BOT: %s";
    private static final String USER_TEMPLATE = "USUÁRIO: %s";
    
    private static final String NAME = "TutorJavaBot";
    private static final String WEATHER = "ensolarado";
    
    private static final Map<String, String> RESPONSES = new HashMap<>();
    
    static {
        RESPONSES.put("qual é o seu nome?", "meu nome é " + NAME);
        RESPONSES.put("como está o clima hoje?", "o clima está " + WEATHER);
        RESPONSES.put("default", "mensagem padrão");
    }
    
    public static String respond(String message) {
        String lowerMessage = message.toLowerCase().trim();
        
        // Verifica se a mensagem tem uma resposta pré-definida
        if (RESPONSES.containsKey(lowerMessage)) {
            return RESPONSES.get(lowerMessage);
        } else {
            return RESPONSES.get("default");
        }
    }
    
    public static void sendMessage(String message) {
        System.out.println(String.format(USER_TEMPLATE, message));
        String response = respond(message);
        System.out.println(String.format(BOT_TEMPLATE, response));
    }
    
    public static void main(String[] args) {
        sendMessage("qual é o seu nome?");
        sendMessage("como está o clima hoje?");
        sendMessage("qual é a sua cor favorita?");
    }
}
```

### 17.4.2 Exercício prático 1

1.  Crie uma classe `EchoBot` com a função `respond()` que concatena “Eu ouvi:” com a mensagem do usuário.

2.  Adicione uma função `sendMessage()` que exibe a mensagem do usuário e a resposta do bot.

3.  Teste com pelo menos 3 mensagens diferentes.

**Critérios de conclusão:**

- O código compila sem erros

- A função `respond()` retorna a string corretamente formatada

- A função `sendMessage()` exibe ambas as mensagens

## 17.5 Adicionando variedade às respostas

Fica entediante ouvir sempre a mesma resposta. Vamos adicionar variedade usando listas de respostas possíveis.

### 17.5.1 Exemplo 4: Respostas aleatórias

``` java

import java.util.*;



public class VariedBot {
    private static final String BOT_TEMPLATE = "BOT: %s";
    private static final String USER_TEMPLATE = "USUÁRIO: %s";
    
    private static final String NAME = "TutorJavaBot";
    private static final String WEATHER = "ensolarado";
    
    private static final Map<String, List<String>> RESPONSES = new HashMap<>();
    private static final Random RANDOM = new Random();
    
    static {
        // Respostas variadas para cada pergunta
        RESPONSES.put("qual é o seu nome?", Arrays.asList(
            "meu nome é " + NAME,
            "me chamam de " + NAME,
            "eu sou o " + NAME
        ));
        RESPONSES.put("como está o clima hoje?", Arrays.asList(
            "o clima está " + WEATHER,
            "hoje está " + WEATHER
        ));
        RESPONSES.put("default", Arrays.asList(
            "não entendi, pode repetir?",
            "desculpe, não sei responder isso",
            "pergunta interessante! mas não sei a resposta"
        ));
    }
    
    public static String respond(String message) {
        String lowerMessage = message.toLowerCase().trim();
        
        List<String> possibleResponses = RESPONSES.getOrDefault(lowerMessage, RESPONSES.get("default"));
        
        // Seleciona uma resposta aleatória da lista
        return possibleResponses.get(RANDOM.nextInt(possibleResponses.size()));
    }
    
    public static void sendMessage(String message) {
        System.out.println(String.format(USER_TEMPLATE, message));
        String response = respond(message);
        System.out.println(String.format(BOT_TEMPLATE, response));
    }
    
    public static void main(String[] args) {
        // Teste a mesma pergunta várias vezes para ver a variedade
        for (int i = 0; i < 5; i++) {
            sendMessage("qual é o seu nome?");
        }
    }
}


```

## 17.6 Distinguindo perguntas de afirmações

Um aspecto importante de chatbots como ELIZA é a capacidade de distinguir entre perguntas e afirmações, respondendo de forma apropriada.

### 17.6.1 Exemplo 5: Detecção de perguntas

``` java

import java.util.*;



public class QuestionBot {
    private static final String BOT_TEMPLATE = "BOT: %s";
    private static final String USER_TEMPLATE = "USUÁRIO: %s";
    
    private static final Map<String, List<String>> RESPONSES = new HashMap<>();
    private static final Random RANDOM = new Random();
    
    static {
        RESPONSES.put("question", Arrays.asList(
            "Eu não sei :(",
            "você me diz!"
        ));
        RESPONSES.put("statement", Arrays.asList(
            "me conte mais!",
            "por que você acha isso?",
            "como você se sente em relação a isso?",
            "eu acho isso extremamente interessante",
            "você pode fundamentar isso?",
            "uau!",
            ":)"
        ));
    }
    
    public static String respond(String message) {
        // Verifica se a mensagem termina com um ponto de interrogação
        if (message.trim().endsWith("?")) {
            return getRandomResponse("question");
        } else {
            return getRandomResponse("statement");
        }
    }
    
    private static String getRandomResponse(String key) {
        List<String> possibleResponses = RESPONSES.get(key);
        return possibleResponses.get(RANDOM.nextInt(possibleResponses.size()));
    }
    
    public static void sendMessage(String message) {
        System.out.println(String.format(USER_TEMPLATE, message));
        String response = respond(message);
        System.out.println(String.format(BOT_TEMPLATE, response));
    }
    
    public static void main(String[] args) {
        // Mensagens que terminam com ?
        sendMessage("como está o clima hoje?");
        sendMessage("qual é o seu nome?");
        
        // Mensagens que não terminam com ?
        sendMessage("Eu amo programar chatbots");
        sendMessage("Java é uma linguagem interessante");
    }
}


```

## 17.7 Evolução do projeto: Versão base do chatbot

Neste capítulo, criamos a fundação do nosso chatbot:

1.  **EchoBot**: Um chatbot simples que repete mensagens

2.  **SmalltalkBot**: Adiciona respostas pré-definidas para perguntas específicas

3.  **VariedBot**: Introduz variedade nas respostas usando seleção aleatória

4.  **QuestionBot**: Distingue entre perguntas e afirmações

Esses conceitos formam a base para os capítulos seguintes, onde vamos adicionar:

- Extração de frases usando expressões regulares (Capítulo 2)

- Tratamento de pronomes e transformações gramaticais (Capítulo 2)

- Intents e entidades para理解 mais complexo (Capítulo 3)

- Gerenciamento de estado (Capítulo 4)

## 17.8 Prática verificável

1.  Implemente o `EchoBot` com as funções `respond()` e `sendMessage()`.

2.  Modifique o `SmalltalkBot` para incluir pelo menos 5 perguntas diferentes com respostas pré-definidas.

3.  Adicione ao `VariedBot` pelo menos 3 respostas diferentes para cada pergunta.

4.  Teste o `QuestionBot` com 10 mensagens diferentes (5 perguntas e 5 afirmações).

**Critérios de conclusão:**

- Todos os exemplos compilam com `javac --release 21`

- As respostas são apropriadas ao tipo de mensagem (pergunta ou afirmação)

- A seleção aleatória funciona corretamente

- O código segue as convenções de nomeação Java

> **Antes de avançar**
>
> Você deve ser capaz de explicar:
>
> - Qual é a diferença entre um EchoBot e um chatbot com personalidade?
>
> - Como usar um Map para armazenar respostas pré-definidas?
>
> - Como adicionar variedade às respostas usando listas e seleção aleatória?
>
> - Como distinguir entre perguntas e afirmações?

## 17.9 Recursos adicionais

- [ELIZA no Wikipedia](https://pt.wikipedia.org/wiki/ELIZA)

- [História dos chatbots](https://en.wikipedia.org/wiki/Chatterbot)

- [Documentação Java Random](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Random.html)

- [Documentação Java Map](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Map.html)
