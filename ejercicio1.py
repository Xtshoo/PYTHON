import random

import pandas as pd
import matplotlib.pyplot as plt

# Generar datos inventados de enfermedades con un índice de peligrosidad
# El índice va de 1 (menos peligroso) a 100 (más peligroso).
enfermedades = [
    "Enfermedad A",
    "Enfermedad B",
    "Enfermedad C",
    "Enfermedad D",
    "Enfermedad E",
    "Enfermedad F",
    "Enfermedad G",
]
peligrosidad = [random.randint(1, 100) for _ in enfermedades]

df = pd.DataFrame({"enfermedad": enfermedades, "peligrosidad": peligrosidad})

# Identificar las enfermedades más y menos peligrosas
indice_mas = df["peligrosidad"].idxmax()
indice_menos = df["peligrosidad"].idxmin()
mas_peligrosa = df.loc[indice_mas]
menos_peligrosa = df.loc[indice_menos]

print("Enfermedad más peligrosa:", mas_peligrosa["enfermedad"], 
      "(índice de peligrosidad=", mas_peligrosa["peligrosidad"], ")")
print("Enfermedad menos peligrosa:", menos_peligrosa["enfermedad"], 
      "(índice de peligrosidad=", menos_peligrosa["peligrosidad"], ")")

# Gráficos
# Barras horizontales ordenadas por peligrosidad
plt.figure(figsize=(7, 5))
df_sorted = df.sort_values("peligrosidad")
barras = plt.barh(df_sorted["enfermedad"], df_sorted["peligrosidad"], color="skyblue")

# Resaltar extremos
barras[df_sorted["peligrosidad"].idxmin()].set_color("green")
barras[df_sorted["peligrosidad"].idxmax()].set_color("red")

plt.title("Índice de peligrosidad de enfermedades")
plt.xlabel("Peligrosidad")
plt.tight_layout()
# Guardar imagen para referencia
plt.savefig("grafico_enfermedades.png")
plt.show()
