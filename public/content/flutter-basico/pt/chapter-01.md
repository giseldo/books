# Preparando o ambiente

## 1.1 Antes de começar: uma analogia da cozinha

Imagine que você vai cozinhar pela primeira vez. Antes de qualquer receita, você precisa de três coisas: os **utensílios** (panelas, facas e colheres), a **bancada** onde vai trabalhar e o **prato** onde a comida será servida. Programar com Flutter funciona de um jeito parecido.

| Na cozinha | No Flutter | Para que serve |
|----|----|----|
| Utensílios | Flutter SDK | Ferramentas que criam, compilam e executam o projeto. |
| Bancada | Editor (VS Code ou Android Studio) | Lugar onde você escreve e organiza o código. |
| Prato | Chrome, emulador ou celular | Onde o aplicativo aparece funcionando. |

Quando algo dá errado, a primeira pergunta é: **qual das três peças está com problema?** Se o terminal diz que não conhece o comando `flutter`, o problema está nos utensílios. Se o código está sublinhado de vermelho, o problema está na bancada. Se o app não abre, o problema está no prato.

> **Não se assuste com a instalação**
>
> A instalação é a parte menos divertida do caminho, mas você faz isso uma vez só. Se algo não funcionar de primeira, é normal. Até pessoas experientes precisam consultar a documentação ao configurar um computador novo. Leia a mensagem de erro com calma: ela quase sempre diz o que falta.

## 1.2 O que será instalado

O SDK reúne as ferramentas que criam o projeto, baixam dependências e executam o aplicativo. O editor é onde você altera os arquivos. O destino de execução é onde aparece a tela. Separar essas três peças ajuda a interpretar os erros: se o terminal desconhece o comando `flutter`, confira o caminho do SDK antes de mexer no código.

Você precisa do Flutter SDK, de um editor (VS Code ou Android Studio) e de um destino para executar o app: navegador, emulador ou aparelho físico.

1.  Baixe o SDK na documentação oficial do Flutter.
2.  Adicione a pasta `flutter/bin` à variável `PATH`.
3.  Instale as extensões **Flutter** e **Dart** no editor.
4.  Verifique a instalação:

``` bash
flutter doctor
```

O comando mostra o que está pronto e o que ainda precisa de configuração. Para começar pela web, Chrome e o Flutter SDK são suficientes.

## 1.3 Primeiro projeto

Abra o terminal na pasta onde deseja guardar seus projetos. O comando `flutter create` cria uma pasta chamada `ola_flutter`. Entre nessa pasta antes dos próximos comandos. É ali que as ferramentas encontram o `pubspec.yaml`.

``` bash
flutter create ola_flutter
cd ola_flutter
flutter run -d chrome
```

A estrutura principal é:

- `lib/main.dart`: ponto de entrada do aplicativo;
- `pubspec.yaml`: nome, versão, dependências e recursos;
- `test/`: testes automatizados;
- pastas de plataforma (`android`, `ios`, `web` etc.): integração nativa.

![Estrutura de um projeto Flutter](assets/flutter-basico/capitulos/../imagens/estrutura-projeto.png)

***Figura 1.1.** Estrutura de um projeto Flutter*

Substitua `lib/main.dart` por:

``` dart
import 'package:flutter/material.dart';

void main() {
  runApp(const MeuApp());
}

class MeuApp extends StatelessWidget {
  const MeuApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        appBar: AppBar(title: const Text('Olá, Flutter!')),
        body: const Center(child: Text('Meu primeiro aplicativo')),
      ),
    );
  }
}
```

Salve o arquivo. O **hot reload** atualiza a tela preservando o estado; use **hot restart** quando precisar reiniciar toda a aplicação.

## 1.4 Conferindo o destino e a primeira alteração

Se o comando com `-d chrome` reclamar do destino, use `flutter devices` para listar os destinos que o SDK encontrou. O identificador exibido na lista é o valor que você pode passar para `-d`. Quando o Chrome estiver disponível, esta sequência abre o projeto e verifica o código:

``` bash
flutter devices
flutter analyze
flutter run -d chrome
```

No exemplo do capítulo, localize o widget `Text` que exibe «Meu primeiro aplicativo». Troque a mensagem por «Olá, turma!». A frase deve mudar no centro da página. Se você iniciou o app pelo terminal, pressione `r` na sessão em execução para recarregar. A barra superior e o texto do centro são configurados em lugares diferentes. Localize os dois `Text` no arquivo e acompanhe onde cada um aparece na tela.

`runApp` recebe o primeiro widget. O método `build` de `MeuApp` descreve a tela inicial, e `Scaffold` oferece lugares próprios para a barra superior e o corpo. Para adicionar um segundo texto no corpo, você precisará de um widget que aceite vários filhos. Essa será uma das aplicações de `Column` no capítulo de layouts.

