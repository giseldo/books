# Intents e Entidades: Entendendo o Usuário

*Classificação de intenções e extração de informações*

## 19.1 Objetivos de aprendizagem

Ao concluir este capítulo, você deverá ser capaz de:

- explicar o que são intents e entidades em chatbots;

- implementar um classificador de intenções básico em Java;

- extrair entidades de mensagens do usuário;

- usar expressões regulares para reconhcer intenções;

- aplicar vetores de palavras para similaridade (conceitual);

- integrar intents e entidades em um chatbot.

## 19.2 O que são Intents e Entidades?

![Intents e Entidades: os blocos de construção do entendimento.](assets/introducao-a-programacao-em-java/en/assets/illustrations/intents-entidades.svg)

***Figura 19.1.** Intents e Entidades: os blocos de construção do entendimento.*

Um **intent** (intenção) representa o objetivo ou ação que o usuário deseja realizar. É a categorização do que o usuário quer.

Exemplos de intents:

- `cumprimentar`: “Olá”, “Oi”, “Bom dia”

- `reserva_voo`: “Quero reservar um voo”, “Preciso de uma passagem aérea”

- `busca_restaurante`: “Onde tem um bom restaurante?”, “Quero comer pizza”

- `pergunta_clima`: “Como está o clima?”, “Vai chover hoje?”

Uma **entidade** é um pedaço específico de informação relevante para o intent. Entidades fornecem os detalhes necessários para executar a ação.

Exemplos de entidades:

- Para o intent `reserva_voo`: `origem`, `destino`, `data`, `horário`

- Para o intent `busca_restaurante`: `tipo_cozinha`, `localização`, `faixa_preco`

- Para o intent `pergunta_clima`: `localização`, `data`

## 19.3 Reconhecendo Intents com Expressões Regulares

Uma abordagem simples para classificar intenções é usar expressões regulares. Embora não seja tão robusta quanto machine learning, é computacionalmente eficiente e fácil de implementar.

### 19.3.1 Exemplo 1: Classificador de intenções com regex

