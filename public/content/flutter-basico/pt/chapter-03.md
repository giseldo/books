# Pensando em widgets

No Flutter, quase tudo é um widget: texto, espaço, botão e até a própria aplicação. Widgets são descrições imutáveis da interface; o framework atualiza somente o necessário.

## 3.1 Widgets são peças de LEGO

Quem já brincou com LEGO sabe: uma construção grande nasce da união de peças pequenas. Uma roda, uma janela e um telhado, sozinhos, não são uma casa. Juntos, e na ordem certa, são.

O Flutter funciona exatamente assim. Cada **widget** é uma peça. Há peças que mostram algo (como `Text` e `Icon`), peças que organizam outras (como `Row` e `Column`) e peças que dão acabamento (como `Padding` e `Center`). Para construir uma tela, você encaixa peças dentro de peças.

Outra boa imagem é a **árvore genealógica**. O widget do topo é o avô, ele tem filhos, e esses filhos podem ter outros filhos. Ao olhar uma tela de aplicativo, tente desenhar essa árvore no caderno: é um ótimo jeito de entender o que o código está fazendo.

## 3.2 A árvore de widgets

No Flutter, a interface é construída como uma hierarquia de widgets. Cada widget pode ter filhos, formando uma árvore.

![Árvore de widgets típica do Flutter](assets/flutter-basico/capitulos/../imagens/arvore-widgets.png)

***Figura 3.1.** Árvore de widgets típica do Flutter*

``` dart
MaterialApp(
  home: Scaffold(
    appBar: AppBar(title: const Text('Perfil')),
    body: const Center(
      child: Text('Olá, Ana!'),
    ),
  ),
)
```

`MaterialApp` configura a aplicação, `Scaffold` oferece a estrutura visual de uma página e `Center` posiciona seu filho.

Leia a árvore de fora para dentro. Dentro de `Scaffold` há uma barra e um corpo. Dentro do corpo há `Center`, que recebe `Text`. Se você colocar a centralização dentro da barra por engano, a alteração fica limitada àquela parte da árvore. A indentação mostra onde cada widget participa da composição.

## 3.3 StatelessWidget

Use quando a aparência depende apenas dos dados recebidos:

``` dart
class Saudacao extends StatelessWidget {
  const Saudacao({super.key, required this.nome});

  final String nome;

  @override
  Widget build(BuildContext context) {
    return Text(
      'Olá, $nome!',
      style: Theme.of(context).textTheme.headlineMedium,
    );
  }
}
```

## 3.4 Composição

No `Card` a seguir, `Padding` define o espaço interno e `ListTile` distribui ícone, título, subtítulo e ação. Cada widget resolve uma parte da interface. Essa divisão permite trocar o ícone ou alterar o espaçamento sem redesenhar o cartão.

``` dart
Card(
  child: Padding(
    padding: const EdgeInsets.all(16),
    child: ListTile(
      leading: const CircleAvatar(child: Icon(Icons.person)),
      title: const Text('Ana Lima'),
      subtitle: const Text('Estudante de Flutter'),
      trailing: IconButton(
        icon: const Icon(Icons.favorite_border),
        onPressed: () {},
      ),
    ),
  ),
)
```

Extraia widgets quando um trecho tiver significado próprio, for reutilizado ou deixar o método `build` difícil de ler.

## 3.5 Reutilizando um widget com dados diferentes

Coloque esta expressão no `body` de um `Scaffold` do primeiro projeto e copie a classe `Saudacao` para o mesmo arquivo. Você verá duas saudações, uma abaixo da outra. Ambas usam o estilo do tema, mas cada instância recebe seu próprio nome.

``` dart
const Center(
  child: Column(
    mainAxisSize: MainAxisSize.min,
    children: [
      Saudacao(nome: 'Ana'),
      SizedBox(height: 12),
      Saudacao(nome: 'Rita'),
    ],
  ),
)
```

O parâmetro `context` indica a posição da saudação na árvore. Por isso, `Theme.of(context)` consegue encontrar o tema disponível naquela parte do aplicativo. Experimente alterar o estilo em `Saudacao`. A mudança aparece nos dois lugares porque ambos usam a mesma classe.

> **const é sua amiga**
>
> Use construtores `const` sempre que os argumentos forem constantes. Isso comunica intenção e permite ao Flutter reutilizar widgets.

## 3.6 Os widgets mais usados

Você vai encontrar estes widgets o tempo todo. Reconhecê-los é como aprender as letras antes de ler.

| Widget | O que faz | Exemplo |
|----|----|----|
| `Text` | Mostra um texto. | `Text('Olá')` |
| `Icon` | Mostra um ícone. | `Icon(Icons.home)` |
| `Image` | Mostra uma imagem. | `Image.network('https://...')` |
| `Container` | Caixa com cor, borda e tamanho. | `Container(color: Colors.blue)` |
| `Padding` | Cria espaço ao redor de um filho. | `Padding(padding: EdgeInsets.all(8), child: ...)` |
| `Center` | Centraliza o filho. | `Center(child: Text('Oi'))` |
| `SizedBox` | Cria um espaço de tamanho fixo. | `SizedBox(height: 16)` |
| `Card` | Cartão com sombra suave. | `Card(child: ...)` |
| `ElevatedButton` / `FilledButton` | Botões. | `FilledButton(onPressed: () {}, child: Text('OK'))` |

