import numpy as np
import matplotlib.pyplot as plt

years = np.arange(2005, 2051) #46 posiciones
entso_installed_power = np.array([19, 89, 364, 2940, 260, 500, 400, 300, 150, 7, 7, 9, 100, 800, 100, 1500, 1800, 2000, 2250, 2500, 3100, 3750, 4400, 5250, 6200, 7000, 2200] + [2147] * 19)  # Ejemplo simplificado
bnef_installed_power = np.array([19, 89, 364, 2940, 260, 500, 400, 300, 150, 7, 7, 9, 100, 800, 1000, 1500, 1700] + [2000] * 29)  # Ejemplo simplificado

# Cálculo de la capacidad acumulativa
entso_cumulative = np.cumsum(entso_installed_power)
bnef_cumulative = np.cumsum(bnef_installed_power)

# Conversión a GW (dividir por 1000 para pasar de MW a GW)
entso_cumulative_gw = entso_cumulative / 1000
bnef_cumulative_gw = bnef_cumulative / 1000

# Mostrar valores acumulados en 2030
print(f"Capacidad acumulada ENTSO en 2030: {entso_cumulative_gw[years.tolist().index(2030)]} GW")
print(f"Capacidad acumulada BNEF en 2030: {bnef_cumulative_gw[years.tolist().index(2030)]} GW")

plt.figure(figsize=(8, 5))
plt.plot(years, entso_cumulative_gw, label='ENTSO (Acumulado)', linestyle='--')
plt.plot(years, bnef_cumulative_gw, label='BNEF (Acumulado)', linestyle='-')
plt.axhline(47, color='r', linestyle=':', label='Objetivo ENTSO 2030 (47 GW)')
plt.axhline(26, color='b', linestyle=':', label='Objetivo BNEF 2030 (26 GW)')
plt.xlabel("Año")
plt.ylabel("Capacidad acumulada (GW)")
plt.title("Proyecciones acumulativas (ENTSO vs. BNEF)")
plt.legend()
plt.grid()
plt.show()
