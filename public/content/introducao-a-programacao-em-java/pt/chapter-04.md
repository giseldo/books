# Estruturas de repetição

*Manter a conversa ativa com critérios de parada claros*

## 4.1 Objetivos de aprendizagem

Ao concluir este capítulo, você deverá ser capaz de:

- escolher entre `while`, `do-while` e `for`;
- definir uma condição de parada;
- usar contadores e acumuladores;
- empregar `break` e `continue` sem esconder o fluxo.

## 4.2 Escolhendo o laço

![Anatomia de um laço com condição de parada.](assets/introducao-a-programacao-em-java/chapters/../assets/illustrations/repeticao.png)

***Figura 4.1.** Anatomia de um laço com condição de parada.*

Use:

- `while` quando a quantidade de repetições é desconhecida;
- `do-while` quando o bloco precisa executar ao menos uma vez;
- `for` quando existe um intervalo ou contador bem definido;
- `for-each` para percorrer todos os elementos de uma estrutura.

``` java
for (int tentativa = 1; tentativa <= 3; tentativa++) {
    System.out.println("Tentativa " + tentativa);
}
```

## 4.3 Chatbot em repetição

``` java
import java.util.Scanner;

public class Capitulo04Repeticao {
    public static void main(String[] args) {
        int totalMensagens = 0;

        try (Scanner scanner = new Scanner(System.in)) {
            while (true) {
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
```

A condição de parada está explícita: o comando `sair` executa `break`. Entradas em branco usam `continue` e não são contabilizadas.

## 4.4 Contadores e acumuladores

![Quadrinho: o laço infinito.](assets/introducao-a-programacao-em-java/chapters/../assets/illustrations/quadrinho-repeticao.png)

***Figura 4.2.** Quadrinho: o laço infinito.*

Um contador registra quantas vezes algo aconteceu. Um acumulador agrega valores, como o total de caracteres:

``` java
int totalMensagens = 0;
int totalCaracteres = 0;

totalMensagens++;
totalCaracteres += mensagem.length();
```

Antes de escrever um laço, responda:

1.  qual estado muda em cada iteração?
2.  quando a repetição termina?
3.  o caso vazio foi previsto?
4.  existe risco de acessar uma posição inválida?

## 4.5 Laços aninhados

Laços aninhados são úteis para tabelas e matrizes, mas multiplicam o número de iterações. Para dois laços que percorrem `n` elementos, o trabalho pode crescer aproximadamente como $n^2$. Primeiro escreva uma solução correta; depois avalie se o volume de dados exige outra estrutura.

## 4.6 Evolução do projeto: versão 4

O chatbot permanece ativo até receber `sair`, rejeita mensagens vazias e mostra quantas mensagens válidas foram recebidas.

O exemplo completo está em [`examples/src/Capitulo04Repeticao.java`](assets/introducao-a-programacao-em-java/pt/exemplos/Capitulo04Repeticao.java).

## 4.7 Prática verificável

Acrescente:

1.  limite opcional de cinco mensagens;
2.  contador de comandos desconhecidos;
3.  total de caracteres digitados, sem contar `sair`.

Casos de teste:

| Sequência           | Resultado esperado       |
|---------------------|--------------------------|
| `oi`, `sair`        | uma mensagem registrada  |
| linha vazia, `sair` | zero mensagens           |
| cinco mensagens     | encerramento pelo limite |
| `SAIR`              | encerramento normal      |

> **Erro clássico**
>
> Um `while` em que nenhuma variável altera a condição pode produzir repetição infinita. Verifique a condição de parada antes de executar.