``` java

import java.util.*;

import java.util.regex.*;



public class IntentClassifier {
    
    // Enum para representar os intents
    public enum Intent {
        GREETING,       // Cumprimentos
        GOODBYE,        // Despedidas
        THANKS,         // Agradecimentos
        WEATHER_QUESTION, // Perguntas sobre clima
        FOOD_ORDER,     // Pedidos de comida
        FLIGHT_BOOKING, // Reserva de voo
        UNKNOWN         // Desconhecido
    }
    
    // Mapa de padrões para cada intent
    private static final Map<Intent, List<Pattern>> INTENT_PATTERNS = new EnumMap<>(Intent.class);
    
    static {
        // Cumprimentos
        INTENT_PATTERNS.put(Intent.GREETING, Arrays.asList(
            Pattern.compile("\\(oi|olá|bom dia|boa tarde|boa noite|hey|e ai)\\b", Pattern.CASE_INSENSITIVE),
            Pattern.compile("^olá?$", Pattern.CASE_INSENSITIVE)
        ));
        
        // Despedidas
        INTENT_PATTERNS.put(Intent.GOODBYE, Arrays.asList(
            Pattern.compile("\\(tchau|adeus|até|falou|flw|xau)\\b", Pattern.CASE_INSENSITIVE),
            Pattern.compile("^até( logo)?$", Pattern.CASE_INSENSITIVE)
        ));
        
        // Agradecimentos
        INTENT_PATTERNS.put(Intent.THANKS, Arrays.asList(
            Pattern.compile("\\(obrigado|obrigada|valeu|agradeço|thanks|thank you)\\b", Pattern.CASE_INSENSITIVE)
        ));
        
        // Perguntas sobre clima
        INTENT_PATTERNS.put(Intent.WEATHER_QUESTION, Arrays.asList(
            Pattern.compile("\\(clima|tempo|chuva|sol|frio|quente)\\b", Pattern.CASE_INSENSITIVE),
            Pattern.compile("como está (o )?(clima|tempo)", Pattern.CASE_INSENSITIVE)
        ));
        
        // Pedidos de comida
        INTENT_PATTERNS.put(Intent.FOOD_ORDER, Arrays.asList(
            Pattern.compile("\\(quer|quero|gostaria|peço|pedir)\\b.*\\(comida|comer|pizza|hambúrguer|lanche)\\b", Pattern.CASE_INSENSITIVE),
            Pattern.compile("\\(fome|comer)\\b", Pattern.CASE_INSENSITIVE)
        ));
        
        // Reserva de voo
        INTENT_PATTERNS.put(Intent.FLIGHT_BOOKING, Arrays.asList(
            Pattern.compile("\\(reservar|comprar|passagem|voo|aviao|aéreo)\\b", Pattern.CASE_INSENSITIVE)
        ));
    }
    
    public static Intent classify(String message) {
        String normalizedMessage = message.toLowerCase().trim();
        
        for (Map.Entry<Intent, List<Pattern>> entry : INTENT_PATTERNS.entrySet()) {
            Intent intent = entry.getKey();
            List<Pattern> patterns = entry.getValue();
            
            for (Pattern pattern : patterns) {
                if (pattern.matcher(normalizedMessage).find()) {
                    return intent;
                }
            }
        }
        
        return Intent.UNKNOWN;
    }
    
    public static void main(String[] args) {
        System.out.println(classify("Olá, como você está?"));  // GREETING
        System.out.println(classify("Até logo!"));             // GOODBYE
        System.out.println(classify("Obrigado pela ajuda"));    // THANKS
        System.out.println(classify("Como está o clima hoje?")); // WEATHER_QUESTION
        System.out.println(classify("Quero uma pizza"));        // FOOD_ORDER
        System.out.println(classify("Preciso reservar um voo")); // FLIGHT_BOOKING
        System.out.println(classify("Qual é a capital da França?")); // UNKNOWN
    }
}


```

## 19.4 Extraindo Entidades

Agora que podemos classificar intenções, vamos extrair entidades das mensagens.

### 19.4.1 Exemplo 2: Extração de entidades com regex

