import pandas as pd
import warnings
warnings.filterwarnings("ignore")

# Cargamos el CSV que ya limpiamos
df = pd.read_csv("/home/vicbarrett/python_curso/ventas_limpias.csv")

# Convertimos la fecha a tipo fecha
df["fecha"] = pd.to_datetime(df["fecha"])

# 1. Vemos el rango general
print("Rango de fechas:", df["fecha"].min(), "a", df["fecha"].max())

# 2. Contamos cuántas ventas hay por año
print("\n--- VENTAS POR AÑO ---")
print(df["fecha"].dt.year.value_counts().sort_index())

# 3. Filtramos solo las fechas de 2025 y 2026 (las ventas "reales")
df_valido = df[(df["fecha"].dt.year == 2025) | (df["fecha"].dt.year == 2026)]

print("\n--- VENTAS VÁLIDAS (2025-2026) ---")
print("Total:", len(df_valido))

# 4. Vemos cuántas ventas hay por cliente (top 10)
print("\n--- TOP 10 CLIENTES POR IMPORTE ---")
top_clientes = df_valido.groupby("cliente")["importe"].sum().sort_values(ascending=False).head(10)
print(top_clientes)

# 5. Vemos los productos más vendidos (top 10 por importe)
print("\n--- TOP 10 PRODUCTOS POR IMPORTE ---")
top_productos = df_valido.groupby("producto")["importe"].sum().sort_values(ascending=False).head(10)
print(top_productos)

# 6. Vemos la suma total de ventas
print("\n--- SUMA TOTAL DE VENTAS (2025-2026) ---")
print(f"Total: ${df_valido['importe'].sum():,.2f}")
