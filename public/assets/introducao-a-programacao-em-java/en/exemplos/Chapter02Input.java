import java.util.Scanner;

public class Chapter02Input {
    public static void main(String[] args) {
        try (Scanner scanner = new Scanner(System.in)) {
            System.out.print("Your name: ");
            String name = scanner.nextLine().strip();

            System.out.print("Your age: ");
            int age = Integer.parseInt(scanner.nextLine());

            System.out.printf("Hello, %s! Recorded age: %d.%n", name, age);
        }
    }
}
