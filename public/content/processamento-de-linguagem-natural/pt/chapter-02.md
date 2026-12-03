# Preparação do Ambiente

Neste capítulo, abordaremos como preparar o ambiente necessário para trabalhar com vetorização de texto em Python. Isso inclui a instalação do Python e das bibliotecas necessárias, além de uma breve introdução ao uso do Jupyter Notebook.

## 2.1 Instalação do Python

Para começar a trabalhar com vetorização de texto, é essencial ter o Python instalado. Python é uma linguagem de programação amplamente utilizada para análise de dados e aprendizado de máquina devido à sua simplicidade e a vasta gama de bibliotecas disponíveis.

### 2.1.1 Instalando o Python

Para instalar o Python, siga as instruções abaixo:

- No Windows, baixe o instalador do site oficial do Python (<https://www.python.org/>) e siga as instruções do instalador.

- No macOS, você pode usar o `Homebrew` para instalar o Python executando o comando `brew install python`.

- No Linux, o Python geralmente já está instalado, mas você pode atualizá-lo usando o gerenciador de pacotes da sua distribuição.

## 2.2 Instalação de Bibliotecas Necessárias

Uma vez que o Python esteja instalado, precisamos instalar algumas bibliotecas que são fundamentais para a vetorização de texto. Entre as principais estão `NumPy`, `Pandas`, `Scikit-learn`, `NLTK` e `SpaCy`.

### 2.2.1 Instalando Bibliotecas com `pip`

O `pip` é o gerenciador de pacotes padrão do Python. Você pode instalar as bibliotecas necessárias usando o seguinte comando:

Dependências

``` python
pip install numpy pandas scikit-learn nltk spacy
```

### 2.2.2 Exemplo em Python: Verificando Instalações

Após instalar as bibliotecas, é importante verificar se elas foram instaladas corretamente:

Código Python

``` python
import numpy as np
import pandas as pd
import sklearn
import nltk
import spacy

print("NumPy version:", np.__version__)
print("Pandas version:", pd.__version__)
print("Scikit-learn version:", sklearn.__version__)
print("NLTK version:", nltk.__version__)
print("SpaCy version:", spacy.__version__)
```

Saída do Console

``` python
NumPy version: 1.26.4
Pandas version: 2.2.2
Scikit-learn version: 1.5.1
NLTK version: 3.9.1
SpaCy version: 3.7.6
```

Este código importará as bibliotecas e exibirá suas versões, garantindo que todas estejam corretamente instaladas.

## 2.3 Introdução ao Jupyter Notebook

O Jupyter Notebook é uma ferramenta poderosa para o desenvolvimento de scripts em Python, permitindo a combinação de código, texto, visualizações e resultados em um único documento.

### 2.3.1 Instalando o Jupyter Notebook

Você pode instalar o Jupyter Notebook usando o tpip:

Código Python

``` python
pip install jupyterlab
```

Para iniciar o Jupyter Notebook, execute o seguinte comando no terminal:

No terminal

``` bash
jupyter notebook
```

Isso abrirá o Jupyter Notebook no seu navegador padrão, permitindo que você comece a escrever e executar código Python de maneira interativa.

### 2.3.2 Exemplo em Python: Primeiros Passos no Jupyter

Um exemplo simples de uso do Jupyter Notebook seria a criação de uma célula de código para calcular a soma de dois números:

Código Python

``` python
a = 10
b = 20
print("A soma de a e b é:", a + b)
```

Este exemplo demonstra a simplicidade e interatividade que o Jupyter Notebook oferece, permitindo que você execute código Python célula por célula e veja os resultados imediatamente.

Em resumo, configuramos o ambiente necessário para trabalhar com Python e as principais bibliotecas instaladas, além da configuração do Jupyter Notebook.
