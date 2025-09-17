import numpy as np
import matplotlib.pyplot as plt

# Crear una secuencia de años de 2005 a 2050
years = np.arange(2005, 2051)

# Datos exactos de residuos fotovoltaicos en toneladas para BNEF y ENTSO
residues_bnef_1 = [0.26, 0.52, 0.52, 0.52, 0.52, 0.78, 0.26, 0.78, 0.78, 0.52, 0.78, 1.04, 1.04, 0.78, 0.78, 1.04, 1.57, 2.36, 3.40, 4.45, 5.49, 7.07, 8.90, 10.99, 13.08, 15.70, 18.84, 21.72, 25.13, 28.53, 31.41, 34.81, 37.69, 40.31, 43.45, 46.07, 48.95, 51.57, 54.71, 58.63, 62.56, 67.27, 73.03, 78.79, 84.81, 90.83]
residues_entso_1 = [0.26, 0.52, 0.52, 0.52, 0.52, 0.52, 0.52, 0.78, 0.78, 0.78, 0.78, 0.78, 0.78, 0.78, 1.04, 1.04, 1.83, 2.35, 3.40, 4.45, 5.75, 7.32, 9.16, 10.99, 13.35, 16.23, 18.84, 21.98, 25.91, 29.05, 32.19, 35.07, 39.26, 43.19, 47.12, 51.30, 56.02, 61.51, 67.27, 74.60, 82.46, 92.14, 102.35, 113.61, 129.84, 141.09]

# Datos exactos para Regular Loss 2 y Early Loss 2
residues_bnef_2 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0.26, 1.04, 1.57, 2.61, 3.92, 6.28, 8.63, 12.04, 15.70, 19.89, 24.08, 27.74, 30.62, 32.19, 31.93, 30.10, 26.43, 22.25, 18.32, 15.70, 14.39, 14.65, 16.23, 18.84, 21.98, 26.17, 30.36, 35.60, 41.36, 47.38, 53.92, 60.99, 68.32, 75.65, 82.98, 90.05, 96.85]
residues_entso_2 = [0.26, 0.52, 0.52, 0.52, 0.52, 0.78, 0.78, 0.78, 0.78, 0.78, 1.30, 1.57, 2.87, 4.18, 6.28, 8.90, 12.04, 15.70, 19.89, 23.82, 27.48, 30.36, 32.19, 31.67, 29.58, 26.70, 22.51, 18.58, 15.96, 14.65, 15.18, 17.27, 20.15, 23.82, 29.31, 35.60, 42.40, 50.26, 59.42, 69.89, 81.15, 92.14, 104.71, 119.37, 132.98, 147.90]

# Crear la gráfica
plt.figure(figsize=(10, 6))
plt.plot(years, residues_bnef_1, '<', label='Regular Loss 1 - BNEF')
plt.plot(years, residues_entso_1, '--', label='Regular Loss 1 - ENTSO')
plt.plot(years, residues_bnef_2, 'o', label='Regular Loss 2 - BNEF')
plt.plot(years, residues_entso_2, '-', label='Regular Loss 2 - ENTSO')

# Configuración del gráfico
plt.xlabel("Año")
plt.ylabel("Residuos Fotovoltaicos (toneladasx10^3)")
plt.title("Evolución de Residuos Fotovoltaicos")
plt.legend()
plt.grid()

# Mostrar el gráfico
plt.show()

