# Estado e interação

Estado é qualquer dado que pode mudar enquanto o app está aberto. Para estado local e pequeno, `StatefulWidget` e `setState` são suficientes.

## 5.1 O placar de um jogo

Pense em um jogo de futebol na quadra da escola. O placar começa em 0 a 0. Quando alguém faz um gol, alguém precisa **mudar o número** e **redesenhar o placar** para que todos vejam. Se você muda o número escondido, mas não atualiza o quadro, a torcida continua achando que o jogo está empatado.

No Flutter, é a mesma coisa:

- O número do placar é o **estado**.
- O quadro que todos veem é a **interface**.
- Avisar que o número mudou e pedir para redesenhar é o trabalho do **`setState`**.

Outro exemplo do dia a dia é o interruptor de luz. Ele tem dois estados, ligado e desligado, e a lâmpada reflete o estado atual. Todo aplicativo é cheio de «interruptores»: curtir ou descurtir, aberto ou fechado, marcado ou desmarcado.

> **Uma regra de ouro**
>
> A interface é sempre um **reflexo do estado**. Você não muda a tela diretamente. Você muda o estado, e o Flutter redesenha a tela para combinar com ele.

## 5.2 Como o estado funciona

No Flutter, o estado é gerenciado através de widgets StatefulWidget que mantêm um objeto State associado.

![Fluxo de gerenciamento de estado no Flutter](assets/flutter-basico/capitulos/../imagens/estado-flutter.png)

***Figura 5.1.** Fluxo de gerenciamento de estado no Flutter*

## 5.3 Exemplo básico

``` dart
class Contador extends StatefulWidget {
  const Contador({super.key});

  @override
  State<Contador> createState() => _ContadorState();
}

class _ContadorState extends State<Contador> {
  int valor = 0;

  void incrementar() {
    setState(() => valor++);
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisAlignment: MainAxisAlignment.center,
      children: [
        Text('$valor', style: Theme.of(context).textTheme.displayMedium),
        FilledButton(onPressed: incrementar, child: const Text('Somar')),
      ],
    );
  }
}
```

`setState` informa que os dados mudaram e que o widget deve ser reconstruído. Coloque dentro dele apenas a alteração, não operações demoradas.

Siga um toque no botão `Somar`. O botão chama `incrementar`, o contador aumenta e o framework chama `build` novamente. O `Text` recebe a nova representação de `valor`. Se você fizer `valor++` fora de `setState`, o número armazenado muda, mas o framework pode não atualizar a tela naquele momento. A diferença fica clara quando você observa o valor no depurador e compara com o texto exibido.

## 5.4 Lista de tarefas em memória

``` dart
final tarefas = <String>[];

void adicionar(String titulo) {
  if (titulo.trim().isEmpty) return;
  setState(() => tarefas.add(titulo.trim()));
}

void remover(int indice) {
  setState(() => tarefas.removeAt(indice));
}
```

Na interface:

``` dart
ListView.builder(
  itemCount: tarefas.length,
  itemBuilder: (context, index) => ListTile(
    title: Text(tarefas[index]),
    trailing: IconButton(
      tooltip: 'Remover tarefa',
      icon: const Icon(Icons.delete_outline),
      onPressed: () => remover(index),
    ),
  ),
)
```

Estado usado por uma única tela deve ficar próximo dela. Quando muitas telas compartilham dados, considere uma solução como `ChangeNotifier`, Riverpod ou Bloc — depois de dominar estes fundamentos.

## 5.5 Mostrando um resumo que acompanha a lista

Dentro do `build` da tela de tarefas, use `tarefas.length` para montar um resumo. A quantidade vem da mesma lista que alimenta `ListView.builder`. Teste com a lista vazia, com um item e com dois títulos iguais. Os dois itens com o mesmo título devem contar separadamente, e o botão de remoção atua sobre a linha em que você tocou.

``` dart
final quantidade = tarefas.length;
final resumo = switch (quantidade) {
  0 => 'Nenhuma tarefa cadastrada',
  1 => '1 tarefa cadastrada',
  _ => '$quantidade tarefas cadastradas',
};
```

Passe `resumo` a um `Text` acima da lista. Como esse valor é calculado a partir da lista a cada construção, adicionar ou remover uma tarefa atualiza tanto as linhas quanto o resumo. Um segundo contador armazenado exigiria lembrar de atualizá-lo em cada operação.

## 5.6 Exemplo: botão de curtir

Um estado do tipo verdadeiro ou falso é perfeito para um botão de curtir. O ícone troca entre um coração vazio e um coração preenchido, e a cor muda junto.

``` dart
class BotaoCurtir extends StatefulWidget {
  const BotaoCurtir({super.key});

  @override
  State<BotaoCurtir> createState() => _BotaoCurtirState();
}

class _BotaoCurtirState extends State<BotaoCurtir> {
  bool curtiu = false;

  @override
  Widget build(BuildContext context) {
    return IconButton(
      iconSize: 40,
      icon: Icon(
        curtiu ? Icons.favorite : Icons.favorite_border,
        color: curtiu ? Colors.red : null,
      ),
      onPressed: () => setState(() => curtiu = !curtiu),
    );
  }
}
```

