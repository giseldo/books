# Processamento de Texto com Expressões Regulares

*Extraindo significado de texto livre*

## 18.1 Objetivos de aprendizagem

Ao concluir este capítulo, você deverá ser capaz de:

- usar expressões regulares para identificar padrões em texto;

- extrair frases-chave de mensagens do usuário;

- aplicar transformações gramaticais em respostas;

- integrar regex com o chatbot para criar respostas mais inteligentes;

- entender o mecanismo por trás do ELIZA.

## 18.2 Introdução ao processamento de texto

![Processamento de texto: de mensagem bruta a resposta inteligente.](assets/introducao-a-programacao-em-java/en/assets/illustrations/processamento-texto.svg)

***Figura 18.1.** Processamento de texto: de mensagem bruta a resposta inteligente.*

O que torna um chatbot como ELIZA especial é sua capacidade de:

1.  **Identificar padrões** no texto do usuário

2.  **Extrair frases-chave** que são importantes para a resposta

3.  **Transformar gramaticalmente** essas frases para criar respostas coerentes

Por exemplo, quando um usuário diz “Eu quero um café”, um chatbot inteligente pode responder “Por que você quer um café?” ou “O que significa para você ter um café?”.

## 18.3 Expressões regulares em Java

Java fornece a classe `Pattern` e `Matcher` no pacote `java.util.regex` para trabalhar com expressões regulares.

### 18.3.1 Conceitos básicos de regex

| Símbolo | Significado              | Exemplo                                  |
|---------|--------------------------|------------------------------------------|
| `.`     | Qualquer caractere       | `a.c` casa com “abc”, “aXc”, “a c”       |
| `*`     | Zero ou mais ocorrências | `ab*c` casa com “ac”, “abc”, “abbc”      |
| `+`     | Uma ou mais ocorrências  | `ab+c` casa com “abc”, “abbc” (não “ac”) |
| `?`     | Zero ou uma ocorrência   | `ab?c` casa com “ac”, “abc”              |
| `[]`    | Conjunto de caracteres   | `[aeiou]` casa com qualquer vogal        |
| `|`     | OU                       | `cat|dog` casa com “cat” ou “dog”        |
| `()`    | Grupo de captura         | `(ab)+` casa com “ab”, “abab”, “ababab”  |
| `^`     | Início da string         | `^Hello` casa com “Hello world”          |
| `$`     | Final da string          | `world$` casa com “Hello world”          |
| `\\d`   | Dígito                   | `\\d+` casa com “123”, “45”              |
| `\\w`   | Caractere alfanumérico   | `\\w+` casa com “hello”, “test123”       |
| `\\s`   | Espaço em branco         | `\\s+` casa com ” “,” ”                  |

### 18.3.2 Exemplo 1: Verificação de padrões simples

``` java

import java.util.regex.*;



public class RegexBasico {
    public static void main(String[] args) {
        String text = "Eu quero aprender Java";
        
        // Verifica se o texto contém "Java"
        Pattern pattern = Pattern.compile("Java");
        Matcher matcher = pattern.matcher(text);
        
        System.out.println("Contém 'Java': " + matcher.find());
        
        // Verifica se o texto começa com "Eu"
        pattern = Pattern.compile("^Eu");
        matcher = pattern.matcher(text);
        System.out.println("Começa com 'Eu': " + matcher.find());
        
        // Verifica se o texto termina com "Java"
        pattern = Pattern.compile("Java$");
        matcher = pattern.matcher(text);
        System.out.println("Termina com 'Java': " + matcher.find());
    }
}


```

## 18.4 Extraindo frases-chave

A técnica do ELIZA envolve identificar padrões e extrair partes importantes da mensagem para incorporar na resposta.

### 18.4.1 Exemplo 2: Extração com grupos de captura

