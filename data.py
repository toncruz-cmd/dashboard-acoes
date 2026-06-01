import yfinance as yf
import pandas as pd


TICKERS = {
    "Petrobras": "PETR4.SA",
    "Itaú": "ITUB4.SA",
    "Vale": "VALE3.SA",
}


def carregar_dados(tickers: dict, inicio: str, fim: str) -> pd.DataFrame:
    symbols = list(tickers.values())
    raw = yf.download(symbols, start=inicio, end=fim, auto_adjust=True, progress=False)
    close = raw["Close"].copy()
    close.columns = [name for name, sym in tickers.items() if sym in close.columns]
    close.index = pd.to_datetime(close.index)
    return close.dropna(how="all")


def carregar_volume(tickers: dict, inicio: str, fim: str) -> pd.DataFrame:
    symbols = list(tickers.values())
    raw = yf.download(symbols, start=inicio, end=fim, auto_adjust=True, progress=False)
    volume = raw["Volume"].copy()
    volume.columns = [name for name, sym in tickers.items() if sym in volume.columns]
    volume.index = pd.to_datetime(volume.index)
    return volume.dropna(how="all")


def carregar_ohlc(ticker_symbol: str, inicio: str, fim: str) -> pd.DataFrame:
    df = yf.download(ticker_symbol, start=inicio, end=fim, auto_adjust=True, progress=False)
    df.index = pd.to_datetime(df.index)
    return df.dropna()


def calcular_performance(df: pd.DataFrame) -> pd.DataFrame:
    primeiro = df.dropna().iloc[0]
    return ((df - primeiro) / primeiro * 100).round(2)
