import numpy as np
import matplotlib.pyplot as plt

# Crear una secuencia de años de 2005 a 2050
years = np.arange(2005, 2051)

# Datos proporcionados
residues_bnef_regularloss1_alg = [0, 0, 0.02, 0.13, 0.77, 3.49, 11.59, 30.51, 68.14, 134.96, 244.09, 411.28, 654.64, 994.47, 1452.76, 2052.88, 2819.01, 3775.59, 4946.42, 6353.51, 8015.55, 9945.90, 12150.33, 14624.46, 17351.52, 20300.54, 23425.83, 26668.25, 29958.86, 33225.50, 36402.10, 39440.22, 42321.16, 45066.49, 47743.90, 50465.64, 53377.49, 56637.95, 60390.00, 64730.33, 69682.48, 75180.66, 81068.90, 87116.73, 93048.50, 98580.15]
residues_bnef_regularloss1_orig = [x * 1e3 for x in [0.26, 0.52, 0.52, 0.52, 0.52, 0.78, 0.26, 0.78, 0.78, 0.52, 0.78, 1.04, 1.04, 0.78, 0.78, 1.04, 1.57, 2.36, 3.40, 4.45, 5.49, 7.07, 8.90, 10.99, 13.08, 15.70, 18.84, 21.72, 25.13, 28.53, 31.41, 34.81, 37.69, 40.31, 43.45, 46.07, 48.95, 51.57, 54.71, 58.63, 62.56, 67.27, 73.03, 78.79, 84.81, 90.83]]

# Crear la gráfica
plt.figure(figsize=(10, 6))
plt.plot(years, residues_bnef_regularloss1_alg, 'o-', label='(Algoritmo propio)')
plt.plot(years, residues_bnef_regularloss1_orig, 's-', label='(Artículo de referencia)')

# Configuración del gráfico
plt.xlabel("Año", fontsize=15)
plt.ylabel("Residuos Fotovoltaicos (toneladas/MW)", fontsize=15)
#plt.title("Comparación del escenario ENTSO Regular Loss (1) ")
plt.legend()
plt.legend(fontsize=12)
plt.grid()

# Mostrar el gráfico
plt.show()
