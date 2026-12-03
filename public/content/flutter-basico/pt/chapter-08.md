# Dados da internet

Quando o aplicativo busca dados na internet, a tela precisa funcionar antes, durante e depois da resposta. Pense em uma lista de notícias. Enquanto a conexão está lenta, faz sentido mostrar que a busca está em andamento. Se a resposta chega sem itens, a mensagem deve indicar que a busca terminou. Assim o usuário consegue distinguir espera de uma lista vazia.

## 8.1 O restaurante e o pedido

Quando você vai a um restaurante, não entra na cozinha para pegar a comida. Você faz um **pedido** ao garçom, espera e recebe o **prato** pronto. Pode acontecer de a cozinha estar cheia (demora), de o prato acabar (erro) ou de o cardápio estar vazio (nenhum resultado).

Um aplicativo que busca dados na internet funciona do mesmo jeito:

| No restaurante | No aplicativo                 |
|----------------|-------------------------------|
| Cliente        | Seu app                       |
| Garçom         | Biblioteca HTTP               |
| Cozinha        | Servidor                      |
| Pedido         | Requisição                    |
| Prato          | Resposta (geralmente em JSON) |

Entender essa troca é o que permite criar apps de clima, notícias, filmes, cotação de moedas e muito mais. Todos eles pedem dados a um servidor e mostram o resultado na tela.

Adicione o pacote HTTP:

``` bash
flutter pub add http
```

Modele primeiro o dado externo:

``` dart
class Post {
  const Post({required this.id, required this.titulo});

  final int id;
  final String titulo;

  factory Post.fromJson(Map<String, dynamic> json) {
    return Post(id: json['id'] as int, titulo: json['title'] as String);
  }
}
```

O JSON usa a chave `title`, mas o aplicativo trabalha com `titulo`. `Post.fromJson` faz essa tradução em um só lugar. Por exemplo, `Post.fromJson({'id': 7, 'title': 'Primeiro post'})` cria um objeto cujo título é `Primeiro post`. Se a resposta mudar de formato, você pode investigar a conversão antes de procurar o problema na interface.

Depois, isole o acesso à rede. A função monta o endereço, aguarda o servidor e verifica o código HTTP antes de interpretar o corpo. O limite de dez segundos neste exemplo evita deixar o leitor esperando indefinidamente pela resposta do aplicativo.

``` dart
import 'dart:convert';
import 'package:http/http.dart' as http;

Future<List<Post>> buscarPosts() async {
  final uri = Uri.parse('https://jsonplaceholder.typicode.com/posts');
  final resposta = await http.get(uri).timeout(const Duration(seconds: 10));

  if (resposta.statusCode != 200) {
    throw Exception('Falha ao carregar: ${resposta.statusCode}');
  }

  final dados = jsonDecode(resposta.body) as List<dynamic>;
  return dados
      .map((item) => Post.fromJson(item as Map<String, dynamic>))
      .toList();
}
```

## 8.2 Exibindo todos os estados

