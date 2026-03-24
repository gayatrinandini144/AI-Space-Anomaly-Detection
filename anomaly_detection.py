import pandas as pd
from sklearn.ensemble import IsolationForest

data = pd.read_csv("data/telemetry.csv")

features = data[['temperature','voltage','vibration']]

model = IsolationForest(contamination=0.2)

data['anomaly'] = model.fit_predict(features)

data['anomaly'] = data['anomaly'].apply(lambda x: 1 if x==-1 else 0)

print(data)