import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Definir los parámetros
media = 0
desviacion_estandar = 1
cantidad_muestras = 1000

# 2. Generar datos
datos = np.random.normal(loc=media, scale=desviacion_estandar, size=cantidad_muestras)

# 3. Crear la gráfica usando seaborn
plt.figure(figsize=(8, 6))
sns.histplot(datos, kde=True, bins=30, color='skyblue')

# 4. Añadir título y etiquetas
title = "Distribución Normal (μ={}, σ={})".format(media, desviacion_estandar)
plt.title(title)
plt.xlabel("Valor")
plt.ylabel("Densidad")

# 5. Mostrar la gráfica
plt.show()
