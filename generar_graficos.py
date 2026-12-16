import pandas as pd
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings("ignore")

# 1. Cargar los datos limpios
df = pd.read_csv("/home/vicbarrett/python_curso/ventas_limpias.csv")
df["fecha"] = pd.to_datetime(df["fecha"])

# Filtramos solo 2025-2026 (ventas válidas)
df = df[(df["fecha"].dt.year == 2025) | (df["fecha"].dt.year == 2026)]

# Configuración general de estilo
plt.rcParams.update({
    "font.size": 11,
    "axes.titlesize": 14,
    "axes.labelsize": 12,
    "figure.autolayout": True,
    "axes.grid": True,
    "grid.alpha": 0.3
})

# =========================================================
# GRÁFICO 1: TOP 10 CLIENTES POR IMPORTE
# =========================================================
top_clientes = df.groupby("cliente")["importe"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10, 6))
bars = plt.barh(top_clientes.index[::-1], top_clientes.values[::-1], color="#1f77b4")
plt.xlabel("Importe (USD)")
plt.title("Top 10 Clientes por Importe (2025–2026)")
for bar in bars:
    width = bar.get_width()
    plt.text(width, bar.get_y() + bar.get_height()/2, f"${width:,.0f}", va="center", ha="left", fontsize=9)
plt.xlim(0, top_clientes.max() * 1.15)
plt.tight_layout()
plt.savefig("/home/vicbarrett/python_curso/grafico_clientes.png", dpi=150)
plt.close()

# =========================================================
# GRÁFICO 2: TOP 10 PRODUCTOS POR IMPORTE
# =========================================================
top_productos = df.groupby("producto")["importe"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10, 6))
bars = plt.barh(top_productos.index[::-1], top_productos.values[::-1], color="#ff7f0e")
plt.xlabel("Importe (USD)")
plt.title("Top 10 Productos por Importe (2025–2026)")
for bar in bars:
    width = bar.get_width()
    plt.text(width, bar.get_y() + bar.get_height()/2, f"${width:,.0f}", va="center", ha="left", fontsize=9)
plt.xlim(0, top_productos.max() * 1.15)
plt.tight_layout()
plt.savefig("/home/vicbarrett/python_curso/grafico_productos.png", dpi=150)
plt.close()

# =========================================================
# GRÁFICO 3: EVOLUCIÓN MENSUAL DE VENTAS
# =========================================================
df["mes"] = df["fecha"].dt.to_period("M")
por_mes = df.groupby("mes")["importe"].sum()
plt.figure(figsize=(12, 6))
plt.plot(por_mes.index.astype(str), por_mes.values, marker="o", color="#2ca02c", linewidth=2)
plt.xticks(rotation=90)
plt.ylabel("Importe (USD)")
plt.title("Evolución Mensual de Ventas (2025–2026)")
plt.tight_layout()
plt.savefig("/home/vicbarrett/python_curso/grafico_mensual.png", dpi=150)
plt.close()

# =========================================================
# GRÁFICO 4: TOP 10 SEMANAS POR IMPORTE
# =========================================================
df["semana"] = df["fecha"].dt.isocalendar().week
top_semanas = df.groupby("semana")["importe"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10, 6))
bars = plt.bar(top_semanas.index.astype(str), top_semanas.values, color="#9467bd")
plt.xlabel("Semana ISO")
plt.ylabel("Importe (USD)")
plt.title("Top 10 Semanas por Importe (2025–2026)")
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, height, f"${height:,.0f}", ha="center", va="bottom", fontsize=8)
plt.tight_layout()
plt.savefig("/home/vicbarrett/python_curso/grafico_semanas.png", dpi=150)
plt.close()

# =========================================================
# GRÁFICO 5: VENTAS POR DÍA DE LA SEMANA
# =========================================================
df["dia"] = df["fecha"].dt.day_name()
por_dia = df.groupby("dia")["importe"].sum().reindex(
    ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
)
plt.figure(figsize=(9, 5))
plt.bar(por_dia.index, por_dia.values, color="#d62728")
plt.ylabel("Importe (USD)")
plt.title("Ventas por Día de la Semana (2025–2026)")
plt.tight_layout()
plt.savefig("/home/vicbarrett/python_curso/grafico_dias.png", dpi=150)
plt.close()

print("✅ Gráficos generados correctamente en:")
print("/home/vicbarrett/python_curso/")
print(" - grafico_clientes.png")
print(" - grafico_productos.png")
print(" - grafico_mensual.png")
print(" - grafico_semanas.png")
print(" - grafico_dias.png")