``` java

import java.util.*;

import java.util.regex.*;



public class EntityExtractor {
    
    public static class Entity {
        public final String type;
        public final String value;
        public final int start;
        public final int end;
        
        public Entity(String type, String value, int start, int end) {
            this.type = type;
            this.value = value;
            this.start = start;
            this.end = end;
        }
        
        @Override
        public String toString() {
            return String.format("Entity{type='%s', value='%s', start=%d, end=%d}", type, value, start, end);
        }
    }
    
    // Mapa de padrões para entidades
    private static final Map<String, Pattern> ENTITY_PATTERNS = new HashMap<>();
    
    static {
        // Localizações (cidades brasileiras e países)
        ENTITY_PATTERNS.put("location", Pattern.compile(
            "\\(são paulo|rio de janeiro|brasilia|salvador|recife|porto alegre|belo horizonte|curitiba|" +
            "manaus|belém|fortaleza|natal|joão pessoa|campinas|santos|goiânia|brasil|portugal|eua|" +
            "estados unidos|japão|china|alemanha|frança|inglaterra|espanha|italia)\\b",
            Pattern.CASE_INSENSITIVE
        ));
        
        // Tipos de comida
        ENTITY_PATTERNS.put("food_type", Pattern.compile(
            "\\(pizza|hambúrguer|sushi|lanche|churrasco|feijoada|moqueca|pão|bolo|café|suco|água|refrigerante|cerveja)\\b",
            Pattern.CASE_INSENSITIVE
        ));
        
        // Datas (formato simples)
        ENTITY_PATTERNS.put("date", Pattern.compile(
            "\\(hoje|amanhã|ontem|segunda|terça|quarta|quinta|sexta|sábado|domingo|" +
            "segunda-feira|terça-feira|quarta-feira|quinta-feira|sexta-feira|" +
            "\\d{1,2}/\\d{1,2}/\\d{4}\")",
            Pattern.CASE_INSENSITIVE
        ));
        
        // Horários
        ENTITY_PATTERNS.put("time", Pattern.compile(
            "\\(\\d{1,2}:\\d{2}|\\d{1,2}h\\d{2}|manhã|tarde|noite|meio-dia|meia-noite)\\b",
            Pattern.CASE_INSENSITIVE
        ));
        
        // Números (para quantidades, preços, etc.)
        ENTITY_PATTERNS.put("number", Pattern.compile("\\d+"));
        
        // Nomes próprios (iniciais maiúsculas seguidas de minúsculas)
        ENTITY_PATTERNS.put("person", Pattern.compile("[A-Z][a-z]+([ ][A-Z][a-z]+)*"));
    }
    
    public static List<Entity> extract(String message) {
        List<Entity> entities = new ArrayList<>();
        
        for (Map.Entry<String, Pattern> entry : ENTITY_PATTERNS.entrySet()) {
            String entityType = entry.getKey();
            Pattern pattern = entry.getValue();
            Matcher matcher = pattern.matcher(message);
            
            while (matcher.find()) {
                String value = matcher.group();
                int start = matcher.start();
                int end = matcher.end();
                entities.add(new Entity(entityType, value, start, end));
            }
        }
        
        return entities;
    }
    
    public static void main(String[] args) {
        String message = "Quero reservar um voo para São Paulo amanhã às 15:00";
        List<Entity> entities = extract(message);
        
        System.out.println("Mensagem: " + message);
        System.out.println("Entidades encontradas:");
        for (Entity entity : entities) {
            System.out.println("  " + entity);
        }
    }
}


```

### 19.4.2 Exemplo 3: Extração de entidades com contexto

Às vezes, precisamos entender o contexto para extrair entidades corretamente. Por exemplo, em “Quero ir de São Paulo para Rio de Janeiro”, precisamos identificar qual é a origem e qual é o destino.

``` java

import java.util.*;

import java.util.regex.*;



public class ContextualEntityExtractor {
    
    public static class Entity {
        public final String type;
        public final String value;
        public final String role; // papel da entidade (origem, destino, etc.)
        
        public Entity(String type, String value, String role) {
            this.type = type;
            this.value = value;
            this.role = role;
        }
        
        @Override
        public String toString() {
            return String.format("Entity{type='%s', value='%s', role='%s'}", type, value, role);
        }
    }
    
    public static List<Entity> extractFlightInfo(String message) {
        List<Entity> entities = new ArrayList<>();
        message = message.toLowerCase();
        
        // Padron para "de [origem] para [destino]"
        Pattern fromToPattern = Pattern.compile(
            "de (\\w+(?: \\w+)*) para (\\w+(?: \\w+)*)",
            Pattern.CASE_INSENSITIVE
        );
        Matcher matcher = fromToPattern.matcher(message);
        
        if (matcher.find()) {
            String origin = matcher.group(1);
            String destination = matcher.group(2);
            entities.add(new Entity("location", origin, "origin"));
            entities.add(new Entity("location", destination, "destination"));
        }
        
        // Padron para "[origem] para [destino]"
        Pattern toPattern = Pattern.compile(
            "(\\w+(?: \\w+)*) para (\\w+(?: \\w+)*)",
            Pattern.CASE_INSENSITIVE
        );
        matcher = toPattern.matcher(message);
        
        if (matcher.find()) {
            String origin = matcher.group(1);
            String destination = matcher.group(2);
            entities.add(new Entity("location", origin, "origin"));
            entities.add(new Entity("location", destination, "destination"));
        }
        
        // Extrai data
        Pattern datePattern = Pattern.compile(
            "(hoje|amanhã|ontem|\\d{1,2}/\\d{1,2}/\\d{4})",
            Pattern.CASE_INSENSITIVE
        );
        matcher = datePattern.matcher(message);
        
        while (matcher.find()) {
            entities.add(new Entity("date", matcher.group(), "date"));
        }
        
        return entities;
    }
    
    public static void main(String[] args) {
        String message = "Quero um voo de São Paulo para Rio de Janeiro amanhã";
        List<Entity> entities = extractFlightInfo(message);
        
        System.out.println("Mensagem: " + message);
        System.out.println("Entidades contextuais:");
        for (Entity entity : entities) {
            System.out.println("  " + entity);
        }
    }
}


```

