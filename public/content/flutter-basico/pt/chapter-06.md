# Navegação entre telas

O `Navigator` administra uma pilha de páginas. `push` coloca uma página no topo; `pop` retorna.

## 6.1 Uma pilha de livros sobre a mesa

Imagine que você está lendo um livro de matemática e alguém lhe entrega um livro de física. Você coloca o de física **por cima** do outro. Quando termina, tira o de física do topo e **reencontra o de matemática** exatamente onde o deixou. Isso é uma **pilha**.

O `Navigator` do Flutter funciona assim. Cada tela é um livro:

- **`push`** coloca uma nova tela no topo da pilha.
- **`pop`** retira a tela do topo e volta à anterior.

O botão «Voltar» do celular e a setinha na barra superior fazem justamente um `pop`. Ao abrir um perfil dentro de uma rede social, você empilha uma tela. Ao tocar em voltar, ela sai e a lista de antes reaparece, ainda com a rolagem na mesma posição.

Pense no caminho da lista de tarefas até os detalhes de um item. Ao abrir os detalhes, a lista permanece na pilha. Ao voltar, você reencontra a mesma tela. No sentido de ida, o construtor da nova tela pode receber o item selecionado. Na volta, a rota pode entregar um resultado à tela que a abriu.

## 6.2 Abrindo uma página e recebendo um resultado

``` dart
await Navigator.of(context).push(
  MaterialPageRoute(
    builder: (context) => const TelaDetalhes(),
  ),
);
```

``` dart
class TelaDetalhes extends StatelessWidget {
  const TelaDetalhes({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Detalhes')),
      body: Center(
        child: FilledButton(
          onPressed: () => Navigator.pop(context, 'confirmado'),
          child: const Text('Confirmar'),
        ),
      ),
    );
  }
}
```

O valor passado ao `pop` é recebido pelo `await`:

``` dart
final resultado = await Navigator.push<String>(
  context,
  MaterialPageRoute(builder: (_) => const TelaDetalhes()),
);

if (resultado == 'confirmado' && context.mounted) {
  ScaffoldMessenger.of(context).showSnackBar(
    const SnackBar(content: Text('Ação confirmada')),
  );
}
```

Após um `await`, verifique `context.mounted` antes de usar o contexto. Em apps web ou com links profundos, um roteador declarativo como `go_router` costuma ser mais adequado.

## 6.3 Exemplo com uma caixa de confirmação

Uma caixa de diálogo também pode devolver um valor. No exemplo, a ação principal retorna `true`, o botão `Cancelar` retorna `false` e fechar a caixa sem tocar nos botões pode retornar `null`. A função converte essas três possibilidades em uma decisão que a tela pode usar.

``` dart
Future<bool> pedirConfirmacao(BuildContext context) async {
  final resposta = await showDialog<bool>(
    context: context,
    builder: (dialogContext) => AlertDialog(
      title: const Text('Excluir tarefa?'),
      content: const Text('A tarefa será removida da lista.'),
      actions: [
        TextButton(
          onPressed: () => Navigator.pop(dialogContext, false),
          child: const Text('Cancelar'),
        ),
        FilledButton(
          onPressed: () => Navigator.pop(dialogContext, true),
          child: const Text('Excluir'),
        ),
      ],
    ),
  );
  return resposta == true;
}
```

