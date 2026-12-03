# Chatbots com Estado: Mantendo o Contexto

*Máquinas de estado e diálogo contínuo*

## 20.1 Objetivos de aprendizagem

Ao concluir este capítulo, você deverá ser capaz de:

- explicar a importância do estado em chatbots;

- implementar uma máquina de estados finitos para um chatbot;

- manter o contexto da conversa entre múltiplas mensagens;

- usar ações pendentes para lidar com confirmações;

- implementar preenchimento incremental de slots;

- lidar com negações em diálogo.

## 20.2 Por que o estado é importante?

![Conversa com vs. sem estado.](assets/introducao-a-programacao-em-java/en/assets/illustrations/chatbot-estado.svg)

***Figura 20.1.** Conversa com vs. sem estado.*

Considere estas duas interações:

**Sem estado (stateless):**

``` text

Usuário: Quero comprar um café

Bot: Ok, que tipo de café?

Usuário: Com leite

Bot: Ok, que tipo de café?  // <- Não se lembra da mensagem anterior!
```

**Com estado (stateful):**

``` text

Usuário: Quero comprar um café

Bot: Ok, que tipo de café?

Usuário: Com leite

Bot: Certo! Um café com leite. Qual tamanho?
```

A diferença é que um **chatbot com estado** mantém informações sobre a conversa em andamento, permitindo diálogos mais naturais e úteis.

## 20.3 Máquinas de Estados Finitos

Uma **Máquina de Estados Finitos (FSM - Finite State Machine)** é um modelo matemático usado para projetar sistemas que podem estar em um de um número finito de estados. Em chatbots, usamos FSM para:

1.  Controlar o fluxo da conversa

2.  Gerenciar o contexto

3.  Definir quais mensagens são válidas em cada momento

### 20.3.1 Conceitos básicos de FSM

- **Estado**: Representa um momento específico da conversa
- **Transição**: Mudança de um estado para outro, geralmente desencadeada por uma mensagem do usuário
- **Evento/Entrada**: Ação do usuário que desencadeia uma transição
- **Ação/Saída**: Resposta do bot ou ação executada durante uma transição

### 20.3.2 Exemplo 1: Máquina de estados simples para pedido de café

