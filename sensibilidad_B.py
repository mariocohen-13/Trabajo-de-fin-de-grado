import numpy as np
import matplotlib.pyplot as plt

# Definimos la función Weibull de probabilidad de falla
def weibull_failure_probability(alpha, T, t):
    """Función de falla acumulada Weibull."""
    return 1 - np.exp(-(t / T) ** alpha)

# Función de relación masa-potencia con diferentes valores de B
def mass_to_power_ratio(year, A, B):
    return A * np.exp(-year / B)

# Función para calcular residuos acumulados
def pv_waste_mass_accumulated(installed_power, years, alpha, T, params, A, B):
    """Calcula la masa de residuos acumulados."""
    waste_mass = np.zeros_like(years, dtype=float)
    boom_years = {2007, 2008}

    for j, year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > year:
                continue  # No calcular para años futuros

            t_lifetime = params.get('T_2007_2008', T) if install_year in boom_years else T
            t = year - install_year

            failure_prob = weibull_failure_probability(alpha, t_lifetime, t + 1) - \
                           weibull_failure_probability(alpha, t_lifetime, t)

            waste_mass[j] += installed_power[i] * mass_to_power_ratio(year, A, B) * failure_prob

    return np.cumsum(waste_mass)

# Parámetros generales
years = np.arange(2005, 2051)  # Años del 2005 al 2050

# Datos de potencia instalada en MW
entso_installed_power = np.array(
    [19, 89, 364, 2940, 260, 500, 400, 300, 150, 7, 7, 9, 100, 800, 100, 1500, 1800, 2000, 2250, 
     2500, 3100, 3750, 4400, 5250, 6200, 7000, 2200] + [2147] * 19)

# Parámetros Weibull para RegularLoss-1 (como referencia)
weibull_params = {'alpha': 5.3759, 'T': 30, 'T_2007_2008': 30}

# Valores a analizar para B
B_values = np.linspace(45, 50, 10)  # Probamos valores de B entre 45 y 50
A = 1.11e20  # Valor fijo de A

# Almacenamos resultados para cada B
results = {}
for B in B_values:
    results[B] = pv_waste_mass_accumulated(entso_installed_power, years, weibull_params['alpha'], 
                                           weibull_params['T'], weibull_params, A, B)

# Graficamos el impacto de B en la masa de residuos acumulados
plt.figure(figsize=(10, 6))
for B, waste in results.items():
    plt.plot(years, waste, label=f"B = {B:.2f}")

plt.xlabel("Año", fontsize=16)
plt.ylabel("Masa de residuos acumulados (toneladas)", fontsize=16)
plt.legend()
plt.legend(fontsize=16)
plt.grid()
plt.show()
