# Dart essencial

Dart é a linguagem usada pelo Flutter. Ela tem tipagem estática, inferência de tipos, orientação a objetos e segurança contra valores nulos.

## 2.1 Programar é dar instruções claras

Imagine que você precisa explicar a um colega como fazer um sanduíche. Se você disser apenas “faça o sanduíche”, ele não saberá por onde começar. Você precisa dizer: pegue o pão, passe a manteiga, coloque o queijo e feche. Um programa é isso: uma **sequência de instruções** tão claras que até um computador consegue seguir.

O computador é muito rápido, mas não adivinha nada. Se você escrever uma instrução errada, ele obedece mesmo assim e entrega um resultado errado. Por isso, nas próximas páginas, vamos aprender a escrever instruções precisas e a testá-las com valores diferentes.

> **Como ler este capítulo**
>
> Rode cada exemplo no seu computador. Em seguida, mude um número ou uma palavra e rode de novo. Prever o resultado **antes** de executar é um dos melhores treinos para quem está aprendendo a programar.

## 2.2 Objetivos de aprendizagem

- Executar um programa Dart e interpretar sua saída.
- Usar tipos, decisões, laços e coleções para processar entradas.
- Dividir um programa em funções e classes com responsabilidades claras.
- Integrar os conceitos em um chatbot de terminal que ensina Dart.

## 2.3 Conceitos básicos

![Conceitos fundamentais do Dart](assets/flutter-basico/capitulos/../imagens/dart-conceitos.png)

***Figura 2.1.** Conceitos fundamentais do Dart*

### 2.3.1 Do arquivo à primeira saída

O SDK do Flutter inclui o Dart. Em um terminal onde o SDK está disponível, confirme com `dart --version`. Os exemplos deste capítulo usam Dart 3 e podem ser praticados sem criar um projeto Flutter. Salve cada exemplo completo em um arquivo próprio para que o arquivo tenha apenas uma função `main`.

``` dart
void main() {
  final assunto = 'widgets';
  print('Hoje vou praticar $assunto.');
}
```

Salve como `primeiro.dart` e execute `dart run primeiro.dart`. A função `main` é a entrada do programa. `print` escreve uma linha e `$assunto` insere o valor da variável no texto. Para inserir uma expressão, como o tamanho do texto, use `${assunto.length}`. A saída esperada é `Hoje vou praticar widgets.`

## 2.4 Variáveis e tipos

``` dart
void main() {
  var nome = 'Ana';
  int sessoes = 3;
  double horasPorSessao = 1.5;
  bool estudaFlutter = true;
  final anoAtual = DateTime.now().year;
  const minutosPorHora = 60;

  nome = 'Rita';
  final totalMinutos = sessoes * horasPorSessao * minutosPorHora;
  print('$anoAtual: $nome planejou $totalMinutos minutos.');
  print('Flutter no plano? $estudaFlutter');
}
```

Prefira `final` quando o valor não mudará. Use `const` quando ele já for conhecido na compilação.

| Tipo     | O que representa                 | Exemplo                          |
|----------|----------------------------------|----------------------------------|
| `int`    | Número inteiro                   | `25` minutos                     |
| `double` | Número de ponto flutuante        | `1.5` horas                      |
| `bool`   | Uma condição verdadeira ou falsa | `false` para uma sessão pendente |
| `String` | Texto                            | `'Revisar Dart'`                 |

### 2.4.1 Conversão e escopo

Uma entrada digitada como `'25'` ainda é texto. `int.tryParse` devolve um inteiro quando consegue ler a entrada e `null` quando a conversão falha. No exemplo, `minutos` existe apenas dentro de `main`. A variável `segundos` pertence ao bloco `else`, onde a conversão já foi verificada.

``` dart
void main() {
  final entrada = ' 25 ';
  final minutos = int.tryParse(entrada.trim());

  if (minutos == null) {
    print('Digite um número inteiro.');
  } else {
    final segundos = minutos * 60;
    print('$minutos min correspondem a $segundos s.');
  }
}
```

Troque a entrada por `'vinte'`. O programa exibe a mensagem de correção e termina normalmente. Esse padrão combina bem com dados digitados em formulários e no terminal.

