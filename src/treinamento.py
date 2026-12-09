import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "carro_combustivel.csv"
FIGURE_PATH = BASE_DIR / "reports" / "figures" / "grafico_ia_tecnico.png"


# 1. Carregamento e tratamento dos dados
df = pd.read_csv(DATA_PATH, sep=None, engine="python", on_bad_lines="skip")
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]
df.columns = df.columns.str.strip()


def limpar_numero(coluna):
    return pd.to_numeric(coluna.astype(str).str.replace(",", "."), errors="coerce")


df["km_por_litro"] = limpar_numero(df["km_por_litro"])
df["litros"] = limpar_numero(df["litros"])
df["km_rodado"] = limpar_numero(df["km_rodado"])

df_limpo = df[
    (df["km_por_litro"] > 5) & (df["km_por_litro"] < 20)
].dropna().copy()


# 2. Agrupamento por data
df_limpo["data"] = pd.to_datetime(
    df_limpo["data"], dayfirst=True, format="mixed"
).dt.strftime("%Y-%m-%d")

df_final = df_limpo.groupby("data").agg({
    "km": "max",
    "km_rodado": "sum",
    "valor_pago": "sum",
    "litros": "sum"
}).reset_index()

df_final["km_por_litro"] = df_final["km_rodado"] / df_final["litros"]
df_final = df_final.dropna()

print(f"Dias processados: {len(df_final)}")


# 3. Treinamento e previsão
X = df_final[["km_rodado"]]
y = df_final["km_por_litro"]

modelo = LinearRegression().fit(X, y)

previsao = modelo.predict(pd.DataFrame({"km_rodado": [150]}))

print(f"Média geral: {df_final['km_por_litro'].mean():.2f} km/l")
print(f"Previsão para 150 km: {previsao[0]:.2f} km/l")


# 4. Visualização dos resultados
plt.figure(figsize=(10, 6))
plt.scatter(X["km_rodado"], y, color="#1E257C", label="Dados reais")
plt.plot(X["km_rodado"], modelo.predict(X), color="red", label="Regressão Linear")

plt.title("Análise de Eficiência: Distância vs Consumo")
plt.xlabel("Distância percorrida (km)")
plt.ylabel("Eficiência (km/l)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig(FIGURE_PATH)
plt.show()