``` java

import java.util.*;



public class CoffeeOrderBot {
    
    // Definição dos estados
    public enum State {
        INIT,           // Estado inicial
        CHOOSE_COFFEE, // Escolhendo tipo de café
        CHOOSE_SIZE,   // Escolhendo tamanho
        CHOOSE_MILK,   // Escolhendo se quer leite
        CONFIRM,       // Confirmando pedido
        COMPLETE       // Pedido completo
    }
    
    // Definição dos tipos de eventos (mensagens do usuário)
    public enum Event {
        START_ORDER,
        SELECT_COFFEE,
        SELECT_SIZE,
        SELECT_MILK,
        CONFIRM,
        CANCEL,
        UNKNOWN
    }
    
    // Estado atual do bot
    private State currentState;
    
    // Dados do pedido
    private String coffeeType;
    private String size;
    private boolean withMilk;
    
    // Regras de transição: (estado atual, evento) -> (novo estado, resposta)
    private static final Map<State, Map<Event, String>> TRANSITION_RULES = new EnumMap<>(State.class);
    
    static {
        // Regras para o estado INIT
        Map<Event, String> initRules = new EnumMap<>(Event.class);
        initRules.put(Event.START_ORDER, "Ok, que tipo de café você quer? (Expresso, Latte, Cappuccino)");
        TRANSITION_RULES.put(State.INIT, initRules);
        
        // Regras para o estado CHOOSE_COFFEE
        Map<Event, String> coffeeRules = new EnumMap<>(Event.class);
        coffeeRules.put(Event.SELECT_COFFEE, "Ok! Agora, qual tamanho? (Pequeno, Médio, Grande)");
        TRANSITION_RULES.put(State.CHOOSE_COFFEE, coffeeRules);
        
        // Regras para o estado CHOOSE_SIZE
        Map<Event, String> sizeRules = new EnumMap<>(Event.class);
        sizeRules.put(Event.SELECT_SIZE, "Com leite ou sem leite? (Com, Sem)");
        TRANSITION_RULES.put(State.CHOOSE_SIZE, sizeRules);
        
        // Regras para o estado CHOOSE_MILK
        Map<Event, String> milkRules = new EnumMap<>(Event.class);
        milkRules.put(Event.SELECT_MILK, "Confirma: {0} {1} com leite: {2}. (Sim, Não)");
        TRANSITION_RULES.put(State.CHOOSE_MILK, milkRules);
        
        // Regras para o estado CONFIRM
        Map<Event, String> confirmRules = new EnumMap<>(Event.class);
        confirmRules.put(Event.CONFIRM, "Perfeito! Seu café será preparado.");
        confirmRules.put(Event.CANCEL, "Pedido cancelado.");
        TRANSITION_RULES.put(State.CONFIRM, confirmRules);
    }
    
    public CoffeeOrderBot() {
        currentState = State.INIT;
        resetOrder();
    }
    
    private void resetOrder() {
        coffeeType = null;
        size = null;
        withMilk = false;
    }
    
    // Classifica a mensagem do usuário em um evento
    private Event classifyEvent(String message) {
        message = message.toLowerCase().trim();
        
        switch (currentState) {
            case INIT:
                if (message.contains("café") || message.contains("comprar") || message.contains("pedir")) {
                    return Event.START_ORDER;
                }
                break;
                
            case CHOOSE_COFFEE:
                if (message.contains("expresso")) return Event.SELECT_COFFEE;
                if (message.contains("latte")) return Event.SELECT_COFFEE;
                if (message.contains("cappuccino")) return Event.SELECT_COFFEE;
                break;
                
            case CHOOSE_SIZE:
                if (message.contains("pequeno")) return Event.SELECT_SIZE;
                if (message.contains("médio")) return Event.SELECT_SIZE;
                if (message.contains("grande")) return Event.SELECT_SIZE;
                break;
                
            case CHOOSE_MILK:
                if (message.contains("com")) return Event.SELECT_MILK;
                if (message.contains("sem")) return Event.SELECT_MILK;
                break;
                
            case CONFIRM:
                if (message.contains("sim") || message.contains("ok")) return Event.CONFIRM;
                if (message.contains("não") || message.contains("cancelar")) return Event.CANCEL;
                break;
        }
        
        return Event.UNKNOWN;
    }
    
    // Processa a mensagem e atualiza o estado
    public String process(String message) {
        Event event = classifyEvent(message);
        
        // Atualiza os dados do pedido com base no evento
        switch (currentState) {
            case CHOOSE_COFFEE:
                if (event == Event.SELECT_COFFEE) {
                    coffeeType = message;
                }
                break;
                
            case CHOOSE_SIZE:
                if (event == Event.SELECT_SIZE) {
                    size = message;
                }
                break;
                
            case CHOOSE_MILK:
                if (event == Event.SELECT_MILK) {
                    withMilk = message.toLowerCase().contains("com");
                }
                break;
        }
        
        // Aplica as regras de transição
        Map<Event, String> stateRules = TRANSITION_RULES.get(currentState);
        if (stateRules != null && stateRules.containsKey(event)) {
            String response = stateRules.get(event);
            
            // Formata a mensagem de confirmação
            if (currentState == State.CHOOSE_MILK && event == Event.SELECT_MILK) {
                String milkText = withMilk ? "com leite" : "sem leite";
                response = response.replace("{0}", coffeeType)
                                  .replace("{1}", size)
                                  .replace("{2}", milkText);
            }
            
            // Atualiza o estado
            switch (currentState) {
                case INIT:
                    if (event == Event.START_ORDER) currentState = State.CHOOSE_COFFEE;
                    break;
                    
                case CHOOSE_COFFEE:
                    if (event == Event.SELECT_COFFEE) currentState = State.CHOOSE_SIZE;
                    break;
                    
                case CHOOSE_SIZE:
                    if (event == Event.SELECT_SIZE) currentState = State.CHOOSE_MILK;
                    break;
                    
                case CHOOSE_MILK:
                    if (event == Event.SELECT_MILK) currentState = State.CONFIRM;
                    break;
                    
                case CONFIRM:
                    if (event == Event.CONFIRM) currentState = State.COMPLETE;
                    if (event == Event.CANCEL) currentState = State.INIT;
                    break;
                    
                case COMPLETE:
                    if (event == Event.START_ORDER) {
                        currentState = State.CHOOSE_COFFEE;
                        resetOrder();
                    }
                    break;
            }
            
            return response;
        }
        
        // Se não houver regra para este evento no estado atual
        switch (currentState) {
            case CONFIRM:
            case COMPLETE:
                if (event == Event.START_ORDER) {
                    currentState = State.CHOOSE_COFFEE;
                    resetOrder();
                    return "Ok, novo pedido. Que tipo de café você quer?";
                }
                break;
        }
        
        return "Não entendi. Poderia repetir ou digitar uma opção válida?";
    }
    
    public State getCurrentState() {
        return currentState;
    }
    
    public static void main(String[] args) {
        CoffeeOrderBot bot = new CoffeeOrderBot();
        Scanner scanner = new Scanner(System.in);
        
        System.out.println("Bot de Pedidos de Café. Digite 'sair' para encerrar.");
        
        while (true) {
            System.out.print("Usuário: ");
            String input = scanner.nextLine();
            
            if (input.equalsIgnoreCase("sair")) {
                break;
            }
            
            String response = bot.process(input);
            System.out.println("Bot: " + response);
            
            if (bot.getCurrentState() == State.COMPLETE) {
                System.out.println("Pedido concluído! Digite 'comprar' para novo pedido.");
            }
        }
        
        scanner.close();
    }
}


```

