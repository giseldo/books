# Case Studies

In this chapter, we explore several case studies that illustrate the practical application of linear regression to real-world problems. These examples highlight how linear regression can be used to solve complex problems across different domains.

## 12.1 Real Estate Price Prediction

Real estate price prediction is a common application of linear regression, where the goal is to predict the value of a property based on features such as location, size, and number of bedrooms.

### Problem Description

The price of a property can be influenced by several features. Linear regression can be used to quantify the relationship between these features and the price, enabling accurate predictions for new properties.

### Python Implementation

``` python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# Load sample data
data = pd.read_csv('house_prices.csv')
x = data[['area', 'bedrooms', 'bathrooms', 'location_score']]
y = data['price']

# Split the data
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=0)

# Train the model
model = LinearRegression()
model.fit(x_train, y_train)

# Make predictions
y_pred = model.predict(x_test)

# Model evaluation
mse = mean_squared_error(y_test, y_pred)
print(f'Mean Squared Error: {mse}')
```

### Results

The prediction results are evaluated using the Mean Squared Error (MSE). The lower the MSE, the better the model fits the data.

## 12.2 Market Trend Analysis

Market trend analysis is an application of linear regression used to forecast future behavior based on historical data.

### Problem Description

Companies frequently use linear regression to analyze trends in sales, stock prices, and other market metrics. By modeling these trends, businesses can make informed decisions about future strategies.

### Python Implementation

``` python
import numpy as np

# Sample data
dates = np.array([1, 2, 3, 4, 5]).reshape(-1, 1)  # Simplified for demonstration
sales = np.array([100, 150, 200, 250, 300])

# Linear regression model
trend_model = LinearRegression()
trend_model.fit(dates, sales)

# Future sales prediction
future_dates = np.array([6, 7, 8]).reshape(-1, 1)
future_sales_pred = trend_model.predict(future_dates)

print(f'Future Sales Predictions: {future_sales_pred}')
```

### Results

Linear regression enables companies to anticipate market shifts and adjust their strategies accordingly.

## 12.3 Sales Forecasting

Sales forecasting is crucial for business planning, enabling companies to allocate resources efficiently and optimize their operations.

### Problem Description

Forecasting future sales based on historical data helps companies manage inventory, plan production, and define marketing strategies.

### Python Implementation

``` python
import pandas as pd

# Load sample data
data = pd.read_csv('sales_data.csv')
x = data[['advertising', 'price', 'season']]
y = data['sales']

# Split the data
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=0)

# Train the model
sales_model = LinearRegression()
sales_model.fit(x_train, y_train)

# Make predictions
y_sales_pred = sales_model.predict(x_test)

# Model evaluation
sales_mse = mean_squared_error(y_test, y_sales_pred)
print(f'Sales Mean Squared Error: {sales_mse}')
```

### Results

The model helps forecast future sales based on advertising investments, pricing, and seasonality, supporting strategic planning.
