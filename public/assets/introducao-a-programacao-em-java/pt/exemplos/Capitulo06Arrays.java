public class Capitulo06Arrays {
    public static void main(String[] args) {
        double[] notas = {7.0, 8.5, 10.0, 6.5};
        double soma = 0.0;
        double maior = notas[0];

        for (double nota : notas) {
            soma += nota;
            if (nota > maior) {
                maior = nota;
            }
        }

        double media = soma / notas.length;
        System.out.printf("Média: %.2f%n", media);
        System.out.printf("Maior nota: %.2f%n", maior);
    }
}
