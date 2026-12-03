# Respostas sugeridas

Os desafios aceitam muitas soluções. Compare a ideia, não apenas a sintaxe.

## Capítulo 1

Para mudar o fundo da tela, adicione `backgroundColor: Colors.amber[100]` ao `Scaffold`. Para um título personalizado, altere o `Text` dentro do `AppBar`.

## Capítulo 2

``` dart
class Produto {
  const Produto(this.nome, this.preco);
  final String nome;
  final double preco;
}

double somar(List<Produto> produtos) =>
    produtos.fold(0, (total, produto) => total + produto.preco);
```

Para a função de soma, o resultado de `somar([Produto('Caderno', 12.5), Produto('Caneta', 3)])` é `15.5`.

## Capítulo 3

``` dart
class CartaoCurso extends StatelessWidget {
  const CartaoCurso({
    super.key,
    required this.titulo,
    required this.aulas,
    required this.icone,
  });
  final String titulo;
  final int aulas;
  final IconData icone;

  @override
  Widget build(BuildContext context) => Card(
    child: ListTile(
      leading: Icon(icone),
      title: Text(titulo),
      subtitle: Text('$aulas aulas'),
    ),
  );
}
```

## Capítulo 4

Uma grade com duas colunas em telas largas e uma em telas estreitas pode usar `LayoutBuilder` e `constraints.maxWidth >= 600 ? 2 : 1`. Para corrigir um overflow em uma linha, envolva o texto longo em `Expanded`.

## Capítulo 5

``` dart
void diminuir() {
  if (valor > 0) setState(() => valor--);
}
```

## Capítulo 6

Para devolver um valor, chame `Navigator.pop(context, true)` na tela de detalhes. Na tela de origem, use `final favoritou = await Navigator.push<bool>(...)` e confira `favoritou == true`.

## Capítulo 7

Para limitar a idade, converta com `int.tryParse` e rejeite `null`, valores menores que 14 e maiores que 99:

``` dart
String? validarIdade(String? valor) {
  final idade = int.tryParse(valor?.trim() ?? '');
  if (idade == null) return 'Digite apenas números';
  if (idade < 14 || idade > 99) return 'A idade deve estar entre 14 e 99';
  return null;
}
```

Para confirmar a senha, compare com o controlador do outro campo: `valor == _senha.text ? null : 'As senhas não coincidem'`.

## Capítulo 8

Use `final posts = (snapshot.data ?? []).take(10).toList();` e `subtitle: Text('ID: ${posts[i].id}')`.

## Capítulo 9

Para o tema escuro, grave com `prefs.setBool('temaEscuro', valor)` dentro do `onChanged` do `Switch` e leia com `getBool('temaEscuro') ?? false` no `initState`. Para apagar apenas o contador, use `prefs.remove('contador')`.

## Projeto final

Um filtro pode ser representado por `enum Filtro { todas, pendentes, concluidas }`. Produza a lista visível com `where`, sem alterar a lista original.