## 20.4 Ações Pendentes

Em muitos diálogos, precisamos lidar com confirmações. Por exemplo:

``` text

Usuário: Quero comprar um café

Bot: Ok, mas primeiro você precisa fazer login. Qual é o seu número de telefone?

Usuário: 555-12345

Bot: Perfeito! Bem-vindo de volta. Que tipo de café você quer?
```

Aqui, o bot precisava executar uma ação (login) antes de continuar com o fluxo principal. Chamamos isso de **ação pendente**.

### 20.4.1 Exemplo 2: Ações pendentes

``` java

import java.util.*;



public class PendingActionBot {
    
    public enum State {
        INIT,
        AUTH_REQUIRED,    // Precisa de autenticação
        AUTHENTICATED,    // Usuário autenticado
        CHOOSE_PRODUCT,
        CONFIRM_ORDER,
        ORDER_COMPLETE
    }
    
    public enum PendingAction {
        NONE,
        AUTHENTICATE
    }
    
    private State currentState;
    private PendingAction pendingAction;
    private String pendingMessage; // Mensagem a ser mostrada após a ação
    
    // Dados do usuário
    private String phoneNumber;
    private String selectedProduct;
    
    public PendingActionBot() {
        currentState = State.INIT;
        pendingAction = PendingAction.NONE;
    }
    
    private void setPendingAction(PendingAction action, String message) {
        pendingAction = action;
        pendingMessage = message;
    }
    
    private void clearPendingAction() {
        pendingAction = PendingAction.NONE;
        pendingMessage = null;
    }
    
    public String process(String message) {
        // Se há uma ação pendente, tratar dela primeiro
        if (pendingAction != PendingAction.NONE) {
            switch (pendingAction) {
                case AUTHENTICATE:
                    // Verificar se a mensagem é um número de telefone
                    if (isPhoneNumber(message)) {
                        phoneNumber = message;
                        clearPendingAction();
                        currentState = State.AUTHENTICATED;
                        return "Perfeito! Bem-vindo de volta. " + pendingMessage;
                    } else {
                        return "Por favor, digite um número de telefone válido.";
                    }
            }
        }
        
        // Processamento normal
        message = message.toLowerCase().trim();
        
        switch (currentState) {
            case INIT:
                if (message.contains("comprar") || message.contains("pedir")) {
                    // Verificar se o usuário está autenticado
                    if (phoneNumber == null) {
                        setPendingAction(PendingAction.AUTHENTICATE, "Que produto você quer comprar?");
                        return "Ok, mas primeiro você precisa fazer login. Qual é o seu número de telefone?";
                    } else {
                        currentState = State.CHOOSE_PRODUCT;
                        return "Que produto você quer comprar?";
                    }
                }
                break;
                
            case AUTHENTICATED:
            case CHOOSE_PRODUCT:
                if (message.contains("café") || message.contains("livro") || message.contains("celular")) {
                    selectedProduct = message;
                    currentState = State.CONFIRM_ORDER;
                    return String.format("Você quer comprar: %s. Confirma? (Sim/Não)", selectedProduct);
                }
                break;
                
            case CONFIRM_ORDER:
                if (message.contains("sim") || message.contains("ok")) {
                    currentState = State.ORDER_COMPLETE;
                    return String.format("Pedido confirmado: %s. Obrigado!", selectedProduct);
                } else if (message.contains("não") || message.contains("cancelar")) {
                    currentState = State.CHOOSE_PRODUCT;
                    selectedProduct = null;
                    return "Pedido cancelado. Que outro produto você quer?";
                }
                break;
                
            case ORDER_COMPLETE:
                if (message.contains("comprar") || message.contains("pedir")) {
                    currentState = State.CHOOSE_PRODUCT;
                    selectedProduct = null;
                    return "Que produto você quer comprar?";
                }
                break;
        }
        
        return "Não entendi. Poderia repetir?";
    }
    
    private boolean isPhoneNumber(String message) {
        // Verificação simples: apenas dígitos e hífens
        return message.matches("^[\\d-]+$");
    }
    
    public static void main(String[] args) {
        PendingActionBot bot = new PendingActionBot();
        Scanner scanner = new Scanner(System.in);
        
        System.out.println("Bot com Ações Pendentes. Digite 'sair' para encerrar.");
        
        while (true) {
            System.out.print("Usuário: ");
            String input = scanner.nextLine();
            
            if (input.equalsIgnoreCase("sair")) {
                break;
            }
            
            String response = bot.process(input);
            System.out.println("Bot: " + response);
        }
        
        scanner.close();
    }
}


```

