# Projeto final: Minhas Tarefas

Vamos reunir os fundamentos em um aplicativo pequeno. Crie o projeto e adicione a dependência no terminal:

## 10.1 Do plano ao aplicativo

Chegou a hora de juntar tudo. Pense em um projeto de feira de ciências: você não começa colando as peças. Primeiro faz um plano, depois constrói em etapas e testa cada etapa antes de seguir. Com o aplicativo é igual.

Uma boa ordem de trabalho para o **Minhas Tarefas** é esta:

1.  **Planejar**: listar o que o app faz e desenhar as telas no papel.
2.  **Modelar**: criar a classe `Tarefa`.
3.  **Construir a lista em memória**: adicionar, marcar e remover.
4.  **Criar o formulário**: com validação do título.
5.  **Conectar as telas**: abrir o formulário e receber o título de volta.
6.  **Persistir**: gravar e carregar as tarefas.
7.  **Polir e testar**: estados vazios, confirmações e testes finais.

Esse método se chama **desenvolvimento incremental**. A cada etapa, o app fica um pouco melhor e **continua funcionando**. Se algo quebrar, você sabe que o problema está no último passo dado.

> **Histórias de usuário**
>
> Profissionais descrevem o que o app deve fazer em frases simples, como «Como estudante, quero marcar uma tarefa como concluída para saber o que falta». Escreva três ou quatro frases assim antes de programar. Elas viram sua lista de conferência.

``` bash
flutter create minhas_tarefas
cd minhas_tarefas
flutter pub add shared_preferences
```

## 10.2 Visão geral do aplicativo

O aplicativo Minhas Tarefas permite adicionar, marcar como concluídas e remover tarefas. Os dados são persistidos localmente.

Comece com um caso completo e pequeno. Digite `Revisar layouts`, salve, marque a tarefa e reinicie o app. Ao reabrir, o título deve continuar visível e riscado. Por último, exclua a tarefa e confirme que ela não volta em uma segunda reinicialização. Esse percurso testa o modelo, a tela e a gravação usando a mesma tarefa.

![Interface do aplicativo Minhas Tarefas](assets/flutter-basico/capitulos/../imagens/minhas-tarefas.png)

***Figura 10.1.** Interface do aplicativo Minhas Tarefas*

## 10.3 Modelo

Defina o que deve sobreviver ao fechamento do app. Cada tarefa precisa de um título e de um estado de conclusão. O método `toJson` transforma esses dois campos em valores que podem ser gravados. O construtor `fromJson` faz a operação inversa e interpreta uma tarefa sem o campo `concluida` como pendente.

``` dart
class Tarefa {
  Tarefa({required this.titulo, this.concluida = false});
  final String titulo;
  bool concluida;

  Map<String, dynamic> toJson() => {
    'titulo': titulo,
    'concluida': concluida,
  };

  factory Tarefa.fromJson(Map<String, dynamic> json) => Tarefa(
    titulo: json['titulo'] as String,
    concluida: json['concluida'] as bool? ?? false,
  );
}
```

## 10.4 Tela principal

Uma organização inicial pode usar `lib/main.dart` para o ponto de entrada e a tela da lista, `lib/tarefa.dart` para o modelo e `lib/formulario_tarefa.dart` para o formulário do Capítulo 7. Para começar a montar a tela, faça a lista e os botões funcionarem em memória. Depois conecte `salvar()` e `carregar()`. Mantenha os `import` no início dos arquivos.

Crie um `StatefulWidget` com `List<Tarefa> tarefas = []`. As operações centrais são:

``` dart
void adicionar(String titulo) {
  final tituloLimpo = titulo.trim();
  if (tituloLimpo.isEmpty) return;
  setState(() => tarefas.add(Tarefa(titulo: tituloLimpo)));
  salvar();
}

void alternar(int indice, bool? valor) {
  setState(() => tarefas[indice].concluida = valor ?? false);
  salvar();
}

void remover(int indice) {
  setState(() => tarefas.removeAt(indice));
  salvar();
}
```

Renderize cada item:

