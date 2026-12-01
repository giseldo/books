# Tokenização e Vocabulários

> **Objetivo**
>
> Este capítulo detalha a ponte fundamental entre a linguagem humana e a representação numérica compreendida por redes neurais. Exploraremos a teoria da tokenização *subword* (subpalavra), implementaremos o algoritmo **Byte-Pair Encoding (BPE)** do zero e discutiremos a arquitetura de preparação de dados para treinamento de Large Language Models (LLMs).

## 4.1 Por Que Tokenizar é Necessário

Redes neurais não processam strings; elas processam tensores de números (ponto flutuante ou inteiros). O processo de converter texto em números é chamado de **Tokenização**.

Modelos de linguagem não processam texto diretamente como strings de caracteres. Eles operam em unidades discretas chamadas tokens. A tokenização é o processo de converter texto em uma sequência de tokens que o modelo pode processar matematicamente.

A granularidade da tokenização varia entre abordagens. Em um extremo, temos tokenização por caractere, onde cada caractere é um token. No outro extremo, temos tokenização por palavra, onde cada palavra é um token. A maioria dos LLMs modernos utiliza uma abordagem intermediária chamada tokenização por subpalavras, que divide palavras incomuns em unidades menores enquanto mantém palavras frequentes como tokens únicos.

## 4.2 Visão Geral do Byte Pair Encoding (BPE)

O algoritmo mais amplamente utilizado para tokenização em LLMs é o Byte Pair Encoding (BPE), ou alguma variante dele. Originalmente desenvolvido para compressão de dados, o BPE foi adaptado para tokenização de linguagem natural e oferece um equilíbrio excelente entre granularidade e tamanho de vocabulário.

O BPE funciona começando com um vocabulário de caracteres individuais e iterativamente mesclando o par de tokens mais frequente para criar novos tokens. O processo continua até que o vocabulário atinja um tamanho desejado. O resultado é um vocabulário que contém tanto caracteres quanto sequências de caracteres de tamanhos variados, das palavras inteiras mais frequentes às subpalavras menos frequentes.

Por exemplo, a palavra “desproporcionalidade” seria tokenizada em unidades menores como \[“des”, “pro”, “por”, “cional”, “idade”\], pois é improvável que apareça frequentemente como uma palavra única. Já a palavra “o” seria um único token, pois aparece com altíssima frequência.

## 4.3 Vocabulários Típicos e Seus Tamanhos

Os vocabulários utilizados em LLMs modernos variam em tamanho, tipicamente entre 30.000 e 200.000 tokens únicos. Vocabulários maiores capturam mais nuances, mas exigem mais memória e computação. Vocabulários menores são mais eficientes, mas podem forçar a divisão de muitas palavras em múltiplos tokens, aumentando a profundidade da sequência de entrada.

A tokenização também participa do custo de inferência. Processar texto para produzir tokens e, no sentido inverso, converter tokens novamente em texto são operações realizadas em cada interação com o modelo.

## 4.4 O Impacto da Tokenização na Geração

A forma como o texto é tokenizado tem implicações profundas para o comportamento do modelo. Diferentes idiomas tokenizam de formas radicalmente diferentes: idiomas como o inglês tokenizam relativamente bem em BPE, enquanto idiomas como o chinês ou idiomas com sistemas de escrita complexos podem requerer tokenizadores especializados para atingir eficiência comparável.

O número de tokens em um texto também impacta diretamente o custo computacional de processá-lo. Muitos serviços de API que utilizam LLMs cobram com base no número de tokens processados, refletindo o custo computacional real da tokenização e do processamento subsequente.

### 4.4.1 Dilema da Granularidade

Historicamente, existiam duas abordagens principais, ambas com limitações severas para modelos modernos:

1.  **Tokenização por Palavra (Word-level):**
    - Divide o texto por espaços.
    - *Problema:* O vocabulário se torna gigantesco (milhões de palavras possíveis). Palavras não vistas durante o treino tornam-se tokens `<UNK>` (Unknown), perdendo informação semântica.
2.  **Tokenização por Caractere (Character-level):**
    - Divide o texto em letras individuais.
    - *Problema:* O vocabulário é pequeno, mas as sequências tornam-se extremamente longas, dificultando a modelagem de dependências de longo prazo e aumentando o custo computacional.

### 4.4.2 A Solução: Tokenização Subword (Subpalavra)

A abordagem moderna (utilizada pelo GPT-4, Llama 3, BERT) é a tokenização *subword*. Ela baseia-se no princípio de que palavras frequentes não devem ser divididas, mas palavras raras devem ser decompostas em unidades menores e significativas.

- **Exemplo:** A palavra “tokenização” pode ser dividida em `["token", "iza", "ção"]`.
- **Benefício:** Permite um vocabulário de tamanho fixo (ex: 32k a 100k tokens) com capacidade de representar virtualmente qualquer palavra através da composição de subunidades.

## 4.5 Treinamento do Byte Pair Encoding (BPE)

O BPE é um algoritmo iterativo que constrói um vocabulário fundindo os pares de caracteres (ou bytes) mais frequentes no corpus de treinamento.

