import streamlit as st
import pandas as pd
from sklearn.ensemble import IsolationForest

st.title("AI Space Mission Monitoring")

data = pd.read_csv("data/telemetry.csv")

st.write("Telemetry Data")

st.dataframe(data)

features = data[['temperature','voltage','vibration']]

model = IsolationForest(contamination=0.2)

data['anomaly'] = model.fit_predict(features)

data['anomaly'] = data['anomaly'].apply(lambda x: "Anomaly" if x==-1 else "Normal")

st.write("Detection Result")

st.dataframe(data)

st.line_chart(data[['temperature','voltage','vibration']])