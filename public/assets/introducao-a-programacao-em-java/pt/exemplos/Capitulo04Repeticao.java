import java.util.Scanner;

public class Capitulo04Repeticao {
    public static void main(String[] args) {
        int totalMensagens = 0;

        try (Scanner scanner = new Scanner(System.in)) {
            while (totalMensagens < 5) {
                System.out.print("Você: ");
                String mensagem = scanner.nextLine().strip();

                if (mensagem.equalsIgnoreCase("sair")) {
                    break;
                }
                if (mensagem.isBlank()) {
                    System.out.println("Bot: Digite uma mensagem.");
                    continue;
                }

                totalMensagens++;
                System.out.println("Bot: Recebi -> " + mensagem);
            }
        }

        System.out.println("Mensagens registradas: " + totalMensagens);
    }
}
