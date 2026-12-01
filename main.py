# Taller 2

# Actividad A

import numpy as np
from PIL import Image
import time

inicio = time.perf_counter()

imagen = Image.open("cria-leopardo-nieves.png").convert("RGB")

pixeles = np.array(imagen)

pixeles = pixeles.reshape(-1, 3)

colores, frecuencias = np.unique(
    pixeles, axis=0, return_counts=True
)

indice = np.argmax(frecuencias)

print("Color RGB más frecuente:", colores[indice])
print("Frecuencia:", frecuencias[indice])

# Identificar los 10 colores más frecuentes
indices = np.argsort(frecuencias)[-10:]

top10 = colores[indices]

mascara = np.isin(
    pixeles,
    top10
).all(axis=1)

pixeles[mascara] = [0, 0, 255]

imagen_modificada = pixeles.reshape(imagen.height, imagen.width, 3)

resultado = Image.fromarray(imagen_modificada)
resultado.save("cria-leopardo-nieves_azul.png")

# tiempo
fin = time.perf_counter()

print("Tiempo de ejecución:", fin - inicio, "segundos")


# ACTIVIDAD B

# np.clip: entiendo que sirve para limitar los valores de un array 
# dentro de un rango específico. Es decir, si un valor se sale del intervalo,
# np.clip lo ajusta al límite más cercano.

# np.rint: sirve para redondear los valores de un array al número entero más cercano.
# Por ejemplo, si un valor es 2.3, np.rint lo redondeará a 2, y si es 2.7, a 3.

# segunda parte:

cierres = np.genfromtxt("cierres.csv", delimiter=",", skip_header=1)

cierres = np.clip(cierres, 95.0, 105.0)

cierres = np.rint(cierres * 100) / 100

# guardar los resultados en el nuevo csv
np.savetxt(
    "cierre_aceptable.csv",
    cierres,
    delimiter=",",
    header="cierre",
    comments="",
    fmt="%.2f"
)

print("Archivo generado correctamente.")
print(cierres)


# ACTIVIDAD C

from tqdm import tqdm

# matrices aleatorias
matrices = [np.random.rand(10, 10) for _ in range(100)]

# total de multiplicaciones
total = 100 * 99 // 2

# multiplicar las matrices
resultados = []

with tqdm(total=total, desc="Multiplicando matrices") as barra:

    for i in range(100):
        for j in range(i + 1, 100):

            resultado = np.dot(matrices[i], matrices[j])

            resultados.append(resultado)

            barra.update(1)

# resultados
print("\nMultiplicaciones realizadas:", len(resultados))
print("Primera multiplicación:")
print(resultados[0])