## 20.5 Preenchimento Incremental de Slots

No contexto de chatbots, **slots** são os campos de informações necessários para completar uma ação. O **preenchimento incremental de slots** é o processo de coletar essas informações ao longo da conversa.

Por exemplo, para uma reserva de restaurante, os slots podem ser:

- Tipo de cozinha
- Localização
- Faixa de preço
- Data
- Hora
- Número de pessoas

### 20.5.1 Exemplo 3: Preenchimento de slots

``` java

import java.util.*;



public class SlotFillingBot {
    
    public enum State {
        INIT,
        COLLECTING_SLOTS,
        CONFIRMING,
        COMPLETE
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
            return value != null;
        }
    }
    
    private State currentState;
    private List<Slot> slots;
    private int currentSlotIndex;
    
    public SlotFillingBot() {
        currentState = State.INIT;
        
        // Define os slots necessários
        slots = new ArrayList<>();
        slots.add(new Slot("food_type", "Que tipo de cozinha você prefere? (Italiana, Chinesa, Brasileira, Japonesa)"));
        slots.add(new Slot("location", "Em qual área você quer o restaurante? (Centro, Norte, Sul, Leste, Oeste)"));
        slots.add(new Slot("price_range", "Qual faixa de preço? (Barato, Médio, Caro)"));
        slots.add(new Slot("date", "Para qual data? (Hoje, Amanhã, Segunda, etc.)"));
        slots.add(new Slot("time", "Que horário? (12:00, 19:00, etc.)"));
        slots.add(new Slot("people", "Para quantas pessoas?"));
        
        currentSlotIndex = 0;
    }
    
    private boolean allSlotsFilled() {
        for (Slot slot : slots) {
            if (!slot.isFilled()) {
                return false;
            }
        }
        return true;
    }
    
    private Slot getNextSlot() {
        if (currentSlotIndex < slots.size()) {
            return slots.get(currentSlotIndex);
        }
        return null;
    }
    
    private Slot findSlotByName(String name) {
        for (Slot slot : slots) {
            if (slot.name.equals(name)) {
                return slot;
            }
        }
        return null;
    }
    
    private boolean fillSlotFromMessage(String message, Slot slot) {
        message = message.toLowerCase().trim();
        
        switch (slot.name) {
            case "food_type":
                if (message.contains("italiana")) {
                    slot.value = "Italiana";
                    return true;
                } else if (message.contains("chinesa")) {
                    slot.value = "Chinesa";
                    return true;
                } else if (message.contains("brasileira")) {
                    slot.value = "Brasileira";
                    return true;
                } else if (message.contains("japonesa")) {
                    slot.value = "Japonesa";
                    return true;
                }
                break;
                
            case "location":
                if (message.contains("centro")) {
                    slot.value = "Centro";
                    return true;
                } else if (message.contains("norte")) {
                    slot.value = "Norte";
                    return true;
                } else if (message.contains("sul")) {
                    slot.value = "Sul";
                    return true;
                } else if (message.contains("leste")) {
                    slot.value = "Leste";
                    return true;
                } else if (message.contains("oeste")) {
                    slot.value = "Oeste";
                    return true;
                }
                break;
                
            case "price_range":
                if (message.contains("barato") || message.contains("econômico")) {
                    slot.value = "Barato";
                    return true;
                } else if (message.contains("médio") || message.contains("normal")) {
                    slot.value = "Médio";
                    return true;
                } else if (message.contains("caro") || message.contains("luxo")) {
                    slot.value = "Caro";
                    return true;
                }
                break;
                
            case "date":
                // Data simples
                slot.value = message;
                return true;
                
            case "time":
                // Hora simples
                slot.value = message;
                return true;
                
            case "people":
                // Número de pessoas
                try {
                    int num = Integer.parseInt(message);
                    if (num > 0) {
                        slot.value = String.valueOf(num);
                        return true;
                    }
                } catch (NumberFormatException e) {
                    // Não é um número
                }
                break;
        }
        
        return false;
    }
    
    public String process(String message) {
        message = message.toLowerCase().trim();
        
        switch (currentState) {
            case INIT:
                if (message.contains("restaurante") || message.contains("comer") || message.contains("jantar")) {
                    currentState = State.COLLECTING_SLOTS;
                    return getNextSlot().question;
                }
                break;
                
            case COLLECTING_SLOTS:
                Slot currentSlot = getNextSlot();
                
                if (currentSlot == null) {
                    // Todos os slots preenchidos
                    currentState = State.CONFIRMING;
                    return generateConfirmation();
                }
                
                // Verificar se a mensagem preenche o slot atual
                if (fillSlotFromMessage(message, currentSlot)) {
                    currentSlotIndex++;
                    
                    if (allSlotsFilled()) {
                        currentState = State.CONFIRMING;
                        return generateConfirmation();
                    } else {
                        return getNextSlot().question;
                    }
                } else {
                    // Verificar se a mensagem preenche algum outro slot
                    for (Slot slot : slots) {
                        if (!slot.isFilled() && fillSlotFromMessage(message, slot)) {
                            return getNextSlot().question;
                        }
                    }
                    
                    return "Não entendi. " + currentSlot.question;
                }
                
            case CONFIRMING:
                if (message.contains("sim") || message.contains("ok") || message.contains("confirmar")) {
                    currentState = State.COMPLETE;
                    return generateFinalResponse();
                } else if (message.contains("não") || message.contains("cancelar")) {
                    // Reinicia a coleta
                    for (Slot slot : slots) {
                        slot.value = null;
                    }
                    currentSlotIndex = 0;
                    currentState = State.COLLECTING_SLOTS;
                    return "Ok, vamos começar de novo. " + getNextSlot().question;
                } else if (message.contains("mudar") || message.contains("alterar")) {
                    // Permite mudar um slot específico
                    for (Slot slot : slots) {
                        if (message.contains(slot.name.toLowerCase())) {
                            slot.value = null;
                            currentSlotIndex = slots.indexOf(slot);
                            return "Ok, qual é o novo valor para " + slot.name + "?";
                        }
                    }
                    return "Qual slot você quer alterar? " + getSlotNames();
                }
                return "Confirma ou cancela?";
                
            case COMPLETE:
                if (message.contains("restaurante") || message.contains("comer") || message.contains("jantar")) {
                    // Reinicia para novo pedido
                    for (Slot slot : slots) {
                        slot.value = null;
                    }
                    currentSlotIndex = 0;
                    currentState = State.COLLECTING_SLOTS;
                    return getNextSlot().question;
                }
                break;
        }
        
        return "Não entendi. Poderia ser mais específico?";
    }
    
    private String generateConfirmation() {
        StringBuilder sb = new StringBuilder();
        sb.append("Por favor, confirme sua reserva: ");
        
        for (Slot slot : slots) {
            sb.append(String.format("%s: %s, ", slot.name, slot.value));
        }
        
        String confirmation = sb.toString();
        return confirmation.substring(0, confirmation.length() - 2) + ". (Sim/Não)";
    }
    
    private String generateFinalResponse() {
        StringBuilder sb = new StringBuilder();
        sb.append("Reserva confirmada! \n");
        
        for (Slot slot : slots) {
            sb.append(String.format("%s: %s\n", slot.name, slot.value));
        }
        
        return sb.toString();
    }
    
    private String getSlotNames() {
        StringBuilder sb = new StringBuilder();
        for (Slot slot : slots) {
            sb.append(slot.name).append(", ");
        }
        return sb.toString();
    }
    
    public static void main(String[] args) {
        SlotFillingBot bot = new SlotFillingBot();
        Scanner scanner = new Scanner(System.in);
        
        System.out.println("Bot de Reserva de Restaurante. Digite 'sair' para encerrar.");
        
        while (true) {
            System.out.print("Usuário: ");
            String input = scanner.nextLine();
            
            if (input.equalsIgnoreCase("sair")) {
                break;
            }
            
            String response = bot.process(input);
            System.out.println("Bot: " + response);
        }
        
        scanner.close();
    }
}


```

