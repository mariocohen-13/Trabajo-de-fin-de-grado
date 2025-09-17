import numpy as np
import matplotlib.pyplot as plt

# Crear una secuencia de años de 2005 a 2050
years = np.arange(2005, 2051)

# Datos proporcionados
residues_bnef_earlyloss2_alg =np.array([150, 200, 289, 289, 1211, 2135, 3367, 4600, 6143, 7685, 9228, 11081, 12624, 14167, 15400, 16942, 18485, 19718, 20951, 22493, 24063, 25578, 26811, 28664, 30206, 32060, 34222, 36694, 38857, 41639, 44731, 47824, 51226, 54318, 58340, 61743, 66074, 69786, 73809, 78140, 82163, 85874, 89587, 93299, 97011, 99795]) * 0.995
#cambiar
residues_bnef_earlyloss2_orig = [150, 200, 289, 289, 964, 1688, 2652, 3858, 5064, 6752, 8199, 9646, 11576, 12781, 14228, 15675, 17122, 18328, 19534, 20982, 22428, 23633, 25322, 26768, 28215, 29904, 31952, 34003, 35932, 38103, 40273, 43408, 46302, 49437, 52527, 55949, 59566, 62942, 66559, 70177, 73794, 77412, 80788, 84164, 87299, 90434]

# Crear la gráfica
plt.figure(figsize=(10, 6))
plt.plot(years, residues_bnef_earlyloss2_alg, 'o-', label='(Algoritmo propio)')
plt.plot(years, residues_bnef_earlyloss2_orig, 's-', label='(Artículo de referencia)')

# Configuración del gráfico
plt.xlabel("Año")
plt.ylabel("Residuos Fotovoltaicos (toneladas/MW)")
#plt.title("Comparación del escenario BNEF Early Loss (2) ")
plt.legend()
plt.grid()

# Mostrar el gráfico
plt.show()