``` dart
ListTile(
  leading: Checkbox(
    value: tarefa.concluida,
    onChanged: (valor) => alternar(index, valor),
  ),
  title: Text(
    tarefa.titulo,
    style: TextStyle(
      decoration: tarefa.concluida ? TextDecoration.lineThrough : null,
    ),
  ),
  trailing: IconButton(
    tooltip: 'Excluir tarefa',
    icon: const Icon(Icons.delete_outline),
    onPressed: () => remover(index),
  ),
)
```

Essas linhas pertencem ao `itemBuilder` da lista. Nesse ponto, atribua `final tarefa = tarefas[index];` antes de retornar o `ListTile`. O `Checkbox` altera a situação do objeto, o estilo risca o título com base nessa mesma situação e o botão de exclusão remove a linha. Para acrescentar confirmação, use `pedirConfirmacao` do Capítulo 6 antes de chamar `remover`.

Dentro do `build`, escolha o conteúdo da tela a partir da lista. Este exemplo pressupõe que você moveu o `ListTile` para um método `construirLinha(int index)` no mesmo `State`. Na primeira abertura, a frase orienta o próximo passo. Depois do cadastro, a lista ocupa o corpo da página.

``` dart
final corpo = tarefas.isEmpty
    ? const Center(child: Text('Toque em + para adicionar uma tarefa.'))
    : ListView.builder(
        itemCount: tarefas.length,
        itemBuilder: (_, index) => construirLinha(index),
      );
```

Passe `corpo` para `Scaffold.body` quando a leitura inicial terminar. Enquanto ela estiver em andamento, mostre um indicador. Se houver erro, mostre a mensagem de leitura antes de liberar a edição.

## 10.5 Salvando JSON

``` dart
import 'dart:convert';
import 'package:shared_preferences/shared_preferences.dart';

Future<void> salvar() async {
  final prefs = await SharedPreferences.getInstance();
  final texto = jsonEncode(tarefas.map((t) => t.toJson()).toList());
  await prefs.setString('tarefas', texto);
}

Future<void> carregar() async {
  final prefs = await SharedPreferences.getInstance();
  final texto = prefs.getString('tarefas');
  if (texto == null) return;
  final lista = jsonDecode(texto) as List<dynamic>;
  final restauradas = lista
      .map((item) => Tarefa.fromJson(item as Map<String, dynamic>))
      .toList();
  if (!mounted) return;
  setState(() => tarefas = restauradas);
}
```

Inicie `carregar()` em `initState` e use um estado de carregamento como no Capítulo 9. Durante a leitura inicial, mantenha a edição indisponível. Os dois capítulos usam a mesma chave para mostrar abordagens diferentes, por isso experimente a lista simples e o aplicativo final em projetos separados. Aqui, `tarefas` guarda uma string JSON. Um registro possível é:

``` json
[
  {"titulo": "Revisar layouts", "concluida": true},
  {"titulo": "Praticar validação", "concluida": false}
]
```

Se a lista volta vazia após a reinicialização, comece conferindo a chave e o tipo do valor gravado. Se a lista volta, mas perde a marcação, verifique se `alternar` chama `salvar` e se `toJson` e `fromJson` usam o mesmo nome para o campo.

## 10.6 Ligando o botão de cadastro ao formulário

Importe o formulário do Capítulo 7 e passe `abrirFormulario` ao `onPressed` de um `FloatingActionButton` no `Scaffold` da lista. Na tela de formulário, o `Scaffold` oferece uma barra com a opção de voltar. Assim o leitor pode cancelar o cadastro sem precisar preencher um título.

``` dart
Future<void> abrirFormulario() async {
  final titulo = await Navigator.of(context).push<String>(
    MaterialPageRoute<String>(
      builder: (_) => Scaffold(
        appBar: AppBar(title: const Text('Nova tarefa')),
        body: const Padding(
          padding: EdgeInsets.all(16),
          child: FormularioTarefa(),
        ),
      ),
    ),
  );
  if (!mounted || titulo == null) return;
  adicionar(titulo);
}
```