O operador `!` inverte o valor: se `curtiu` era `false`, passa a ser `true`, e vice-versa. A expressão `curtiu ? Icons.favorite : Icons.favorite_border` lê-se como «se curtiu, use o coração cheio; senão, use o coração vazio». Toque no botão várias vezes e acompanhe a troca.

## 5.7 Exemplo: o placar de um jogo

Agora, dois estados na mesma tela. Cada time tem seu próprio contador, e um botão zera tudo.

``` dart
class Placar extends StatefulWidget {
  const Placar({super.key});

  @override
  State<Placar> createState() => _PlacarState();
}

class _PlacarState extends State<Placar> {
  int golsCasa = 0;
  int golsVisitante = 0;

  void zerar() {
    setState(() {
      golsCasa = 0;
      golsVisitante = 0;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisAlignment: MainAxisAlignment.center,
      children: [
        Text(
          '$golsCasa x $golsVisitante',
          style: Theme.of(context).textTheme.displayMedium,
        ),
        const SizedBox(height: 16),
        Row(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            FilledButton(
              onPressed: () => setState(() => golsCasa++),
              child: const Text('Gol da casa'),
            ),
            const SizedBox(width: 12),
            FilledButton(
              onPressed: () => setState(() => golsVisitante++),
              child: const Text('Gol do visitante'),
            ),
          ],
        ),
        TextButton(onPressed: zerar, child: const Text('Zerar')),
      ],
    );
  }
}
```

Veja que o placar é mostrado em apenas **um** `Text`, que usa os dois números. Quando qualquer gol é marcado, `setState` manda o Flutter reconstruir o `build`, e o texto sai atualizado. Note também que `zerar` altera as duas variáveis dentro do mesmo `setState`, então a tela só é redesenhada uma vez.

## 5.8 Exemplo: interruptor de tema

Os widgets `Switch` e `Checkbox` já nasceram para trabalhar com estados do tipo verdadeiro ou falso. Eles pedem o valor atual (`value`) e avisam quando o usuário o altera (`onChanged`).

``` dart
class InterruptorLuz extends StatefulWidget {
  const InterruptorLuz({super.key});

  @override
  State<InterruptorLuz> createState() => _InterruptorLuzState();
}

class _InterruptorLuzState extends State<InterruptorLuz> {
  bool ligado = false;

  @override
  Widget build(BuildContext context) {
    return Container(
      color: ligado ? Colors.yellow[200] : Colors.grey[800],
      child: Center(
        child: SwitchListTile(
          title: Text(
            ligado ? 'Luz acesa' : 'Luz apagada',
            style: TextStyle(color: ligado ? Colors.black : Colors.white),
          ),
          value: ligado,
          onChanged: (valor) => setState(() => ligado = valor),
        ),
      ),
    );
  }
}
```

Ao mexer no interruptor, o fundo e o texto mudam juntos. Perceba que **nenhum widget é alterado diretamente**: apenas o valor de `ligado` muda, e o `build` decide as cores. Esse é o jeito Flutter de pensar.

## 5.9 Como o Flutter decide o que redesenhar

Quando você chama `setState`, o Flutter marca aquele widget como «sujo». No próximo quadro da animação, ele chama o `build` desse widget novamente e compara o resultado com o anterior. Apenas as partes que realmente mudaram são redesenhadas na tela. Por isso reconstruir um `build` é barato, e você não precisa ter medo de chamar `setState`.

## 5.10 Erros comuns neste capítulo

| Sintoma | Causa provável | Correção |
|----|----|----|
| O número muda, mas a tela não | Você alterou a variável sem `setState`. | Coloque a alteração dentro de `setState`. |
| `setState() called after dispose()` | O `setState` foi chamado depois que a tela fechou. | Verifique `if (mounted)` antes. |
| O valor volta a zero ao rolar ou navegar | O widget foi destruído e recriado. | Guarde o estado em um widget pai ou persista o dado. |
| Dois botões usam a mesma variável sem querer | Confusão de nomes. | Dê nomes claros, como `golsCasa` e `golsVisitante`. |
| Erro ao usar uma função com `()` no `onPressed` | `onPressed: incrementar()` chama na hora. | Escreva `onPressed: incrementar`, sem parênteses. |

## 5.11 Resumo do capítulo

- Estado é o dado que pode mudar durante o uso do app.
- `StatefulWidget` guarda o estado em um objeto `State`.
- `setState` avisa o Flutter que é preciso redesenhar.
- A interface deve ser um reflexo do estado, e não o contrário.
- Valores derivados, como um resumo, devem ser calculados no `build`, e não guardados à parte.

## 5.12 Vocabulário

- **Estado**: dado que pode mudar com o tempo.
- **`setState`**: função que informa a mudança e pede a reconstrução da tela.
- **Reconstruir**: executar o `build` de novo.
- **`StatefulWidget`**: widget que possui estado interno.

> **Exercício**
>
> Adicione ao contador um botão para diminuir e impeça valores abaixo de zero.

> **Mais exercícios**
>
> 1.  Faça um contador de água: cada toque soma 250 ml e o texto mostra o total em litros.
> 2.  Crie um quiz de uma única pergunta com duas respostas. Ao tocar, mostre «Certo!» ou «Errado!» e use cores diferentes.
> 3.  Acrescente ao placar um botão que desfaça o último gol marcado, sem deixar o número ficar negativo.
> 4.  Faça uma lista de compras em que cada item tenha um `Checkbox` para marcar como comprado.
