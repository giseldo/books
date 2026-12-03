# Projeto Final: Chatbot Avançado

*Integrando todos os conceitos em um chatbot completo*

## 22.1 Objetivos de aprendizagem

Ao concluir este capítulo, você será capaz de:

- integrar todos os conceitos aprendidos (intents, entidades, regex, estado, banco de dados);

- projetar uma arquitetura de chatbot modular e extensível;

- implementar um chatbot completo com múltiplas funcionalidades;

- lidar com erros e situações inesperadas de forma elegante;

- testar e validar o chatbot de ponta a ponta.

## 22.2 Visão geral do projeto

![Arquitetura do Chatbot Avançado.](assets/introducao-a-programacao-em-java/en/assets/illustrations/chatbot-avancado-arquitetura.svg)

***Figura 22.1.** Arquitetura do Chatbot Avançado.*

Vamos criar um chatbot chamado **TutorJavaBot Avançado** que integra:

1.  **Processamento de linguagem natural** (regex, intents, entidades)

2.  **Gerenciamento de estado** (máquina de estados, slots)

3.  **Acesso a dados** (SQLite, consultas seguras)

4.  **Geração de respostas inteligentes** (transformação de pronomes, variedade)

5.  **Interface amigável** (console com histórico, formatação)

## 22.3 Arquitetura do sistema

### 22.3.1 Camadas do chatbot

``` text

+------------------+

|   Interface      |  <-- Envia/recebe mensagens

+------------------+

|   Controlador    |  <-- Gerencia fluxo

+------------------+

| Processador de   |  <-- Classifica intents, extrai entidades

|   Mensagens      |

+------------------+

| Gerenciador de   |  <-- Mantém estado e contexto

|   Estado         |

+------------------+

|   Banco de       |  <-- Armazena dados

|   Dados          |

+------------------+
```

### 22.3.2 Estrutura de classes

``` text

ChatbotApp (main)
    ↓
ChatbotController
    ├─ MessageProcessor
    │   ├─ IntentClassifier
    │   └─ EntityExtractor
    ├─ StateManager
    │   └─ SlotFiller
    ├─ DatabaseManager
    └─ ResponseGenerator
        └─ PronounReplacer
```

## 22.4 Implementação completa

### 22.4.1 Passo 1: Definindo os Intents

``` java

package chatbot;

/**
 * Intents suportados pelo chatbot.
 */
public enum Intent {
    GREETING,           // Cumprimentos
    GOODBYE,           // Despedidas
    THANKS,            // Agradecimentos
    HELP,              // Pedido de ajuda
    SEARCH_RESTAURANT, // Busca de restaurante
    BOOK_TABLE,         // Reserva de mesa
    WEATHER,            // Pergunta sobre clima
    JOKE,              // Pedido de piada
    UNKNOWN            // Desconhecido
}


```

### 22.4.2 Passo 2: Classificador de Intents

