import pandas as pd

# Ruta del archivo CSV original
ruta_entrada = "C:/Users/tauri/OneDrive/Escritorio/Bike Sales/Sales.csv"

# Leer el CSV
df = pd.read_csv(ruta_entrada)

# Nombre de la columna que querés eliminar
columna_a_eliminar1 = "Revenue"
columna_a_eliminar2 = "Profit"

# Eliminar la columna
df.drop(columns=[columna_a_eliminar1, columna_a_eliminar2], inplace=True)

# Guardar el CSV sin la columna
df.to_csv("datos_sin_columnas.csv", index=False)

print("Columnas eliminadas y archivo guardado como 'datos_sin_columna.csv'")