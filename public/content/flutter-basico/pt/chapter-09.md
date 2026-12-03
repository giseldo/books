# Persistência local

Até aqui, os dados de uma tela vivem na memória. Experimente marcar uma tarefa e fechar completamente o aplicativo. Quando o processo é encerrado, a lista em memória deixa de existir. Para recuperar uma informação em outra execução, você precisa gravá-la e ler o valor gravado quando a tela voltar a abrir.

## 9.1 Quadro-negro ou caderno?

Na sala de aula, o professor escreve no quadro-negro. Quando a aula termina, alguém apaga o quadro e todo o conteúdo desaparece. Quem copiou no **caderno** ainda tem o material na semana seguinte.

Para um aplicativo, a **memória** é o quadro-negro: rápida, mas some quando o app é fechado. O **armazenamento local** é o caderno: um pouco mais lento, porém guarda a informação para a próxima vez.

Pense nos aplicativos que você usa. Um jogo lembra a sua pontuação máxima. Um app de música guarda o tema escuro que você escolheu. Um bloco de notas mantém as anotações depois de o celular reiniciar. Tudo isso é persistência.

Neste capítulo, você vai escolher **o que merece ser guardado** e **como guardar**. Para começar, vamos usar o armazenamento mais simples do Flutter: pares de chave e valor.

## 9.2 Guardando uma preferência

Para preferências simples, use o pacote `shared_preferences`:

``` bash
flutter pub add shared_preferences
```

``` dart
import 'package:shared_preferences/shared_preferences.dart';

Future<void> salvarTemaEscuro(bool ativo) async {
  final prefs = await SharedPreferences.getInstance();
  await prefs.setBool('temaEscuro', ativo);
}

Future<bool> carregarTemaEscuro() async {
  final prefs = await SharedPreferences.getInstance();
  return prefs.getBool('temaEscuro') ?? false;
}
```

Nos dois métodos, `temaEscuro` é a chave usada para gravar e ler o valor. Na primeira execução, a chave ainda não existe e `getBool` devolve `null`. O valor padrão `false` deixa o tema claro até o usuário escolher outra opção. Durante um teste, mude apenas a chave na leitura e observe que o resultado sempre cai no padrão.

## 9.3 Guardando uma lista simples

O pacote aceita uma lista de strings diretamente. Use essa opção quando cada tarefa for apenas um título. Para salvar tarefas com campos como título, situação e prazo, transforme os objetos em mapas e serialize a lista em JSON, como no projeto final.

``` dart
Future<void> salvarTarefas(List<String> tarefas) async {
  final prefs = await SharedPreferences.getInstance();
  await prefs.setStringList('tarefas', tarefas);
}

Future<List<String>> carregarTarefas() async {
  final prefs = await SharedPreferences.getInstance();
  return prefs.getStringList('tarefas') ?? [];
}
```

`shared_preferences` é adequado para configurações e poucos dados não sensíveis. Para consultas, muitos registros e relacionamentos, use um banco como SQLite ou Isar. Para segredos, use armazenamento seguro da plataforma.

> **Não bloqueie a primeira tela**
>
> Carregar dados é assíncrono. Mostre uma tela de carregamento ou defina valores padrão enquanto a leitura termina.

## 9.4 Restaurando uma lista ao abrir a tela

No `State` que contém a lista de títulos do Capítulo 5, chame a restauração em `initState`. Após a leitura, verifique `mounted`. O usuário pode sair da tela enquanto ela aguarda o armazenamento.

``` dart
bool carregando = true;
String? erroDeLeitura;

@override
void initState() {
  super.initState();
  restaurar();
}

Future<void> restaurar() async {
  try {
    final salvas = await carregarTarefas();
    if (!mounted) return;
    setState(() {
      tarefas
        ..clear()
        ..addAll(salvas);
    });
  } catch (_) {
    if (mounted) {
      setState(() => erroDeLeitura = 'Não foi possível ler as tarefas.');
    }
  } finally {
    if (mounted) setState(() => carregando = false);
  }
}
```

Use `carregando` para mostrar um indicador e `erroDeLeitura` para exibir a mensagem em caso de falha. Libere a edição só depois de uma leitura bem-sucedida. Assim a restauração não apaga uma tarefa digitada enquanto os dados antigos ainda estão chegando. Para experimentar o ciclo, grave dois títulos chamando `salvarTarefas(tarefas)`, encerre o app e abra novamente.

## 9.5 Chave e valor: como funciona

O `shared_preferences` guarda informação como em um armário com gavetas etiquetadas. A etiqueta é a **chave**, e o conteúdo da gaveta é o **valor**.

| Chave           | Valor             | Tipo              |
|-----------------|-------------------|-------------------|
| `'nomeDoAluno'` | `'Ana'`           | `String`          |
| `'pontuacao'`   | `120`             | `int`             |
| `'temaEscuro'`  | `true`            | `bool`            |
| `'notas'`       | `['8', '7', '9']` | lista de `String` |

Cada tipo tem seu par de métodos: `setString`/`getString`, `setInt`/`getInt`, `setBool`/`getBool`, `setDouble`/`getDouble` e `setStringList`/`getStringList`.

## 9.6 Exemplo: contador que não esquece

