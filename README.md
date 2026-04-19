# 🦅 Garuda Terminal — IDX Open-Source Analytics Platform

A production-grade, Bloomberg-dark stock terminal for the **Indonesia Stock Exchange (IDX)** built entirely on free APIs. No Bloomberg subscription. No paid data feeds.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## What it does

| Module | Feature |
|---|---|
| Market Pulse | Live candlestick chart · EMA · Bollinger Bands · RSI · MACD · Signal engine |
| Probabilistic Forecast | Monte Carlo GBM — 1,000+ simulated price paths · Probability cloud · P5/P50/P95 targets |
| Risk Analytics | Parametric VaR & CVaR · Return distribution · Max drawdown · Sharpe ratio |
| Bandarmology | VPT + MFI as institutional smart-money proxies (no restricted broker APIs needed) |
| Fundamentals | Auto-scrapes IDNFinancials → fallback to yfinance info |

---

## Tech stack

- **Data**: `yfinance` (OHLCV), `requests` + `BeautifulSoup` (IDNFinancials scraper)
- **Math**: Geometric Brownian Motion · Variance-Covariance VaR · VPT · MFI · RSI · MACD
- **UI**: Streamlit · Plotly · Bloomberg Dark CSS theme · IBM Plex Mono

---

## Quickstart

```bash
git clone https://github.com/YOUR_USERNAME/garuda-terminal.git
cd garuda-terminal
pip install -r requirements.txt
streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

---

## Usage

1. Type any IDX ticker in the sidebar (e.g. `BBCA`, `TLKM`, `GOTO`, `MDKA`)
2. Set your historical period, Monte Carlo simulations, and VaR parameters
3. Click **Analyze**

---

## Disclaimer

This tool is for **educational and research purposes only**. It is not financial advice. Always do your own due diligence before making investment decisions.

---

## License

MIT © 2025 — Kenneth Jefferson