## 20.6 Lidando com Negação

Em diálogos, os usuários frequentementem usam negações: “Não quero isso”, “Exceto pizza”, etc. Precisamos ser capazes de identificar e tratar essas negações.

### 20.6.1 Exemplo 4: Detecção de negação

``` java

import java.util.*;

import java.util.regex.*;



public class NegationHandler {
    
    // Lista de palavras de negação
    private static final List<String> NEGATION_WORDS = Arrays.asList(
        "não", "não quer", "não quero", "não gosto", "exceto", 
        "menos", "sem", "nunca", "nada"
    );
    
    // Padrões para detectar negação
    private static final Pattern NEGATION_PATTERN = Pattern.compile(
        "\\(não|n|sem|exceto|menos|nunca|nada)\" +
        "[\\s]*[^\\w]*\\w*" +
        "(?=\$\\(e\\b\\w*\\s+\\w+\$\\|[^\\s]\\))",
        Pattern.CASE_INSENSITIVE
    );
    
    public static boolean hasNegation(String message) {
        message = message.toLowerCase().trim();
        
        for (String negation : NEGATION_WORDS) {
            if (message.contains(negation)) {
                return true;
            }
        }
        
        return false;
    }
    
    public static List<String> extractNegatedEntities(String message, List<String> allEntities) {
        List<String> negatedEntities = new ArrayList<>();
        message = message.toLowerCase();
        
        // Verifica se há negação
        if (!hasNegation(message)) {
            return negatedEntities;
        }
        
        // Para cada entidade, verifica se está próxima a uma palavra de negação
        for (String entity : allEntities) {
            String lowerEntity = entity.toLowerCase();
            
            // Verifica se a entidade aparece depois de uma negação
            Pattern entityPattern = Pattern.compile(
                "(não|n|sem|exceto|menos|nunca|nada)[\\s]+" + Pattern.quote(lowerEntity),
                Pattern.CASE_INSENSITIVE
            );
            
            if (entityPattern.matcher(message).find()) {
                negatedEntities.add(entity);
            }
        }
        
        return negatedEntities;
    }
    
    public static void main(String[] args) {
        String message1 = "Quero comer pizza mas não quero hambúrguer";
        String message2 = "Todos os restaurantes exceto o italiano";
        String message3 = "Gosto de café sem açúcar";
        
        List<String> entities1 = Arrays.asList("pizza", "hambúrguer");
        List<String> entities2 = Arrays.asList("restaurantes", "italiano");
        List<String> entities3 = Arrays.asList("café", "açúcar");
        
        System.out.println("Mensagem: " + message1);
        System.out.println("Tem negação: " + hasNegation(message1));
        System.out.println("Entidades negadas: " + extractNegatedEntities(message1, entities1));
        System.out.println();
        
        System.out.println("Mensagem: " + message2);
        System.out.println("Tem negação: " + hasNegation(message2));
        System.out.println("Entidades negadas: " + extractNegatedEntities(message2, entities2));
        System.out.println();
        
        System.out.println("Mensagem: " + message3);
        System.out.println("Tem negação: " + hasNegation(message3));
        System.out.println("Entidades negadas: " + extractNegatedEntities(message3, entities3));
    }
}


```

