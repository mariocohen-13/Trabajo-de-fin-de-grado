import numpy as np
import matplotlib.pyplot as plt

# Datos actualizados de capacidad instalada del PNIEC
pniec_installed_power = np.array([
    19, 89, 364, 2940, 260, 500, 400, 300, 150, 7, 7, 9, 100, 800, 2361, 2698,
    3049, 6098, 5400, 8137, 17580, 3930, 3930, 3930, 3930, 3930, 3930, 3930,
    3930, 3930, 3930
] + [3930] * 15) * 0.995

years = np.arange(2005, 2051)

# Crear el gráfico de barras
fig, ax = plt.subplots(figsize=(10, 6))
ax.bar(years, pniec_installed_power, color='slateblue')
#ax.set_title("Capacidad fotovoltaica anual instalada según el PNIEC")
ax.set_xlabel("Año")
ax.set_ylabel("Capacidad instalada (MW)")
ax.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()
