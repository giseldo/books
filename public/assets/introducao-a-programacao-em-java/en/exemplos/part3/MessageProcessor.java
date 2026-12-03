/**
 * MessageProcessor - Complete message processor
 * This example integrates the intent classifier and entity extractor
 * to process user messages into structured information.
 *
 * Part III of the book "Introduction to Programming in Java"
 */

import java.util.*;

public class MessageProcessor {

    /**
     * Processes a message and returns structured information.
     * @param message The user's message
     * @return ProcessedMessage object with intent, entities, and parameters
     */
    public ProcessedMessage process(String message) {
        // Classify the intent
        IntentClassifier.Intent intent = IntentClassifier.classify(message);

        // Extract entities
        List<EntityExtractor.Entity> entities = EntityExtractor.extract(message);

        // Extract parameters
        Map<String, String> params = extractParameters(entities);

        return new ProcessedMessage(intent, entities, params);
    }

    /**
     * Extracts a key-value parameter map from the list of entities.
     * @param entities List of extracted entities
     * @return Map of entity types to their first matched values
     */
    private Map<String, String> extractParameters(List<EntityExtractor.Entity> entities) {
        Map<String, String> params = new LinkedHashMap<>();

        for (EntityExtractor.Entity entity : entities) {
            // Do not overwrite if already present (preserves priority order)
            if (!params.containsKey(entity.type)) {
                params.put(entity.type, entity.value);
            }
        }

        return params;
    }

    /**
     * Class representing a processed message.
     */
    public static class ProcessedMessage {
        public final IntentClassifier.Intent intent;
        public final List<EntityExtractor.Entity> entities;
        public final Map<String, String> params;

        public ProcessedMessage(IntentClassifier.Intent intent,
                                List<EntityExtractor.Entity> entities,
                                Map<String, String> params) {
            this.intent = intent;
            this.entities = entities;
            this.params = params;
        }
    }

    public static void main(String[] args) {
        MessageProcessor processor = new MessageProcessor();

        String[] messages = {
            "Hello, how are you?",
            "I want a pizza in New York tomorrow",
            "I need to book a flight to London",
            "Thanks for your help!"
        };

        for (String message : messages) {
            System.out.println("Message: " + message);
            ProcessedMessage processed = processor.process(message);
            System.out.println("  Intent: " + processed.intent);
            System.out.println("  Entities: " + processed.entities);
            System.out.println("  Parameters: " + processed.params);
            System.out.println();
        }
    }
}