`var` permite que Dart deduza o tipo a partir do valor inicial. Depois que `nome` é inferido como `String`, você pode trocar `'Ana'` por `'Rita'`, mas atribuir `24` causa um erro de tipo. Em um app, essa verificação ajuda a evitar, por exemplo, que o campo de quantidade receba um título por engano. [Guia de variáveis do Dart](https://dart.dev/language/variables).

Uma variável `final` guarda a mesma referência após a primeira atribuição. Se essa referência aponta para uma lista mutável, você ainda pode adicionar itens. Uma lista criada com `const` tem seus elementos fixos.

``` dart
void main() {
  final tarefas = <String>['Ler o capítulo'];
  tarefas.add('Testar o exemplo');
  print(tarefas.length); // 2

  const dias = ['segunda', 'terça'];
  print(dias.first); // segunda
}
```

## 2.5 Nulos

``` dart
void mostrarApelido(String? apelido) {
  print(apelido?.toUpperCase());
  print(apelido ?? 'Sem apelido');
}

void main() {
  mostrarApelido(null);
  mostrarApelido('Nina');
}
```

Quando um valor pode faltar, o tipo precisa expressar essa possibilidade. Em um perfil, `String? apelido` permite que o formulário seja salvo sem apelido. A expressão `apelido ?? nome` escolhe o nome quando o apelido é nulo. Uma string vazia ainda é uma string, então normalize a entrada do usuário com `trim()` se espaços em branco também precisarem contar como ausência.

## 2.6 Coleções e controle de fluxo

### 2.6.1 Operadores e decisões

`+`, `-` e `*` fazem cálculos. `/` produz o resultado da divisão como `double`, `~/` trunca a divisão para um inteiro e `%` calcula o resto. Para decisões, use comparações como `==`, `>=` e `<`. `&&` exige duas condições verdadeiras, `||` aceita pelo menos uma e `!` inverte um booleano. Em Dart, a condição de `if` precisa resultar em `bool`.

``` dart
void main() {
  const minutos = 50;
  const duracaoDoBloco = 20;
  final blocos = minutos ~/ duracaoDoBloco;
  final sobra = minutos % duracaoDoBloco;

  if (blocos >= 2 && sobra > 0) {
    print('$blocos blocos completos e $sobra minutos livres.');
  } else {
    print('$blocos blocos completos.');
  }
}
```

Para escolher entre valores conhecidos, uma expressão `switch` devolve diretamente o resultado do caso escolhido. A alternativa `_` cobre o restante. O chatbot vai empregar essa forma para selecionar a resposta.

``` dart
String descreverPrioridade(int nivel) => switch (nivel) {
  1 => 'Pode esperar',
  2 => 'Planeje para hoje',
  3 => 'Comece agora',
  _ => 'Prioridade inválida',
};
```

### 2.6.2 Laços e coleções

`for` percorre uma coleção ou uma faixa de índices. `while` repete enquanto a condição for verdadeira, o que serve para uma conversa cujo número de mensagens você ainda desconhece. Dentro de um laço, `break` encerra a repetição e `continue` passa à próxima volta.

``` dart
void main() {
  final temas = <String>['Tipos', 'Laços', 'Funções'];

  for (final tema in temas) {
    print(tema);
  }

  final pares = [for (var n = 1; n <= 10; n++) if (n.isEven) n];
  print(pares); // [2, 4, 6, 8, 10]
}
```

Um `Map` associa chaves a valores:

``` dart
final usuario = <String, Object>{
  'nome': 'Ana',
  'idade': 24,
};
```

Use `List<T>` quando a ordem e as repetições importarem. Use `Set<T>` para itens únicos, como etiquetas de uma tarefa. `Map<K, V>` associa cada chave a um valor. Ao procurar uma chave que pode faltar, combine a consulta com `??` para escolher um padrão.

``` dart
void main() {
  final etiquetas = <String>{'dart', 'flutter', 'dart'};
  final minutosPorTema = <String, int>{'dart': 20, 'flutter': 30};

  for (final tema in etiquetas) {
    final minutos = minutosPorTema[tema] ?? 0;
    print('$tema: $minutos min');
  }
}
```

Cada tema é impresso uma vez. A lista do chatbot, em contrapartida, vai guardar interações repetidas para que o histórico reflita a ordem da conversa.

## 2.7 Funções e classes

``` dart
double calcularTotal(double preco, {int quantidade = 1}) {
  return preco * quantidade;
}

class Tarefa {
  Tarefa({required this.titulo, this.concluida = false});

  final String titulo;
  bool concluida;

  void alternar() => concluida = !concluida;
}

void main() {
  print(calcularTotal(15, quantidade: 3));

  final tarefa = Tarefa(titulo: 'Estudar widgets');
  tarefa.alternar();
  print('${tarefa.titulo}: ${tarefa.concluida}');
}
```

Parâmetros nomeados tornam chamadas legíveis; `required` exige que o argumento seja informado.

`calcularTotal(15, quantidade: 3)` retorna `45.0`. A função tem um parâmetro posicional obrigatório, `preco`, e um parâmetro nomeado opcional, `quantidade`. Separar o cálculo da exibição permite testar o total diretamente. Uma função também pode ser passada para outra. No exemplo de tarefas abaixo, `where` recebe a condição a aplicar a cada item.

Uma classe reúne dados e operações ligados ao mesmo objeto. Chamar `alternar` em uma tarefa modifica aquela instância. Se dois objetos forem criados com o mesmo título, cada um mantém seu próprio valor de `concluida`. No chatbot, a instância vai guardar o histórico da sessão. O nome `_historico`, com sublinhado inicial, indica que esse campo é privado à biblioteca Dart.

## 2.8 Exemplo completo com uma lista de tarefas

Salve o código a seguir em `tarefas.dart` e execute `dart run tarefas.dart`. Cada tarefa é um objeto com os mesmos campos. A função `where` seleciona as pendentes e `map` transforma cada objeto selecionado no título que queremos mostrar.

``` dart
class Tarefa {
  const Tarefa(this.titulo, {this.concluida = false});

  final String titulo;
  final bool concluida;
}

void main() {
  const tarefas = [
    Tarefa('Revisar Dart', concluida: true),
    Tarefa('Praticar Flutter'),
    Tarefa('Testar o aplicativo'),
  ];

  final pendentes = tarefas
      .where((tarefa) => !tarefa.concluida)
      .map((tarefa) => tarefa.titulo)
      .toList();
  print(pendentes.join(', '));
}
```

A saída é `Praticar Flutter, Testar o aplicativo`. Marque a segunda tarefa como concluída no código e execute novamente. Só o último título deve aparecer. O projeto final poderá usar o mesmo raciocínio para decidir quais tarefas mostrar quando um filtro estiver ativo.

## 2.9 Tratamento de erros e assincronicidade

Para uma entrada que pode ser inválida no uso normal, `tryParse` permite decidir com um `if`. Quando uma operação lança uma exceção, use `try` para executar o trecho e `on` para tratar o tipo de falha que você espera. Neste exemplo, `int.parse` lança `FormatException` para um texto que não representa um inteiro.

``` dart
void main() {
  try {
    final numero = int.parse('dois');
    print(numero);
  } on FormatException {
    print('Informe a quantidade em algarismos.');
  }
}
```

Uma operação também pode demorar. Uma busca pela internet ou a leitura de um arquivo pode entregar seu resultado depois que a chamada começou. Declare `async` na função que usa `await` e empregue `Future<T>` para representar o resultado esperado.

``` dart
Future<String> buscarMensagem() async {
  await Future.delayed(const Duration(seconds: 1));
  return 'Dados carregados';
}
```

`Future` representa um resultado que chegará depois. `await` pausa somente aquela função, sem travar a interface.

Para observar a ordem, execute a função abaixo junto de `buscarMensagem`. Primeiro o terminal mostra «Início». Depois da espera simulada, mostra «Dados carregados» e, por fim, «Fim».

``` dart
Future<void> main() async {
  print('Início');
  final mensagem = await buscarMensagem();
  print(mensagem);
  print('Fim');
}
```

## 2.10 Projeto prático de Dart — TutorDartBot

O TutorDartBot é um chatbot de terminal para quem está estudando Dart. Ele processa uma mensagem por vez, consulta regras predefinidas e mantém o histórico daquela execução. Assim, você consegue seguir o caminho de cada entrada e relacionar a resposta ao código que a produziu.

### 2.10.1 Evolução do projeto

1.  **Primeira execução.** Crie `main` e imprima a apresentação. Execute o arquivo antes de acrescentar as próximas partes.
2.  **Entrada e decisões.** Leia uma linha com `stdin.readLineSync()`. Use `trim()` e `toLowerCase()` para que `DICA` funcione como `dica`. Trate linha vazia e fim da entrada como situações diferentes.
3.  **Conversa contínua.** Coloque a leitura dentro de um `while`. O comando `sair` encerra o laço. Durante cada volta, use `switch` para selecionar a resposta.
4.  **Histórico e organização.** Mova as regras para uma classe. Deixe `main` responsável pelo terminal e use uma `List<String>` privada para guardar os pares de mensagens da sessão.

### 2.10.2 Contrato de comandos

| Entrada                    | O que acontece                          |
|----------------------------|-----------------------------------------|
| `oi`                       | Apresenta o TutorDartBot.               |
| `ajuda`                    | Mostra os comandos disponíveis.         |
| `dica`                     | Dá uma dica de conversão em Dart.       |
| `historico` ou `histórico` | Mostra as interações anteriores.        |
| `sair`                     | Encerra e mostra o total de interações. |
| Linha vazia ou com espaços | Solicita um comando.                    |
| Outra mensagem             | Orienta a consultar `ajuda`.            |

O histórico registra duas linhas para cada interação normal, incluindo comandos desconhecidos. Consultar o histórico, pressionar Enter em uma linha vazia ou encerrar a conversa não acrescenta um par de linhas.

### 2.10.3 Implementação completa

Abra um terminal na raiz do projeto do livro e execute `dart run exemplos/tutor_dart_bot.dart`. Se estiver acompanhando apenas pelo PDF, salve o código abaixo como `tutor_dart_bot.dart` e rode `dart run tutor_dart_bot.dart` na mesma pasta. O exemplo usa apenas a biblioteca padrão. Execute-o no terminal porque `dart:io` dá acesso à entrada e à saída do processo. [Referência de dart:io](https://api.dart.dev/dart-io/).

``` dart
import 'dart:io';

String normalizar(String texto) => texto.trim().toLowerCase();

class TutorDartBot {
  static const comandos = ['oi', 'ajuda', 'dica', 'historico', 'sair'];

  final _historico = <String>[];

  int get totalInteracoes => _historico.length ~/ 2;

  String responder(String entrada) {
    final comando = normalizar(entrada);

    if (comando.isEmpty) return 'Escreva um comando para continuar.';
    if (comando == 'historico' || comando == 'histórico') {
      return _historico.isEmpty
          ? 'A conversa ainda está vazia.'
          : _historico.join('\n');
    }

    final resposta = switch (comando) {
      'oi' => 'Olá! Sou o TutorDartBot. Vamos praticar Dart?',
      'ajuda' => 'Comandos disponíveis: ${comandos.join(', ')}.',
      'dica' => 'Use int.tryParse para testar se um texto é um inteiro.',
      _ => 'Comando desconhecido. Digite ajuda para ver as opções.',
    };

    _historico.add('Você: ${entrada.trim()}');
    _historico.add('Bot: $resposta');
    return resposta;
  }
}

void main() {
  final bot = TutorDartBot();
  stdout.writeln('TutorDartBot pronto. Digite ajuda para começar.');

  while (true) {
    if (stdin.hasTerminal) stdout.write('Você: ');
    final entrada = stdin.readLineSync();

    if (entrada == null || normalizar(entrada) == 'sair') break;

    stdout.writeln('Bot > ${bot.responder(entrada)}');
  }

  stdout.writeln('Interações registradas: ${bot.totalInteracoes}');
  stdout.writeln('Bot > Até a próxima prática!');
}
```

A checagem de `null` encerra a leitura quando a entrada acaba, por exemplo, ao enviar um arquivo ao programa. Uma linha vazia chega como `''`, então pode receber sua própria resposta. Depois que `main` trata o fim da conversa, `responder` recebe uma `String` válida e decide o que fazer com ela. A classe usa o mesmo catálogo para informar os comandos na ajuda, enquanto a interface do terminal exibe todas as respostas. [Referência de readLineSync](https://api.dart.dev/dart-io/Stdin/readLineSync.html).

A lista é `final` porque a instância do bot usa a mesma lista durante toda a sessão. Seus elementos ainda podem mudar. Como cada par ocupa duas posições, `~/ 2` calcula a quantidade de interações. A consulta apenas junta as linhas existentes com uma quebra de linha. Ao executar o arquivo novamente, uma nova instância começa com o histórico vazio.

### 2.10.4 Roteiro de teste manual

Inicie uma nova execução para cada linha da tabela. Use o terminal para digitar os comandos na ordem indicada.

| Sequência | Resultado esperado |
|----|----|
| `historico`, `sair` | Histórico vazio e total zero. |
| `oi`, `dica`, `historico`, `sair` | Quatro linhas no histórico e duas interações. |
| Enter em uma linha vazia, `sair` | O bot pede um comando e informa total zero. |
| `AJUDA`, `sair` | Exibe os comandos e informa uma interação. |
| `xyz`, `sair` | Sugere a ajuda e informa uma interação. |

A progressão por incrementos e o roteiro de conferência seguem a abordagem de *livro-java*. A sequência de fundamentos e a prática com exemplos pequenos seguem a organização de *livro-javascript*. Para consultar a sintaxe, veja o [guia da linguagem Dart](https://dart.dev/language) e a [referência de decisões com switch](https://dart.dev/language/branches).

## 2.11 Variáveis são caixas com etiqueta

Uma variável funciona como uma caixa com uma etiqueta colada. A etiqueta é o **nome**, o conteúdo é o **valor** e o formato da caixa é o **tipo**. Uma caixa feita para guardar números inteiros não aceita texto, e o Dart avisa quando você tenta fazer isso.

Escolher bons nomes é metade do trabalho. Compare:

``` dart
var x = 7.5;            // x o quê?
var notaDeMatematica = 7.5;  // agora faz sentido
```

Em Dart, nomes de variáveis começam com letra minúscula e usam o estilo `camelCase`: a primeira palavra em minúsculas e as seguintes com a inicial maiúscula, como em `notaDeMatematica` ou `totalDeAulas`.

## 2.12 Exemplo: o boletim escolar

Vamos calcular a média de um aluno e dizer se ele foi aprovado. O programa usa uma lista, um laço `for` e uma função que decide a situação. Salve como `boletim.dart` e execute com `dart run boletim.dart`.

``` dart
String situacao(double media) {
  if (media >= 7) return 'Aprovado';
  if (media >= 5) return 'Recuperação';
  return 'Reprovado';
}

void main() {
  final notas = [8.0, 6.0, 7.0, 9.0];

  var soma = 0.0;
  for (final nota in notas) {
    soma += nota;
  }

  final media = soma / notas.length;
  print('Média: ${media.toStringAsFixed(1)}');
  print('Situação: ${situacao(media)}');
}
```

A saída esperada é `Média: 7.5` e `Situação: Aprovado`. O operador `+=` soma o valor à variável. Assim, depois de cada volta do laço, `soma` guarda o total parcial: 8, depois 14, depois 21 e, por fim, 30. Dividindo por 4 notas, chegamos a 7,5.

Agora experimente trocar as notas por `[4.0, 5.0, 6.0, 5.0]`. A média cai para 5,0 e o programa mostra `Recuperação`. Troque por `[2.0, 3.0, 4.0, 3.0]` para ver `Reprovado`. Você acabou de testar os três caminhos da função `situacao`.

## 2.13 Exemplo: a tabuada

Um laço `for` é ideal quando sabemos quantas vezes algo deve repetir. A tabuada do 7 repete dez vezes, uma para cada multiplicador.

``` dart
void main() {
  const numero = 7;

  for (var i = 1; i <= 10; i++) {
    print('$numero x $i = ${numero * i}');
  }
}
```

O laço tem três partes: `var i = 1` é o ponto de partida, `i <= 10` é a condição para continuar e `i++` soma um a cada volta. A primeira linha impressa é `7 x 1 = 7` e a última é `7 x 10 = 70`. Troque `numero` por 9 e veja a tabuada do 9. Depois, mude `i <= 10` para `i <= 5` e observe que o programa para antes.

## 2.14 Exemplo: o conversor de temperatura

Funções servem para guardar uma ideia com nome. A fórmula que converte graus Celsius em Fahrenheit é `F = C × 1,8 + 32`. Escrevendo-a em uma função, você a reutiliza sempre que precisar.

``` dart
double celsiusParaFahrenheit(double celsius) => celsius * 1.8 + 32;

void main() {
  for (final c in [0.0, 25.0, 100.0]) {
    print('$c °C = ${celsiusParaFahrenheit(c)} °F');
  }
}
```

A água congela a 0 °C (32 °F), um dia agradável fica em torno de 25 °C (77 °F) e a água ferve a 100 °C (212 °F). Se a função estivesse errada, esses três valores conhecidos denunciariam o erro imediatamente. Escolher entradas cujo resultado você já conhece é uma técnica simples de teste.

## 2.15 Exemplo: o cadastro de um aluno com classes

Uma classe é uma **forma de bolo**: ela define o molde, e cada objeto é um bolo feito com esse molde. Todos os bolos têm o mesmo formato, mas cada um pode ter recheio diferente.

``` dart
class Aluno {
  Aluno(this.nome, this.turma);

  final String nome;
  final String turma;
  final List<double> notas = [];

  void lancarNota(double nota) => notas.add(nota);

  double get media =>
      notas.isEmpty ? 0 : notas.reduce((a, b) => a + b) / notas.length;
}

void main() {
  final ana = Aluno('Ana', '2º Info');
  ana.lancarNota(8);
  ana.lancarNota(6);

  final bia = Aluno('Bia', '2º Info');
  bia.lancarNota(10);

  print('${ana.nome}: ${ana.media}'); // Ana: 7.0
  print('${bia.nome}: ${bia.media}'); // Bia: 10.0
}
```

Ana e Bia nasceram da mesma classe, mas cada uma guarda suas próprias notas. O `get media` é uma propriedade calculada: ela parece um campo, mas faz a conta toda vez que é lida. A condição `notas.isEmpty ? 0 : ...` evita dividir por zero quando ainda não há nenhuma nota.

## 2.16 Erros comuns neste capítulo

| Mensagem ou sintoma | Provável causa | Como corrigir |
|----|----|----|
| `A value of type 'String' can't be assigned to a variable of type 'int'` | Tipos incompatíveis. | Converta com `int.tryParse` ou corrija o tipo. |
| `The getter ... isn't defined` | Erro de digitação no nome. | Confira maiúsculas e minúsculas. |
| `Can't assign to the final variable` | Tentativa de alterar uma `final`. | Use `var` se o valor precisa mudar. |
| Esqueceu o `;` no fim da linha | Dart exige ponto e vírgula. | Adicione o `;`. |
| O laço nunca termina | A condição do `while` nunca fica falsa. | Garanta que algo dentro do laço muda a condição. |
| A divisão mostra casas decimais inesperadas | `/` devolve `double`. | Use `~/` para divisão inteira. |

## 2.17 Resumo do capítulo

- Variáveis guardam valores; escolha nomes que expliquem o conteúdo.
- `final` e `const` protegem valores que não devem mudar.
- Tipos nulos (`String?`) obrigam você a pensar no caso em que o valor falta.
- `if`, `switch`, `for` e `while` controlam o fluxo do programa.
- Funções dão nome a uma ideia; classes reúnem dados e ações.
- `Future`, `async` e `await` permitem esperar sem travar o aplicativo.

## 2.18 Vocabulário

- **Variável**: espaço nomeado que guarda um valor.
- **Tipo**: categoria do valor (`int`, `double`, `bool`, `String`).
- **Função**: bloco de código com nome, que pode receber valores e devolver um resultado.
- **Classe**: molde para criar objetos.
- **Objeto**: uma instância criada a partir de uma classe.
- **Laço**: estrutura que repete instruções.

> **Exercício**
>
> 1.  Crie uma classe `Produto` com nome e preço e uma função que some os preços de uma lista de produtos.
> 2.  No exemplo de conversão, rejeite números negativos. Teste com `25`, `-5` e `'vinte'`.
> 3.  Execute o roteiro de teste do chatbot. Depois, acrescente o comando `sobre` e confirme que ele aparece na ajuda.

> **Mais exercícios**
>
> 1.  Escreva uma função `ehPar(int n)` que devolva `true` quando o número for par. Teste com `4`, `7` e `0`.
> 2.  Altere o boletim para calcular a média de **cinco** notas e mostrar a maior delas.
> 3.  Crie um programa que mostre os números de 1 a 20, mas troque os múltiplos de 3 pela palavra `Fizz`.
> 4.  Acrescente à classe `Aluno` um método `situacao` que reutilize a lógica do boletim.
> 5.  Peça um número ao usuário com `stdin.readLineSync()` e mostre a tabuada dele. Trate o caso em que a entrada não é um número.
