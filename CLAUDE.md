# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the App

```bash
streamlit run app.py
```

No build step needed. Install dependencies with:

```bash
pip install -r requirements.txt
```

## Architecture

Three-module Streamlit dashboard for Brazilian stock prices (Petrobras, Itaú, Vale) using Yahoo Finance data.

- **`app.py`** — Streamlit entry point. Handles sidebar controls (stock picker, date range), calls data/chart functions, and renders metrics + 4 charts. All caching (`@st.cache_data`, 1h TTL) lives here.
- **`data.py`** — All Yahoo Finance fetching via `yfinance`. Returns pandas DataFrames. Four functions: closing prices, volume, OHLC, and cumulative performance (%-change from first date).
- **`charts.py`** — All Plotly chart definitions: price line, performance line, volume bar, candlestick. Ticker colors are fixed: Petrobras `#009B3A`, Itaú `#EC7000`, Vale `#004F9F`. Date display format is `DD/MM/YYYY`.

## Key Conventions

- Ticker symbols use the `.SA` suffix for B3 (Brazilian exchange): `PETR4.SA`, `ITUB4.SA`, `VALE3.SA`.
- UI labels and variable names are in Brazilian Portuguese.
- The minimum selectable start date is `2025-01-02` (hardcoded in `app.py`).
- Data fetching functions in `data.py` accept a list of tickers and a date range; chart functions in `charts.py` accept a DataFrame and a list of tickers.
