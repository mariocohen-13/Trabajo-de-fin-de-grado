import numpy as np
import matplotlib.pyplot as plt

# Años de análisis
years = np.arange(2005, 2051)
base_year = 2005

# Valor base de B y A
base_B = 48.24
base_A = 1.11e20

# Valor de referencia en 2005 con el parámetro base
base_value_2005 = base_A * np.exp(-base_year / base_B)

# Valores de B a comparar
B_values = {
    "B = 46": 46,
    "B = 48.24 (base)": 48.24,
    "B = 50": 50,
    "B = 52": 52,
    "B = 55": 55,
}

# Función ajustada con normalización
def normalized_mass_to_power(t, B, target_value_2005):
    A_adjusted = target_value_2005 / np.exp(-base_year / B)
    return A_adjusted * np.exp(-t / B)

# Calcular los valores y graficar
plt.figure(figsize=(10, 6))
for label, B in B_values.items():
    mpr = normalized_mass_to_power(years, B, base_value_2005)
    plt.plot(years, mpr, label=label)

plt.xlabel("Año")
plt.ylabel("Relación masa/potencia (toneladas/MW)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
