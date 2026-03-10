from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import numpy as np

x = np.array([[1000], [1500], [2000], [2500], [3000]])
y = np.array([30, 45, 60, 75, 90])
x_train,x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(x_train, y_train)
y_pred = model.predict(x_test)
mse = mean_squared_error(y_test, y_pred)
print("Mean Squared Error:", mse)
area = float(input("Enter area in sq ft:"))
predicted_price = model.predict([[area]])
print("Predicted Price (in lakhs):", predicted_price[0])