# Respostas e pistas

*Consulte depois de tentar resolver as atividades*

Este apêndice apresenta critérios de conferência e caminhos possíveis. A solução pode usar nomes ou estruturas diferentes e ainda estar correta se respeitar o contrato proposto. Os programas completos estão em [`examples/src`](assets/introducao-a-programacao-em-java/pt/exemplos-java.zip).

![Como usar as respostas sem perder a oportunidade de praticar.](assets/introducao-a-programacao-em-java/chapters/../assets/illustrations/respostas.png)

***Figura 1.** Como usar as respostas sem perder a oportunidade de praticar.*

## Primeiros passos

A classe pública e o arquivo devem ter o mesmo nome. A sequência correta é:

``` powershell
javac NomeDaClasse.java
java NomeDaClasse
```

Se o compilador apontar `';' expected`, revise a instrução indicada e também a linha anterior.

## Variáveis, tipos e entrada

Uma solução possível usa `String` para nome e cidade e `int` para horas. A carga de quatro semanas é `horasSemanais * 4`. Aplique `strip()` aos textos e leia números com `Integer.parseInt(scanner.nextLine())`.

## Condicionais

A classificação deve testar os limites em ordem:

``` java
if (horas < 3) {
    return "ritmo inicial";
} else if (horas <= 6) {
    return "ritmo consistente";
}
return "ritmo intensivo";
```

O valor `3` pertence ao intervalo consistente; o valor `6` também.

## Repetição

Mantenha contadores separados para mensagens válidas, desconhecidas e caracteres. Atualize-os somente depois de rejeitar entrada vazia e antes de verificar o limite máximo.

## Métodos

Uma implementação possível de comando conhecido:

``` java
static boolean ehComandoConhecido(String entrada) {
    return switch (normalizarComando(entrada)) {
        case "oi", "ajuda", "dica", "sair" -> true;
        default -> false;
    };
}
```

O método não deve imprimir; ele apenas devolve uma decisão.

## Arrays

Para o array `{30, 40, 20, 50, 10}`, o total é `150`, a média é `30.0`, o maior é `50` e o menor é `10`. Antes de inicializar maior e menor com o primeiro elemento, rejeite `length == 0`.

## Listas

Para manter somente os dez últimos itens:

``` java
historico.add(mensagem);
if (historico.size() > 10) {
    historico.remove(0);
}
```

Para consultar as três últimas, calcule `Math.max(0, size - 3)` e devolva uma cópia do subintervalo.

## Classes e objetos

`totalMensagens()` deve consultar a lista, não manter um segundo contador que possa ficar dessincronizado. O construtor rejeita `null` e `isBlank()`. `List.copyOf` protege a estrutura interna.

## Exceções e arquivos

Capture `NumberFormatException` dentro do laço de leitura. Propague `IOException` no método de persistência e capture-a na aplicação de console. Assim, cada camada decide apenas o erro que sabe apresentar.

## Chatbot integrado

A consulta ao histórico deve ocorrer antes do registro da interação. O comando `sair` é tratado pelo laço externo. Entradas vazias não passam para o método que registra.

## Design orientado a objetos

A extração está correta quando `Historico` pode ser testado sem `Scanner` e quando `ProcessadorComandos` não conhece arquivo ou console. O comportamento observado pela pessoa usuária deve permanecer igual.

## Herança

`Aviso extends MensagemBot` chama `super("aviso")` e sobrescreve `texto()`. Se avisos precisarem apenas conter uma mensagem variável, composição pode ser mais simples que criar muitas subclasses.

## Interfaces e polimorfismo

`ComandoSobre` implementa `Comando` e é adicionado à coleção. O método `processar` não deve ganhar outro `if` ou `case`.

## Generics e coleções

Use `putIfAbsent` para detectar chave duplicada. Normalize a chave no registro e na consulta. `List.copyOf` e `Map.copyOf` são adequados para expor visões imutáveis.

## Testes e refatoração

Faça um teste falhar alterando temporariamente o valor esperado. A mensagem deve identificar descrição, esperado e obtido. Restaure o teste antes de continuar. Uma refatoração só termina quando todos os casos voltam a passar.

## Projeto final

Antes de consultar a referência, confirme:

- [ ] todos os comandos obrigatórios funcionam;
- [ ] entrada vazia não entra no histórico;
- [ ] histórico e contador usam a mesma definição de interação;
- [ ] comandos duplicados são rejeitados;
- [ ] falha de arquivo é tratada;
- [ ] exemplos compilam com `--release 21`;
- [ ] um comando novo não exige alteração do processador central.

Compare sua solução com `Capitulo16Projeto.java` e registre ao menos uma decisão que você manteria e uma que mudaria.