``` java

package chatbot;

import java.util.*;

import java.util.regex.*;



/**
 * Classifica mensagens do usuário em intents.
 */
public class IntentClassifier {
    
    private static final Map<Intent, List<Pattern>> PATTERNS = new EnumMap<>(Intent.class);
    
    static {
        PATTERNS.put(Intent.GREETING, Arrays.asList(
            Pattern.compile("\\(oi|olá|bom dia|boa tarde|boa noite|hey|e ai)\\b", Pattern.CASE_INSENSITIVE)
        ));
        
        PATTERNS.put(Intent.GOODBYE, Arrays.asList(
            Pattern.compile("\\(tchau|adeus|até|falou|flw|xau)\\b", Pattern.CASE_INSENSITIVE)
        ));
        
        PATTERNS.put(Intent.THANKS, Arrays.asList(
            Pattern.compile("\\(obrigado|obrigada|valeu|agradeço|thanks)\\b", Pattern.CASE_INSENSITIVE)
        ));
        
        PATTERNS.put(Intent.HELP, Arrays.asList(
            Pattern.compile("\\(ajuda|socorro|o que você faz)\\b", Pattern.CASE_INSENSITIVE)
        ));
        
        PATTERNS.put(Intent.SEARCH_RESTAURANT, Arrays.asList(
            Pattern.compile("\\(restaurante|comer|jantar|pizza|sushi|churrasco)\\b", Pattern.CASE_INSENSITIVE)
        ));
        
        PATTERNS.put(Intent.BOOK_TABLE, Arrays.asList(
            Pattern.compile("\\(reservar|reserva|mesa|lugar)\\b", Pattern.CASE_INSENSITIVE)
        ));
        
        PATTERNS.put(Intent.WEATHER, Arrays.asList(
            Pattern.compile("\\(clima|tempo|chuva|sol|frio|quente)\\b", Pattern.CASE_INSENSITIVE)
        ));
        
        PATTERNS.put(Intent.JOKE, Arrays.asList(
            Pattern.compile("\\(piada|conto|gracejo|engraçado)\\b", Pattern.CASE_INSENSITIVE)
        ));
    }
    
    public static Intent classify(String message) {
        String normalized = message.toLowerCase().trim();
        
        for (Map.Entry<Intent, List<Pattern>> entry : PATTERNS.entrySet()) {
            for (Pattern pattern : entry.getValue()) {
                if (pattern.matcher(normalized).find()) {
                    return entry.getKey();
                }
            }
        }
        
        return Intent.UNKNOWN;
    }
}


```

### 22.4.3 Passo 3: Extrator de Entidades

``` java

package chatbot;

import java.util.*;

import java.util.regex.*;



/**
 * Extrai entidades de mensagens.
 */
public class EntityExtractor {
    
    public static class Entity {
        public final String type;
        public final String value;
        
        public Entity(String type, String value) {
            this.type = type;
            this.value = value;
        }
        
        @Override
        public String toString() {
            return String.format("%s:%s", type, value);
        }
    }
    
    private static final Map<String, Pattern> ENTITY_PATTERNS = new HashMap<>();
    
    static {
        ENTITY_PATTERNS.put("food", Pattern.compile(
            "\\(pizza|sushi|churrasco|churrascaria|italiano|japonês|brasileiro)\\b",
            Pattern.CASE_INSENSITIVE
        ));
        
        ENTITY_PATTERNS.put("price", Pattern.compile(
            "\\(barato|médio|caro|econômico|luxo)\\b",
            Pattern.CASE_INSENSITIVE
        ));
        
        ENTITY_PATTERNS.put("area", Pattern.compile(
            "\\(centro|norte|sul|leste|oeste)\\b",
            Pattern.CASE_INSENSITIVE
        ));
        
        ENTITY_PATTERNS.put("date", Pattern.compile(
            "\\(hoje|amanhã|ontem|segunda|terça|quarta|quinta|sexta|sábado|domingo)\\b",
            Pattern.CASE_INSENSITIVE
        ));
        
        ENTITY_PATTERNS.put("time", Pattern.compile(
            "\\d{1,2}:\\d{2}", Pattern.CASE_INSENSITIVE
        ));
        
        ENTITY_PATTERNS.put("people", Pattern.compile(
            "\\d+", Pattern.CASE_INSENSITIVE
        ));
    }
    
    public static List<Entity> extract(String message) {
        List<Entity> entities = new ArrayList<>();
        
        for (Map.Entry<String, Pattern> entry : ENTITY_PATTERNS.entrySet()) {
            Matcher matcher = entry.getValue().matcher(message);
            while (matcher.find()) {
                entities.add(new Entity(entry.getKey(), matcher.group()));
            }
        }
        
        return entities;
    }
}


```

### 22.4.4 Passo 4: Gerenciador de Estado

