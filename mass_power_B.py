import numpy as np
import matplotlib.pyplot as plt

years = np.arange(2005, 2051)
t = years 

# Parámetro A constante
A = 1.11e20  # toneladas/MW

# Diferentes valores de B para el análisis
B_values = {
    "B = 46": 46,
    "B = 48.24 (base)": 48.24,
    "B = 50": 50,
    "B = 52": 52,
    "B = 55": 55,
}

# Función mass-to-power
def mass_to_power(t, A, B):
    return A * np.exp(-t / B)

# Graficar para distintos valores de B
plt.figure(figsize=(10, 6))
for label, B in B_values.items():
    plt.plot(years, mass_to_power(t, A, B), label=label)

print("Año\tMPR (toneladas/MW)")
for t in years:
    t = 2005
    mpr = A * np.exp(-t / B)
    print(f"{years}\t{mpr:.2f}")

plt.title("Evolución de la relación masa/potencia con distintos valores de B")
plt.xlabel("Año")
plt.ylabel("Relación masa/potencia (toneladas/MW)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