## 1.5 Lendo o resultado do flutter doctor

O `flutter doctor` é como uma consulta médica do seu computador. Ele examina cada parte do ambiente e dá um diagnóstico. Cada linha começa com um símbolo:

- **`[✓]`** significa que aquela parte está pronta.
- **`[!]`** significa que existe um aviso. Em geral, o app ainda roda, mas falta algo opcional.
- **`[✗]`** significa que há um problema que precisa ser resolvido.

Se você só quer começar pela web, não precisa de tudo verde. Basta que o item do Flutter e o do Chrome estejam marcados com `[✓]`. Itens como Android Studio ou Xcode só importam quando você quiser rodar em celular.

## 1.6 O que cada arquivo do projeto faz

Quando o `flutter create` termina, aparecem muitas pastas. Isso assusta no começo, mas para este livro você só mexe em dois lugares:

1.  **`lib/main.dart`**: é aqui que você escreve o aplicativo. Quase tudo do livro acontece neste arquivo.
2.  **`pubspec.yaml`**: é a lista de compras do projeto. Quando você instala um pacote com `flutter pub add`, ele é anotado aqui.

As demais pastas (`android`, `ios`, `web` e outras) são geradas automaticamente. Você não precisa editá-las agora.

## 1.7 Entendendo o código do primeiro app, linha por linha

Vale a pena ler o primeiro programa devagar, como quem lê uma frase em outra língua.

- `import 'package:flutter/material.dart';` traz para o arquivo o conjunto de widgets visuais do Material Design.
- `void main()` é a porta de entrada. Todo programa começa por ela.
- `runApp(const MeuApp());` entrega o primeiro widget ao Flutter e diz: “comece por aqui”.
- `class MeuApp extends StatelessWidget` cria um widget novo chamado `MeuApp`. Ele é “sem estado” porque nada nele muda sozinho.
- `Widget build(BuildContext context)` é o método que descreve **como a tela deve ficar**.
- `MaterialApp`, `Scaffold`, `AppBar` e `Text` são os widgets que formam a tela.

Pense assim: `main` liga o aplicativo, `MeuApp` é o aplicativo e `build` é o desenho da tela.

## 1.8 Brincando com cores

Para sentir que o código controla a tela, troque o `AppBar` por esta versão e salve o arquivo:

``` dart
AppBar(
  title: const Text('Olá, Flutter!'),
  backgroundColor: Colors.teal,
  foregroundColor: Colors.white,
),
```

A barra fica verde-azulada e o título, branco. `backgroundColor` pinta o fundo e `foregroundColor` pinta o que fica por cima, como texto e ícones. Teste outras cores: `Colors.orange`, `Colors.indigo`, `Colors.pink`. Cada alteração aparece em menos de um segundo graças ao hot reload.

## 1.9 Erros comuns neste capítulo

| O que aparece | Provável causa | Como resolver |
|----|----|----|
| `'flutter' is not recognized` | O SDK não está no `PATH`. | Adicione `flutter/bin` ao `PATH` e abra um terminal novo. |
| Nenhum dispositivo encontrado | O Chrome não foi detectado. | Rode `flutter devices` e confirme que o Chrome aparece. |
| Sublinhado vermelho no código | Falta um `import` ou há erro de digitação. | Passe o mouse sobre o trecho e leia a mensagem. |
| A tela não muda depois de salvar | O app não está em execução ou o arquivo não foi salvo. | Salve com `Ctrl+S` e pressione `r` no terminal. |
| Erro dizendo que não está na pasta do projeto | O terminal está na pasta errada. | Use `cd ola_flutter` antes de `flutter run`. |

## 1.10 Resumo do capítulo

- O Flutter precisa de três peças: SDK, editor e um destino de execução.
- `flutter doctor` diagnostica o ambiente e `flutter devices` lista os destinos.
- `flutter create` gera um projeto; `flutter run` executa.
- Você escreve quase tudo em `lib/main.dart`.
- Hot reload atualiza a tela rapidamente; hot restart reinicia o app.

## 1.11 Vocabulário

- **SDK**: conjunto de ferramentas para desenvolver.
- **Widget**: peça que compõe a interface.
- **Hot reload**: atualização rápida da tela, sem perder o estado.
- **PATH**: lista de pastas onde o sistema procura programas.

> **Exercício**
>
> Altere o título, o texto central e a cor do `AppBar`.

> **Mais exercícios**
>
> 1.  Troque «Meu primeiro aplicativo» por uma frase sobre você, como «Aluno do curso técnico em Informática».
> 2.  Mude a cor de fundo da tela usando `backgroundColor: Colors.amber[100]` no `Scaffold`.
> 3.  Execute `flutter analyze` e leia o resultado. Provoque um erro de propósito, apagando um parêntese, e veja a mensagem que aparece.