``` java

package chatbot;

import java.util.*;



/**
 * Gerencia o estado da conversa.
 */
public class StateManager {
    
    public enum State {
        IDLE,              // Aguardando comando
        COLLECTING_SLOTS,  // Coletando informações
        CONFIRMING,        // Confirmando pedido
        EXECUTING          // Executando ação
    }
    
    public static class Slot {
        public final String name;
        public final String question;
        public String value;
        
        public Slot(String name, String question) {
            this.name = name;
            this.question = question;
            this.value = null;
        }
        
        public boolean isFilled() {
            return value != null && !value.isEmpty();
        }
    }
    
    private State currentState;
    private Intent currentIntent;
    private List<Slot> slots;
    private int currentSlotIndex;
    private Map<String, String> context;
    
    public StateManager() {
        currentState = State.IDLE;
        slots = new ArrayList<>();
        context = new HashMap<>();
    }
    
    public void startConversation(Intent intent, List<Slot> requiredSlots) {
        currentIntent = intent;
        currentState = State.COLLECTING_SLOTS;
        slots = requiredSlots;
        currentSlotIndex = 0;
        context.clear();
    }
    
    public void endConversation() {
        currentState = State.IDLE;
        currentIntent = null;
        slots.clear();
        currentSlotIndex = 0;
        context.clear();
    }
    
    public State getCurrentState() {
        return currentState;
    }
    
    public Intent getCurrentIntent() {
        return currentIntent;
    }
    
    public Slot getCurrentSlot() {
        if (currentSlotIndex < slots.size()) {
            return slots.get(currentSlotIndex);
        }
        return null;
    }
    
    public void fillCurrentSlot(String value) {
        if (currentSlotIndex < slots.size()) {
            slots.get(currentSlotIndex).value = value;
            context.put(slots.get(currentSlotIndex).name, value);
            currentSlotIndex++;
        }
    }
    
    public boolean allSlotsFilled() {
        for (Slot slot : slots) {
            if (!slot.isFilled()) {
                return false;
            }
        }
        return true;
    }
    
    public Map<String, String> getContext() {
        return new HashMap<>(context);
    }
    
    public void advanceState() {
        switch (currentState) {
            case COLLECTING_SLOTS:
                if (allSlotsFilled()) {
                    currentState = State.CONFIRMING;
                }
                break;
            case CONFIRMING:
                currentState = State.EXECUTING;
                break;
            case EXECUTING:
                currentState = State.IDLE;
                break;
        }
    }
}


```

### 22.4.5 Passo 5: Gerador de Respostas

