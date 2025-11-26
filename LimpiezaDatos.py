#importamos librerias
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# Ruta al dataset
PATH = "Dataset/datos.csv"
data = pd.read_csv(PATH)

#Mostrar las primeras filas del dataset
print(data.shape)        # muestra cantidad filas y columnas
print(data.head())       # muestra las primeras 5 filas del dataset

# veamos las variables categóricas y las numericas
data.info()

#Datos faltantes dropna de pandas para eliminar esos datos faltantes
data.dropna(inplace=True)
data.info()

# Conteo de los niveles en las diferentes columnas categóricas
cols_cat = ['Country', 'Code', '% of World', 'Density(km2)']

for col in cols_cat:
    print(f'Columna {col}: {data[col].nunique()} subniveles')

# Validar las columnas numéricas
print(data.describe())


#Filas repetidas

print(f'Tamaño del set antes de eliminar las filas repetidas: {data.shape}')
data.drop_duplicates(inplace=True)
print(f'Tamaño dell set despues de eliminar las filas repetidas:  {data.shape}')

