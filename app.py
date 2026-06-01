import streamlit as st
from datetime import date
from data import TICKERS, carregar_dados, carregar_volume, carregar_ohlc, calcular_performance
from charts import grafico_preco, grafico_performance, grafico_volume, grafico_candlestick

st.set_page_config(page_title="Dashboard de Ações 2025", layout="wide")

# --- Sidebar ---
st.sidebar.title("Configurações")

acoes_selecionadas = st.sidebar.multiselect(
    "Ações:",
    options=list(TICKERS.keys()),
    default=list(TICKERS.keys()),
)

data_inicio = st.sidebar.date_input("Data de início", value=date(2025, 1, 2), min_value=date(2025, 1, 2), max_value=date.today())
data_fim = st.sidebar.date_input("Data de fim", value=date.today(), min_value=date(2025, 1, 2), max_value=date.today())

# --- Cabeçalho ---
st.title("Dashboard de Ações 2025")
st.caption("Petrobras (PETR4) · Itaú (ITUB4) · Vale (VALE3) — Dados via Yahoo Finance")

if not acoes_selecionadas:
    st.warning("Selecione ao menos uma ação no menu lateral.")
    st.stop()

if data_inicio >= data_fim:
    st.error("A data de início deve ser anterior à data de fim.")
    st.stop()

tickers_selecionados = {nome: TICKERS[nome] for nome in acoes_selecionadas}
inicio_str = data_inicio.strftime("%Y-%m-%d")
fim_str = data_fim.strftime("%Y-%m-%d")

# --- Carregamento com cache ---
@st.cache_data(ttl=3600)
def get_dados(tickers, inicio, fim):
    return carregar_dados(tickers, inicio, fim)

@st.cache_data(ttl=3600)
def get_volume(tickers, inicio, fim):
    return carregar_volume(tickers, inicio, fim)

@st.cache_data(ttl=3600)
def get_ohlc(symbol, inicio, fim):
    return carregar_ohlc(symbol, inicio, fim)

with st.spinner("Carregando dados..."):
    df_preco = get_dados(tickers_selecionados, inicio_str, fim_str)
    df_volume = get_volume(tickers_selecionados, inicio_str, fim_str)

if df_preco.empty:
    st.error("Não foi possível carregar os dados. Verifique sua conexão ou tente outro período.")
    st.stop()

# --- Métricas resumo ---
st.subheader("Resumo do Período")
cols = st.columns(len(acoes_selecionadas))
for i, nome in enumerate(acoes_selecionadas):
    if nome in df_preco.columns:
        serie = df_preco[nome].dropna()
        preco_atual = serie.iloc[-1]
        preco_inicio = serie.iloc[0]
        variacao = (preco_atual - preco_inicio) / preco_inicio * 100
        cols[i].metric(
            label=nome,
            value=f"R$ {preco_atual:.2f}",
            delta=f"{variacao:+.2f}%",
        )

st.divider()

# --- Gráfico 1: Preço ---
st.plotly_chart(grafico_preco(df_preco), use_container_width=True)

# --- Gráfico 2: Performance ---
df_perf = calcular_performance(df_preco)
st.plotly_chart(grafico_performance(df_perf), use_container_width=True)

# --- Gráfico 3: Volume ---
st.plotly_chart(grafico_volume(df_volume), use_container_width=True)

# --- Gráfico 4: Candlestick por ação ---
st.subheader("Candlestick por Ação")
for nome in acoes_selecionadas:
    symbol = TICKERS[nome]
    df_ohlc = get_ohlc(symbol, inicio_str, fim_str)
    if not df_ohlc.empty:
        st.plotly_chart(grafico_candlestick(df_ohlc, nome), use_container_width=True)