``` java

package chatbot;

import java.util.*;

import java.util.regex.*;



/**
 * Gera respostas com base no contexto.
 */
public class ResponseGenerator {
    
    private static final Random RANDOM = new Random();
    
    // Respostas para cada intent
    private static final Map<Intent, List<String>> INTENT_RESPONSES = new EnumMap<>(Intent.class);
    
    static {
        INTENT_RESPONSES.put(Intent.GREETING, Arrays.asList(
            "Olá! Como posso te ajudar hoje?",
            "Oi! Estou aqui para te ajudar.",
            "Bom dia! O que você precisa?"
        ));
        
        INTENT_RESPONSES.put(Intent.GOODBYE, Arrays.asList(
            "Até logo! Tenha um bom dia!",
            "Tchau! Volte sempre!",
            "Até mais! Fique bem!"
        ));
        
        INTENT_RESPONSES.put(Intent.THANKS, Arrays.asList(
            "De nada! Fico feliz em ajudar.",
            "Não há de quê!",
            "Por nada! Estou aqui para isso."
        ));
        
        INTENT_RESPONSES.put(Intent.HELP, Arrays.asList(
            "Posso te ajudar com: restaurantes, reservas, clima, piadas e mais! " +
            "Pergunte algo como: 'Encontre um restaurante italiano' ou 'Conte uma piada'.",
            "Sou um chatbot que pode buscar restaurantes, fazer reservas, " +
            "informar o clima e contar piadas. Tente me fazer uma pergunta!"
        ));
        
        INTENT_RESPONSES.put(Intent.WEATHER, Arrays.asList(
            "Hoje está ensolarado com temperatura agradável.",
            "O clima está bom para um passeio!",
            "Previsão do tempo: sol com algumas nuvens."
        ));
        
        INTENT_RESPONSES.put(Intent.JOKE, Arrays.asList(
            "Por que o Java é tão popular? Porque ele é 'class'! 😄",
            "Qual é o tipo de dado favorito do programador? O 'boolean' porque é sempre true ou false! 😂",
            "Por que o programador não saiu de casa? Porque ele ainda não fez 'commit'! 🤣"
        ));
        
        INTENT_RESPONSES.put(Intent.UNKNOWN, Arrays.asList(
            "Desculpe, não entendi. Poderia repetir ou ser mais claro?",
            "Não estou certo do que você quer. TenteAlguma coisa como 'ajuda'.",
            "Parece que não sei responder isso. Você quer que eu chame alguém?"
        ));
    }
    
    public static String generateRandomResponse(Intent intent) {
        List<String> responses = INTENT_RESPONSES.get(intent);
        return responses.get(RANDOM.nextInt(responses.size()));
    }
    
    public static String replacePronouns(String text) {
        text = Pattern.compile("\\beu\\b").matcher(text).replaceAll("você");
        text = Pattern.compile("\\bmeu\\b").matcher(text).replaceAll("seu");
        text = Pattern.compile("\\bvocê\\b").matcher(text).replaceAll("eu");
        text = Pattern.compile("\\bseu\\b").matcher(text).replaceAll("meu");
        return text;
    }
    
    public static String formatRestaurantResults(List<Map<String, Object>> results) {
        if (results.isEmpty()) {
            return "Desculpe, não encontrei nenhum restaurante com esses critérios.";
        } else if (results.size() == 1) {
            Map<String, Object> r = results.get(0);
            return String.format("Encontrei: %s (%s, %s, %.1f★)",
                r.get("nome"), r.get("faixa_preco"), r.get("area"), r.get("avaliacao"));
        } else {
            StringBuilder sb = new StringBuilder();
            sb.append("Encontrei " + results.size() + " opções:\n");
            for (Map<String, Object> r : results) {
                sb.append(String.format("  - %s (%s, %.1f★)\n", 
                    r.get("nome"), r.get("area"), r.get("avaliacao")));
            }
            return sb.toString();
        }
    }
    
    public static String formatBookingConfirmation(Map<String, String> context) {
        return String.format(
            "Reserva confirmada!\n" +
            "Restaurante: %s\n" +
            "Data: %s\n" +
            "Hora: %s\n" +
            "Pessoas: %s",
            context.getOrDefault("restaurant", "?"),
            context.getOrDefault("date", "?"),
            context.getOrDefault("time", "?"),
            context.getOrDefault("people", "?")
        );
    }
}


```

### 22.4.6 Passo 6: Processador de Mensagens

``` java

package chatbot;

import java.util.*;



/**
 * Processa mensagens do usuário.
 */
public class MessageProcessor {
    
    private IntentClassifier intentClassifier;
    private EntityExtractor entityExtractor;
    private DatabaseManager databaseManager;
    
    public MessageProcessor(DatabaseManager dbManager) {
        this.intentClassifier = new IntentClassifier();
        this.entityExtractor = new EntityExtractor();
        this.databaseManager = dbManager;
    }
    
    public ProcessedMessage process(String message) {
        // Classifica o intent
        Intent intent = intentClassifier.classify(message);
        
        // Extrai entidades
        List<EntityExtractor.Entity> entities = entityExtractor.extract(message);
        
        // Extrai parâmetros
        Map<String, String> params = extractParameters(entities);
        
        return new ProcessedMessage(intent, entities, params);
    }
    
    private Map<String, String> extractParameters(List<EntityExtractor.Entity> entities) {
        Map<String, String> params = new HashMap<>();
        
        for (EntityExtractor.Entity entity : entities) {
            // Se já existe, não sobrescreve (para manter a ordem de prioridade)
            if (!params.containsKey(entity.type)) {
                params.put(entity.type, entity.value);
            }
        }
        
        return params;
    }
    
    public static class ProcessedMessage {
        public final Intent intent;
        public final List<EntityExtractor.Entity> entities;
        public final Map<String, String> params;
        
        public ProcessedMessage(Intent intent, List<EntityExtractor.Entity> entities, Map<String, String> params) {
            this.intent = intent;
            this.entities = entities;
            this.params = params;
        }
    }
}


```

