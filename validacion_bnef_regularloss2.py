import numpy as np
import matplotlib.pyplot as plt

# Crear una secuencia de años de 2005 a 2050
years = np.arange(2005, 2051)

# Datos proporcionados

residues_bnef_regularloss2_alg = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0.26, 1134.96, 1978, 2967, 4945, 7252, 10220, 13846, 17802, 22088, 26374, 29670, 32308, 32967, 31978, 29670, 25714, 21429, 18132, 15824, 15495, 16484, 18791, 21758, 25385, 29670, 34615, 40220, 46154, 52418, 60000, 67912, 75165, 83736, 92637, 100880, 107800]

residues_bnef_regularloss2_orig = [x * 1e3 for x in [0, 0, 0, 0, 0, 0, 0, 0, 0, 0.26, 1.04, 1.57, 2.61, 3.92, 6.28, 8.63, 12.04, 15.70, 19.89, 24.08, 27.74, 30.62, 32.19, 31.93, 30.10, 26.43, 22.25, 18.32, 15.70, 14.39, 14.65, 16.23, 18.84, 21.98, 26.17, 30.36, 35.60, 41.36, 47.38, 53.92, 60.99, 68.32, 75.65, 82.98, 90.05, 96.85]]

# Crear la gráfica
plt.figure(figsize=(10, 6))
plt.plot(years, residues_bnef_regularloss2_alg, 'o-', label='(Algoritmo propio)')
plt.plot(years, residues_bnef_regularloss2_orig, 's-', label='(Artículo de referencia)')

# Configuración del gráfico
plt.xlabel("Año")
plt.ylabel("Residuos Fotovoltaicos (toneladas/MW)")
#plt.title("Comparación del escenario BNEF Regular Loss (2) ")
plt.legend()
plt.grid()

# Mostrar el gráfico
plt.show()
