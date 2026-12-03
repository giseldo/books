# Estudos de Caso

Neste capítulo, exploraremos alguns estudos de caso que ilustram a aplicação prática da regressão linear em problemas do mundo real. Esses exemplos destacam como a regressão linear pode ser usada para resolver problemas complexos em diferentes áreas.

## 12.1 Previsão de Preços de Imóveis

A previsão de preços de imóveis é uma aplicação comum da regressão linear, onde o objetivo é prever o valor de um imóvel com base em características como localização, tamanho e número de quartos.

### Descrição do Problema

O preço de um imóvel pode ser influenciado por várias características. A regressão linear pode ser usada para quantificar a relação entre essas características e o preço, permitindo previsões precisas para novos imóveis.

### Implementação em Python

``` python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# Carregar dados de exemplo
data = pd.read_csv('house_prices.csv')
x = data[['area', 'bedrooms', 'bathrooms', 'location_score']]
y = data['price']

# Dividir os dados
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=0)

# Treinar o modelo
model = LinearRegression()
model.fit(x_train, y_train)

# Fazer previsões
y_pred = model.predict(x_test)

# Avaliação do modelo
mse = mean_squared_error(y_test, y_pred)
print(f'Erro Quadrático Médio: {mse}')
```

### Resultados

Os resultados da previsão são avaliados usando o erro quadrático médio (MSE). Quanto menor o MSE, melhor o modelo se ajusta aos dados.

## 12.2 Análise de Tendências de Mercado

A análise de tendências de mercado é uma aplicação de regressão linear usada para prever comportamentos futuros com base em dados históricos.

### Descrição do Problema

As empresas frequentemente usam regressão linear para analisar tendências em vendas, preços de ações e outras métricas de mercado. Ao modelar essas tendências, as empresas podem tomar decisões informadas sobre estratégias futuras.

### Implementação em Python

``` python
import numpy as np

# Dados de exemplo
dates = np.array([1, 2, 3, 4, 5]).reshape(-1, 1)  # Simplificação para demonstração
sales = np.array([100, 150, 200, 250, 300])

# Modelo de regressão linear
trend_model = LinearRegression()
trend_model.fit(dates, sales)

# Predição de vendas futuras
future_dates = np.array([6, 7, 8]).reshape(-1, 1)
future_sales_pred = trend_model.predict(future_dates)

print(f'Previsões de Vendas Futuras: {future_sales_pred}')
```

### Resultados

A regressão linear permite que as empresas antecipem mudanças no mercado e ajustem suas estratégias de acordo.

## 12.3 Previsão de Vendas

A previsão de vendas é crucial para o planejamento de negócios, permitindo que as empresas aloque recursos eficientemente e otimize suas operações.

### Descrição do Problema

Prever as vendas futuras com base em dados históricos ajuda as empresas a gerenciar estoques, planejar a produção e definir estratégias de marketing.

### Implementação em Python

``` python
import pandas as pd

# Carregar dados de exemplo
data = pd.read_csv('sales_data.csv')
x = data[['advertising', 'price', 'season']]
y = data['sales']

# Dividir os dados
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=0)

# Treinar o modelo
sales_model = LinearRegression()
sales_model.fit(x_train, y_train)

# Fazer previsões
y_sales_pred = sales_model.predict(x_test)

# Avaliação do modelo
sales_mse = mean_squared_error(y_test, y_sales_pred)
print(f'Erro Quadrático Médio das Vendas: {sales_mse}')
```

### Resultados

O modelo ajuda a prever as vendas futuras com base em investimentos em publicidade, preços e sazonalidade, auxiliando no planejamento estratégico.
