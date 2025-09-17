import numpy as np
import matplotlib.pyplot as plt

# Parámetros Weibull y relación masa-potencia
def weibull_failure_probability(alpha, T, t):
    """Función de falla acumulada Weibull."""
    return 1 - np.exp(-(t / T)**alpha)

def mass_to_power_ratio(year):
    """Relación masa-potencia."""
    #Valores de B: 48.24(original) 48.87(corregido
    #A, B = 1.11e20, 48.24  
    A, B = 1.11e20, 48.24  
    return A * np.exp(-year / B)

weibull_params = {
    'RegularLoss-1': {'alpha': 5.3759, 'T': 30, 'T_2007_2008':30},
    'EarlyLoss-1': {'alpha': 2.4928, 'T': 30, 'T_2007_2008':30},
    'RegularLoss-2': {'alpha': 5.3759, 'T': 30, 'T_2007_2008':20},
    'EarlyLoss-2': {'alpha': 2.4928, 'T': 30, 'T_2007_2008':20},
}

# Es la misma funcion que pv_waste_mass
# def repowering_needs(installed_power, years, alpha, T):
#     """Calcula la masa de residuos anuales basada en la ecuación 5."""
#     repowering_needs = np.zeros_like(years, dtype=float)
#     for j, year in enumerate(years):
#         for i, install_year in enumerate(years):
#             if install_year > year:
#                 continue  # No calcular para años futuros
#             boom_years = [2007,2008]
#             t_lifetime = params['T_2007_2008'] if install_year in boom_years else T
#             t = year - install_year
#             failure_prob = weibull_failure_probability(alpha, t_lifetime, t + 1) - weibull_failure_probability(alpha, t_lifetime, t)
#             repowering_needs[j] += installed_power[i] * failure_prob
#     return repowering_needs

# Ecuación 5: Cálculo de masa de desechos fotovoltaicos
def pv_waste_mass(installed_power, years, alpha, T):
    """Calcula la masa de residuos anuales basada en la ecuación 5."""
    waste_mass = np.zeros_like(years, dtype=float)
    for j, year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > year:
                continue  # No calcular para años futuros
            boom_years = [2007,2008]
            t_lifetime = params['T_2007_2008'] if install_year in boom_years else T
            t = year - install_year
            failure_prob = weibull_failure_probability(alpha, t_lifetime, t + 1) - weibull_failure_probability(alpha, t_lifetime, t)
            waste_mass[j] += installed_power[i] * mass_to_power_ratio(year) * failure_prob
    return waste_mass

# Datos de potencia anual instalada (MW) para ENTSO y BNEF
years = np.arange(2005, 2051) #46 posiciones
entso_installed_power = np.array([19, 89, 364, 2940, 260, 500, 400, 300, 150, 7, 7, 9, 100, 800, 100, 1500, 1800, 2000, 2250, 2500, 3100, 3750, 4400, 5250, 6200, 7000, 2200] + [2147] * 19) 
bnef_installed_power = np.array([19, 89, 364, 2940, 260, 500, 400, 300, 150, 7, 7, 9, 100, 800, 1000, 1500, 1700] + [2000] * 29) 
#pniec_installed_power = np.array([19, 89, 364, 2940, 260, 500, 400, 300, 150, 7, 7, 9, 100, 800, 100, 1500, 1800, 2000, 2250, 2500, 3100, 3750, 4400, 5250, 6200, 7000, 2200] + [38404] * 19) 


# ENTSO_PROJECTION = {
#     2005:19, 2006:89, 2007:364, 2008:2940, 2009:260, 2010:500, 2011:400, 2012:300, 2013:150, 2014:7, 2015:7, 2016:9, 2017:100, 2018:800, 2019:100, 2020:1500, 2021:1800, 2022:2000, 2023:2250, 2024:2500, 2025:3100, 2026:3750, 2027:4400, 2028:5250, 2029:6200, 2030: 7000, 2031:2200, 2032:2147, 2033:2147, 2034:2147, 2035:2147, 2036:2147,2037:2147,2038:2147,2039:2147,2040:2147, 2041:2147,2042:2147,2043:2147,204:42147,2045:2147,2046:2147,2047:2147,2048:2147,2049:2147, 2050:2147
# }
# BNEF_PROJECTION = {
#     2005:19, 2006:89, 2007:364, 2008:2940, 2009:260, 2010:500, 2011:400, 2012:300, 2013:150, 2014:7, 2015:7, 2016:9, 2017:100, 2018:800, 2019:1000, 2020:1500, 2021:1700, 2022:2000, 2023:2000, 2024:2000, 2025:2000, 2026:2000, 2027:2000, 2028:2000, 2029:2000, 2030: 2000, 2031:2000, 2032:2000, 2033:2000, 2034:2000, 2035:2000, 2036:2000, 2037:2000, 2038:2000, 2039:2000, 2040:2000, 2041:2000, 2042:2000, 2043:2000, 2044:2000, 2045:2000, 2046:2000, 2047:2000, 2048:2000, 2049:2000, 2050:2000
# }
# Parámetros Weibull para los escenarios