## 19.5 Integração: Intents + Entidades

Agora vamos integrar o classificador de intenções com o extrator de entidades para criar um sistema mais completo.

### 19.5.1 Exemplo 4: Processador de mensagens completo

``` java

import java.util.*;

import java.util.regex.*;



public class MessageProcessor {
    
    public enum Intent {
        GREETING, GOODBYE, THANKS, WEATHER_QUESTION, 
        FOOD_ORDER, FLIGHT_BOOKING, UNKNOWN
    }
    
    public static class Entity {
        public final String type;
        public final String value;
        
        public Entity(String type, String value) {
            this.type = type;
            this.value = value;
        }
    }
    
    public static class ProcessedMessage {
        public final Intent intent;
        public final List<Entity> entities;
        public final String originalMessage;
        
        public ProcessedMessage(Intent intent, List<Entity> entities, String originalMessage) {
            this.intent = intent;
            this.entities = entities;
            this.originalMessage = originalMessage;
        }
    }
    
    // Classificador de intenções (simplificado)
    private static Intent classifyIntent(String message) {
        message = message.toLowerCase();
        
        if (message.contains("oi") || message.contains("olá") || message.contains("hey")) {
            return Intent.GREETING;
        } else if (message.contains("tchau") || message.contains("adeus") || message.contains("até")) {
            return Intent.GOODBYE;
        } else if (message.contains("obrigado") || message.contains("valeu") || message.contains("agradeço")) {
            return Intent.THANKS;
        } else if (message.contains("clima") || message.contains("tempo")) {
            return Intent.WEATHER_QUESTION;
        } else if (message.contains("voo") || message.contains("passagem")) {
            return Intent.FLIGHT_BOOKING;
        } else if (message.contains("comida") || message.contains("comer") || message.contains("pizza")) {
            return Intent.FOOD_ORDER;
        }
        
        return Intent.UNKNOWN;
    }
    
    // Extrator de entidades (simplificado)
    private static List<Entity> extractEntities(String message) {
        List<Entity> entities = new ArrayList<>();
        
        // Localizações
        Pattern locationPattern = Pattern.compile(
            "\\(são paulo|rio de janeiro|brasilia|salvador|recife)\\b",
            Pattern.CASE_INSENSITIVE
        );
        Matcher matcher = locationPattern.matcher(message);
        while (matcher.find()) {
            entities.add(new Entity("location", matcher.group()));
        }
        
        // Datas
        Pattern datePattern = Pattern.compile(
            "\\(hoje|amanhã|ontem|\\d{1,2}/\\d{1,2}/\\d{4})\\b",
            Pattern.CASE_INSENSITIVE
        );
        matcher = datePattern.matcher(message);
        while (matcher.find()) {
            entities.add(new Entity("date", matcher.group()));
        }
        
        // Tipos de comida
        Pattern foodPattern = Pattern.compile(
            "\\(pizza|hambúrguer|sushi)\\b",
            Pattern.CASE_INSENSITIVE
        );
        matcher = foodPattern.matcher(message);
        while (matcher.find()) {
            entities.add(new Entity("food_type", matcher.group()));
        }
        
        return entities;
    }
    
    public static ProcessedMessage process(String message) {
        Intent intent = classifyIntent(message);
        List<Entity> entities = extractEntities(message);
        return new ProcessedMessage(intent, entities, message);
    }
    
    public static String generateResponse(ProcessedMessage processedMessage) {
        Intent intent = processedMessage.intent;
        List<Entity> entities = processedMessage.entities;
        
        switch (intent) {
            case GREETING:
                return "Olá! Como posso te ajudar hoje?";
            
            case GOODBYE:
                return "Até logo! Tenha um bom dia!";
            
            case THANKS:
                return "De nada! Fico feliz em ajudar.";
            
            case WEATHER_QUESTION:
                String location = "aqui";
                for (Entity entity : entities) {
                    if (entity.type.equals("location")) {
                        location = entity.value;
                        break;
                    }
                }
                return String.format("O clima em %s está ensolarado hoje.", location);
            
            case FOOD_ORDER:
                String food = "algo gostoso";
                for (Entity entity : entities) {
                    if (entity.type.equals("food_type")) {
                        food = entity.value;
                        break;
                    }
                }
                return String.format("Certo! Vou pedir um(a) %s para você.", food);
            
            case FLIGHT_BOOKING:
                String origin = "origem";
                String destination = "destino";
                String date = "hoje";
                
                for (Entity entity : entities) {
                    if (entity.type.equals("location")) {
                        if (origin.equals("origem")) {
                            origin = entity.value;
                        } else {
                            destination = entity.value;
                        }
                    } else if (entity.type.equals("date")) {
                        date = entity.value;
                    }
                }
                return String.format("Ok, vou procurar voos de %s para %s na data %s.", 
                    origin, destination, date);
            
            case UNKNOWN:
            default:
                return "Desculpe, não entendi. Poderia repetir ou ser mais específico?";
        }
    }
    
    public static void main(String[] args) {
        String[] messages = {
            "Olá, como você está?",
            "Até logo!",
            "Obrigado pela ajuda",
            "Como está o clima em São Paulo hoje?",
            "Quero pedir uma pizza",
            "Preciso de um voo de São Paulo para Rio de Janeiro amanhã"
        };
        
        for (String message : messages) {
            System.out.println("Usuário: " + message);
            ProcessedMessage processed = process(message);
            System.out.println("  Intent: " + processed.intent);
            System.out.println("  Entidades: " + processed.entities);
            String response = generateResponse(processed);
            System.out.println("Bot: " + response);
            System.out.println();
        }
    }
}


```

