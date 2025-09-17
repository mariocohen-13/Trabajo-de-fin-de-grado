import numpy as np
import matplotlib.pyplot as plt

# Crear una secuencia de años de 2005 a 2050
years = np.arange(2005, 2051)

# Datos proporcionados
residues_bnef_2_scaled = [x * 1e-3 for x in [0, 0, 0.02, 0.38, 4.10, 23.38, 84.65, 230.56, 520.58, 1030.59, 1850.98, 3082.59, 4829.30, 7185.81, 10219.43, 13944.96, 18294.09, 23083.48, 27990.97, 32554.21, 36209.31, 38382.71, 38634.03, 36819.52, 33214.84, 28523.12, 23723.89, 19793.83, 17416.05, 16821.69, 17837.55, 20085.00, 23192.59, 26912.49, 31126.80, 35798.79, 40923.41, 46496.80, 52499.96, 58888.29, 65583.35, 72467.52, 79383.17, 86138.66, 92521.49, 98317.99]]
residues_bnef_2 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0.26, 1.04, 1.57, 2.61, 3.92, 6.28, 8.63, 12.04, 15.70, 19.89, 24.08, 27.74, 30.62, 32.19, 31.93, 30.10, 26.43, 22.25, 18.32, 15.70, 14.39, 14.65, 16.23, 18.84, 21.98, 26.17, 30.36, 35.60, 41.36, 47.38, 53.92, 60.99, 68.32, 75.65, 82.98, 90.05, 96.85]

# Crear la gráfica
plt.figure(figsize=(10, 6))
plt.plot(years, residues_bnef_2_scaled, 'o-', label='residues_bnef_2 (Algoritmo propio)')
plt.plot(years, residues_bnef_2, 's-', label='residues_bnef_2 (Original)')

# Configuración del gráfico
plt.xlabel("Año")
plt.ylabel("Residuos Fotovoltaicos")
plt.title("Comparación de Datos de BNEF 2 con B=48.87")
plt.legend()
plt.grid()

# Mostrar el gráfico
plt.show()
