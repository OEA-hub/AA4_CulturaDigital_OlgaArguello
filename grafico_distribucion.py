import matplotlib.pyplot as plt

tiempos = [111.47, 0.54]

plt.hist(tiempos)

plt.title("Distribución de tiempos")
plt.xlabel("Tiempo")
plt.ylabel("Frecuencia")

plt.savefig("distribucion_tiempos.png")

plt.show()