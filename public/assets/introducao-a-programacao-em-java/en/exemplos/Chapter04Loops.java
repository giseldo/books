import java.util.Scanner;

public class Chapter04Loops {
    public static void main(String[] args) {
        int totalMessages = 0;

        try (Scanner scanner = new Scanner(System.in)) {
            while (totalMessages < 5) {
                System.out.print("You: ");
                String message = scanner.nextLine().strip();

                if (message.equalsIgnoreCase("exit")) {
                    break;
                }
                if (message.isBlank()) {
                    System.out.println("Bot: Enter a message.");
                    continue;
                }

                totalMessages++;
                System.out.println("Bot: Received -> " + message);
            }
        }

        System.out.println("Recorded messages: " + totalMessages);
    }
}
