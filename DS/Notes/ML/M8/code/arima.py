import pandas as pd

data = {
    "Month": pd.date_range(start="2023-01-01", periods=12, freq="ME"),
    "Sales": [100,120,130,150,170,200,220,210,190,180,160,170]
}

df = pd.DataFrame(data)
df.set_index("Month", inplace=True)

print(df)

from statsmodels.tsa.arima.model import ARIMA
import matplotlib.pyplot as plt

# Train ARIMA
model = ARIMA(df['Sales'], order=(1,1,1))
model_fit = model.fit()

# Forecast next 3 months
forecast = model_fit.forecast(steps=3)

print("Forecast:")
print(forecast)

# Plot
plt.plot(df['Sales'], label="Original")
plt.plot(forecast, label="Forecast")
plt.legend()
plt.show()