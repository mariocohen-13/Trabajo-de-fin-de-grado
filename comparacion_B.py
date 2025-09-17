import numpy as np
import matplotlib.pyplot as plt

# Parámetros Weibull y relación masa-potencia
def weibull_failure_probability(alpha, T, t):
    """Función de falla acumulada Weibull."""
    return 1 - np.exp(-(t / T)**alpha)

def mass_to_power_ratio(year, B):
    """Relación masa-potencia ajustada para diferentes valores de B."""
    A = 1.11e20  # Ajuste de constantes basado en observaciones del documento
    return A * np.exp(-year / B)

# Parámetros Weibull ajustados
weibull_params = {
    'RegularLoss-1': {'alpha': 5.3759, 'T': 30, 'T_2007_2008': 30},
    'RegularLoss-2': {'alpha': 5.3759, 'T': 30, 'T_2007_2008': 20},
}

def pv_waste_mass(installed_power, years, alpha, T, T_2007_2008, B):
    """Calcula la masa de residuos anuales basada en Weibull y B variable."""
    waste_mass = np.zeros_like(years, dtype=float)
    boom_years = [2007, 2008]
    
    for j, year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > year:
                continue
            t_lifetime = T_2007_2008 if install_year in boom_years else T
            t = year - install_year
            if t >= 0:
                failure_prob = (weibull_failure_probability(alpha, t_lifetime, t + 1) -
                                weibull_failure_probability(alpha, t_lifetime, t))
                waste_mass[j] += installed_power[i] * mass_to_power_ratio(year, B) * failure_prob
    return waste_mass

# Datos de potencia anual instalada (MW) con posible ajuste después de 2030
years = np.arange(2005, 2051)
entso_installed_power = np.array([19, 89, 364, 2940, 260, 500, 400, 300, 150, 7, 7, 9, 100, 800, 100, 1500, 1800, 2000, 2250, 2500, 3100, 3750, 4400, 5250, 6200, 7000, 2200] + [2147] * 19) 
bnef_installed_power = np.array([19, 89, 364, 2940, 260, 500, 400, 300, 150, 7, 7, 9, 100, 800, 1000, 1500, 1700] + [2000] * 29) 

# Cálculo de desechos para cada escenario y valores de B
B_values = [48.24, 48.87]
results = {B: {} for B in B_values}
for B in B_values:
    for scenario_name, params in weibull_params.items():
        results[B][scenario_name] = {
            'ENTSO': pv_waste_mass(entso_installed_power, years, params['alpha'], params['T'], params['T_2007_2008'], B),
            'BNEF': pv_waste_mass(bnef_installed_power, years, params['alpha'], params['T'], params['T_2007_2008'], B),
        }

# Generar gráficos
fig, axs = plt.subplots(2, 1, figsize=(10, 12), sharex=True)

# Comparación para RegularLoss-1
for B in B_values:
    axs[0].plot(years, results[B]['RegularLoss-1']['ENTSO'], label=f"ENTSO B={B}", linestyle='--')
    axs[0].plot(years, results[B]['RegularLoss-1']['BNEF'], label=f"BNEF B={B}", linestyle='-')
axs[0].set_title("Comparación de RegularLoss-1 para diferentes valores de B")
axs[0].set_ylabel("Masa de residuos (toneladas)")
axs[0].legend()
axs[0].grid()

# Comparación para RegularLoss-2
for B in B_values:
    axs[1].plot(years, results[B]['RegularLoss-2']['ENTSO'], label=f"ENTSO B={B}", linestyle='--')
    axs[1].plot(years, results[B]['RegularLoss-2']['BNEF'], label=f"BNEF B={B}", linestyle='-')
axs[1].set_title("Comparación de RegularLoss-2 para diferentes valores de B")
axs[1].set_xlabel("Año")
axs[1].set_ylabel("Masa de residuos (toneladas)")
axs[1].legend()
axs[1].grid()

plt.tight_layout()
plt.show()

# Mostrar valores de la gráfica en la terminal

