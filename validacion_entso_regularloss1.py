import numpy as np
import matplotlib.pyplot as plt

# Crear una secuencia de años de 2005 a 2050
years = np.arange(2005, 2051)

# Datos proporcionados
residues_entso_regularloss1_alg = [0, 0, 0.02, 0.13, 0.77, 3.49, 11.59, 30.51, 68.14, 134.96, 244.09, 411.28, 654.64, 994.47, 1452.76, 2052.82, 2818.60, 3773.93, 4941.64, 6342.46, 7993.44, 9906.27, 12085.21, 14525.29, 17210.73, 20114.44, 23198.80, 26418.49, 29725.18, 33074.42, 36435.22, 39801.47, 43203.92, 46720.00, 50478.82, 54657.92, 59469.82, 65137.74, 71862.56, 79785.91, 88955.63, 99300.86, 110621.75, 122596.20, 134801.98, 146750.07]
residues_entso_regularloss1_orig = [x * 1e3 for x in [0.26, 0.52, 0.52, 0.52, 0.52, 0.52, 0.52, 0.78, 0.78, 0.78, 0.78, 0.78, 0.78, 0.78, 1.04, 1.04, 1.83, 2.35, 3.40, 4.45, 5.75, 7.32, 9.16, 10.99, 13.35, 16.23, 18.84, 21.98, 25.91, 29.05, 32.19, 35.07, 39.26, 43.19, 47.12, 51.30, 56.02, 61.51, 67.27, 74.60, 82.46, 92.14, 102.35, 113.61, 129.84, 141.09]]

# Crear la gráfica
plt.figure(figsize=(10, 6))
plt.plot(years, residues_entso_regularloss1_alg, 'o-', label='(Algoritmo propio)')
plt.plot(years, residues_entso_regularloss1_orig, 's-', label='(Artículo de referencia)')

# Configuración del gráfico
plt.xlabel("Año", fontsize=15)
plt.ylabel("Residuos Fotovoltaicos (toneladas/MW)", fontsize=15)
#plt.title("Comparación del escenario ENTSO Regular Loss (1) ")
plt.legend()
plt.legend(fontsize=12)
plt.grid()

# Opcional: aumentar tamaño de ticks

# Mostrar el gráfico
plt.show()
