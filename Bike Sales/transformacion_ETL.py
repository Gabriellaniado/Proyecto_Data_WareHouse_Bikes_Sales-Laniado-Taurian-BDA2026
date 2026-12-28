"""ETL de ventas: sales_bikes.csv -> sales_cleaned.csv"""
from pathlib import Path

import pandas as pd

CARPETA = Path(__file__).parent
ENTRADA = CARPETA / "sales_bikes.csv"
SALIDA = CARPETA / "sales_cleaned.csv"

COLUMNAS_FINALES = [
    "Date", "Age_Group", "Customer_Gender", "Country", "Product_Category",
    "Product", "Order_Quantity", "Unit_Price", "Cost", "Ganancia_Total",
]


def transformar():
    # 1. Extracción
    df = pd.read_csv(ENTRADA)
    total = len(df)

    # 2. Fechas: las que no se puedan convertir quedan como NaT
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    print(f"Fechas vacías o inválidas: {df['Date'].isna().sum()}")

    # 3. Campos vacíos: se elimina toda fila con al menos un nulo
    print("Campos vacíos por columna:")
    nulos = df.isna().sum()
    print(nulos[nulos > 0] if nulos.any() else "  ninguno")
    df = df.dropna()
    print(f"Filas eliminadas: {total - len(df)}")

    # 4. Controles de calidad (solo informan, no eliminan filas)
    numericas = ["Order_Quantity", "Unit_Price", "Cost"]
    print(f"Filas con cantidad, precio o costo <= 0: {(df[numericas] <= 0).any(axis=1).sum()}")
    print(f"Filas repetidas: {df.duplicated().sum()}")

    # 5. Métrica calculada
    df["Ganancia_Total"] = df["Order_Quantity"] * df["Unit_Price"] - df["Cost"]
    print(f"Filas con ganancia negativa: {(df['Ganancia_Total'] < 0).sum()}")

    # 6. Selección de columnas y carga del archivo limpio
    df[COLUMNAS_FINALES].to_csv(SALIDA, index=False, date_format="%Y-%m-%d")
    print(f"Archivo generado: {SALIDA.name} ({len(df)} filas)")


if __name__ == "__main__":
    transformar()