### 20.6.2 Exemplo 5: Integração com slot filling e negação

``` java

import java.util.*;



public class RestaurantBotWithNegation {
    
    public static class Slot {
        public final String name;
        public final String question;
        public String value;
        public boolean negated;
        
        public Slot(String name, String question) {
            this.name = name;
            this.question = question;
            this.value = null;
            this.negated = false;
        }
        
        public boolean isFilled() {
            return value != null;
        }
    }
    
    private List<Slot> slots;
    private int currentSlotIndex;
    
    public RestaurantBotWithNegation() {
        slots = new ArrayList<>();
        slots.add(new Slot("food_type", "Que tipo de cozinha você quer? (Italiana, Chinesa, etc.)"));
        slots.add(new Slot("exclude_food", "Algum tipo de comida que você não quer? (ou 'nenhum')"));
        slots.add(new Slot("price_range", "Qual faixa de preço? (Barato, Médio, Caro)"));
        
        currentSlotIndex = 0;
    }
    
    private boolean hasNegation(String message) {
        message = message.toLowerCase();
        return message.contains("não") || message.contains("exceto") || 
               message.contains("sem") || message.contains("menos");
    }
    
    private boolean fillSlotFromMessage(String message, Slot slot) {
        message = message.toLowerCase().trim();
        slot.negated = hasNegation(message);
        
        if (slot.negated) {
            // Extrai a entidade negada
            if (message.contains("não") || message.contains("exceto")) {
                String[] words = message.split("\\s+");
                for (int i = 0; i < words.length - 1; i++) {
                    if (words[i].equals("não") || words[i].equals("exceto") || words[i].equals("sem")) {
                        slot.value = words[i + 1];
                        return true;
                    }
                }
            }
        } else {
            // Preenchimento normal
            switch (slot.name) {
                case "food_type":
                    if (message.contains("italiana")) {
                        slot.value = "Italiana";
                        return true;
                    } else if (message.contains("chinesa")) {
                        slot.value = "Chinesa";
                        return true;
                    }
                    // ... outras opções
                    break;
                    
                case "exclude_food":
                    if (message.contains("nenhum") || message.contains("nada")) {
                        slot.value = "Nenhum";
                        return true;
                    }
                    // Se não for negado e não for "nenhum", pular
                    return false;
                    
                case "price_range":
                    if (message.contains("barato")) {
                        slot.value = "Barato";
                        return true;
                    } else if (message.contains("médio")) {
                        slot.value = "Médio";
                        return true;
                    } else if (message.contains("caro")) {
                        slot.value = "Caro";
                        return true;
                    }
                    break;
            }
        }
        
        return false;
    }
    
    private Slot getNextSlot() {
        if (currentSlotIndex < slots.size()) {
            return slots.get(currentSlotIndex);
        }
        return null;
    }
    
    public String process(String message) {
        Slot currentSlot = getNextSlot();
        
        if (currentSlot == null) {
            return generateSummary();
        }
        
        if (fillSlotFromMessage(message, currentSlot)) {
            currentSlotIndex++;
            currentSlot = getNextSlot();
            
            if (currentSlot == null) {
                return generateSummary();
            }
            
            return currentSlot.question;
        }
        
        return "Não entendi. " + currentSlot.question;
    }
    
    private String generateSummary() {
        StringBuilder sb = new StringBuilder();
        sb.append("Resumo da reserva:\n");
        
        for (Slot slot : slots) {
            if (slot.isFilled()) {
                String prefix = slot.negated ? "NÃO quer" : "Quer";
                sb.append(String.format("- %s: %s\n", slot.name, slot.value));
            }
        }
        
        return sb.toString();
    }
    
    public static void main(String[] args) {
        RestaurantBotWithNegation bot = new RestaurantBotWithNegation();
        Scanner scanner = new Scanner(System.in);
        
        System.out.println("Bot de Restaurante com Negação. Digite 'sair' para encerrar.");
        
        while (true) {
            System.out.print("Usuário: ");
            String input = scanner.nextLine();
            
            if (input.equalsIgnoreCase("sair")) {
                break;
            }
            
            String response = bot.process(input);
            System.out.println("Bot: " + response);
        }
        
        scanner.close();
    }
}


```

