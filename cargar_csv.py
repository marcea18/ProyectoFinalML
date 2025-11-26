import pandas as pd

# Cargar el archivo CSV
df = pd.read_csv('Dataset/datos.csv',
                 sep = ',')


# Mostrar las primeras filas
print(df.head())


