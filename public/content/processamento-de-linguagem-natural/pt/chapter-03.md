# Pré-processamento de Texto

O pré-processamento de texto é uma etapa crucial na análise de dados textuais e no aprendizado de máquina. Antes de aplicar técnicas de vetorização, é essencial transformar e limpar os dados de texto para que possam ser processados eficientemente pelos algoritmos. Neste capítulo, abordaremos as principais técnicas de pré-processamento de texto, incluindo limpeza, tokenização, lematização e stemming.

## 3.1 Limpeza de Texto

A limpeza de texto envolve a remoção de elementos indesejados, como stopwords, pontuação, números e caracteres especiais, que não contribuem para a análise. Abaixo está um exemplo em Python de como realizar a limpeza básica de texto usando a biblioteca *re* para expressões regulares e *NLTK* para remoção de stopwords.

### 3.1.1 Exemplo em Python: Limpeza de Texto

O código a seguir remove as stopwords e pontuação de determinado texto.

Código Python

``` python
import re
import nltk
from nltk.corpus import stopwords

# Certifique-se de baixar as stopwords
nltk.download('stopwords')

# Exemplo de texto
texto = 'O processo de vetorização \de texto envolve várias etapas, como a limpeza do texto!'

# Convertendo para minúsculas
texto = texto.lower()

# Removendo pontuação e caracteres especiais
texto = re.sub(r'[^\w\s]', '', texto)
print('Texto sem pontuação:', texto)

# Removendo stopwords
stop_words = set(stopwords.words('portuguese'))
texto_limpo = ' '.join([palavra for palavra in texto.split() if palavra not in stop_words])
print('Texto limpo:', texto_limpo)
```

Saída do Console

``` bash
Texto sem pontuação: o processo de vetorização de texto envolve várias etapas como a limpeza do texto
Texto limpo: processo vetorização texto envolve várias etapas limpeza texto
```

Este código converte o texto para minúsculas, remove pontuação e palavras que não trazem sentido semântico, tais como stopwords, resultando em uma versão limpa do texto pronta para vetorização.

## 3.2 Tokenização

A tokenização é o processo de dividir o texto em unidades menores, como palavras ou frases. Essas unidades são chamadas de tokens. A tokenização pode ser feita de várias formas, dependendo da granularidade desejada. A seguir, mostramos como tokenizar um texto usando a biblioteca *NLTK*.

### 3.2.1 Exemplo em Python: Tokenização

Código Python

``` python
import nltk

# Certifique-se de baixar o tokenizer
nltk.download('punkt')

from nltk.tokenize import word_tokenize

# Exemplo de texto
texto = 'Tokenização é o processo de dividir o texto em palavras ou frases.'

# Tokenizando o texto
tokens = word_tokenize(texto)

print('Tokens:', tokens)
```

Console

``` bash
Tokens: ['Tokenização', 'é', 'o', 'processo', 'de', 'dividir', 'o', 'texto', 'em', 'palavras', 'ou', 'frases', '.']
```

Neste exemplo, o texto é dividido em tokens individuais, que podem ser utilizados para análise posterior, como vetorização.

## 3.3 Lematização e Stemming

Lematização e stemming são técnicas para reduzir as palavras às suas formas base ou raízes. A lematização considera o contexto e reduz as palavras ao seu lema, enquanto o stemming simplesmente corta os sufixos para encontrar a raiz.

### 3.3.1 Exemplo em Python: Lematização e Stemming

Este código demonstra como aplicar stemming e lematização em um conjunto de palavras, resultando em suas formas raiz e lema, respectivamente.

Código Python

``` python
from nltk.stem import PorterStemmer, WordNetLemmatizer

# Certifique-se de baixar o WordNet
nltk.download('wordnet')
nltk.download('omw-1.4')

# Exemplo de texto
palavras = ['running', 'jumps', 'easily', 'fairly']

# Inicializando Stemmer e Lemmatizer
stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

# Aplicando Stemming e Lematização
stems = [stemmer.stem(palavra) for palavra in palavras]
lemmas = [lemmatizer.lemmatize(palavra) for palavra in palavras]

print('Stemming:', stems)
print('Lematização:', lemmas)
```

Saída do Console

``` bash
Stemming: ['run', 'jump', 'easili', 'fairli']
Lematização: ['running', 'jump', 'easily', 'fairly']
```

Em resumo, o pré-processamento de texto é uma etapa essencial para garantir que os dados textuais estejam em uma forma adequada para a vetorização e para o aprendizado de máquina. Técnicas como limpeza, tokenização, lematização e stemming são fundamentais para preparar o texto para análise.