``` java

import java.util.regex.*;



public class ExtracaoFrases {
    
    private static final String BOT_TEMPLATE = "BOT: %s";
    private static final String USER_TEMPLATE = "USUÁRIO: %s";
    
    public static void main(String[] args) {
        String message = "Eu quero aprender a programar chatbots";
        
        // Padrão para capturar o que o usuário quer
        Pattern pattern = Pattern.compile("Eu quero (.*)");
        Matcher matcher = pattern.matcher(message);
        
        if (matcher.find()) {
            String phrase = matcher.group(1); // "aprender a programar chatbots"
            System.out.println(String.format(USER_TEMPLATE, message));
            System.out.println(String.format(BOT_TEMPLATE, "O que você acha de " + phrase + "?"));
        }
        
        // Teste com outra mensagem
        message = "Você se lembra da última vez que programamos juntos?";
        pattern = Pattern.compile("Você se lembra (.*)");
        matcher = pattern.matcher(message);
        
        if (matcher.find()) {
            String phrase = matcher.group(1);
            System.out.println(String.format(USER_TEMPLATE, message));
            System.out.println(String.format(BOT_TEMPLATE, "Como eu poderia esquecer " + phrase + "?"));
        }
    }
}


```

### 18.4.2 Exemplo 3: Múltiplos padrões

Vamos criar um mapa de padrões e respostas, semelhante ao ELIZA:

``` java

import java.util.*;

import java.util.regex.*;



public class ElizaRegex {
    private static final String BOT_TEMPLATE = "BOT: %s";
    private static final String USER_TEMPLATE = "USUÁRIO: %s";
    
    // Mapa de padrões e respostas possíveis
    private static final Map<Pattern, List<String>> RULES = new LinkedHashMap<>();
    private static final Random RANDOM = new Random();
    
    static {
        // Padronização para frases do tipo "Eu quero X"
        RULES.put(Pattern.compile("Eu quero (.*)"), Arrays.asList(
            "O que significaria para você se você conseguisse {0}?",
            "Por que você quer {0}?",
            "O que está te impedindo de ter {0}?"
        ));
        
        // Padronização para frases do tipo "Você se lembra de X"
        RULES.put(Pattern.compile("Você se lembra (.*)"), Arrays.asList(
            "Como eu poderia esquecer {0}?",
            "Por que você não conseguiria esquecer {0}?",
            "O que tem de especial em {0}?"
        ));
        
        // Padronização para frases do tipo "Se X"
        RULES.put(Pattern.compile("Se (.*)"), Arrays.asList(
            "Você acha que é provável que {0}?",
            "Você gostaria que {0}?",
            "O que você acha sobre {0}?",
            "Realmente... se {0}"
        ));
    }
    
    public static String matchRule(String message) {
        for (Map.Entry<Pattern, List<String>> entry : RULES.entrySet()) {
            Pattern pattern = entry.getKey();
            Matcher matcher = pattern.matcher(message);
            
            if (matcher.find()) {
                // Extrai a frase do grupo 1
                String phrase = matcher.group(1);
                
                // Seleciona uma resposta aleatória
                List<String> responses = entry.getValue();
                String response = responses.get(RANDOM.nextInt(responses.size()));
                
                // Substitui {0} pela frase extraída
                return response.replace("{0}", phrase);
            }
        }
        
        // Resposta padrão se nenhum padrão for encontrado
        return "Isso é interessante. Me conte mais.";
    }
    
    public static void sendMessage(String message) {
        System.out.println(String.format(USER_TEMPLATE, message));
        String response = matchRule(message);
        System.out.println(String.format(BOT_TEMPLATE, response));
    }
    
    public static void main(String[] args) {
        sendMessage("Eu quero aprender a programar");
        sendMessage("Você se lembra da última aula?");
        sendMessage("Se eu estudar muito, vou passar");
        sendMessage("Olá, como você está?");
    }
}


```

## 18.5 Transformação gramatical: Tratamento de pronomes

Um dos segredos do ELIZA é a capacidade de transformar pronomes para criar respostas que pareçam mais naturais. Por exemplo:

- Usuário: “Eu odeio Java”

- Bot: “Por que você odeia Java?” (em vez de “Por que eu odeio Java?”)

- Usuário: “Você gosta de programar”