### 22.4.7 Passo 7: Gerenciador de Banco de Dados

``` java

package chatbot;

import java.sql.*;

import java.util.*;



/**
 * Gerencia conexão e consultas ao banco de dados.
 */
public class DatabaseManager {
    
    private static final String DB_URL = "jdbc:sqlite:restaurantes.db";
    
    public DatabaseManager() {
        initializeDatabase();
    }
    
    private void initializeDatabase() {
        try (Connection conn = DriverManager.getConnection(DB_URL);
             Statement stmt = conn.createStatement()) {
            
            stmt.execute("CREATE TABLE IF NOT EXISTS restaurantes (" +
                "id INTEGER PRIMARY KEY AUTOINCREMENT," +
                "nome TEXT NOT NULL," +
                "faixa_preco TEXT CHECK(faixa_preco IN ('barato', 'médio', 'caro'))," +
                "area TEXT CHECK(area IN ('norte', 'sul', 'leste', 'oeste', 'centro'))," +
                "avaliacao REAL)");
            
            // Verifica se já tem dados
            ResultSet rs = stmt.executeQuery("SELECT COUNT(*) FROM restaurantes");
            if (rs.next() && rs.getInt(1) == 0) {
                // Insere dados de exemplo
                stmt.executeUpdate("INSERT INTO restaurantes (nome, faixa_preco, area, avaliacao) VALUES " +
                    "('Pizza Place', 'médio', 'centro', 4.5)," +
                    "('Sushi Corner', 'caro', 'norte', 4.8)," +
                    "('Churrascaria do João', 'caro', 'sul', 4.7)," +
                    "('Lanchonete do Zé', 'barato', 'leste', 4.2)," +
                    "('Restaurante Italiano', 'médio', 'oeste', 4.6)," +
                    "('Bar do Mineiro', 'barato', 'centro', 4.3)");
            }
            
        } catch (SQLException e) {
            System.err.println("Erro ao inicializar banco: " + e.getMessage());
        }
    }
    
    public List<Map<String, Object>> searchRestaurants(Map<String, String> params) throws SQLException {
        List<Map<String, Object>> results = new ArrayList<>();
        
        StringBuilder sql = new StringBuilder("SELECT * FROM restaurantes WHERE 1=1");
        List<String> values = new ArrayList<>();
        
        if (params.containsKey("food")) {
            sql.append(" AND nome LIKE ?");
            values.add("%" + params.get("food") + "%");
        }
        if (params.containsKey("price")) {
            sql.append(" AND faixa_preco = ?");
            values.add(params.get("price"));
        }
        if (params.containsKey("area")) {
            sql.append(" AND area = ?");
            values.add(params.get("area"));
        }
        
        sql.append(" ORDER BY avaliacao DESC");
        
        Connection conn = DriverManager.getConnection(DB_URL);
        PreparedStatement pstmt = conn.prepareStatement(sql.toString());
        
        for (int i = 0; i < values.size(); i++) {
            pstmt.setString(i + 1, values.get(i));
        }
        
        ResultSet rs = pstmt.executeQuery();
        ResultSetMetaData meta = rs.getMetaData();
        
        while (rs.next()) {
            Map<String, Object> row = new HashMap<>();
            for (int i = 1; i <= meta.getColumnCount(); i++) {
                row.put(meta.getColumnName(i), rs.getObject(i));
            }
            results.add(row);
        }
        
        conn.close();
        return results;
    }
}


```

### 22.4.8 Passo 8: Controlador Principal

