# ProyectoFinalML
Clasificación de paises sudamericanos según sus niveles de emisión de CO₂

# ¿Cuál es el problema real?
Las emisiones de dióxido de carbono (CO₂) son uno de los principales factores responsables del cambio climático. En Sudamérica, la industrialización, la deforestación y el aumento del consumo energético han generado un crecimiento desigual en las emisiones de cada país.
Identificar y clasificar los países según su nivel de emisiones puede ayudar a diseñar estrategias regionales más efectivas para la reducción de gases contaminantes y el cumplimiento de metas ambientales internacionales.

# ¿Cuál será la clasificación?
El proyecto clasificará a los países en tres categorías de emisiones:
Bajo: emisiones menores a 10 millones de toneladas.
Medio: entre 10 y 100 millones de toneladas.
Alto: superiores a 100 millones de toneladas.

Variable objetivo: Nivel_emision (creada a partir de la columna CO2 emission (Tons)).

4) ¿Cuál es el dataset?
●	Nombre: CO2 emission by countries in South America
●	Fuente: Archivo en formato CSV con datos históricos de emisiones desde 1887.
●	Descripción: Contiene información sobre emisiones anuales de CO₂, población, área, densidad poblacional y otros indicadores para países sudamericanos.
●	Tamaño: 1.233 registros y 9 columnas.

# ¿Qué variables tiene?
Variables principales utilizadas para el modelo:
●	Country (país)
●	Year (año)
●	CO2 emission (Tons) (emisiones de CO₂, usada para crear la clase)
●	Population(2022) (población de referencia)
●	Area (área total del país)
●	Density(km2) (densidad poblacional)
●	% of World (porcentaje del área mundial)

# ¿Por qué un modelo ayudaría?
El modelo de clasificación permitirá:
●	Identificar patrones que explican por qué ciertos países tienen mayores emisiones.
●	Priorizar acciones ambientales según los grupos de riesgo.
●	Apoyar políticas públicas y compromisos internacionales de reducción de emisiones.
●	Generar visualizaciones útiles para la toma de decisiones sostenibles.
