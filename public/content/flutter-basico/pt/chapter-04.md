# Layouts e responsividade

O layout segue uma regra curta: **restrições descem, tamanhos sobem e posições são definidas pelos pais**.

## 4.1 Organizar a tela é como arrumar uma estante

Pense em uma estante de livros. Você pode empilhar os livros de baixo para cima, colocá-los lado a lado em uma prateleira ou até deixar um livro sobre outro, escondendo parte da capa. Cada arrumação serve a um propósito, e o Flutter oferece um widget para cada uma:

- **`Column`** empilha os filhos na vertical, como livros em pilha.
- **`Row`** alinha os filhos na horizontal, como livros lado a lado.
- **`Stack`** sobrepõe os filhos, como um adesivo colado sobre uma capa.

Quase toda tela de aplicativo que você já usou é uma combinação desses três. Um aplicativo de mensagens, por exemplo, usa `Column` para a lista de conversas, `Row` para colocar a foto ao lado do nome e `Stack` para o pequeno círculo de «mensagem nova» sobre a foto.

> **Dica de estudo**
>
> Antes de escrever o código de uma tela, desenhe-a no papel e risque retângulos em volta dos grupos. Cada retângulo vira um `Row` ou um `Column`. Esse hábito poupa muitos erros.

## 4.2 Organizando widgets

No Flutter, os layouts são criados combinando widgets de layout como Row, Column e Stack.

![Exemplos de layouts no Flutter](assets/flutter-basico/capitulos/../imagens/layouts-flutter.png)

***Figura 4.1.** Exemplos de layouts no Flutter*

## 4.3 Linha e coluna

Imagine um formulário com um título, um campo e dois botões. Use `Column` para colocar esses blocos um abaixo do outro e `Row` para alinhar os botões lado a lado. O eixo principal acompanha a ordem dos filhos: vertical em `Column` e horizontal em `Row`. O eixo transversal é perpendicular. Por isso `CrossAxisAlignment.stretch`, na coluna abaixo, faz seus filhos ocuparem a largura disponível.

``` dart
Column(
  crossAxisAlignment: CrossAxisAlignment.stretch,
  children: [
    const Text('Resumo', style: TextStyle(fontSize: 24)),
    const SizedBox(height: 12),
    Row(
      children: [
        Expanded(child: FilledButton(onPressed: () {}, child: const Text('Salvar'))),
        const SizedBox(width: 8),
        OutlinedButton(onPressed: () {}, child: const Text('Cancelar')),
      ],
    ),
  ],
)
```

`Expanded` ocupa o espaço restante. `Padding`, `SizedBox` e `Spacer` controlam respiros sem valores mágicos espalhados.

## 4.4 Listas longas

``` dart
ListView.builder(
  itemCount: 100,
  itemBuilder: (context, index) {
    return ListTile(
      leading: CircleAvatar(child: Text('${index + 1}')),
      title: Text('Item ${index + 1}'),
    );
  },
)
```

O construtor cria somente os itens próximos da área visível.

## 4.5 Adaptando-se à largura

``` dart
LayoutBuilder(
  builder: (context, constraints) {
    final colunas = constraints.maxWidth >= 700 ? 3 : 1;
    return GridView.count(
      crossAxisCount: colunas,
      crossAxisSpacing: 12,
      mainAxisSpacing: 12,
      children: const [Card(child: Center(child: Text('A')))],
    );
  },
)
```

Pense em espaço disponível, não em modelos específicos de aparelho. Para evitar conteúdo sob recortes e barras do sistema, envolva a área principal em `SafeArea`.

## 4.6 Quando o título é maior que a linha

Um título curto pode funcionar mesmo que o layout ainda esteja frágil. Experimente um título longo ao lado de um ícone e diminua a janela. O ícone precisa manter seu espaço, enquanto o texto deve se adaptar à largura restante.

``` dart
const Row(
  children: [
    Icon(Icons.check_circle_outline),
    SizedBox(width: 8),
    Expanded(
      child: Text(
        'Escrever os primeiros testes do aplicativo de tarefas',
        maxLines: 2,
        overflow: TextOverflow.ellipsis,
      ),
    ),
  ],
)
```

Coloque o trecho no `body` de um `Scaffold` e redimensione a janela. Com espaço suficiente, o título cabe em uma linha. Com menos espaço, ele quebra em duas linhas e fica reticente se ainda assim for longo demais. Para observar a diferença, remova temporariamente o `Expanded` e reduza a largura de novo.

Uma lista rolável também precisa de limites. Se você colocar um `ListView` abaixo de um cabeçalho em uma `Column` que ocupa a tela, envolva a lista em `Expanded`. A coluna mede o cabeçalho primeiro e reserva o restante da altura para a área rolável.

## 4.7 Alinhando os filhos

Tanto `Row` quanto `Column` têm dois parâmetros de alinhamento que causam confusão no começo. A dica é lembrar dos **eixos**.

- `mainAxisAlignment` controla o alinhamento **ao longo** da direção do widget (vertical na coluna, horizontal na linha).
- `crossAxisAlignment` controla o alinhamento **na direção perpendicular**.

| Valor de `mainAxisAlignment` | Efeito |
|----|----|
| `start` | Junta os filhos no começo. |
| `center` | Junta os filhos no meio. |
| `end` | Junta os filhos no fim. |
| `spaceBetween` | Espaço igual entre os filhos, sem espaço nas pontas. |
| `spaceAround` | Espaço ao redor de cada filho. |
| `spaceEvenly` | Espaço totalmente igual, inclusive nas pontas. |

Para uma barra de ícones distribuídos, `spaceEvenly` costuma ficar bonito:

