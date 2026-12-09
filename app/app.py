import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.linear_model import LinearRegression
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "carro_combustivel.csv"


# Configuração da página
st.set_page_config(
    page_title="Eficiência de Combustível",
    layout="wide"
)

st.title("⛽ Previsão de Consumo de Combustível")
st.markdown("---")


# 1. Carregamento e tratamento dos dados
@st.cache_data
def carregar_e_limpar():
    df = pd.read_csv(
        DATA_PATH,
        sep=None,
        engine="python",
        on_bad_lines="skip"
    )

    df = df.loc[:, ~df.columns.str.contains("^Unnamed")]
    df.columns = df.columns.str.strip()

    def to_num(col):
        return pd.to_numeric(
            col.astype(str).str.replace(",", "."),
            errors="coerce"
        )

    df["km_por_litro"] = to_num(df["km_por_litro"])
    df["litros"] = to_num(df["litros"])
    df["km_rodado"] = to_num(df["km_rodado"])

    df_limpo = df[
        (df["km_por_litro"] > 5) &
        (df["km_por_litro"] < 20)
    ].dropna().copy()

    df_limpo["data"] = pd.to_datetime(
        df_limpo["data"],
        dayfirst=True,
        format="mixed"
    ).dt.strftime("%Y-%m-%d")

    df_agrupado = df_limpo.groupby("data").agg({
        "km_rodado": "sum",
        "litros": "sum",
        "valor_pago": "sum"
    }).reset_index()

    df_agrupado["km_por_litro"] = (
        df_agrupado["km_rodado"] / df_agrupado["litros"]
    )

    return df_agrupado.dropna().sort_values(
        by="data",
        ascending=False
    )


df_final = carregar_e_limpar()


# 2. Treinamento e previsão
st.sidebar.header("🧪 Simulação de Viagem")

km_teste = st.sidebar.number_input(
    "Quantos quilômetros pretende percorrer?",
    min_value=1,
    max_value=1000,
    value=150
)

X = df_final[["km_rodado"]]
y = df_final["km_por_litro"]

modelo = LinearRegression().fit(X, y)

previsao = modelo.predict(pd.DataFrame({
    "km_rodado": [km_teste]
}))

st.metric(
    label=f"Rendimento estimado para {km_teste} km",
    value=f"{previsao[0]:.2f} km/l"
)


# 3. Visualização dos resultados
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Análise de Regressão Linear")

    fig = px.scatter(
        df_final,
        x="km_rodado",
        y="km_por_litro",
        labels={
            "km_rodado": "Distância percorrida (km)",
            "km_por_litro": "Eficiência (km/l)"
        },
        template="plotly_dark"
    )

    fig.update_traces(
        marker=dict(
            size=12,
            color="#00E676",
            opacity=0.6
        ),
        name="Abastecimentos reais"
    )

    x_range = np.linspace(
        df_final["km_rodado"].min(),
        df_final["km_rodado"].max(),
        100
    )

    y_range = modelo.predict(pd.DataFrame({
        "km_rodado": x_range
    }))

    fig.add_trace(go.Scatter(
        x=x_range,
        y=y_range,
        mode="lines",
        name="Regressão Linear",
        line=dict(color="#FF1744", width=3)
    ))

    st.plotly_chart(fig, width="stretch")

with col2:
    st.subheader("📋 Histórico de Abastecimentos")

    st.dataframe(
        df_final[["data", "km_rodado", "km_por_litro", "litros"]],
        width="stretch",
        height=400
    )

st.markdown("---")
st.caption("Desenvolvido por Elias Santos Silva | GitHub: elias-ml-dev")