Cadastre uma tarefa, abra o formulário outra vez e volte sem salvar. A lista deve continuar com apenas um item. Depois tente salvar um título inválido. Você deve permanecer no formulário com a mensagem de validação. Esses testes ajudam a localizar erros de fluxo antes de acrescentar filtros.

Se o app usa o teste de contador gerado por `flutter create`, substitua esse teste por um que descreva a tela de tarefas. Uma primeira verificação útil é abrir a tela com armazenamento vazio e procurar a mensagem de lista vazia. No exercício final, avance para a sequência que simula o cadastro de uma tarefa.

## 10.7 Checklist de conclusão

- estado vazio amigável;
- adicionar, concluir e excluir tarefas;
- validação do título;
- confirmação antes de excluir;
- dados restaurados depois de fechar o app;
- interface utilizável em tela estreita e larga;
- `flutter analyze` sem problemas.

## 10.8 Estrutura de arquivos sugerida

Organizar o projeto desde cedo evita confusão. Uma estrutura simples e suficiente para este aplicativo é:

``` text
lib/
├── main.dart                 // ponto de entrada e MaterialApp
├── tarefa.dart               // classe Tarefa (modelo)
├── tela_tarefas.dart         // tela da lista
└── formulario_tarefa.dart    // formulário com validação
```

Cada arquivo tem uma responsabilidade. Se um dia você precisar mudar a regra do título, sabe exatamente onde procurar. Para usar uma classe de outro arquivo, importe-a no topo:

``` dart
import 'tarefa.dart';
import 'formulario_tarefa.dart';
```

## 10.9 O arquivo main.dart completo

Para que você não se perca na montagem, este é um `main.dart` mínimo que apenas liga a tela de tarefas:

``` dart
import 'package:flutter/material.dart';
import 'tela_tarefas.dart';

void main() {
  runApp(const MinhasTarefasApp());
}

class MinhasTarefasApp extends StatelessWidget {
  const MinhasTarefasApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Minhas Tarefas',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorSchemeSeed: Colors.deepPurple,
        useMaterial3: true,
      ),
      home: const TelaTarefas(),
    );
  }
}
```

Note o `colorSchemeSeed`: com uma única cor, o Flutter gera uma paleta inteira e harmônica para o app. Troque `Colors.deepPurple` por `Colors.teal` e veja o aplicativo todo mudar de aparência.

## 10.10 Um contador de tarefas pendentes

Um detalhe que melhora muito a experiência é mostrar quantas tarefas ainda faltam. Como vimos no capítulo de estado, esse número **não deve ser guardado em uma variável**: ele deve ser calculado a partir da lista.

``` dart
final pendentes = tarefas.where((t) => !t.concluida).length;
final resumo = pendentes == 0
    ? 'Tudo em dia!'
    : '$pendentes pendente${pendentes == 1 ? '' : 's'}';
```

O trecho `pendentes == 1 ? '' : 's'` cuida do plural: «1 pendente» e «3 pendentes». Coloque `resumo` em um `Text` acima da lista. Ao marcar ou remover uma tarefa, o texto acompanha sozinho.

## 10.11 Implementando o filtro

O exercício final pede um filtro. Veja o raciocínio, que usa o `enum` sugerido no Apêndice B.

``` dart
enum Filtro { todas, pendentes, concluidas }

Filtro filtro = Filtro.todas;

List<Tarefa> get visiveis => switch (filtro) {
  Filtro.todas => tarefas,
  Filtro.pendentes => tarefas.where((t) => !t.concluida).toList(),
  Filtro.concluidas => tarefas.where((t) => t.concluida).toList(),
};
```

Para trocar de filtro, a interface pode usar um `SegmentedButton`:

``` dart
SegmentedButton<Filtro>(
  segments: const [
    ButtonSegment(value: Filtro.todas, label: Text('Todas')),
    ButtonSegment(value: Filtro.pendentes, label: Text('Pendentes')),
    ButtonSegment(value: Filtro.concluidas, label: Text('Concluídas')),
  ],
  selected: {filtro},
  onSelectionChanged: (escolha) => setState(() => filtro = escolha.first),
)
```

