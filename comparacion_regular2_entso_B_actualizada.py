import numpy as np
import matplotlib.pyplot as plt

# Crear una secuencia de años de 2005 a 2050
years = np.arange(2005, 2051)

# Datos proporcionados
residues_entso_2_scaled = [x * 1e-3 for x in [0, 0, 0.02, 0.38, 4.10, 23.38, 84.65, 230.56, 520.58, 1030.59, 1850.98, 3082.59, 4829.30, 7185.81, 10219.43, 13944.91, 18293.68, 23081.82, 27986.20, 32543.16, 36187.21, 38343.07, 38568.92, 36720.35, 33074.06, 28337.03, 23496.85, 19544.07, 17182.38, 16670.62, 17870.67, 20446.25, 24075.34, 28566.00, 33861.73, 39991.07, 47015.74, 54996.59, 63972.53, 73943.87, 84856.50, 96587.71, 108936.02, 121618.13, 134274.98, 146487.91]]
residues_entso_2 = [0.26, 0.52, 0.52, 0.52, 0.52, 0.78, 0.78, 0.78, 0.78, 0.78, 1.30, 1.57, 2.87, 4.18, 6.28, 8.90, 12.04, 15.70, 19.89, 23.82, 27.48, 30.36, 32.19, 31.67, 29.58, 26.70, 22.51, 18.58, 15.96, 14.65, 15.18, 17.27, 20.15, 23.82, 29.31, 35.60, 42.40, 50.26, 59.42, 69.89, 81.15, 92.14, 104.71, 119.37, 132.98, 147.90]

# Crear la gráfica
plt.figure(figsize=(10, 6))
plt.plot(years, residues_entso_2_scaled, 'o-', label='residues_entso_2 (Algoritmo propio)')
plt.plot(years, residues_entso_2, 's-', label='residues_entso_2 (Original)')

# Configuración del gráfico
plt.xlabel("Año")
plt.ylabel("Residuos Fotovoltaicos")
plt.title("Comparación de Datos de ENTSO 2 con B=48.87")
plt.legend()
plt.grid()

# Mostrar el gráfico
plt.show()