Guarde a busca como um campo no `State` da tela e inicialize o campo em `initState`. Se a mesma tela for reconstruída por outro motivo, `FutureBuilder` continua acompanhando a solicitação que já existe. O botão de tentar novamente substitui esse `Future` explicitamente. [Referência do Flutter sobre FutureBuilder](https://api.flutter.dev/flutter/widgets/FutureBuilder-class.html).

``` dart
late Future<List<Post>> _posts;

@override
void initState() {
  super.initState();
  _posts = buscarPosts();
}

void tentarNovamente() {
  setState(() => _posts = buscarPosts());
}
```

Use o trecho a seguir no corpo do `Scaffold` dessa tela.

``` dart
FutureBuilder<List<Post>>(
  future: _posts,
  builder: (context, snapshot) {
    if (snapshot.connectionState == ConnectionState.waiting) {
      return const Center(child: CircularProgressIndicator());
    }
    if (snapshot.hasError) {
      return Center(
        child: FilledButton(
          onPressed: tentarNovamente,
          child: const Text('Falha na busca. Tentar novamente'),
        ),
      );
    }
    final posts = snapshot.data ?? [];
    if (posts.isEmpty) return const Center(child: Text('Nenhum item'));
    return ListView.builder(
      itemCount: posts.length,
      itemBuilder: (_, i) => ListTile(title: Text(posts[i].titulo)),
    );
  },
)
```

Para verificar o estado vazio, substitua temporariamente a chamada em `initState` por `Future.value(<Post>[])`. Para verificar falha e recuperação, desligue a conexão antes de abrir a página, aguarde a falha e religue a conexão antes de tocar em `Tentar novamente`. A lista deve aparecer quando a nova solicitação for concluída.

## 8.3 O que é JSON

JSON é um formato de texto para trocar dados entre sistemas. Ele é fácil de ler, mesmo para pessoas. Veja como ficaria um aluno em JSON:

``` json
{
  "nome": "Ana",
  "idade": 16,
  "turma": "2º Info",
  "notas": [8.5, 7.0, 9.0]
}
```

As chaves `{ }` delimitam um objeto, os colchetes `[ ]` delimitam uma lista, e cada dado tem um nome (a chave) e um valor. Em Dart, esse JSON vira um `Map<String, dynamic>`, onde as chaves são textos e os valores podem ter tipos variados.

## 8.4 Experimentando o JSON sem internet

Antes de chamar um servidor real, treine com um texto fixo. Assim você separa o aprendizado do JSON do aprendizado da rede. Salve em `json_teste.dart`:

``` dart
import 'dart:convert';

void main() {
  const texto = '{"nome": "Ana", "idade": 16, "notas": [8.5, 7.0, 9.0]}';

  final dados = jsonDecode(texto) as Map<String, dynamic>;
  final notas = (dados['notas'] as List<dynamic>).cast<num>();

  print('Nome: ${dados['nome']}');
  print('Idade: ${dados['idade']}');
  print('Maior nota: ${notas.reduce((a, b) => a > b ? a : b)}');
}
```

A saída será `Nome: Ana`, `Idade: 16` e `Maior nota: 9.0`. A função `jsonDecode` transforma o texto em estruturas do Dart. O `as Map<String, dynamic>` avisa o Dart qual é o formato esperado. Troque `"idade": 16` por `"idade": "dezesseis"` e observe que o programa continua imprimindo, já que `dynamic` aceita qualquer tipo. Em um modelo como `Post`, uma conversão `as int` falharia, e o erro apareceria perto do problema.

## 8.5 Códigos de status HTTP

Toda resposta traz um número que resume o resultado. Você não precisa decorar todos, mas conhecer os mais comuns ajuda bastante a diagnosticar problemas.

| Código        | Significado         | Analogia                                |
|---------------|---------------------|-----------------------------------------|
| `200`         | Tudo certo.         | O prato chegou.                         |
| `201`         | Criado com sucesso. | O pedido foi anotado.                   |
| `400`         | Pedido malformado.  | O garçom não entendeu o que você pediu. |
| `401` / `403` | Sem permissão.      | Área só para funcionários.              |
| `404`         | Não encontrado.     | O prato não existe no cardápio.         |
| `500`         | Erro no servidor.   | A cozinha pegou fogo.                   |

No capítulo, a função `buscarPosts` só aceita `200`. Qualquer outro código dispara uma exceção, e a tela mostra o botão de tentar novamente.

## 8.6 Exemplo: mostrando um item com imagem

Muitas APIs devolvem endereços de imagens. O widget `Image.network` baixa e exibe a figura. Como a imagem pode demorar ou falhar, é uma boa prática tratar os dois casos:

``` dart
Image.network(
  'https://picsum.photos/200',
  width: 200,
  height: 200,
  loadingBuilder: (context, child, progresso) {
    if (progresso == null) return child;
    return const SizedBox(
      width: 200,
      height: 200,
      child: Center(child: CircularProgressIndicator()),
    );
  },
  errorBuilder: (context, erro, pilha) =>
      const Icon(Icons.broken_image, size: 64),
)
```

Enquanto a imagem carrega, aparece o indicador circular. Se a rede falhar, aparece o ícone de imagem quebrada. É o mesmo raciocínio de «esperando, erro e sucesso» que a lista de posts usa, só que dentro de um único widget.

## 8.7 Os três estados de toda tela que busca dados

Sempre que uma tela depende da internet, pense em **quatro** situações possíveis:

1.  **Carregando**: o pedido foi feito e a resposta ainda não chegou.
2.  **Erro**: algo deu errado (sem rede, servidor fora do ar).
3.  **Vazio**: a resposta chegou, mas não há itens.
4.  **Sucesso**: a resposta chegou com dados para mostrar.

Um aplicativo que só trata o quarto caso parece quebrado nas outras três. Uma tela bem feita avisa a pessoa em cada situação, com uma mensagem clara.

## 8.8 Erros comuns neste capítulo

| Sintoma | Causa | Solução |
|----|----|----|
| `type 'Null' is not a subtype of type 'String'` | A chave do JSON não existe ou tem outro nome. | Confira a resposta real e o nome das chaves. |
| `type 'int' is not a subtype of type 'String'` | O tipo do campo é diferente do esperado. | Ajuste o tipo no modelo. |
| Falha no Android em versão de lançamento | Faltou a permissão de internet. | Adicione `INTERNET` no `AndroidManifest.xml`. |
| Erro de CORS no Chrome | O servidor não permite acesso pelo navegador. | Use uma API que aceite CORS ou teste em outro destino. |
| A busca se repete a cada reconstrução | A chamada está dentro do `build`. | Guarde o `Future` em uma variável criada no `initState`. |
| Esqueceu `Uri.parse` | `http.get` exige um `Uri`. | Use `Uri.parse('https://...')`. |

## 8.9 Resumo do capítulo

- Um app pede dados a um servidor, que responde geralmente em JSON.
- `jsonDecode` converte o texto em `Map` e `List`.
- Um modelo com `fromJson` isola a conversão em um só lugar.
- Sempre verifique o código de status antes de usar o corpo.
- Toda tela com dados externos precisa tratar carregando, erro, vazio e sucesso.

## 8.10 Vocabulário

- **API**: conjunto de endereços pelos quais um servidor oferece dados.
- **Requisição**: pedido feito ao servidor.
- **JSON**: formato de texto para trocar dados.
- **Status code**: número que resume o resultado do pedido.
- **`Future`**: resultado que chegará mais tarde.

> **Exercício**
>
> Mostre somente os dez primeiros posts e apresente o identificador no subtítulo.

> **Mais exercícios**
>
> 1.  Altere o modelo `Post` para guardar também o campo `body` e mostre-o como subtítulo.
> 2.  Escreva em um arquivo Dart um JSON com três alunos e some as idades deles.
> 3.  Procure uma API gratuita de sua preferência (por exemplo, piadas ou citações) e mostre o primeiro resultado na tela.
> 4.  Adicione um `RefreshIndicator` à lista para que o gesto de puxar para baixo busque os dados de novo.