# Cálculo de desechos para cada escenario
results = {}

#Escenarios RegularLoss-1 y EarlyLoss-1 (sin T2007-2008)

for scenario_name, params in weibull_params.items():
        if '1' in scenario_name:  # Escenarios sin T2007-2008
            results[scenario_name] = {
            'ENTSO': pv_waste_mass(entso_installed_power, years, params['alpha'], params['T']),
            'BNEF': pv_waste_mass(bnef_installed_power, years, params['alpha'], params['T']),
        }
            
# Escenarios RegularLoss-2 y EarlyLoss-2 (con T2007-2008)

for scenario_name, params in weibull_params.items():
    if '2' in scenario_name:  # Escenarios con T2007-2008
        results[scenario_name] = {
            'ENTSO': pv_waste_mass(entso_installed_power, years, params['alpha'], params['T']),
            'BNEF': pv_waste_mass(bnef_installed_power, years, params['alpha'], params['T']),
        }

# for scenario_name, params in weibull_params.items():
#     T_used = T_2007_2008 if '2' in scenario_name else params['T']
#     results[scenario_name] = {
#         'ENTSO': pv_waste_mass(entso_installed_power, years, params['alpha'],params['T'], T_2007_2008),
#         'BNEF': pv_waste_mass(bnef_installed_power, years, params['alpha'],params['T'], T_2007_2008),
#     }

entso = pv_waste_mass(entso_installed_power, years, params['alpha'], params['T'])
bnef = pv_waste_mass(bnef_installed_power, years, params['alpha'],params['T'] )


print("\n-----Tabla VI - Masa Anual de Desechos PV")
print("\nENTSO - Regular Loss 1 Annual Waste:\n", entso)
print("\nBNEF - Regular Loss 1 Annual Waste:\n", bnef)


print("\n----- Valores de la Gráfica -----\n")

for scenario_name, scenario_data in results.items():
    print(f"\nEscenario: {scenario_name}")
    print(f"{'Año':<6} {'ENTSO (ton)':<15} {'BNEF (ton)':<15}")
    print("-" * 40)
    for year, entso_val, bnef_val in zip(years, scenario_data['ENTSO'], scenario_data['BNEF']):
        print(f"{year:<6} {entso_val:<15.2f} {bnef_val:<15.2f}")

print("\n----- Fin de los Valores de la Gráfica -----\n")

# Graficar las Figuras 2 y 3
fig, axs = plt.subplots(2, 1, figsize=(8, 10), sharex=True)

# Figura 2: RegularLoss
for scenario_name in ['RegularLoss-1', 'RegularLoss-2']:
    axs[0].plot(years, results[scenario_name]['ENTSO'], '--', label=f"{scenario_name} ENTSO")
    axs[0].plot(years, results[scenario_name]['BNEF'],'<', label=f"{scenario_name} BNEF")

axs[0].set_title("Figura 2: Evolución de masa de residuos (RegularLoss)")
axs[0].set_ylabel("Masa de residuos (toneladas)")
axs[0].legend()
axs[0].grid()

# Figura 3: EarlyLoss
for scenario_name in ['EarlyLoss-1', 'EarlyLoss-2']:
    axs[1].plot(years, results[scenario_name]['ENTSO'],'<', label=f"{scenario_name} ENTSO")
    axs[1].plot(years, results[scenario_name]['BNEF'],'--', label=f"{scenario_name} BNEF")

axs[1].set_title("Figura 3: Evolución de masa de residuos (EarlyLoss)")
axs[1].set_xlabel("Año")
axs[1].set_ylabel("Masa de residuos (toneladas)")
axs[1].legend()
axs[1].grid()

plt.tight_layout()
plt.show()