``` java

package chatbot;

import chatbot.StateManager.Slot;

import java.util.*;



/**
 * Controlador principal do chatbot.
 */
public class ChatbotController {
    
    private StateManager stateManager;
    private MessageProcessor messageProcessor;
    private DatabaseManager databaseManager;
    
    public ChatbotController() {
        this.databaseManager = new DatabaseManager();
        this.messageProcessor = new MessageProcessor(databaseManager);
        this.stateManager = new StateManager();
    }
    
    public String handleMessage(String message) {
        Intent intent = null;
        MessageProcessor.ProcessedMessage processed = null;
        
        // Processa a mensagem
        processed = messageProcessor.process(message);
        intent = processed.intent;
        
        // Verifica o estado atual
        switch (stateManager.getCurrentState()) {
            case IDLE:
                return handleIdleState(message, intent, processed);
                
            case COLLECTING_SLOTS:
                return handleCollectingSlotsState(message, intent, processed);
                
            case CONFIRMING:
                return handleConfirmingState(message);
                
            case EXECUTING:
                return handleExecutingState(message);
                
            default:
                return ResponseGenerator.generateRandomResponse(Intent.UNKNOWN);
        }
    }
    
    private String handleIdleState(String message, Intent intent, 
                                   MessageProcessor.ProcessedMessage processed) {
        switch (intent) {
            case GREETING:
            case GOODBYE:
            case THANKS:
            case HELP:
            case WEATHER:
            case JOKE:
                return ResponseGenerator.generateRandomResponse(intent);
                
            case SEARCH_RESTAURANT:
                try {
                    List<Map<String, Object>> results = 
                        databaseManager.searchRestaurants(processed.params);
                    return ResponseGenerator.formatRestaurantResults(results);
                } catch (SQLException e) {
                    return "Erro ao buscar restaurantes: " + e.getMessage();
                }
                
            case BOOK_TABLE:
                // Inicia fluxo de reserva
                List<Slot> slots = Arrays.asList(
                    new Slot("restaurant", "Qual restaurante?"),
                    new Slot("date", "Para qual data?"),
                    new Slot("time", "Que horário?"),
                    new Slot("people", "Para quantas pessoas?")
                );
                stateManager.startConversation(intent, slots);
                return stateManager.getCurrentSlot().question;
                
            case UNKNOWN:
            default:
                return ResponseGenerator.generateRandomResponse(intent);
        }
    }
    
    private String handleCollectingSlotsState(String message, Intent intent, 
                                               MessageProcessor.ProcessedMessage processed) {
        Slot currentSlot = stateManager.getCurrentSlot();
        
        // Verifica se a mensagem preenche o slot atual
        String value = extractSlotValue(currentSlot.name, message, processed);
        
        if (value != null) {
            stateManager.fillCurrentSlot(value);
            
            if (stateManager.allSlotsFilled()) {
                stateManager.advanceState();
                return formatConfirmation();
            } else {
                return stateManager.getCurrentSlot().question;
            }
        }
        
        return "Não entendi. " + currentSlot.question;
    }
    
    private String handleConfirmingState(String message) {
        if (message.toLowerCase().contains("sim") || 
            message.toLowerCase().contains("ok") ||
            message.toLowerCase().contains("confirm")) {
            stateManager.advanceState();
            return ResponseGenerator.formatBookingConfirmation(stateManager.getContext());
        } else if (message.toLowerCase().contains("não") || 
                   message.toLowerCase().contains("cancel")) {
            stateManager.endConversation();
            return "Reserva cancelada. Como posso te ajudar?";
        } else {
            return "Confirma ou cancela?";
        }
    }
    
    private String handleExecutingState(String message) {
        stateManager.endConversation();
        return "Ação executada! " + ResponseGenerator.generateRandomResponse(Intent.THANKS);
    }
    
    private String extractSlotValue(String slotName, String message, 
                                    MessageProcessor.ProcessedMessage processed) {
        // Verifica se tem a entidade correspondente
        for (EntityExtractor.Entity entity : processed.entities) {
            if (entity.type.equals(slotName)) {
                return entity.value;
            }
        }
        
        // Verifica nos parâmetros
        if (processed.params.containsKey(slotName)) {
            return processed.params.get(slotName);
        }
        
        // Tenta extrair diretamente da mensagem
        switch (slotName) {
            case "restaurant":
                if (message.toLowerCase().contains("pizza")) return "Pizza Place";
                if (message.toLowerCase().contains("sushi")) return "Sushi Corner";
                if (message.toLowerCase().contains("churrasco")) return "Churrascaria do João";
                break;
                
            case "date":
                if (message.toLowerCase().contains("hoje")) return "hoje";
                if (message.toLowerCase().contains("amanhã")) return "amanhã";
                break;
                
            case "time":
                if (message.matches(".*\\d{1,2}:\\d{2}.*")) {
                    return message.replaceAll(".*(\\d{1,2}:\\d{2}).*", "$1");
                }
                break;
                
            case "people":
                if (message.matches(".*\\d+.*")) {
                    return message.replaceAll(".*(\\d+).*", "$1");
                }
                break;
        }
        
        return null;
    }
    
    private String formatConfirmation() {
        Map<String, String> context = stateManager.getContext();
        StringBuilder sb = new StringBuilder();
        sb.append("Por favor, confirme a reserva:\n");
        for (Map.Entry<String, String> entry : context.entrySet()) {
            sb.append(String.format("  %s: %s\n", entry.getKey(), entry.getValue()));
        }
        sb.append("Confirma? (sim/não)");
        return sb.toString();
    }
}


```

