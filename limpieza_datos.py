import pandas as pd

ruta = "https://github.com/thomaslorab/Fundamentos-de-programacion/raw/refs/heads/main/data_prueba.csv"

df = pd.read_csv(ruta)
print(df.head())

import streamlit as st

st.title("Limpieza de Datos")
st.write("En esta sección, vamos a cargar un conjunto de datos y realizar algunas operaciones de limpieza de datos.")
st.dataframe(df)