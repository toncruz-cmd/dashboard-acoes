import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

CORES = {
    "Petrobras": "#009B3A",
    "Itaú": "#EC7000",
    "Vale": "#004F9F",
}


def grafico_preco(df: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    for col in df.columns:
        fig.add_trace(go.Scatter(
            x=df.index, y=df[col],
            name=col,
            line=dict(color=CORES.get(col), width=2),
            hovertemplate="%{x|%d/%m/%Y}<br>R$ %{y:.2f}<extra>" + col + "</extra>",
        ))
    fig.update_layout(
        title="Preço de Fechamento (R$)",
        xaxis_title="Data",
        yaxis_title="Preço (R$)",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
        height=450,
    )
    return fig


def grafico_performance(df: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    for col in df.columns:
        fig.add_trace(go.Scatter(
            x=df.index, y=df[col],
            name=col,
            line=dict(color=CORES.get(col), width=2),
            hovertemplate="%{x|%d/%m/%Y}<br>%{y:.2f}%<extra>" + col + "</extra>",
        ))
    fig.add_hline(y=0, line_dash="dash", line_color="gray", opacity=0.5)
    fig.update_layout(
        title="Performance Acumulada (%)",
        xaxis_title="Data",
        yaxis_title="Variação (%)",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
        height=450,
    )
    return fig


def grafico_volume(df: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    for col in df.columns:
        fig.add_trace(go.Bar(
            x=df.index, y=df[col],
            name=col,
            marker_color=CORES.get(col),
            opacity=0.8,
            hovertemplate="%{x|%d/%m/%Y}<br>%{y:,.0f}<extra>" + col + "</extra>",
        ))
    fig.update_layout(
        title="Volume Negociado",
        xaxis_title="Data",
        yaxis_title="Volume",
        barmode="group",
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
        height=400,
    )
    return fig


def grafico_candlestick(df: pd.DataFrame, nome: str) -> go.Figure:
    fig = go.Figure(go.Candlestick(
        x=df.index,
        open=df["Open"].squeeze(),
        high=df["High"].squeeze(),
        low=df["Low"].squeeze(),
        close=df["Close"].squeeze(),
        name=nome,
        increasing_line_color="#26a69a",
        decreasing_line_color="#ef5350",
    ))
    fig.update_layout(
        title=f"Candlestick — {nome}",
        xaxis_title="Data",
        yaxis_title="Preço (R$)",
        xaxis_rangeslider_visible=False,
        height=420,
    )
    return fig