## 19.6 Vetores de Palavras e Similaridade (Conceitual)

Em sistemas mais avançados, usamos **word embeddings** (vetores de palavras) para representar palavras em um espaço vetorial. Palavras com significados semelhantes terão vetores semelhantes.

Em Java, podemos usar bibliotecas como **DL4J** (Deep Learning for Java) ou integrar com modelos pré-treinados. Para fins didáticos, vamos simular um sistema simples.

### 19.6.1 Exemplo 5: Similaridade de palavras (simplificado)

``` java

import java.util.*;



public class WordSimilarity {
    
    // Mapa de palavras para vetores (simplificado - apenas 3 dimensões)
    private static final Map<String, double[]> WORD_VECTORS = new HashMap<>();
    
    static {
        // Vetores fictícios para demonstração
        WORD_VECTORS.put("cachorro", new double[]{0.8, 0.2, 0.1});
        WORD_VECTORS.put("gato", new double[]{0.7, 0.3, 0.2});
        WORD_VECTORS.put("animal", new double[]{0.75, 0.25, 0.15});
        WORD_VECTORS.put("carro", new double[]{0.1, 0.8, 0.3});
        WORD_VECTORS.put("ônibus", new double[]{0.2, 0.7, 0.4});
        WORD_VECTORS.put("veículo", new double[]{0.15, 0.75, 0.35});
        WORD_VECTORS.put("computador", new double[]{0.3, 0.1, 0.9});
        WORD_VECTORS.put("celular", new double[]{0.4, 0.2, 0.8});
        WORD_VECTORS.put("tecnologia", new double[]{0.35, 0.15, 0.85});
    }
    
    // Calcula a similaridade de cosseno entre dois vetores
    public static double cosineSimilarity(double[] vec1, double[] vec2) {
        double dotProduct = 0.0;
        double norm1 = 0.0;
        double norm2 = 0.0;
        
        for (int i = 0; i < vec1.length; i++) {
            dotProduct += vec1[i] * vec2[i];
            norm1 += Math.pow(vec1[i], 2);
            norm2 += Math.pow(vec2[i], 2);
        }
        
        norm1 = Math.sqrt(norm1);
        norm2 = Math.sqrt(norm2);
        
        if (norm1 == 0 || norm2 == 0) {
            return 0.0;
        }
        
        return dotProduct / (norm1 * norm2);
    }
    
    public static double getSimilarity(String word1, String word2) {
        double[] vec1 = WORD_VECTORS.getOrDefault(word1.toLowerCase(), new double[]{0, 0, 0});
        double[] vec2 = WORD_VECTORS.getOrDefault(word2.toLowerCase(), new double[]{0, 0, 0});
        
        return cosineSimilarity(vec1, vec2);
    }
    
    public static void main(String[] args) {
        System.out.println("Similaridade entre 'cachorro' e 'gato': " + 
            getSimilarity("cachorro", "gato"));
        System.out.println("Similaridade entre 'cachorro' e 'animal': " + 
            getSimilarity("cachorro", "animal"));
        System.out.println("Similaridade entre 'cachorro' e 'carro': " + 
            getSimilarity("cachorro", "carro"));
        System.out.println("Similaridade entre 'carro' e 'ônibus': " + 
            getSimilarity("carro", "ônibus"));
        System.out.println("Similaridade entre 'computador' e 'tecnologia': " + 
            getSimilarity("computador", "tecnologia"));
    }
}


```