### 22.4.9 Passo 9: Aplicação Principal

``` java

package chatbot;

import java.util.Scanner;



/**
 * Aplicação principal do chatbot.
 */
public class ChatbotApp {
    
    public static void main(String[] args) {
        ChatbotController controller = new ChatbotController();
        Scanner scanner = new Scanner(System.in);
        
        System.out.println("=== TutorJavaBot Avançado ===");
        System.out.println("Digite 'sair' para encerrar.");
        System.out.println("Digite 'ajuda' para ver opções.\n");
        
        while (true) {
            System.out.print("Usuário: ");
            String input = scanner.nextLine();
            
            if (input.equalsIgnoreCase("sair")) {
                System.out.println("Bot: Até logo!");
                break;
            }
            
            String response = controller.handleMessage(input);
            System.out.println("Bot: " + response);
            System.out.println();
        }
        
        scanner.close();
    }
}


```

## 22.5 Estrutura de diretórios

``` text

chatbot/
├── ChatbotApp.java          // Classe principal
├── ChatbotController.java   // Controlador
├── DatabaseManager.java     // Gerenciador de banco
├── EntityExtractor.java     // Extrator de entidades
├── IntentClassifier.java    // Classificador de intents
├── MessageProcessor.java    // Processador de mensagens
├── ResponseGenerator.java   // Gerador de respostas
└── StateManager.java        // Gerenciador de estado
```

## 22.6 Compilando e executando

### 22.6.1 Passo 1: Baixar o driver SQLite JDBC

Baixe o arquivo JAR mais recente de: <https://github.com/xerial/sqlite-jdbc/releases>

Coloque o arquivo `sqlite-jdbc-<versão>.jar` no diretório `examples/lib/`.

### 22.6.2 Passo 2: Compilar

No diretório `chatbot/`, execute:

``` powershell

cd examples/src/chatbot

javac -cp ../../lib/sqlite-jdbc-*.jar *.java
```

### 22.6.3 Passo 3: Executar

``` powershell

java -cp .;../../lib/sqlite-jdbc-*.jar ChatbotApp
```

Ou no Linux/Mac:

``` bash

java -cp .:../../lib/sqlite-jdbc-*.jar ChatbotApp
```

## 22.7 Testando o chatbot

### 22.7.1 Testes básicos

``` text

Usuário: Olá
Bot: Olá! Como posso te ajudar hoje?

Usuário: Ajuda
Bot: Posso te ajudar com: restaurantes, reservas, clima, piadas e mais! ...

Usuário: Encontre um restaurante italiano
Bot: Encontrei 1 opções:
  - Restaurante Italiano (oeste, 4.6★)

Usuário: Conte uma piada
Bot: Por que o Java é tão popular? Porque ele é 'class'! 😄

Usuário: Quero reservar uma mesa
Bot: Qual restaurante?

Usuário: Pizza Place
Bot: Para qual data?

Usuário: amanhã
Bot: Que horário?

Usuário: 20:00
Bot: Para quantas pessoas?

Usuário: 4
Bot: Por favor, confirme a reserva:
  restaurant: Pizza Place
  date: amanhã
  time: 20:00
  people: 4
Confirma? (sim/não)

Usuário: sim
Bot: Reserva confirmada!
Restaurante: Pizza Place
Data: amanhã
Hora: 20:00
Pessoas: 4
```