Vamos transformar o contador do Capítulo 5 em um contador que lembra o valor depois de fechar o app.

``` dart
import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';

class ContadorPersistente extends StatefulWidget {
  const ContadorPersistente({super.key});

  @override
  State<ContadorPersistente> createState() => _ContadorPersistenteState();
}

class _ContadorPersistenteState extends State<ContadorPersistente> {
  int valor = 0;

  @override
  void initState() {
    super.initState();
    _carregar();
  }

  Future<void> _carregar() async {
    final prefs = await SharedPreferences.getInstance();
    final salvo = prefs.getInt('contador') ?? 0;
    if (!mounted) return;
    setState(() => valor = salvo);
  }

  Future<void> _incrementar() async {
    setState(() => valor++);
    final prefs = await SharedPreferences.getInstance();
    await prefs.setInt('contador', valor);
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisAlignment: MainAxisAlignment.center,
      children: [
        Text('$valor', style: Theme.of(context).textTheme.displayLarge),
        FilledButton(
          onPressed: _incrementar,
          child: const Text('Somar'),
        ),
      ],
    );
  }
}
```

Siga o fluxo. Ao abrir a tela, `initState` chama `_carregar`, que lê a chave `contador`. Na primeira vez ela não existe, então o valor vira `0`. A cada toque, o número aumenta na tela **e** é gravado. Some até 5, feche o aplicativo e abra de novo: o 5 continua lá.

## 9.7 Exemplo: guardando o nome do usuário

Outro uso clássico é lembrar de quem está usando o app para cumprimentá-lo na próxima abertura.

``` dart
Future<void> salvarNome(String nome) async {
  final prefs = await SharedPreferences.getInstance();
  await prefs.setString('nomeDoAluno', nome.trim());
}

Future<String> carregarNome() async {
  final prefs = await SharedPreferences.getInstance();
  return prefs.getString('nomeDoAluno') ?? 'visitante';
}
```

Se nenhum nome foi gravado, a função devolve `visitante`. Assim a tela sempre tem algo para mostrar, e você evita lidar com `null` em outros pontos do código.

## 9.8 O que guardar e o que não guardar

| Pode guardar com `shared_preferences` | Não use `shared_preferences` para |
|----|----|
| Tema claro ou escuro | Senhas e tokens de acesso |
| Idioma escolhido | Milhares de registros |
| Última tela visitada | Dados com relacionamentos complexos |
| Pontuação máxima | Arquivos grandes, como fotos e vídeos |
| Pequenas listas | Informações pessoais sensíveis |

Quando o volume de dados cresce, um banco como o SQLite é mais adequado. Para informações secretas, existem pacotes de armazenamento seguro que usam recursos de proteção do sistema.

## 9.9 Limpando dados

Durante os testes, é comum querer apagar o que foi gravado. Para remover uma chave específica, use `remove`. Para limpar tudo, use `clear`.

``` dart
Future<void> limparTudo() async {
  final prefs = await SharedPreferences.getInstance();
  await prefs.remove('contador');
}
```

Remover só uma chave é mais seguro. Use `clear()` apenas se tiver certeza de que não há outras informações importantes guardadas.

## 9.10 Erros comuns neste capítulo

| Sintoma | Causa | Solução |
|----|----|----|
| O valor volta ao padrão sempre | A chave de gravação é diferente da de leitura. | Use a mesma chave, de preferência guardada em uma constante. |
| `type 'int' is not a subtype of type 'bool?'` | Gravou com um tipo e leu com outro. | Use o par de métodos do mesmo tipo. |
| Nada é salvo | Esqueceu o `await` na gravação. | Aguarde `setInt`, `setString` etc. |
| A lista vem vazia no primeiro uso | A chave ainda não existe. | Use `?? []` para ter um valor padrão. |
| Erro ao chamar `setState` após a leitura | A tela foi fechada durante o `await`. | Verifique `if (!mounted) return;`. |

## 9.11 Resumo do capítulo

- Dados em memória somem quando o app fecha; dados gravados permanecem.
- `shared_preferences` guarda pares de chave e valor.
- Leituras e gravações são assíncronas e exigem `await`.
- Sempre ofereça um valor padrão para a primeira execução.
- Listas de objetos viram JSON antes de serem gravadas.
- Senhas e dados sensíveis pedem armazenamento seguro.

## 9.12 Vocabulário

- **Persistência**: manter dados entre execuções do app.
- **Chave**: nome que identifica um valor guardado.
- **Serializar**: transformar um objeto em texto para gravar ou enviar.
- **Valor padrão**: valor usado quando nada foi gravado.

> **Exercício**
>
> Salve o valor do contador do [Capítulo 5](book:chapter-05) e restaure-o ao abrir o aplicativo.

> **Mais exercícios**
>
> 1.  Crie uma tela com um `Switch` de tema escuro que lembre a escolha na próxima abertura.
> 2.  Guarde a pontuação máxima de um jogo simples de cliques e mostre «Recorde: N».
> 3.  Crie um diário com um campo de texto que salve o que foi digitado e o mostre ao reabrir o app.
> 4.  Acrescente um botão «Apagar dados» que remova apenas a chave do contador.
