import java.util.Locale;

public class Chapter05Methods {
    public static String normalizeCommand(String input) {
        if (input == null) {
            return "";
        }
        return input.strip().toLowerCase(Locale.ROOT);
    }

    public static String respond(String input) {
        return switch (normalizeCommand(input)) {
            case "hi" -> "Hello!";
            case "help" -> "Commands: hi, help, tip, and exit.";
            case "tip" -> "A method should have one main responsibility.";
            case "exit" -> "See you soon!";
            case "" -> "Enter a message.";
            default -> "I did not understand. Type help.";
        };
    }

    public static boolean shouldExit(String input) {
        return normalizeCommand(input).equals("exit");
    }

    public static void main(String[] args) {
        System.out.println(respond("  TIP "));
    }
}