## 19.7 Evolução do projeto: Chatbot com intents e entidades

Neste capítulo, adicionamos:

1.  **Classificação de intenções** usando expressões regulares

2.  **Extração de entidades** com padrões contextuais

3.  **Integração de intents e entidades** para gerar respostas inteligentes

4.  **Conceitos de similaridade** usando vetores de palavras

Esses recursos permitem que nosso chatbot:

- Entenda o que o usuário quer fazer (intent)

- Identifique informações específicas (entidades)

- Responda de forma mais contextualmente relevante

## 19.8 Prática verificável

1.  Implemente o `IntentClassifier` com pelo menos 5 intents diferentes.

2.  Crie o `EntityExtractor` que identifica pelo menos 3 tipos de entidades.

3.  Desenvolva o `ContextualEntityExtractor` para extrair entidades com papéis específicos.

4.  Integre tudo no `MessageProcessor` com pelo menos 10 mensagens de teste.

5.  (Opcional) Implemente o `WordSimilarity` e teste com diferentes palavras.

**Critérios de conclusão:**

- Todos os exemplos compilam com `javac --release 21`

- O classificador de intenções identifica corretamente os intents

- O extrator de entidades finda as informações relevantes

- O processador de mensagens gera respostas apropriadas

- O código segue as convenções de nomeação Java

> **Antes de avançar**
>
> Você deve ser capaz de explicar:
>
> - O que são intents e entidades?
>
> - Como classificar intenções usando expressões regulares?
>
> - Como extrair entidades de uma mensagem?
>
> - Como integrar intents e entidades para gerar respostas?
>
> - Como a similaridade de palavras pode ajudar em chatbots?

## 19.9 Recursos adicionais

- [NLTK - Natural Language Toolkit (Python)](https://www.nltk.org/)

- [spaCy - Industrial-strength NLP (Python)](https://spacy.io/)

- [DL4J - Deep Learning for Java](https://deeplearning4j.konduit.ai/)

- [Word2Vec - Word Embeddings](https://en.wikipedia.org/wiki/Word2vec)

- [GloVe - Global Vectors for Word Representation](https://nlp.stanford.edu/projects/glove/)