## 22.8 Evolução do projeto

Neste capítulo final, integramos todos os conceitos:

1.  **Intents e Entidades** (Capítulo 3): Classificação e extração
2.  **Expressões Regulares** (Capítulo 2): Processamento de texto
3.  **Gerenciamento de Estado** (Capítulo 4): Máquina de estados e slots
4.  **Banco de Dados** (Capítulo 5): SQLite e consultas seguras
5.  **Geração de Respostas**: Transformação de pronomes e variedade

O resultado é um chatbot completo que:

- Entende intenções do usuário
- Extrai informações específicas
- Mantém contexto da conversa
- Acessa dados reais
- Fornece respostas naturais
- Lida com múltiplas funcionalidades

## 22.9 Prática verificável

1.  Implemente todas as classes do pacote `chatbot`
2.  Baixe o driver SQLite JDBC
3.  Compile e execute o `ChatbotApp`
4.  Teste todas as funcionalidades:
    - Cumprimentos
    - Busca de restaurantes
    - Reserva de mesa
    - Perguntas sobre clima
    - Piadas
    - Ajuda
5.  Teste com mensagens inesperadas

**Critérios de conclusão:**

- Todas as classes compilam sem erros
- O chatbot responde corretamente a todos os intents
- O fluxo de reserva funciona de ponta a ponta
- As consultas ao banco de dados são seguras
- O código segue as convenções de nomeação Java

## 22.10 Desafios para evolução

1.  **Adicionar mais intents**: Dissertação, previsão do tempo real (usando API)
2.  **Melhorar o extrator de entidades**: Usar NLP mais avançado
3.  **Adicionar autenticação**: Sistema de login de usuário
4.  **Incluir histórico**: Salvar conversas no banco de dados
5.  **Criar interface gráfica**: Usar JavaFX ou Swing
6.  **Adicionar suporte a múltiplos idiomas**: Internacionalização
7.  **Implementar aprendizado**: Salvar preferências do usuário

> **Parabéns!**
>
> Você concluiu a Parte III do livro! Agora você tem todas as habilidades necessárias para:
>
> - Criar chatbots inteligentes em Java
> - Processar linguagem natural
> - Gerenciar estado de conversa
> - Acessar bancos de dados
> - Integrar todos esses conceitos em aplicações completas
>
> O conhecimento adquirido aquí pode ser aplicado para:
>
> - Criar assistentes virtuais
> - Desenvolver sistemas de atendimento automatizado
> - Construir bots para redes sociais
> - Implementar interfaces conversacionais para aplicações
> - Explorar tecnologias avançadas de IA
>
> Continue praticando e explorando! O mundo dos chatbots e NLP é vasto e emocionante!

## 22.11 Recursos adicionais

- [Natural Language Processing em Java](https://nlp.stanford.edu/software/)
- [Apache OpenNLP](https://opennlp.apache.org/)
- [Stanford CoreNLP](https://stanfordnlp.github.io/CoreNLP/)
- [DL4J - Deep Learning for Java](https://deeplearning4j.konduit.ai/)
- [Chatbot Frameworks para Java](https://github.com/topics/chatbot-java)

## 22.12 Resumo da Parte III

A Parte III do livro cobriu:

| Capítulo | Tópicos |
|----|----|
| 1 | Introdução a Chatbots, EchoBot, ELIZA, Personalidade |
| 2 | Expressões Regulares, Extração de Frases, Transformação de Pronomes |
| 3 | Intents e Entidades, Classificação, Extração, Similaridade |
| 4 | Chatbots com Estado, Máquinas de Estado, Slots, Negação |
| 5 | Integração com Bancos de Dados, SQL, JDBC, SQLite |
| 6 | Projeto Final - Chatbot Avançado Integrado |

Agora você está pronto para criar seus próprios chatbots em Java!
