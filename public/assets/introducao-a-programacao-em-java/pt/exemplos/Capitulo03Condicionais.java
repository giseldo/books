import java.util.Locale;

public class Capitulo03Condicionais {
    public static String responder(String entrada) {
        String comando = entrada.strip().toLowerCase(Locale.ROOT);
        return switch (comando) {
            case "oi" -> "Olá! Como posso ajudar?";
            case "ajuda" -> "Comandos: oi, dica e sair.";
            case "dica" -> "Use nomes que revelem a intenção.";
            case "sair" -> "Até logo!";
            default -> "Não entendi. Digite ajuda.";
        };
    }

    public static void main(String[] args) {
        System.out.println(responder("  AJUDA  "));
    }
}