- Bot: “O que faz você pensar que eu gosto de programar?” (em vez de “O que faz eu pensar que você gosta de programar?”)

### 18.5.1 Exemplo 4: Função de substituição de pronomes

``` java

import java.util.regex.*;



public class PronounReplacer {
    
    public static String replacePronouns(String phrase) {
        // Converte para minúsculas para facilitar a substituição
        phrase = phrase.toLowerCase();
        
        // Substitui "eu" por "você"
        phrase = Pattern.compile("\\beu\\b").matcher(phrase).replaceAll("você");
        
        // Substitui "meu" por "seu"
        phrase = Pattern.compile("\\bmeu\\b").matcher(phrase).replaceAll("seu");
        
        // Substitui "minha" por "sua"
        phrase = Pattern.compile("\\bminha\\b").matcher(phrase).replaceAll("sua");
        
        // Substitui "você" por "eu"
        phrase = Pattern.compile("\\bvocê\\b").matcher(phrase).replaceAll("eu");
        
        // Substitui "seu" por "meu"
        phrase = Pattern.compile("\\bseu\\b").matcher(phrase).replaceAll("meu");
        
        // Substitui "sua" por "minha"
        phrase = Pattern.compile("\\bsua\\b").matcher(phrase).replaceAll("minha");
        
        return phrase;
    }
    
    public static void main(String[] args) {
        System.out.println(replacePronouns("Eu quero meu café"));  // "você quer seu café"
        System.out.println(replacePronouns("Você tem sua caneta")); // "eu tenho minha caneta"
        System.out.println(replacePronouns("Minha mãe é legal"));   // "sua mãe é legal"
    }
}


```

### 18.5.2 Exemplo 5: Integrando extração e transformação

Agora vamos integrar a extração de frases com a transformação de pronomes:

``` java

import java.util.*;

import java.util.regex.*;



public class ElizaCompleto {
    private static final String BOT_TEMPLATE = "BOT: %s";
    private static final String USER_TEMPLATE = "USUÁRIO: %s";
    
    private static final Map<Pattern, List<String>> RULES = new LinkedHashMap<>();
    private static final Random RANDOM = new Random();
    
    static {
        RULES.put(Pattern.compile("Eu quero (.*)"), Arrays.asList(
            "O que significaria para você se você conseguisse {0}?",
            "Por que você quer {0}?",
            "O que está te impedindo de ter {0}?"
        ));
        
        RULES.put(Pattern.compile("Eu (.*) você"), Arrays.asList(
            "Por que você {0} eu?",
            "O que faz você pensar que eu {0} você?"
        ));
        
        RULES.put(Pattern.compile("Você (.*) eu"), Arrays.asList(
            "Por que você acha que eu {0} você?",
            "O que faz você pensar que eu {0} você?"
        ));
        
        RULES.put(Pattern.compile("Você se lembra (.*)"), Arrays.asList(
            "Como eu poderia esquecer {0}?",
            "Por que você não conseguiria esquecer {0}?"
        ));
    }
    
    public static String replacePronouns(String phrase) {
        phrase = phrase.toLowerCase();
        phrase = Pattern.compile("\\beu\\b").matcher(phrase).replaceAll("você");
        phrase = Pattern.compile("\\bmeu\\b").matcher(phrase).replaceAll("seu");
        phrase = Pattern.compile("\\bminha\\b").matcher(phrase).replaceAll("sua");
        phrase = Pattern.compile("\\bvocê\\b").matcher(phrase).replaceAll("eu");
        phrase = Pattern.compile("\\bseu\\b").matcher(phrase).replaceAll("meu");
        phrase = Pattern.compile("\\bsua\\b").matcher(phrase).replaceAll("minha");
        return phrase;
    }
    
    public static String matchRule(String message) {
        for (Map.Entry<Pattern, List<String>> entry : RULES.entrySet()) {
            Pattern pattern = entry.getKey();
            Matcher matcher = pattern.matcher(message);
            
            if (matcher.find()) {
                String phrase = matcher.group(1);
                List<String> responses = entry.getValue();
                String response = responses.get(RANDOM.nextInt(responses.size()));
                
                // Aplica a transformação de pronomes na frase
                String transformedPhrase = replacePronouns(phrase);
                
                return response.replace("{0}", transformedPhrase);
            }
        }
        
        return "Isso é interessante. Me conte mais.";
    }
    
    public static void sendMessage(String message) {
        System.out.println(String.format(USER_TEMPLATE, message));
        String response = matchRule(message);
        System.out.println(String.format(BOT_TEMPLATE, response));
    }
    
    public static void main(String[] args) {
        sendMessage("Eu quero aprender Java");
        sendMessage("Eu odeio você");
        sendMessage("Você me odeia?");
        sendMessage("Você se lembra do nosso último encontro?");
    }
}


```

