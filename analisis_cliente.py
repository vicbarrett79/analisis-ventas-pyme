import pandas as pd
import warnings
warnings.filterwarnings("ignore")

ruta = "/home/vicbarrett/Descargas/Reporte_ventas_semana_48_2026_clientes_anonimizados.xlsx"

# Leemos TODAS las hojas pero inspeccionamos cada una
hojas = pd.read_excel(ruta, sheet_name=None)

# 1. Filtramos solo las hojas que contengan las columnas clave de ventas
hojas_ventas = {}
for nombre, hoja in hojas.items():
    # Verificamos si tiene las columnas que nos importan
    if "Razon Social" in hoja.columns and "Fecha" in hoja.columns and "Cantidad" in hoja.columns:
        hojas_ventas[nombre] = hoja

print(f"Hojas totales: {len(hojas)}")
print(f"Hojas de ventas detectadas: {len(hojas_ventas)}")
print("Nombres de hojas de ventas:", list(hojas_ventas.keys())[:10], "...")

# 2. Unimos solo las hojas de ventas
df = pd.concat(hojas_ventas.values(), ignore_index=True)

print(f"\nTotal de filas de ventas (crudas): {len(df)}")

# 3. Eliminamos las filas que son resúmenes (Fecha vacía o NaT)
df = df.dropna(subset=["Fecha"])

# 4. Seleccionamos y renombramos SOLO las columnas que nos importan
df = df[["Razon Social", "Fecha", "Cantidad", "DESCRIPTION", "P. U.", "Importe", "Week  "]]

df = df.rename(columns={
    "Razon Social": "cliente",
    "Fecha": "fecha",
    "Cantidad": "cantidad",
    "DESCRIPTION": "producto",
    "P. U.": "precio",
    "Importe": "importe",
    "Week  ": "semana"
})

# 5. Limpieza de fechas y tipos
df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
df = df.dropna(subset=["fecha"])
df["cantidad"] = pd.to_numeric(df["cantidad"], errors="coerce")
df["precio"] = pd.to_numeric(df["precio"], errors="coerce")
df["importe"] = pd.to_numeric(df["importe"], errors="coerce")

print("\n--- RESUMEN DE DATOS LIMPIOS ---")
print("Total de ventas válidas:", len(df))
print("Rango de fechas:", df["fecha"].min(), "a", df["fecha"].max())
print("Número de clientes únicos:", df["cliente"].nunique())
print("Número de productos únicos:", df["producto"].nunique())
print("\nPrimeras 5 filas:")
print(df.head())

# 6. Guardamos la base limpia en un CSV para usarla en próximos análisis
df.to_csv("/home/vicbarrett/python_curso/ventas_limpias.csv", index=False)
print("\nArchivo guardado: ventas_limpias.csv")
