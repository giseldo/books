# Fundamentos Matemáticos

## 3.1 A linguagem como problema matemático

Para que uma máquina possa processar linguagem, é necessário traduzir texto em representações matemáticas. A linguagem humana, com sua riqueza de nuances, ambiguidades e estruturas complexas, não é diretamente interpretável por algoritmos matemáticos. portanto, uma das primeiras tarefas na construção de um LLM é criar representações numéricas adequadas.

O texto é transformado em números através de um processo chamado tokenização, onde palavras, subpalavras ou caracteres são mapeados para inteiros. Esses inteiros são então convertidos em vetores densos de números reais através de camadas de embedding. Cada token recebe um vetor associado que captura certas propriedades semânticas e sintáticas desse token.

## 3.2 Espaços Vetoriais e Embeddings

Um conceito central nos LLMs é o de espaço vetorial. Cada palavra, após o processamento pelo modelo, existe como um ponto — ou mais precisamente, como um vetor — em um espaço de alta dimensionalidade. A dimensionalidade desses espaços varia, mas comumente está na ordem de centenas ou milhares de dimensões. A dimensão refere-se ao número de valores independentes que definem cada vetor.

A magia dos embeddings reside no fato de que relações semânticas entre palavras são refletidas como relações geométricas entre seus vetores. Se você pegar o vetor da palavra “rei”, subtrair o vetor de “homem” e adicionar o vetor de “mulher”, obterá um vetor muito próximo do vetor de “rainha”. Essa propriedade, conhecida como analogia aritmética de word2vec, demonstra que os embeddings capturam relações semânticas de forma quantificável.

## 3.3 Probabilidade e Previsão

No coração de todo modelo de linguagem está o princípio da probabilidade condicional. Dado uma sequência de tokens anteriores, o modelo calcula a probabilidade de cada token possível do vocabulário ser o próximo. Matematicamente, se denotarmos uma sequência de tokens como $x_1, x_2, \ldots, x_t$, o modelo calcula $P(x_{t+1} \mid x_1, x_2, \ldots, x_t)$.

Essa distribuição de probabilidade é calculada através de múltiplas camadas de transformação neural, cada uma processando a representação intermediária da sequência e refinando-a progressivamente. Durante o treinamento, o modelo ajusta seus parâmetros para maximizar a probabilidade dos tokens reais que aparecem no texto de treinamento.

A saída final do modelo é tipicamente uma distribuição de probabilidade sobre todo o vocabulário. Durante a geração de texto, diferentes estratégias de amostragem podem ser usadas para selecionar o próximo token, desde a escolha determinística do token mais provável até métodos estocásticos que introduzemvariabilidade criativa.

## 3.4 Funções de Ativação e Normalização

As redes neurais que compõem os LLMs utilizam diversas funções matemáticas para transformar dados entre camadas. As funções de ativação, como ReLU (Rectified Linear Unit), GELU (Gaussian Error Linear Unit) e SwiGLU, introduzem não-linearidades que permitem ao modelo aprender relações complexas entre entrada e saída.

A normalização é outro componente crucial. Técnicas como Layer Normalization e RMS Normalization estabilizam o treinamento ao garantir que os valores intermediários mantenham magnitudes adequadas, evitando problemas numéricos que poderiam dificultar ou impossibilitar o aprendizado.

## 3.5 Dimensões: a ferramenta de depuração mais útil

Considere um lote $X\in\mathbb{R}^{B\times T\times d}$, em que $B$ é o tamanho do lote, $T$ é o número de tokens e $d$ é a dimensão do modelo. Uma projeção linear com $W\in\mathbb{R}^{d\times d_k}$ produz $XW\in\mathbb{R}^{B\times T\times d_k}$. Acompanhar essas dimensões permite detectar uma grande classe de erros antes mesmo de executar o programa.

O produto escalar mede compatibilidade: $q\cdot k=\sum_i q_i k_i$. Na atenção, produtos maiores indicam que uma consulta e uma chave estão mais alinhadas. Já a *softmax* transforma um vetor de escores $z$ em probabilidades $p_i=e^{z_i}/\sum_j e^{z_j}$. Subtrair $\max(z)$ antes da exponenciação preserva o resultado e melhora a estabilidade numérica.

> **Exemplo rápido**
>
> Para os logits $[2,1,0]$, a softmax atribui mais probabilidade ao primeiro item, mas mantém probabilidade positiva para os demais. Somar a mesma constante a todos os logits não altera essa distribuição. Verifique essa propriedade algebricamente ou com `torch.softmax`.

## 3.6 Regra da cadeia e retropropagação

Uma rede é uma composição de funções. Se $z=Wx+b$, $a=f(z)$ e $L=g(a)$, a influência de $W$ sobre a perda é obtida pela regra da cadeia:

$$
\frac{\partial L}{\partial W}
=\frac{\partial L}{\partial a}
\frac{\partial a}{\partial z}
\frac{\partial z}{\partial W}.
$$

A retropropagação percorre o grafo computacional no sentido inverso, reutilizando derivadas intermediárias. Bibliotecas de diferenciação automática registram as operações do forward e calculam produtos vetor-Jacobiano; elas não “descobrem” a matemática, mas automatizam sua aplicação.

``` python
import torch

w = torch.tensor(2.0, requires_grad=True)
x = torch.tensor(3.0)
y = w * x
loss = (y - 5) ** 2
loss.backward()
print(w.grad)  # 2 * (w*x - 5) * x = 6
```

O sinal do gradiente indica a direção de crescimento local da perda; o otimizador caminha na direção oposta. Gradiente zero pode representar um mínimo, um ponto plano, saturação de uma ativação ou um caminho desconectado do grafo. Por isso, inspecionar apenas a perda não basta.

## 3.7 Entropia cruzada e divergência entre distribuições

Para uma distribuição verdadeira $p$ e uma aproximação $q$, a entropia cruzada é $H(p,q)=-\sum_i p_i\log q_i$. Quando o alvo é um único token, somente o logaritmo da probabilidade desse token contribui. A divergência de Kullback–Leibler satisfaz $D_{KL}(p\Vert q)=H(p,q)-H(p)$; se $p$ é fixo, minimizar entropia cruzada também minimiza essa divergência.

> **KL não é distância**
>
> $D_{KL}(p\Vert q)$ não é simétrica e não obedece, em geral, à desigualdade triangular. Ela quantifica informação perdida ao usar $q$ no lugar de $p$, não uma distância geométrica comum.
