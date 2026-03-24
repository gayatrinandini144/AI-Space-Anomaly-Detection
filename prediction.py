import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.read_csv("data/telemetry.csv")

X = data[['time']]
y = data['temperature']

model = LinearRegression()

model.fit(X,y)

future = [[11],[12],[13]]

prediction = model.predict(future)

print(prediction)