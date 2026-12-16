import pandas as pd
import warnings
warnings.filterwarnings("ignore")

df = pd.read_csv("/home/vicbarrett/python_curso/ventas_limpias.csv")
df["fecha"] = pd.to_datetime(df["fecha"])

# Filtramos solo 2025-2026
df = df[(df["fecha"].dt.year == 2025) | (df["fecha"].dt.year == 2026)]

# 1. Agregamos columnas de mes y semana
df["mes"] = df["fecha"].dt.to_period("M")
df["semana_iso"] = df["fecha"].dt.isocalendar().week

# 2. Ventas por mes
print("--- VENTAS POR MES ---")
por_mes = df.groupby("mes")["importe"].sum().sort_index()
print(por_mes)

# 3. Ventas por semana (top 10 semanas más fuertes)
print("\n--- TOP 10 SEMANAS MÁS FUERTES ---")
por_semana = df.groupby("semana_iso")["importe"].sum().sort_values(ascending=False).head(10)
print(por_semana)

# 4. Ventas por día de la semana
print("\n--- VENTAS POR DÍA DE LA SEMANA ---")
df["dia_semana"] = df["fecha"].dt.day_name()
por_dia = df.groupby("dia_semana")["importe"].sum().sort_values(ascending=False)
print(por_dia)