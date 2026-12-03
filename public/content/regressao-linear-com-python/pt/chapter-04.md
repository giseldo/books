# Fundamentos Matemáticos

## 4.1 Conceito de Variáveis Independentes e Dependentes

Na regressão linear, as variáveis desempenham papéis distintos e são categorizadas como independentes e dependentes:

- **Variável Dependente (Resposta):** É a variável que queremos prever ou explicar. No contexto da regressão, ela é representada por $y$.

- **Variáveis Independentes (Preditoras):** São as variáveis que utilizamos para fazer previsões sobre a variável dependente. Elas são representadas por $x_1, x_2, \ldots, x_n$. A premissa é que essas variáveis influenciam diretamente o valor de $y$.

A relação entre as variáveis é expressa por uma equação linear, onde o valor de $y$ é calculado com base nas variáveis independentes.

## 4.2 Função Linear e Equação de Reta

A função linear é uma expressão matemática que descreve uma linha reta. Na forma mais simples, para uma única variável independente, a equação da reta é:

$$
y = \beta_0 + \beta_1x
$$

Onde:

- $\beta_0$ é o intercepto, que representa o ponto onde a linha cruza o eixo $y$.

- $\beta_1$ é o coeficiente angular, que indica a inclinação da linha, ou seja, como $y$ varia quando $x$ varia.

Para múltiplas variáveis independentes, a equação se expande para:

$$
y = \beta_0 + \beta_1x_1 + \beta_2x_2 + \cdots + \beta_nx_n
$$

Essa equação representa um hiperplano no espaço de dimensões n, onde cada coeficiente $\beta$ influencia a forma do hiperplano.

## 4.3 O Método dos Mínimos Quadrados

O método dos mínimos quadrados é uma técnica utilizada para estimar os coeficientes $\beta$ que minimizam a soma dos quadrados das diferenças entre os valores observados $y_i$ e os valores previstos $\hat{y}_i$:

$$
\textit{Soma dos Quadrados dos Resíduos (SSR)} = \sum_{i=1}^{m} (y_i - \hat{y}_i)^2
$$

Onde:

- $y_i$ é o valor observado,

- $\hat{y}_i$ é o valor previsto pela equação de regressão.

O objetivo é encontrar os valores de $\beta$ que minimizam a SSR, levando à melhor linha de ajuste. A solução para este problema de otimização é dada pela fórmula:

$$
\beta = (X^TX)^{-1}X^Ty
$$

Onde $X$ é a matriz dos dados com termos constantes, $X^T$ é a transposta de $X$, e $y$ é o vetor de resultados.

## 4.4 Coeficientes de Regressão e Interpretação

Os coeficientes de regressão são fundamentais para interpretar o modelo linear. Cada coeficiente $\beta_i$ representa a mudança esperada na variável dependente $y$ para uma unidade de mudança na variável independente $x_i$, mantendo todas as outras variáveis constantes.

- **Intercepto ($\beta_0$):** Indica o valor esperado de $y$ quando todas as variáveis independentes são zero.

- **Coeficientes ($\beta_i$):** Representam a inclinação do plano em relação a cada variável independente. Um coeficiente positivo sugere que um aumento na variável independente levará a um aumento em $y$, enquanto um coeficiente negativo sugere o contrário.

É importante analisar a significância estatística de cada coeficiente, muitas vezes usando testes t, para determinar se a relação entre as variáveis é significativa ou se ocorre por acaso.
