import java.util.ArrayList;
import java.util.List;

public class Chapter08Classes {
    static final class BasicChatbot {
        private final String name;
        private final List<String> history = new ArrayList<>();

        BasicChatbot(String name) {
            if (name == null || name.isBlank()) {
                throw new IllegalArgumentException("Name is required.");
            }
            this.name = name.strip();
        }

        String respond(String message) {
            if (message == null || message.isBlank()) {
                return "Enter a message.";
            }
            history.add(message.strip());
            return name + ": I received your message.";
        }

        List<String> viewHistory() {
            return List.copyOf(history);
        }
    }

    public static void main(String[] args) {
        BasicChatbot bot = new BasicChatbot("TutorJavaBot");
        System.out.println(bot.respond("hi"));
        System.out.println(bot.viewHistory());
    }
}