## 20.7 Evolução do projeto: Chatbot com estado

Neste capítulo, adicionamos:

1.  **Máquinas de estados finitos** para controlar o fluxo da conversa

2.  **Ações pendentes** para lidar com pré-requisitos como autenticação

3.  **Preenchimento incremental de slots** para coletar informações necessárias

4.  **Detecção de negação** para entender preferências do usuário

Esses recursos permitem que nosso chatbot:

- Mantenha o contexto da conversa

- Colete informações de forma estruturada

- Lide com confirmações e cancelamentos

- Entenda negações e exceções

- Crie diálogos mais naturais e úteis

## 20.8 Prática verificável

1.  Implemente a máquina de estados `CoffeeOrderBot` e teste com uma conversa completa.

2.  Crie o `PendingActionBot` e verifique se ele lida corretamente com ações pendentes.

3.  Desenvolva o `SlotFillingBot` e teste com diferentes ordens de preenchimento.

4.  Implemente o `NegationHandler` e verifique se ele identifica corretamente entidade negadas.

5.  Integre negação no slot filling com o `RestaurantBotWithNegation`.

**Critérios de conclusão:**

- Todos os exemplos compilam com `javac --release 21`

- As máquinas de estados transitam corretamente entre os estados

- As ações pendentes são executadas na ordem correta

- O preenchimento de slots coleta todas as informações necessárias

- A detecção de negação funciona corretamente

- O código segue as convenções de nomeação Java

> **Antes de avançar**
>
> Você deve ser capaz de explicar:
>
> - Por que o estado é importante em chatbots?
>
> - Como implementar uma máquina de estados finitos?
>
> - O que são ações pendentes e como usá-las?
>
> - Como funciona o preenchimento incremental de slots?
>
> - Como detectar e lidar com negação em diálogos?

## 20.9 Recursos adicionais

- [Finite State Machines in Chatbots](https://wwwChatbotsLife.com/finite-state-machines-in-chatbots/)

- [Dialog Management](https://en.wikipedia.org/wiki/Dialog_management)

- [Slot Filling in Dialog Systems](https://www.aclweb.org/anthology/P13-2056/)

- [State Pattern in Java](https://www.baeldung.com/java-state-design-pattern)
