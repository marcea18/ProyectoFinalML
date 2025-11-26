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

#Generar gráficas individuales pues las vbles numéricas están en rangos diferentes (Outliers)

cols_num = ['Calling Code', 'Year', 'CO2 emission (Tons)', 'Population(2022)', 'Area']

fig, ax = plt.subplots(nrows=5, ncols=1, figsize=(8,30))
fig.subplots_adjust(hspace=0.5)

for i, col in enumerate(cols_num):
    sns.boxplot(x=col, data=data, ax=ax[i])
    ax[i].set_title(col)

plt.show()

# Errores tipográficos en variables categóricas
cols_cat= ['Country', 'Code', '% of World', 'Density(km2)']

fig, ax = plt.subplots(nrows=4, ncols=1, figsize=(5,30))
fig.subplots_adjust(hspace=1)

for i, col in enumerate(cols_cat):
    sns.countplot(x=col, data=data, ax=ax[i])
    ax[i].set_title(col)
    ax[i].set_xticklabels(ax[i].get_xticklabels(),rotation=30)

plt.show()

PATH = "Dataset/datos_clean.csv"
data.to_csv(PATH, index=False)
