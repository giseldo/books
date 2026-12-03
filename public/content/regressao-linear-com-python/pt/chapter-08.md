# Implementação Prática

Neste capítulo, exploraremos o processo de implementação de um modelo de regressão linear, desde a preparação dos dados até a construção e avaliação do modelo usando Python. Utilizaremos bibliotecas como NumPy e Scikit-learn para exemplificar a aplicação prática.

## 8.1 Preparação dos Dados

A preparação adequada dos dados é uma etapa crítica na construção de modelos de regressão linear. Assegurar que os dados estejam limpos e bem estruturados é fundamental para garantir resultados precisos e interpretáveis.

### Passos na Preparação dos Dados

1.  **Coleta de Dados:**

    - Obtenha os dados relevantes para o problema de regressão. Isso pode incluir dados de fontes públicas, bases de dados internas ou APIs.

2.  **Limpeza de Dados:**

    - *Remoção de Valores Ausentes:* Identifique e trate valores ausentes. Métodos comuns incluem remoção de linhas ou colunas com muitos valores ausentes, ou imputação de dados faltantes.

    - *Tratamento de Outliers:* Identifique e analise outliers. Dependendo do contexto, outliers podem ser removidos ou ajustados.

3.  **Feature Engineering:**

    - *Transformação de Variáveis:* Aplique transformações, como logaritmos ou normalização, para melhorar a linearidade e normalidade dos dados.

    - *Criação de Novas Variáveis:* Crie novas variáveis a partir de dados existentes para capturar melhor as relações subjacentes.

4.  **Divisão de Dados:**

    - Divida os dados em conjuntos de treinamento e teste para validar o desempenho do modelo. Uma divisão comum é 70% para treinamento e 30% para teste.

## 8.2 Implementação em Python usando NumPy

NumPy é uma biblioteca poderosa para computação numérica em Python, frequentemente usada para manipular arrays e realizar operações matemáticas.

### Passos para Implementação

**Definir Funções de Cálculo:** A função que calcula o coeficiente será criada manualmente.

``` python
import numpy as np

def estimate_coef(x, y):
# Número de observações
n = np.size(x)

# Médias de x e y
m_x, m_y = np.mean(x), np.mean(y)

# Cálculo dos coeficientes
SS_xy = np.sum(y*x) - n*m_y*m_x
SS_xx = np.sum(x*x) - n*m_x*m_x

beta_1 = SS_xy / SS_xx
beta_0 = m_y - beta_1*m_x

return (beta_0, beta_1)
```

**Construção do Modelo:**

``` python
# Conjunto de dados exemplo
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 3, 5, 6, 5])

# Estimativa dos coeficientes
b = estimate_coef(x, y)
print(f"Coeficientes estimados:\nIntercepto: {b[0]}\nCoeficiente: {b[1]}")
```

**Visualização dos Resultados:**

``` python
import matplotlib.pyplot as plt

def plot_regression_line(x, y, b):
# Predição dos valores de y
y_pred = b[0] + b[1]*x

# Gráfico de dispersão
plt.scatter(x, y, color="m", marker="o", s=30)

# Linha de regressão
plt.plot(x, y_pred, color="g")

# Rotulagem
plt.xlabel('x')
plt.ylabel('y')

# Mostra o gráfico
plt.show()

plot_regression_line(x, y, b)
```

## 8.3 Implementação em Python usando Scikit-learn

Scikit-learn é uma biblioteca robusta e amplamente utilizada para aprendizagem de máquina em Python. Ela fornece ferramentas simples e eficientes para análise de dados.

### Passos para Implementação

1.  **Importar Bibliotecas Necessárias:**

    ``` python
    from sklearn.linear_model import LinearRegression
    from sklearn.model_selection import train_test_split
    import numpy as np
    ```

2.  **Carregar e Dividir os Dados:**

    ``` python
    # Conjunto de dados exemplo
    x = np.array([1, 2, 3, 4, 5]).reshape(-1, 1)
    y = np.array([2, 3, 5, 6, 5])

    # Dividir os dados em conjuntos de treino e teste
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=0)
    ```

3.  **Treinar o Modelo:**

    ``` python
    # Criar um objeto de regressão linear
    regressor = LinearRegression()

    # Treinar o modelo
    regressor.fit(x_train, y_train)
    ```

4.  **Fazer Previsões:**

    ``` python
    # Fazer previsões com o conjunto de teste
    y_pred = regressor.predict(x_test)

    # Visualizar resultados
    plt.scatter(x_test, y_test, color='gray')
    plt.plot(x_test, y_pred, color='red', linewidth=2)
    plt.show()
    ```

5.  **Avaliar o Modelo:**

    ``` python
    from sklearn.metrics import mean_squared_error, r2_score

    # Calcular MSE e R2
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print(f"Erro Quadrático Médio: {mse}")
    print(f"Coeficiente de Determinação (R2): {r2}")
    ```
