import numpy as np
import matplotlib.pyplot as plt

# Función Weibull
def weibull_failure_probability(alpha, T, t):
    return 1 - np.exp(-(t / T)**alpha)

# Relación masa-potencia
def mass_to_power_ratio(year, B):
    A = 1.11e20
    return A * np.exp(-year / B)

# Cálculo de necesidades de repotenciación
def calculate_repowering_needs(installed_power, years, alpha, T, T_2007_2008):
    repowering_needs = np.zeros_like(years, dtype=float)
    for j, year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > year:
                continue
            t_lifetime = T_2007_2008 if install_year in [2007, 2008] else T
            t = year - install_year
            failure_prob = weibull_failure_probability(alpha, t_lifetime, t + 1) - weibull_failure_probability(alpha, t_lifetime, t)
            repowering_needs[j] += installed_power[i] * failure_prob
    return repowering_needs

# Cálculo de masa de residuos con repotenciación
def pv_waste_mass(installed_power, years, alpha, T, T_2007_2008, B):
    waste_mass = np.zeros_like(years, dtype=float)
    for j, year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > year:
                continue
            t_lifetime = T_2007_2008 if install_year in [2007, 2008] else T
            t = year - install_year
            if t >= 0:
                failure_prob = weibull_failure_probability(alpha, t_lifetime, t + 1) - weibull_failure_probability(alpha, t_lifetime, t)
                waste_mass[j] += installed_power[i] * mass_to_power_ratio(year, B) * failure_prob
    return waste_mass

# Parámetros Weibull
weibull_params = {
    'RegularLoss-1': {'alpha': 5.3759, 'T': 30, 'T_2007_2008': 30},
    'RegularLoss-2': {'alpha': 5.3759, 'T': 30, 'T_2007_2008': 20},
}

# Años y potencia instalada original
years = np.arange(2005, 2051)
entso_installed_power = np.array([19, 89, 364, 2940, 260, 500, 400, 300, 150, 7, 7, 9, 100, 800, 100, 1500, 1800, 2000, 2250, 2500, 3100, 3750, 4400, 5250, 6200, 7000, 2200] + [2147] * 19) * 0.995
bnef_installed_power = np.array([19, 89, 364, 2940, 260, 500, 400, 300, 150, 7, 7, 9, 100, 800, 1000, 1500, 1700] + [2000] * 29) * 0.995

# Valores de B
B_values = [48.24, 48.87]
results = {B: {} for B in B_values}

for B in B_values:
    for scenario_name, params in weibull_params.items():
        # Repowering
        repower_entso = calculate_repowering_needs(entso_installed_power, years, params['alpha'], params['T'], params['T_2007_2008'])
        repower_bnef = calculate_repowering_needs(bnef_installed_power, years, params['alpha'], params['T'], params['T_2007_2008'])

        # Potencia ajustada
        adjusted_entso = entso_installed_power + repower_entso
        adjusted_bnef = bnef_installed_power + repower_bnef

        # Masa de residuos
        results[B][scenario_name] = {
            'ENTSO': pv_waste_mass(adjusted_entso, years, params['alpha'], params['T'], params['T_2007_2008'], B),
            'BNEF': pv_waste_mass(adjusted_bnef, years, params['alpha'], params['T'], params['T_2007_2008'], B),
        }

# Visualización
# fig, axs = plt.subplots(2, 1, figsize=(10, 12), sharex=True)

# RegularLoss-1
# for B in B_values:
#     axs[0].plot(years, results[B]['RegularLoss-1']['ENTSO'], '--', label=f"ENTSO B={B}")
#     axs[0].plot(years, results[B]['RegularLoss-1']['BNEF'], '-', label=f"BNEF B={B}")
# axs[0].set_title("Masa de residuos - RegularLoss-1 para diferentes valores de B")
# axs[0].set_ylabel("Toneladas")
# axs[0].legend()
# axs[0].grid()


# # RegularLoss-2
# for B in B_values:
#     axs[1].plot(years, results[B]['RegularLoss-2']['ENTSO'], '--', label=f"ENTSO B={B}")
#     axs[1].plot(years, results[B]['RegularLoss-2']['BNEF'], '-', label=f"BNEF B={B}")
# axs[1].set_title("Masa de residuos - RegularLoss-2 para diferentes valores de B")
# axs[1].set_xlabel("Año")
# axs[1].set_ylabel("Toneladas")
# axs[1].legend()
# axs[1].grid()

# plt.tight_layout()

fig, ax = plt.subplots(figsize=(10, 6))

for B in B_values:
    ax.plot(years, results[B]['RegularLoss-2']['ENTSO'], '--', label=f"{scenario_name} ENTSO")
    ax.plot(years, results[B]['RegularLoss-2']['BNEF'], '--', label=f"{scenario_name} BNEF")


ax.set_xlabel("Año")
ax.set_ylabel("Masa de residuos (toneladas)")
ax.legend()
ax.grid()

plt.tight_layout()
plt.show()

