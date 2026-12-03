import java.util.ArrayList;
import java.util.List;

public class Capitulo07Colecoes {
    public static void main(String[] args) {
        List<String> historico = new ArrayList<>();
        historico.add("oi");
        historico.add("ajuda");
        historico.add("dica");

        for (String mensagem : historico) {
            System.out.println("Usuário: " + mensagem);
        }

        String ultima = historico.get(historico.size() - 1);
        System.out.println("Última mensagem: " + ultima);
        System.out.println("Total: " + historico.size());
    }
}