## 3.7 Estilizando um texto

O parâmetro `style` recebe um `TextStyle`, que controla o tamanho, o peso e a cor das letras.

``` dart
const Text(
  'Aula de Flutter',
  style: TextStyle(
    fontSize: 28,
    fontWeight: FontWeight.bold,
    color: Colors.indigo,
  ),
)
```

O texto aparece grande, em negrito e na cor índigo. Experimente `fontStyle: FontStyle.italic` para deixá-lo inclinado e `letterSpacing: 2` para afastar as letras.

## 3.8 Uma caixa com cor e bordas arredondadas

`Container` é uma caixa muito versátil. Quando você precisa de cor **e** borda arredondada, a cor vai dentro de `decoration`.

``` dart
Container(
  padding: const EdgeInsets.all(16),
  decoration: BoxDecoration(
    color: Colors.amber[200],
    borderRadius: BorderRadius.circular(12),
  ),
  child: const Text('Prova na sexta-feira!'),
)
```

Esse trecho lembra um aviso colado no mural da escola. Mude o `circular(12)` para `circular(30)` e veja os cantos ficarem mais redondos.

## 3.9 Exemplo: o cartão do aluno

Vamos juntar vários widgets em um componente reutilizável. Ele mostra um avatar, o nome e a turma de um aluno.

``` dart
class CartaoAluno extends StatelessWidget {
  const CartaoAluno({super.key, required this.nome, required this.turma});

  final String nome;
  final String turma;

  @override
  Widget build(BuildContext context) {
    return Card(
      margin: const EdgeInsets.all(16),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Row(
          children: [
            const CircleAvatar(radius: 28, child: Icon(Icons.school)),
            const SizedBox(width: 16),
            Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  nome,
                  style: const TextStyle(
                    fontSize: 20,
                    fontWeight: FontWeight.bold,
                  ),
                ),
                Text('Turma $turma'),
              ],
            ),
          ],
        ),
      ),
    );
  }
}
```

Para usar, coloque no `body` de um `Scaffold`:

``` dart
const CartaoAluno(nome: 'Ana Lima', turma: '2º Informática')
```

Observe o raciocínio por trás do código. O `Card` é a moldura. O `Padding` dá espaço interno. O `Row` coloca o avatar ao lado do bloco de texto. O `Column` empilha o nome sobre a turma. Se você precisar de dez alunos, não escreve tudo dez vezes: cria dez instâncias de `CartaoAluno` com dados diferentes.

## 3.10 Quando extrair um widget?

Uma boa regra é a **regra do nome**. Se você consegue dar um nome claro para um pedaço da tela, como «cartão do aluno» ou «cabeçalho da página», ele provavelmente merece ser um widget próprio. Outro sinal é o método `build` ficar tão comprido que você precisa rolar a tela para entendê-lo.

## 3.11 Erros comuns neste capítulo

| O que acontece | Causa | Solução |
|----|----|----|
| `The named parameter 'child' isn't defined` | O widget usado não aceita um filho. | Veja se ele usa `children` (lista) ou `child`. |
| Falta uma vírgula ou um parêntese | Árvore de widgets muito aninhada. | Confira a indentação e use o formatador do editor. |
| Nada aparece na tela | O widget foi criado, mas não foi colocado na árvore. | Passe-o como `body` ou como filho de outro widget. |
| Aviso `prefer_const_constructors` | Falta o `const`. | Adicione `const` quando os valores forem fixos. |
| O texto fica colado na borda | Faltou espaço. | Envolva com `Padding`. |

## 3.12 Resumo do capítulo

- Quase tudo no Flutter é um widget.
- Widgets formam uma árvore: pais contêm filhos.
- `StatelessWidget` descreve uma interface que depende apenas dos dados recebidos.
- Pequenos widgets reutilizáveis deixam o código curto e organizado.
- `const` ajuda o Flutter a trabalhar menos.

## 3.13 Vocabulário

- **Widget**: descrição de uma parte da interface.
- **Árvore de widgets**: hierarquia de pais e filhos.
- **Composição**: montar algo grande juntando peças pequenas.
- **Parâmetro nomeado**: argumento que você identifica pelo nome, como `padding:`.

> **Exercício**
>
> Crie um widget `CartaoCurso` que receba título, quantidade de aulas e um ícone.

> **Mais exercícios**
>
> 1.  Desenhe no caderno a árvore de widgets do `CartaoAluno`, com cada widget em uma caixinha.
> 2.  Altere o cartão para mostrar também o número de matrícula.
> 3.  Crie um widget `AvisoMural` que receba um texto e o exiba em um `Container` amarelo com cantos arredondados.
> 4.  Coloque três `CartaoAluno` com nomes diferentes dentro de uma `Column`.