### 4.5.1 Fluxo de Treinamento do BPE

Abaixo, o diagrama ilustra o ciclo de vida do treinamento de um tokenizador BPE:

![Diagrama](assets/modelos-de-linguagem/mermaid-56e2df7a58.png)

### 4.5.2 Exemplo de Execução (Trace)

Suponha o corpus: `("hug", 10), ("pug", 5), ("pun", 12), ("bun", 4)`

1.  **Base:** `h, u, g, p, n, b`
2.  **Iteração 1:** O par `u, n` aparece em “pun” e “bun” (12 + 4 = 16 vezes). É o mais frequente.
    - Novo token: `un`.
    - Vocabulário: `h, u, g, p, n, b, un`.
3.  **Iteração 2:** O par `u, g` aparece em “hug” e “pug” (10 + 5 = 15 vezes).
    - Novo token: `ug`.
    - Vocabulário: `h, u, g, p, n, b, un, ug`.

## 4.6 Implementação Prática: BPE do Zero em Python

A seguir, implementamos um BPE simplificado para demonstrar a lógica interna de manipulação de strings e contagem estatística.

``` python
import collections
import re

class SimpleBPE:
    def __init__(self, vocab_size=300):
        self.vocab_size = vocab_size
        self.merges = {} # Armazena as regras de fusão
        self.vocab = {}  # Mapeamento token -> ID

    def get_stats(self, vocab_counts):
        """Conta a frequência de todos os pares adjacentes."""
        pairs = collections.defaultdict(int)
        for word, freq in vocab_counts.items():
            symbols = word.split()
            for i in range(len(symbols) - 1):
                pairs[symbols[i], symbols[i+1]] += freq
        return pairs

    def merge_vocab(self, pair, v_in):
        """Aplica a fusão do par mais frequente no vocabulário atual."""
        v_out = {}
        bigram = re.escape(' '.join(pair))
        p = re.compile(r'(?<!\S)' + bigram + r'(?!\S)')
        
        for word in v_in:
            # Substitui 'a b' por 'ab'
            w_out = p.sub(''.join(pair), word)
            v_out[w_out] = v_in[word]
        return v_out

    def train(self, text):
        # 1. Pré-tokenização simples (dividir por espaços) e contagem
        word_freqs = collections.defaultdict(int)
        for word in text.split():
            # Adiciona espaços entre chars para representar divisão inicial
            # Ex: "hello" -> "h e l l o"
            word_freqs[" ".join(list(word))] += 1

        num_merges = self.vocab_size - len(set("".join(text.split())))
        
        print(f"Iniciando treinamento BPE para {num_merges} merges...")

        # 2. Loop de Treinamento
        for i in range(num_merges):
            pairs = self.get_stats(word_freqs)
            if not pairs:
                break
            
            # Encontra o par mais frequente
            best = max(pairs, key=pairs.get)
            self.merges[best] = "".join(best)
            
            # Atualiza o vocabulário aplicando o merge
            word_freqs = self.merge_vocab(best, word_freqs)
            
            if i % 10 == 0:
                print(f"Iteração {i}: Merge {best} -> {''.join(best)}")

        # Construir vocabulário final (Token -> ID)
        # Na prática, incluiríamos tokens especiais aqui
        unique_tokens = set()
        for word in word_freqs:
            unique_tokens.update(word.split())
        
        self.vocab = {token: i for i, token in enumerate(sorted(unique_tokens))}
        print(f"Treinamento concluído. Tamanho do vocabulário: {len(self.vocab)}")

    def encode(self, text):
        """Tokeniza um novo texto usando as regras aprendidas."""
        # Esta é uma versão simplificada. Um encoder real aplicaria
        # as regras de merge na mesma ordem em que foram aprendidas.
        tokens = []
        for word in text.split():
            word_spaced = " ".join(list(word))
            
            # Aplica merges iterativamente (ineficiente, apenas didático)
            # Em produção, usa-se uma árvore ou hash map otimizado
            for pair, merged in self.merges.items():
                bigram = " ".join(pair)
                if bigram in word_spaced:
                    word_spaced = word_spaced.replace(bigram, merged)
            
            word_tokens = word_spaced.split()
            ids = [self.vocab.get(t, self.vocab.get("<UNK>", 0)) for t in word_tokens]
            tokens.extend(ids)
        return tokens

# --- Exemplo de Uso ---
corpus = "low low low low low lower lower newest newest newest wider wider wider"
tokenizer = SimpleBPE(vocab_size=20) # Vocabulário pequeno para teste
tokenizer.train(corpus)

print("\nVocabulário:", tokenizer.vocab)
print("Encode 'lower newest':", tokenizer.encode("lower newest"))
```

## 4.7 Preparação do Dataset de Treinamento

Ter um tokenizador é apenas o primeiro passo. Para treinar um LLM, os dados devem ser estruturados em tensores com tokens especiais e janelas de contexto.

### 4.7.1 Tokens Especiais

Um vocabulário robusto deve incluir tokens de controle que não aparecem no texto natural:

