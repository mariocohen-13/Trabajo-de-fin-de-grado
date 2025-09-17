import numpy as np
import matplotlib.pyplot as plt

# Crear una secuencia de años de 2005 a 2050
years = np.arange(2005, 2051)

# Datos proporcionados
residues_entso_regularloss2_alg = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0.26, 1134.96, 1978, 2967, 4945, 7252, 10220, 13846, 17802, 22088, 26374, 29670, 32308, 32967, 31978, 29670, 25714, 21429, 18132, 15824, 15495, 16484, 18791, 21758, 27038, 31319, 37912, 44505, 52088, 61648, 71868, 83736, 94945, 109120, 123330, 137430, 147800]
residues_entso_regularloss2_orig = [x * 1e3 for x in [0.26, 0.52, 0.52, 0.52, 0.52, 0.78, 0.78, 0.78, 0.78, 0.78, 1.30, 1.57, 2.87, 4.18, 6.28, 8.90, 12.04, 15.70, 19.89, 23.82, 27.48, 30.36, 32.19, 31.67, 29.58, 26.70, 22.51, 18.58, 15.96, 14.65, 15.18, 17.27, 20.15, 23.82, 29.31, 35.60, 42.40, 50.26, 59.42, 69.89, 81.15, 92.14, 104.71, 119.37, 132.98, 147.90]]

# Crear la gráfica
plt.figure(figsize=(10, 6))
plt.plot(years, residues_entso_regularloss2_alg, 'o-', label='(Algoritmo propio)')
plt.plot(years, residues_entso_regularloss2_orig, 's-', label='(Artículo de referencia)')

# Configuración del gráfico
plt.xlabel("Año")
plt.ylabel("Residuos Fotovoltaicos (toneladas/MW)")
#plt.title("Comparación del escenario ENTSO Regular Loss (2) ")
plt.legend()
plt.grid()

# Mostrar el gráfico
plt.show()
