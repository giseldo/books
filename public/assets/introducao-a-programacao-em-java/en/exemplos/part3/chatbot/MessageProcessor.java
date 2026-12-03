/**
 * MessageProcessor - Message processor for the final project
 *
 * Part of Part III of the book "Introduction to Programming in Java"
 */

package chatbot;

import java.util.*;

/**
 * Processes user messages and extracts structured information.
 */
public class MessageProcessor {

    private IntentClassifier intentClassifier;
    private EntityExtractor entityExtractor;
    private DatabaseManager databaseManager;

    /**
     * Constructor.
     * @param dbManager Database manager instance
     */
    public MessageProcessor(DatabaseManager dbManager) {
        this.intentClassifier = new IntentClassifier();
        this.entityExtractor = new EntityExtractor();
        this.databaseManager = dbManager;
    }

    /**
     * Processes a user message.
     * @param message The user's message
     * @return ProcessedMessage containing intent, entities, and parameters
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
     * Converts extracted entities into a parameter map.
     * @param entities List of extracted entities
     * @return Parameter map
     */
    private Map<String, String> extractParameters(List<EntityExtractor.Entity> entities) {
        Map<String, String> params = new HashMap<>();

        for (EntityExtractor.Entity entity : entities) {
            // Keep the first value found for each entity type
            if (!params.containsKey(entity.type)) {
                params.put(entity.type, entity.value);
            }
        }

        return params;
    }

    /**
     * Represents a processed user message.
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
}
