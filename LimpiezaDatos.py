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