| Token | Significado | Função |
|:---|:---|:---|
| `[PAD]` | Padding | Preenche sequências curtas para manter o tamanho fixo do lote (batch). Geralmente ID 0. |
| `[UNK]` | Unknown | Representa caracteres ou subpalavras que o modelo nunca viu. |
| `[BOS]` | Beginning of Sentence | Sinaliza o início de uma sequência (crucial para geração). |
| `[EOS]` | End of Sentence | Sinaliza onde a geração deve parar. |
| `[MASK]` | Mask | Usado em modelos tipo BERT para preenchimento de lacunas. |

### 4.7.2 Pipeline de Transformação: De Texto a Tensor

O processo final envolve normalização, tokenização e estruturação em janelas deslizantes (Sliding Windows) ou empacotamento.

![Diagrama](assets/modelos-de-linguagem/mermaid-d5cfd1f917.png)

### 4.7.3 Estratégias de Contexto (Context Window)

Ao preparar o dataset, o texto contínuo deve ser fatiado para caber na janela de contexto do modelo (ex: 4096 tokens).

1.  **Truncation:** Cortar o texto se exceder o limite.
2.  **Sliding Window:** Criar exemplos sobrepostos.
    - Exemplo: Texto `[A, B, C, D, E]`, Janela 3.
    - Amostra 1: `[A, B, C]`
    - Amostra 2: `[B, C, D]` (Stride=1)
3.  **Packing:** Concatenar múltiplos textos curtos em uma única sequência, separados por `[EOS]`, para maximizar a eficiência da GPU (evitando excesso de `[PAD]`).

## 4.8 Considerações de Arquitetura

Ao projetar este pipeline em produção:

- **Normalização Unicode:** Utilize a forma **NFKC** para garantir que caracteres visualmente idênticos tenham a mesma representação de bytes.
- **Byte-Level BPE:** Modelos como GPT-2/3/4 operam em nível de bytes UTF-8, não caracteres Unicode. Isso elimina o token `<UNK>`, pois qualquer string pode ser decomposta em bytes.
- **Eficiência:** A implementação Python acima é educativa. Em produção, utilize bibliotecas escritas em **Rust** (como Hugging Face `tokenizers`) que paralelizam a contagem de pares e a aplicação de merges.

## 4.9 A tokenização muda o problema computacional

Dois textos com o mesmo número de caracteres podem produzir quantidades muito diferentes de tokens. Código, palavras raras, emojis e idiomas pouco representados no corpus de treinamento tendem a ser fragmentados de maneira distinta. Isso afeta custo, latência e quanto conteúdo cabe na janela de contexto.

Considere `transformador`, que poderia ser um token frequente ou ser dividido em partes como `transform` e `ador`. A segunda representação permite reutilizar subpalavras em termos nunca vistos, mas aumenta $T$, o comprimento da sequência. Como a atenção densa constrói uma matriz $T\times T$, pequenas mudanças na fragmentação podem ter efeito quadrático nessa parte do custo.

> **Experimento**
>
> Tokenize a mesma frase em português e em inglês com um tokenizer real. Compare os identificadores, o número de tokens e a reconstrução com `decode`. Nunca assuma que espaços ou caracteres acentuados correspondem um a um aos tokens.

## 4.10 O contrato entre tokenizador e modelo

O tokenizador faz parte do modelo tanto quanto as matrizes de pesos. Cada ID seleciona uma linha específica da tabela de embeddings; trocar o vocabulário sem adaptar essa tabela muda o significado de todos os índices. Por isso, checkpoint, configuração e arquivos do tokenizador devem ser versionados juntos.

Tokens especiais também precisam de semântica consistente. `<bos>` pode marcar início, `<eos>` sinalizar término, `<pad>` completar lotes e tokens de função separar mensagens de sistema, usuário e assistente. Se o template de conversa coloca esses marcadores em ordem diferente daquela vista no treinamento, a qualidade pode cair mesmo que o texto visível pareça correto.

### 4.10.1 Um exemplo de preparação causal

Para IDs `[11, 27, 42, 9]`, o treino autoregressivo pode usar:

```text
entrada: [11, 27, 42]
alvo:    [27, 42,  9]
```

Em um lote com padding, as posições artificiais não devem contribuir para a perda. Uma máscara de atenção controla quais tokens podem ser consultados; um `ignore_index` na função de perda controla quais alvos serão avaliados. São responsabilidades diferentes.

### 4.10.2 Robustez no nível de bytes

Tokenizadores baseados em bytes conseguem representar qualquer sequência UTF-8 sem depender de um token desconhecido. A vantagem é cobertura universal; a desvantagem é que textos com padrões raros podem se fragmentar em muitas unidades. Essa eficiência desigual deve ser medida no idioma e no domínio da aplicação.

> **Teste de ida e volta**
>
> Para entradas válidas, verifique se `decode(encode(texto))` reconstrói o texto conforme as regras de normalização adotadas. Faça testes explícitos com acentos, emojis, quebras de linha, código e espaços consecutivos.