``` dart
const Row(
  mainAxisAlignment: MainAxisAlignment.spaceEvenly,
  children: [
    Icon(Icons.home, size: 32),
    Icon(Icons.search, size: 32),
    Icon(Icons.person, size: 32),
  ],
)
```

## 4.8 Sobrepondo widgets com Stack

Use `Stack` quando um widget precisa ficar **em cima** de outro. No exemplo, um selo verde de «verificado» aparece no canto do avatar:

``` dart
Stack(
  alignment: Alignment.bottomRight,
  children: [
    const CircleAvatar(radius: 40, child: Icon(Icons.person, size: 40)),
    Container(
      padding: const EdgeInsets.all(4),
      decoration: const BoxDecoration(
        color: Colors.green,
        shape: BoxShape.circle,
      ),
      child: const Icon(Icons.check, size: 16, color: Colors.white),
    ),
  ],
)
```

Os filhos são desenhados na ordem da lista: o primeiro fica embaixo e o último fica por cima. Por isso o selo, que é o segundo filho, aparece sobre o avatar. O `alignment` empurra os filhos para o canto inferior direito.

## 4.9 Etiquetas que quebram de linha com Wrap

Uma `Row` com muitos itens estoura a largura da tela. Para etiquetas, como as matérias de um aluno, use `Wrap`: quando falta espaço, os itens descem para a linha seguinte.

``` dart
const Wrap(
  spacing: 8,
  runSpacing: 8,
  children: [
    Chip(label: Text('Dart')),
    Chip(label: Text('Flutter')),
    Chip(label: Text('Banco de dados')),
    Chip(label: Text('Redes')),
    Chip(label: Text('Lógica de programação')),
  ],
)
```

`spacing` é a distância horizontal entre os itens e `runSpacing` é a distância vertical entre as linhas. Diminua a janela do navegador para ver as etiquetas se reorganizando.

## 4.10 Exemplo: tela de perfil completa

Juntando o que vimos, esta tela mostra um avatar, o nome, as matérias e um botão:

``` dart
class TelaPerfil extends StatelessWidget {
  const TelaPerfil({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Meu perfil')),
      body: const SafeArea(
        child: Padding(
          padding: EdgeInsets.all(24),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Center(
                child: CircleAvatar(
                  radius: 48,
                  child: Icon(Icons.person, size: 48),
                ),
              ),
              SizedBox(height: 16),
              Center(
                child: Text(
                  'Ana Lima',
                  style: TextStyle(fontSize: 24, fontWeight: FontWeight.bold),
                ),
              ),
              SizedBox(height: 24),
              Text('Matérias favoritas'),
              SizedBox(height: 8),
              Wrap(
                spacing: 8,
                children: [
                  Chip(label: Text('Dart')),
                  Chip(label: Text('Flutter')),
                ],
              ),
            ],
          ),
        ),
      ),
    );
  }
}
```

Leia essa tela de cima para baixo e identifique cada pedaço: barra superior, avatar centralizado, nome, subtítulo e etiquetas. Os `SizedBox` funcionam como respiros entre os blocos. Se você quiser mais espaço, aumente o `height`.

## 4.11 O famoso «listra amarela e preta»

Uma hora ou outra você verá uma faixa amarela e preta com o aviso `RenderFlex overflowed by 42 pixels`. Isso quer dizer que os filhos de uma `Row` ou `Column` ocuparam mais espaço do que existia. Não é um erro grave: é o Flutter avisando que a tela ficou apertada.

Existem três saídas comuns:

1.  Envolver o widget comprido em `Expanded` (ou `Flexible`), para que ele se adapte ao espaço restante.
2.  Usar `Wrap` no lugar de `Row` quando houver muitos itens.
3.  Colocar o conteúdo em um `SingleChildScrollView`, para que a tela possa rolar.

## 4.12 Erros comuns neste capítulo

| Mensagem | O que significa | Como resolver |
|----|----|----|
| `RenderFlex overflowed` | Os filhos não cabem. | Use `Expanded`, `Wrap` ou rolagem. |
| `Vertical viewport was given unbounded height` | Um `ListView` dentro de uma `Column` sem limite de altura. | Envolva a lista em `Expanded`. |
| `Expanded` fora de `Row`/`Column` | `Expanded` só funciona dentro desses widgets. | Mova-o para o lugar certo. |
| O conteúdo some atrás da barra do sistema | Falta `SafeArea`. | Envolva o corpo com `SafeArea`. |

## 4.13 Resumo do capítulo

- `Column` empilha, `Row` alinha lado a lado e `Stack` sobrepõe.
- O eixo principal e o transversal controlam o alinhamento.
- `Expanded` reparte o espaço restante.
- `ListView.builder` é indicado para listas longas.
- `LayoutBuilder` permite mudar o layout conforme a largura.
- Overflow indica falta de espaço, e existe sempre uma saída.

## 4.14 Vocabulário

- **Layout**: a forma como os elementos são distribuídos na tela.
- **Eixo principal**: direção em que o widget organiza os filhos.
- **Restrição**: limite de tamanho que o pai impõe ao filho.
- **Responsivo**: que se adapta a diferentes tamanhos de tela.

> **Exercício**
>
> Monte uma grade que tenha duas colunas acima de 600 pixels e uma abaixo disso.

> **Mais exercícios**
>
> 1.  Monte uma barra de navegação falsa com três ícones e legendas usando `Row` e `Column`.
> 2.  Reproduza no Flutter a tela inicial de um aplicativo que você usa todo dia, mesmo que de forma simplificada.
> 3.  Provoque propositalmente um overflow com um texto longo em uma `Row`. Depois corrija com `Expanded`.
> 4.  Crie uma galeria de seis quadrados coloridos que use `GridView.count` com 3 colunas.
