/**
 * EntityExtractor - Entity extractor
 * This example demonstrates how to extract entities from messages using
 * regular expressions.
 *
 * Part III of the book "Introduction to Programming in Java"
 */

import java.util.*;
import java.util.regex.*;

public class EntityExtractor {

    /**
     * Class representing an extracted entity.
     */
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

    // Map of regex patterns for entities
    private static final Map<String, Pattern> ENTITY_PATTERNS = new LinkedHashMap<>();

    static {
        // Locations (major cities and countries)
        ENTITY_PATTERNS.put("location", Pattern.compile(
            "\\b(new york|los angeles|chicago|san francisco|miami|boston|seattle|austin|" +
            "london|paris|tokyo|berlin|madrid|rome|toronto|sydney|sao paulo|rio de janeiro|" +
            "brazil|portugal|usa|united states|japan|china|germany|france|england|spain|italy)\\b",
            Pattern.CASE_INSENSITIVE
        ));

        // Food types
        ENTITY_PATTERNS.put("food_type", Pattern.compile(
            "\\b(pizza|burger|hamburger|sushi|sandwich|steak|pasta|salad|bread|cake|coffee|juice|water|soda|beer)\\b",
            Pattern.CASE_INSENSITIVE
        ));

        // Dates (simple format)
        ENTITY_PATTERNS.put("date", Pattern.compile(
            "\\b(today|tomorrow|yesterday|monday|tuesday|wednesday|thursday|friday|saturday|sunday|" +
            "\\d{1,2}/\\d{1,2}/\\d{4})\\b",
            Pattern.CASE_INSENSITIVE
        ));

        // Times
        ENTITY_PATTERNS.put("time", Pattern.compile(
            "\\b(\\d{1,2}:\\d{2}(?:\\s?[ap]m)?|\\d{1,2}\\s?[ap]m|morning|afternoon|evening|night|noon|midnight)\\b",
            Pattern.CASE_INSENSITIVE
        ));

        // Numbers (for quantities, prices, etc.)
        ENTITY_PATTERNS.put("number", Pattern.compile("\\b\\d+\\b"));

        // Proper names (capitalized words)
        ENTITY_PATTERNS.put("person", Pattern.compile("\\b[A-Z][a-z]+(?: [A-Z][a-z]+)*\\b"));
    }

    /**
     * Extracts entities from a message.
     * @param message The user's message
     * @return List of extracted entities
     */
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
        String message = "I want to book a flight to New York tomorrow at 15:00";
        List<Entity> entities = extract(message);

        System.out.println("Message: " + message);
        System.out.println("Entities found:");
        for (Entity entity : entities) {
            System.out.println("  " + entity);
        }

        System.out.println("\n--- Another Example ---\n");

        message = "John wants to eat pizza with Mary tomorrow";
        entities = extract(message);

        System.out.println("Message: " + message);
        System.out.println("Entities found:");
        for (Entity entity : entities) {
            System.out.println("  " + entity);
        }
    }
}
