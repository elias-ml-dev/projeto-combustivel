import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go # Usado para customizar a linha
from sklearn.linear_model import LinearRegression

# Configuração da Página
st.set_page_config(page_title="Dash de Eficiência", layout="wide")

st.title("⛽ Previsão de Consumo: Dash de Eficiências")
st.markdown("---")

# ======================================================
# 1. FUNÇÕES DE TRATAMENTO DE DADOS
# ======================================================

@st.cache_data
def carregar_e_limpar():
    df = pd.read_csv('carro_combustivel.csv', sep=None, engine='python', on_bad_lines='skip')
    
    df = df.loc[:, ~df.columns.str.contains('^Unnamed')]
    df.columns = df.columns.str.strip()

    def to_num(col):
        return pd.to_numeric(col.astype(str).str.replace(',', '.'), errors='coerce')

    df['km_por_litro'] = to_num(df['km_por_litro'])
    df['litros'] = to_num(df['litros'])
    df['km_rodado'] = to_num(df['km_rodado'])

    df_limpo = df[(df['km_por_litro'] > 5) & (df['km_por_litro'] < 20)].dropna().copy()

    # --- AGRUPAMENTO POR DATA ---
    df_limpo['data'] = pd.to_datetime(df_limpo['data'], dayfirst=True, format='mixed').dt.strftime('%Y-%m-%d')

    df_agrupado = df_limpo.groupby('data').agg({
        'km_rodado': 'sum',    
        'litros': 'sum',       
        'valor_pago': 'sum'
    }).reset_index()

    df_agrupado['km_por_litro'] = df_agrupado['km_rodado'] / df_agrupado['litros']
    # Organiza da mais nova para a mais antiga para a tabela
    return df_agrupado.dropna().sort_values(by='data', ascending=False) 

df_final = carregar_e_limpar()

# ======================================================
# 2. INTERFACE E PREVISÃO
# ======================================================

st.sidebar.header("🧪 Simulação de Viagem")
km_teste = st.sidebar.number_input("Quantos KM vais rodar?", min_value=1, max_value=1000, value=150)

X = df_final[['km_rodado']]
y = df_final['km_por_litro']
modelo = LinearRegression().fit(X, y)
previsao = modelo.predict(np.array([[km_teste]]))

st.metric(label=f"Previsão de Rendimento para {km_teste}km", 
          value=f"{previsao[0]:.2f} km/l")

# ======================================================
# 3. VISUALIZAÇÃO INTERATIVA E TABELA COMPLETA
# ======================================================

col1, col2 = st.columns([1.5, 1.5]) # Colunas iguais

with col1:
    st.subheader("📊 Gráfico de Correlação")
    
    # Criamos o gráfico base de dispersão (Scatter Plot)
    fig = px.scatter(df_final, x="km_rodado", y="km_por_litro", 
                     labels={"km_rodado": "KM Rodado", "km_por_litro": "Consumo (km/l)"},
                     template="plotly_dark")

    # CUSTOMIZAÇÃO DOS PONTOS (Nuvem de dados)
    # Escolhi uma cor "neon/elétrica" para destacar no fundo escuro
    fig.update_traces(marker=dict(size=12, color='#00E676', opacity=0.6), 
                      name="Abastecimentos Reais")

    # CUSTOMIZAÇÃO DA LINHA (Lógica da IA)
    # Vamos adicionar a linha de tendência manualmente para maior controle
    x_range = np.linspace(df_final['km_rodado'].min(), df_final['km_rodado'].max(), 100)
    y_range = modelo.predict(x_range.reshape(-1, 1))

    # Adicionamos a linha de Regressão Linear
    fig.add_traces(go.Scatter(x=x_range, y=y_range, 
                              mode='lines', 
                              name='Tendência (Regressão Linear)', 
                              line=dict(color='#FF1744', width=3))) # Vermelho vibrante e linha mais grossa

    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("📋 Histórico Completo de Abastecimentos")
    st.dataframe(df_final[['data', 'km_rodado', 'km_por_litro', 'litros']], 
                 use_container_width=True, 
                 height=400) # Mantive o scroll interno

st.markdown("---")
st.caption("Desenvolvido por Elias Santos Silva | Perfil elias-ml-dev")