import java.util.Scanner;

public class Capitulo02Entrada {
    public static void main(String[] args) {
        try (Scanner scanner = new Scanner(System.in)) {
            System.out.print("Seu nome: ");
            String nome = scanner.nextLine().strip();

            System.out.print("Sua idade: ");
            int idade = Integer.parseInt(scanner.nextLine());

            System.out.printf("Olá, %s! Idade registrada: %d.%n", nome, idade);
        }
    }
}
