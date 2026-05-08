import pandas as pd

data = {
    "Month": pd.date_range(start="2023-01-01", periods=36, freq="ME"),
    "Sales": [
        100, 120, 130, 150, 170, 200, 220, 210, 190, 180, 160, 170,
        120, 140, 150, 170, 190, 220, 240, 230, 210, 200, 180, 190,
        150, 170, 180, 200, 220, 250, 270, 260, 240, 230, 210, 220
    ]
}

df = pd.DataFrame(data)
df.set_index("Month", inplace=True)

df = df.asfreq("ME")

print(df)


from statsmodels.tsa.statespace.sarimax import SARIMAX
import matplotlib.pyplot as plt

model = SARIMAX(
    df['Sales'],
    order=(1,1,1),
    seasonal_order=(1,1,1,12)
)

model_fit = model.fit()

forecast = model_fit.forecast(steps=3)

print(forecast)

# Plot
plt.plot(df['Sales'], label="Original")
plt.plot(forecast, label="Forecast")
plt.legend()
plt.show()