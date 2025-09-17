import numpy as np
import matplotlib.pyplot as plt

# Crear una secuencia de años de 2005 a 2050
years = np.arange(2005, 2051)

# Datos proporcionados
residues_entso_earlyloss1_alg = [150, 200, 200, 289, 289, 619, 929, 1549, 2169, 3099, 4028, 4958, 5888, 6508, 7747, 8677, 9917, 11467, 13017, 14566, 16426, 18595, 20764, 23244, 25723, 30372, 34711, 39050, 44008, 49277, 55165, 61364, 66942, 73760, 79339, 86157, 92045, 98244, 104440, 110640, 116530, 122420, 128000, 132950, 138220, 142250]
#cambiar
residues_entso_earltloss1_orig = [150, 200, 200, 289, 289, 619, 929, 1446, 1929, 2652, 3376, 4582, 5305, 6028, 6993, 7958, 9164, 10370, 11817, 13505, 15193, 17122, 19534, 21704, 25563, 28939, 33521, 38344, 43167, 48473, 53296, 59807, 65595, 71865, 79341, 85129, 91158, 97669, 104180, 110210, 115760, 122270, 128050, 132880, 137940, 143490]
# Crear la gráfica
plt.figure(figsize=(10, 6))
plt.plot(years, residues_entso_earlyloss1_alg, 'o-', label='(Algoritmo propio)')
plt.plot(years, residues_entso_earltloss1_orig, 's-', label='(Artículo de referencia)')

# Configuración del gráfico
plt.xlabel("Año", fontsize=15)
plt.ylabel("Residuos Fotovoltaicos (toneladas/MW)", fontsize=15)
#plt.title("Comparación del escenario ENTSO Regular Loss (1) ")
plt.legend()
plt.legend(fontsize=12)
plt.grid()

# Mostrar el gráfico
plt.show()