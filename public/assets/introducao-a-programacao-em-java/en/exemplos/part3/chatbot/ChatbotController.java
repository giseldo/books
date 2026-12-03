/**
 * ChatbotController - Main chatbot controller for the final project
 *
 * Part of Part III of the book "Introduction to Programming in Java"
 */

package chatbot;

import chatbot.StateManager.Slot;
import java.util.*;

/**
 * Main controller for the chatbot.
 * Manages conversation flow and integrates all components.
 */
public class ChatbotController {

    private StateManager stateManager;
    private MessageProcessor messageProcessor;
    private DatabaseManager databaseManager;

    /**
     * Constructor.
     */
    public ChatbotController() {
        this.databaseManager = new DatabaseManager();
        this.messageProcessor = new MessageProcessor(databaseManager);
        this.stateManager = new StateManager();
    }

    /**
     * Processes a user message.
     * @param message The user's message
     * @return The bot's response
     */
    public String handleMessage(String message) {
        MessageProcessor.ProcessedMessage processed = messageProcessor.process(message);
        IntentClassifier.Intent intent = processed.intent;

        // Route based on the current conversation state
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
                return ResponseGenerator.generateRandomResponse(IntentClassifier.Intent.UNKNOWN);
        }
    }

    /**
     * Handles messages in the IDLE state.
     */
    private String handleIdleState(String message, IntentClassifier.Intent intent,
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
                } catch (Exception e) {
                    return "Error searching restaurants: " + e.getMessage();
                }

            case BOOK_TABLE:
                // Start the reservation flow
                List<Slot> slots = Arrays.asList(
                    new Slot("restaurant", "Which restaurant? (Pizza Place, Sushi Corner, Prime Steakhouse, Corner Diner, Italian Bistro, Downtown Tavern)"),
                    new Slot("date", "For what date? (today, tomorrow, Monday, Tuesday, etc.)"),
                    new Slot("time", "What time? (e.g., 20:00)"),
                    new Slot("people", "For how many people?")
                );
                stateManager.startConversation(intent, slots);
                return stateManager.getCurrentSlot().question;

            case UNKNOWN:
            default:
                return ResponseGenerator.generateRandomResponse(intent);
        }
    }

    /**
     * Handles messages in the COLLECTING_SLOTS state.
     */
    private String handleCollectingSlotsState(String message, IntentClassifier.Intent intent,
                                              MessageProcessor.ProcessedMessage processed) {
        Slot currentSlot = stateManager.getCurrentSlot();

        // Check whether the message fills the current slot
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

        return "I didn't understand. " + currentSlot.question;
    }

    /**
     * Handles messages in the CONFIRMING state.
     */
    private String handleConfirmingState(String message) {
        String lower = message.toLowerCase();
        if (lower.contains("yes") ||
            lower.contains("ok") ||
            lower.contains("confirm")) {
            stateManager.advanceState();
            String confirmation = ResponseGenerator.formatBookingConfirmation(stateManager.getContext());
            stateManager.endConversation();
            return confirmation;
        } else if (lower.contains("no") ||
                   lower.contains("cancel")) {
            stateManager.endConversation();
            return "Reservation canceled. How else can I help you?";
        } else {
            return "Would you like to confirm or cancel? (yes/no)";
        }
    }

    /**
     * Handles messages in the EXECUTING state.
     */
    private String handleExecutingState(String message) {
        stateManager.endConversation();
        return "Action completed! " + ResponseGenerator.generateRandomResponse(IntentClassifier.Intent.THANKS);
    }

    /**
     * Extracts a slot value from the user's message.
     * @param slotName The slot name
     * @param message The user's message
     * @param processed The processed message
     * @return Extracted value, or null if not found
     */
    private String extractSlotValue(String slotName, String message,
                                    MessageProcessor.ProcessedMessage processed) {
        // Check extracted entities first
        for (EntityExtractor.Entity entity : processed.entities) {
            if (entity.type.equals(slotName)) {
                return entity.value;
            }
        }

        // Check extracted parameters
        if (processed.params.containsKey(slotName)) {
            return processed.params.get(slotName);
        }

        // Fall back to direct extraction from the message
        String lower = message.toLowerCase();
        switch (slotName) {
            case "restaurant":
                if (lower.contains("pizza")) return "Pizza Place";
                if (lower.contains("sushi")) return "Sushi Corner";
                if (lower.contains("steak")) return "Prime Steakhouse";
                if (lower.contains("diner")) return "Corner Diner";
                if (lower.contains("italian") || lower.contains("bistro")) return "Italian Bistro";
                if (lower.contains("tavern") || lower.contains("bar")) return "Downtown Tavern";
                break;

            case "date":
                if (lower.contains("today")) return "today";
                if (lower.contains("tomorrow")) return "tomorrow";
                if (lower.contains("monday")) return "Monday";
                if (lower.contains("tuesday")) return "Tuesday";
                if (lower.contains("wednesday")) return "Wednesday";
                if (lower.contains("thursday")) return "Thursday";
                if (lower.contains("friday")) return "Friday";
                if (lower.contains("saturday")) return "Saturday";
                if (lower.contains("sunday")) return "Sunday";
                break;

            case "time":
                if (message.matches(".*(\\d{1,2}:\\d{2}).*")) {
                    return message.replaceAll(".*(\\d{1,2}:\\d{2}).*", "$1");
                }
                if (lower.contains("morning")) return "10:00";
                if (lower.contains("afternoon")) return "15:00";
                if (lower.contains("evening") || lower.contains("night")) return "20:00";
                break;

            case "people":
                if (message.matches(".*\\b(\\d+)\\b.*")) {
                    return message.replaceAll(".*\\b(\\d+)\\b.*", "$1");
                }
                break;
        }

        return null;
    }

    /**
     * Formats the confirmation prompt.
     * @return Confirmation message
     */
    private String formatConfirmation() {
        Map<String, String> context = stateManager.getContext();
        StringBuilder sb = new StringBuilder();
        sb.append("Please confirm your reservation:\n");
        for (Map.Entry<String, String> entry : context.entrySet()) {
            sb.append(String.format("  %s: %s\n", formatSlotName(entry.getKey()), entry.getValue()));
        }
        sb.append("Confirm? (yes/no)");
        return sb.toString();
    }

    /**
     * Formats a slot key for display.
     * @param slotName The slot key
     * @return Human-readable label
     */
    private String formatSlotName(String slotName) {
        switch (slotName) {
            case "restaurant": return "Restaurant";
            case "date": return "Date";
            case "time": return "Time";
            case "people": return "People";
            default: return slotName;
        }
    }
}
