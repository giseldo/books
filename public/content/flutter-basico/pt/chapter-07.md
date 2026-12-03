# Formulários e validação

Um formulário reúne campos e suas regras. A chave permite solicitar validação.

## 7.1 A ficha de matrícula

Quando você se matriculou na escola, preencheu uma ficha. Alguém conferiu: o nome está preenchido? O e-mail tem arroba? A data faz sentido? Se algo estivesse errado, a ficha voltava para você corrigir **antes** de ser arquivada. Um formulário de aplicativo faz exatamente esse papel de conferente.

Validar na hora é gentil com quem usa o app. Em vez de descobrir um erro dias depois, a pessoa vê uma frase curta, como «Digite um e-mail válido», logo abaixo do campo e corrige na hora. Para quem programa, validar também protege o aplicativo: dados malformados causam bugs difíceis de achar.

Neste capítulo, você vai aprender a criar campos, escrever regras e mostrar mensagens de erro de forma clara.

Uma tarefa com título vazio fica difícil de localizar depois de cadastrada. A regra deste formulário exige três caracteres após a remoção dos espaços nas pontas. A validação acontece na tela onde o usuário pode corrigir o texto, antes que o título volte à lista.

## 7.2 Um formulário que devolve o título

A chave identifica o `FormState` mantido pelo Flutter. Ao tocar em `Salvar`, `validate()` pergunta a cada campo se o valor é válido. Quando o `validator` devolve uma frase, o campo mostra a mensagem logo abaixo. Se todos devolverem `null`, o método `salvar` encerra a rota com o título tratado. [Documentação do Flutter sobre validação](https://docs.flutter.dev/cookbook/forms/validation).

``` dart
class FormularioTarefa extends StatefulWidget {
  const FormularioTarefa({super.key});

  @override
  State<FormularioTarefa> createState() => _FormularioTarefaState();
}

class _FormularioTarefaState extends State<FormularioTarefa> {
  final chave = GlobalKey<FormState>();
  final tituloController = TextEditingController();

  @override
  void dispose() {
    tituloController.dispose();
    super.dispose();
  }

  void salvar() {
    if (chave.currentState!.validate()) {
      Navigator.pop(context, tituloController.text.trim());
    }
  }

  @override
  Widget build(BuildContext context) {
    return Form(
      key: chave,
      child: Column(
        children: [
          TextFormField(
            controller: tituloController,
            decoration: const InputDecoration(labelText: 'Título'),
            textInputAction: TextInputAction.done,
            onFieldSubmitted: (_) => salvar(),
            validator: (valor) {
              if (valor == null || valor.trim().length < 3) {
                return 'Digite ao menos 3 caracteres';
              }
              return null;
            },
          ),
          const SizedBox(height: 16),
          FilledButton(onPressed: salvar, child: const Text('Salvar')),
        ],
      ),
    );
  }
}
```

Sempre libere `TextEditingController`, `FocusNode` e outros recursos no `dispose`.

## 7.3 Testando entradas pelo teclado

Abra o formulário dentro do `body` de um `Scaffold` em uma rota própria, como no capítulo de navegação. Toque em `Salvar` com o campo vazio. Em seguida, tente digitar três espaços, depois `AB` e, por fim, `Estudar Dart`. As três primeiras entradas produzem a mensagem de erro. A última fecha a rota e devolve `Estudar Dart`. A tecla de conclusão do teclado chama a mesma função do botão.

Para testar outra regra, extraia o validador para uma função. Assim, você pode aplicar a mesma validação quando o leitor digitar um título em uma tela de edição. No exemplo, a mensagem de tamanho máximo pode ser acionada colando um título muito longo.

``` dart
String? validarTitulo(String? valor) {
  final titulo = valor?.trim() ?? '';
  if (titulo.length < 3) return 'Digite ao menos 3 caracteres';
  if (titulo.length > 60) return 'Use no máximo 60 caracteres';
  return null;
}
```

Troque o bloco `validator: (valor) { ... }` por `validator: validarTitulo` para usar a função. O controlador continua guardando a entrada original enquanto o leitor edita. O `trim()` no salvamento garante que o título exibido na lista tenha o mesmo tratamento aplicado na validação.

## 7.4 Escrevendo mensagens de erro boas

Uma mensagem de erro precisa dizer **o que está errado** e **como consertar**. Compare:

| Ruim                   | Bom                                          |
|------------------------|----------------------------------------------|
| `Inválido`             | `Digite um e-mail como nome@exemplo.com`     |
| `Erro`                 | `A senha precisa de pelo menos 6 caracteres` |
| `Campo obrigatório!!!` | `Informe seu nome`                           |

Evite culpar a pessoa. Prefira «Informe seu nome» a «Você esqueceu de preencher o nome».

## 7.5 Exemplo: formulário de cadastro de aluno

Vamos montar um formulário com nome, e-mail, turno e um termo de aceite. Cada campo tem sua própria regra, e o botão só avança se todas forem cumpridas.

``` dart
class CadastroAluno extends StatefulWidget {
  const CadastroAluno({super.key});

  @override
  State<CadastroAluno> createState() => _CadastroAlunoState();
}

class _CadastroAlunoState extends State<CadastroAluno> {
  final _chave = GlobalKey<FormState>();
  final _nome = TextEditingController();
  final _email = TextEditingController();
  String? _turno;
  bool _aceitou = false;

  @override
  void dispose() {
    _nome.dispose();
    _email.dispose();
    super.dispose();
  }

  String? _validarNome(String? valor) {
    if (valor == null || valor.trim().isEmpty) return 'Informe seu nome';
    return null;
  }

  String? _validarEmail(String? valor) {
    final email = valor?.trim() ?? '';
    if (email.isEmpty) return 'Informe seu e-mail';
    if (!email.contains('@') || !email.contains('.')) {
      return 'Digite um e-mail como nome@exemplo.com';
    }
    return null;
  }

  void _enviar() {
    if (!_chave.currentState!.validate()) return;
    if (!_aceitou) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Aceite os termos para continuar')),
      );
      return;
    }
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(content: Text('Bem-vindo(a), ${_nome.text.trim()}!')),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Form(
      key: _chave,
      child: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          TextFormField(
            controller: _nome,
            decoration: const InputDecoration(labelText: 'Nome'),
            validator: _validarNome,
          ),
          const SizedBox(height: 12),
          TextFormField(
            controller: _email,
            keyboardType: TextInputType.emailAddress,
            decoration: const InputDecoration(labelText: 'E-mail'),
            validator: _validarEmail,
          ),
          const SizedBox(height: 12),
          DropdownButtonFormField<String>(
            initialValue: _turno,
            decoration: const InputDecoration(labelText: 'Turno'),
            items: const [
              DropdownMenuItem(value: 'manha', child: Text('Manhã')),
              DropdownMenuItem(value: 'tarde', child: Text('Tarde')),
              DropdownMenuItem(value: 'noite', child: Text('Noite')),
            ],
            onChanged: (valor) => setState(() => _turno = valor),
            validator: (valor) => valor == null ? 'Escolha um turno' : null,
          ),
          CheckboxListTile(
            title: const Text('Li e aceito os termos'),
            value: _aceitou,
            onChanged: (valor) => setState(() => _aceitou = valor ?? false),
          ),
          FilledButton(onPressed: _enviar, child: const Text('Cadastrar')),
        ],
      ),
    );
  }
}
```

Teste cada caminho. Toque em `Cadastrar` com tudo vazio: três mensagens de erro aparecem. Preencha o nome e digite `ana` no e-mail: a mensagem do e-mail continua. Corrija para `ana@escola.com`, escolha um turno e toque de novo sem marcar o termo: o aviso aparece em uma `SnackBar`. Por fim, marque a caixa e o cadastro é aceito.

O campo `Turno` usa `DropdownButtonFormField`, um menu suspenso que também participa da validação. Se a sua versão do Flutter for mais antiga e não aceitar `initialValue`, use o parâmetro `value` no lugar.

## 7.6 Ocultando a senha

Campos de senha escondem o texto digitado. Basta ativar `obscureText`. Para deixar a pessoa conferir o que digitou, é comum oferecer um olhinho que alterna a visibilidade:

``` dart
bool _esconder = true;

TextFormField(
  obscureText: _esconder,
  decoration: InputDecoration(
    labelText: 'Senha',
    suffixIcon: IconButton(
      icon: Icon(_esconder ? Icons.visibility : Icons.visibility_off),
      onPressed: () => setState(() => _esconder = !_esconder),
    ),
  ),
  validator: (valor) =>
      (valor ?? '').length < 6 ? 'Use ao menos 6 caracteres' : null,
)
```

Aqui o estado `_esconder` controla o texto escondido e o ícone. É o mesmo raciocínio do capítulo anterior, aplicado a um formulário.

## 7.7 Validando enquanto a pessoa digita

Por padrão, as mensagens só aparecem quando `validate()` é chamado. Se você quiser que o campo avise assim que a pessoa mexer nele, use `autovalidateMode`:

``` dart
TextFormField(
  autovalidateMode: AutovalidateMode.onUserInteraction,
  validator: _validarEmail,
)
```

Use esse recurso com moderação. Mostrar um erro antes de a pessoa terminar de digitar pode ser irritante.

## 7.8 Erros comuns neste capítulo

| Sintoma | Causa | Solução |
|----|----|----|
| `validate()` sempre devolve `true` | O `validator` não está no campo ou a chave não está no `Form`. | Confira se `key: _chave` está no `Form`. |
| `Null check operator used on a null value` | `currentState` é `null`. | Verifique se o `Form` com a chave está na árvore. |
| O texto sobra no controlador depois de sair da tela | Faltou `dispose`. | Libere os controladores no `dispose`. |
| O teclado cobre o botão | O corpo não rola. | Use `ListView` ou `SingleChildScrollView`. |
| O e-mail com espaço no final é rejeitado | Faltou `trim()`. | Aplique `trim()` antes de validar. |

## 7.9 Resumo do capítulo

- `Form` agrupa campos e `GlobalKey<FormState>` permite validar todos de uma vez.
- Cada `TextFormField` recebe um `validator` que devolve `null` quando está certo.
- Mensagens de erro devem explicar como corrigir.
- `TextEditingController` lê e controla o texto, e precisa de `dispose`.
- Funções de validação separadas são mais fáceis de reaproveitar e testar.

## 7.10 Vocabulário

- **Validação**: conferência de que o dado cumpre as regras.
- **Controller**: objeto que lê e altera o conteúdo de um campo.
- **`SnackBar`**: aviso curto que aparece na parte de baixo da tela.
- **`dispose`**: método chamado quando o widget deixa de existir.

> **Exercício**
>
> Acrescente um campo opcional de descrição com limite visual de 120 caracteres.

> **Mais exercícios**
>
> 1.  Acrescente ao cadastro um campo de idade que aceite apenas números entre 14 e 99.
> 2.  Crie um campo «Confirmar senha» que só seja válido quando igual à senha.
> 3.  Escreva uma função `validarCpf` que aceite apenas textos com 11 dígitos (sem se preocupar com o cálculo oficial).
> 4.  Mostre, ao final do cadastro, uma caixa de diálogo resumindo nome, e-mail e turno.