Em um botão, aguarde `pedirConfirmacao(context)`. Se o resultado for verdadeiro e `context.mounted` continuar verdadeiro, prossiga com a remoção. Teste os dois botões e o gesto de voltar. Com esse fluxo, apenas a confirmação explícita realiza a exclusão. [Documentação do Flutter sobre retorno de dados](https://docs.flutter.dev/cookbook/navigation/returning-data).

## 6.4 Exemplo: lista de disciplinas com detalhes

Um cenário comum em apps escolares: uma lista de matérias e, ao tocar em uma delas, uma página com mais informações. A ideia é **enviar o dado pelo construtor** da nova tela.

Primeiro, um modelo simples para guardar os dados de cada disciplina:

``` dart
class Disciplina {
  const Disciplina(this.nome, this.professor, this.cargaHoraria);

  final String nome;
  final String professor;
  final int cargaHoraria;
}
```

A tela de detalhes recebe uma `Disciplina` e a exibe:

``` dart
class TelaDisciplina extends StatelessWidget {
  const TelaDisciplina({super.key, required this.disciplina});

  final Disciplina disciplina;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(disciplina.nome)),
      body: Padding(
        padding: const EdgeInsets.all(24),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('Professor: ${disciplina.professor}'),
            const SizedBox(height: 8),
            Text('Carga horária: ${disciplina.cargaHoraria} horas'),
          ],
        ),
      ),
    );
  }
}
```

Por fim, a tela de lista abre os detalhes ao toque:

``` dart
class TelaLista extends StatelessWidget {
  const TelaLista({super.key});

  static const disciplinas = [
    Disciplina('Programação', 'Prof. Marta', 80),
    Disciplina('Banco de Dados', 'Prof. Caio', 60),
    Disciplina('Redes', 'Prof. Lúcia', 40),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Disciplinas')),
      body: ListView.builder(
        itemCount: disciplinas.length,
        itemBuilder: (context, index) {
          final disciplina = disciplinas[index];
          return ListTile(
            title: Text(disciplina.nome),
            subtitle: Text(disciplina.professor),
            trailing: const Icon(Icons.chevron_right),
            onTap: () {
              Navigator.of(context).push(
                MaterialPageRoute(
                  builder: (_) => TelaDisciplina(disciplina: disciplina),
                ),
              );
            },
          );
        },
      ),
    );
  }
}
```

Siga o caminho do dado. A lista escolhe `disciplinas[index]`, entrega esse objeto a `TelaDisciplina` e a nova tela mostra o nome no título e os demais campos no corpo. Ao tocar na seta de voltar da barra superior, o Flutter faz o `pop` sozinho e você retorna à lista. Para testar, use `TelaLista` como `home` do `MaterialApp`.

## 6.5 Exemplo: a tela devolve uma resposta

Nem sempre a navegação só vai. Às vezes, a nova tela precisa **trazer algo de volta**. Imagine uma tela em que o aluno escolhe seu turno e a tela anterior mostra a escolha.

``` dart
class TelaTurno extends StatelessWidget {
  const TelaTurno({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Escolha o turno')),
      body: Column(
        children: [
          for (final turno in ['Manhã', 'Tarde', 'Noite'])
            ListTile(
              title: Text(turno),
              onTap: () => Navigator.pop(context, turno),
            ),
        ],
      ),
    );
  }
}
```

Na tela de origem, o resultado chega pelo `await`:

``` dart
Future<void> escolherTurno() async {
  final turno = await Navigator.of(context).push<String>(
    MaterialPageRoute(builder: (_) => const TelaTurno()),
  );
  if (!mounted || turno == null) return;
  setState(() => turnoEscolhido = turno);
}
```

Pense em um garçom que leva o pedido até a cozinha e volta com o prato. O `await` é o momento de esperar o garçom voltar. O resultado pode ser `null` quando o aluno volta sem escolher nada, por isso a verificação `turno == null` é necessária.

## 6.6 Rotas nomeadas, em poucas palavras

Em apps pequenos, `push` com `MaterialPageRoute` é suficiente. Quando o número de telas cresce, é possível dar um nome a cada uma, como `'/detalhes'`, e navegar por esse nome. Isso evita repetir o código de criação das rotas. Para um primeiro aplicativo, concentre-se em dominar o `push` e o `pop`: eles resolvem a maioria dos casos.

## 6.7 Erros comuns neste capítulo

| Sintoma | Causa | Como resolver |
|----|----|----|
| `Navigator operation requested with a context that does not include a Navigator` | O `context` usado fica acima do `MaterialApp`. | Use o `context` de um widget que esteja dentro do `MaterialApp`. |
| A tela abre, mas não há botão de voltar | A nova tela não tem `AppBar` ou foi aberta com `pushReplacement`. | Use `Scaffold` com `AppBar` e `push`. |
| Aviso `use_build_context_synchronously` | O `context` foi usado depois de um `await`. | Verifique `if (!context.mounted) return;` antes. |
| O dado chega `null` na tela anterior | O usuário voltou sem escolher nada. | Trate o `null` com um `if`. |
| A tela duplica na pilha | O `push` foi chamado mais de uma vez. | Garanta que o botão chama `push` só uma vez por toque. |

## 6.8 Resumo do capítulo

- O `Navigator` guarda as telas em uma pilha.
- `push` abre uma tela e `pop` volta.
- Dados vão para a próxima tela pelo construtor.
- Dados voltam pelo segundo argumento do `pop`, recebidos com `await`.
- Depois de um `await`, confira `mounted` antes de usar o contexto.

## 6.9 Vocabulário

- **Rota**: uma tela dentro da navegação.
- **Pilha**: estrutura em que o último a entrar é o primeiro a sair.
- **Navigator**: widget que administra as rotas.
- **Diálogo**: janela pequena que aparece sobre a tela.

> **Exercício**
>
> Crie uma tela de lista e uma tela de detalhes. Envie o título selecionado pelo construtor.

> **Mais exercícios**
>
> 1.  Crie uma tela de «Início» com três botões que abrem três páginas diferentes.
> 2.  Na tela de disciplinas, acrescente um botão «Favoritar» que devolva `true` ao voltar e marque a disciplina com uma estrela.
> 3.  Faça uma tela de «Sobre o app» e abra-a por um ícone na `AppBar` da tela principal.
> 4.  Desenhe no caderno a pilha de telas depois de abrir, em sequência, A, B e C. Depois, mostre como ela fica após dois `pop`.