Há uma armadilha importante. Se a lista visível é uma cópia filtrada, o índice de cada linha **não corresponde** ao índice da lista original. Por isso, ao marcar ou remover, use o objeto `Tarefa` (por exemplo, `tarefas.remove(tarefa)`) em vez de depender do número da linha. Um bom teste é filtrar por «Pendentes» e remover a segunda linha: só a tarefa certa deve sumir.

## 10.12 Um teste de widget simples

Testar significa escrever um pequeno programa que usa o seu app e confere o resultado. Este exemplo abre a tela, procura o texto da lista vazia e confirma que ele existe. Salve em `test/tela_tarefas_test.dart`:

``` dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:minhas_tarefas/tela_tarefas.dart';

void main() {
  testWidgets('mostra a mensagem de lista vazia', (tester) async {
    SharedPreferences.setMockInitialValues({});

    await tester.pumpWidget(const MaterialApp(home: TelaTarefas()));
    await tester.pumpAndSettle();

    expect(find.text('Toque em + para adicionar uma tarefa.'), findsOneWidget);
  });
}
```

Rode com `flutter test`. A linha `setMockInitialValues({})` simula um armazenamento vazio, e `pumpAndSettle` espera as animações e leituras terminarem. Se o teste passar, o terminal mostra `All tests passed!`. Troque o texto esperado por uma frase errada e veja o teste falhar: é assim que você confirma que o teste realmente verifica algo.

## 10.13 Como depurar quando algo não funciona

Todo programador passa muito tempo procurando erros. A boa notícia é que existe um método.

1.  **Leia a mensagem de erro inteira.** A primeira linha costuma dizer o que houve, e o arquivo e a linha aparecem logo abaixo.
2.  **Reproduza o problema.** Descubra exatamente quais toques causam o erro.
3.  **Isole.** Comente partes do código até achar o trecho culpado.
4.  **Imprima valores.** Use `print` ou `debugPrint` para ver o que as variáveis guardam.
5.  **Mude uma coisa por vez.** Se alterar cinco coisas juntas, você não saberá qual resolveu.
6.  **Explique o problema em voz alta.** Falar com um colega, ou até com um objeto, ajuda a enxergar o erro.

## 10.14 Ideias para evoluir o aplicativo

Quando a versão básica estiver pronta, escolha um ou dois desafios:

- adicionar uma **data limite** a cada tarefa e destacar as atrasadas;
- criar **categorias**, como «Escola», «Casa» e «Trabalho», com cores diferentes;
- permitir **editar** o título de uma tarefa já criada;
- oferecer um botão **«Limpar concluídas»**;
- mostrar um **gráfico simples** com a proporção de tarefas concluídas;
- criar um **tema escuro** que lembre a escolha (use o Capítulo 9).

## 10.15 Resumo do capítulo

- Um projeto cresce em etapas, e cada etapa deve funcionar antes da próxima.
- O modelo (`Tarefa`) define o que é guardado; a tela mostra e altera esses dados.
- O estado vive na tela, e a persistência guarda uma cópia entre execuções.
- Valores como o número de pendentes e a lista filtrada são calculados, não armazenados.
- Testes e `flutter analyze` ajudam a manter o app confiável.

## 10.16 Vocabulário

- **Modelo**: classe que representa um dado do aplicativo.
- **Incremental**: construído em pequenas etapas.
- **Depurar**: procurar e corrigir erros.
- **Teste de widget**: teste automático que simula o uso da interface.
- **Enum**: tipo com um conjunto fixo de opções.

> **Exercício final**
>
> Implemente filtros “Todas”, “Pendentes” e “Concluídas”. Depois, escreva um teste para verificar se uma nova tarefa aparece na lista.

> **Mais desafios**
>
> 1.  Implemente a edição do título tocando em uma tarefa.
> 2.  Acrescente a data de criação a cada tarefa e mostre-a como subtítulo.
> 3.  Escreva um segundo teste que digite um título válido, toque em salvar e verifique se ele aparece na lista.
> 4.  Apresente o seu app para a turma e peça que um colega tente quebrá-lo. Anote o que ele encontrar.
