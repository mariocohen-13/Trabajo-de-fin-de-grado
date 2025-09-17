import numpy as np
import matplotlib.pyplot as plt

# --- Funciones base ---

def weibull_failure_probability(alpha, T, t):
    """Función de falla acumulada Weibull."""
    return 1 - np.exp(-(t / T)**alpha)

def mass_to_power_ratio(year, A=1.11e20, B=48.24):
    """Relación masa/potencia según el año de instalación."""
    return A * np.exp(-year / B)

def calculate_repowering_needs(installed_power, years, alpha, T):
    """Calcula la repotenciación necesaria por año según Weibull."""
    repowering = np.zeros_like(years, dtype=float)
    for j, year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > year:
                continue
            t = year - install_year
            dp = weibull_failure_probability(alpha, T, t + 1) - weibull_failure_probability(alpha, T, t)
            repowering[j] += installed_power[i] * dp
    return repowering

def pv_waste_mass(installed_power, years, alpha, T):
    """Calcula la masa de residuos anuales con base en la potencia instalada y la probabilidad de fallo."""
    waste_mass = np.zeros_like(years, dtype=float)
    for j, current_year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > current_year:
                continue
            t = current_year - install_year
            failure_prob = weibull_failure_probability(alpha, T, t + 1) - weibull_failure_probability(alpha, T, t)
            waste_mass[j] += installed_power[i] * mass_to_power_ratio(install_year) * failure_prob
    return waste_mass

# --- Datos de entrada ---

# Años del estudio
years = np.arange(2005, 2051)

# Potencia instalada ENTSO
installed_power = np.array(
    [19, 89, 364, 2940, 260, 500, 400, 300, 150, 7, 7, 9, 100, 800, 100, 1500, 1800, 2000, 2250, 
    2500, 3100, 3750, 4400, 5250, 6200, 7000, 2200] + [2147] * 19)

#Potencia instalada BNEF
#installed_power = np.array([19, 89, 364, 2940, 260, 500, 400, 300, 150, 7, 7, 9, 100, 800, 1000, 1500, 1700] + [2000] * 29) * 0.995

for i in range(len(years)):
    if years[i] > 2030:
        installed_power[i] = installed_power[i - 1] + 2000  # 2 GW/año

# Valores de α a evaluar
alpha_values = [1.5, 2.4928, 3.5, 5.3759, 6.0]
T = 30  # Vida útil media asumida

# --- Cálculo del análisis de sensibilidad ---

waste_alpha_repowering = {}

for alpha in alpha_values:
    repowering = calculate_repowering_needs(installed_power, years, alpha, T)
    adjusted_power = installed_power + repowering
    waste_alpha_repowering[f"α = {alpha}"] = pv_waste_mass(adjusted_power, years, alpha, T)

# --- Visualización ---

plt.figure(figsize=(10, 6))
for label, waste in waste_alpha_repowering.items():
    plt.plot(years, waste, label=label)

#plt.title("Análisis de sensibilidad del parámetro α (con repotenciación incluida)")
plt.xlabel("Año", fontsize=16)
plt.ylabel("Masa de residuos (toneladas)", fontsize=16)
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend(fontsize=16)
plt.tight_layout()
plt.show()