## 18.6 Padronizando o processamento

Para tornar nosso chatbot mais robusto, vamos padronizar o processamento de mensagens:

1.  Normalizar o caso (converter para minúsculas)

2.  Remover pontuações desnecessárias

3.  Aplicar os padrões de regex

4.  Transformar pronomes

### 18.6.1 Exemplo 6: Normalização de entrada

``` java

import java.util.*;

import java.util.regex.*;



public class Normalizador {
    
    public static String normalizar(String message) {
        // Converte para minúsculas
        message = message.toLowerCase();
        
        // Remove pontuações exceto ? e !
        // Mantém apenas letras, números, espaços, ?, !, e apóstrofos
        message = message.replaceAll("[^a-zA-Z0-9\\s?!?']", "");
        
        // Remove espaços duplicados
        message = message.replaceAll("\\s+", " ");
        
        // Remove espaços no início e fim
        return message.trim();
    }
    
    public static void main(String[] args) {
        System.out.println(normalizar("Olá, como você está?"));  // "olá como você está?"
        System.out.println(normalizar("  EU   QUERO   JAVA!  ")); // "eu quero java!"
        System.out.println(normalizar("Aprendendo... a programar!!!")); // "aprendendo a programar!!!"
    }
}


```

## 18.7 Evolução do projeto: Chatbot com regex

Neste capítulo, adicionamos:

1.  **Expressões regulares** para identificar padrões no texto

2.  **Extração de frases** para capturar partes importantes da mensagem

3.  **Transformação de pronomes** para criar respostas mais naturais

4.  **Normalização de entrada** para lidar com variações no texto do usuário

Esses recursos formam a base para um chatbot mais inteligente que pode:

- Entender intenções do usuário (intents)

- Extrair informações específicas (entidades)

- Gerar respostas contextualmente relevantes

## 18.8 Prática verificável

1.  Implemente uma classe `RegexBasico` que verifica se uma string contém determinados padrões.

2.  Crie uma classe `ExtracaoFrases` que extrai frases usando grupos de captura.

3.  Desenvolva a classe `PronounReplacer` com substituição de pronomes.

4.  Integre tudo em uma classe `ElizaCompleto` que processa mensagens completas.

5.  Teste com pelo menos 15 mensagens diferentes.

**Critérios de conclusão:**

- Todos os exemplos compilam com `javac --release 21`

- Os padrões de regex identificam corretamente as frases

- A transformação de pronomes funciona para todas as combinações

- A normalização lida corretamente com pontuações e espaços

- O código segue as convenções de nomeação Java

> **Antes de avançar**
>
> Você deve ser capaz de explicar:
>
> - Como usar Pattern e Matcher para identificar padrões?
>
> - Como extrair frases usando grupos de captura?
>
> - Como aplicar transformação de pronomes em respostas?
>
> - Como normalizar a entrada do usuário?
>
> - Qual é o mecanismo por trás do ELIZA?

## 18.9 Recursos adicionais

- [Documentação Java Regex](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/regex/Pattern.html)

- [Tutorial Regex](https://regexone.com/)

- [ELIZA Implementation](https://en.wikipedia.org/wiki/ELIZA#Implementation)

- [Java Regex Tutorial](https://www.baeldung.com/regular-expressions-java)
