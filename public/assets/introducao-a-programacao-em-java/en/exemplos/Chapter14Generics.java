import java.util.LinkedHashMap;
import java.util.Locale;
import java.util.Map;

public class Chapter14Generics {
    interface Command {
        String execute();
    }

    private final Map<String, Command> commands = new LinkedHashMap<>();

    void register(String name, Command command) {
        String key = name.toLowerCase(Locale.ROOT);
        if (commands.putIfAbsent(key, command) != null) {
            throw new IllegalArgumentException("Duplicate command.");
        }
    }

    String process(String input) {
        Command command =
                commands.get(input.strip().toLowerCase(Locale.ROOT));
        return command == null ? "Unknown command." : command.execute();
    }

    public static void main(String[] args) {
        Chapter14Generics registry = new Chapter14Generics();
        registry.register("help", () -> "Available commands.");
        registry.register("tip", () -> "Use Map to look up by key.");
        System.out.println(registry.process("TIP"));
    }
}
