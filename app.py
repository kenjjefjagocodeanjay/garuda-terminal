"""
╔══════════════════════════════════════════════════════════════╗
║         GARUDA OPEN-SOURCE — IDX TERMINAL v1.0              ║
║         Production-Grade | Bloomberg Dark | Free APIs        ║
╚══════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import requests
from bs4 import BeautifulSoup
import warnings
from datetime import datetime, timedelta
import time

warnings.filterwarnings("ignore")

# ──────────────────────────────────────────────────────────────
#  PAGE CONFIG — must be first Streamlit call
# ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Garuda Terminal | IDX",
    page_icon="🦅",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────────────────────
#  BLOOMBERG DARK CSS THEME
# ──────────────────────────────────────────────────────────────
BLOOMBERG_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@300;400;500;600&family=IBM+Plex+Sans:wght@300;400;500;600;700&display=swap');

/* ── ROOT VARIABLES ── */
:root {
    --bg-primary:   #0a0a0f;
    --bg-secondary: #111118;
    --bg-card:      #13131c;
    --bg-hover:     #1a1a26;
    --border:       #1e1e2e;
    --border-bright:#2a2a3e;
    --orange:       #f7941d;
    --orange-dim:   #c4770d;
    --cyan:         #00d4ff;
    --cyan-dim:     #0099bb;
    --green:        #00e676;
    --green-dim:    #009944;
    --red:          #ff3d57;
    --red-dim:      #cc1122;
    --yellow:       #ffd600;
    --purple:       #b388ff;
    --text-primary: #e8e8f0;
    --text-secondary:#9090a8;
    --text-dim:     #555568;
    --font-mono:    'IBM Plex Mono', monospace;
    --font-sans:    'IBM Plex Sans', sans-serif;
}

/* ── GLOBAL RESET ── */
html, body, [data-testid="stApp"] {
    background-color: var(--bg-primary) !important;
    color: var(--text-primary) !important;
    font-family: var(--font-sans) !important;
}

/* ── SIDEBAR ── */
[data-testid="stSidebar"] {
    background: var(--bg-secondary) !important;
    border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] * { color: var(--text-primary) !important; }

/* ── HEADER BAR ── */
.garuda-header {
    background: linear-gradient(90deg, var(--bg-secondary) 0%, #0d0d18 100%);
    border-bottom: 2px solid var(--orange);
    padding: 14px 24px;
    display: flex;
    align-items: center;
    gap: 16px;
    margin-bottom: 20px;
    font-family: var(--font-mono);
}
.garuda-logo {
    font-size: 22px;
    font-weight: 700;
    color: var(--orange);
    letter-spacing: 2px;
    text-transform: uppercase;
}
.garuda-sub {
    font-size: 11px;
    color: var(--text-dim);
    letter-spacing: 3px;
    text-transform: uppercase;
}
.garuda-live {
    margin-left: auto;
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 11px;
    color: var(--green);
    font-family: var(--font-mono);
}
.live-dot {
    width: 8px; height: 8px;
    border-radius: 50%;
    background: var(--green);
    animation: pulse 1.5s infinite;
}
@keyframes pulse {
    0%,100% { opacity:1; transform:scale(1); }
    50%      { opacity:0.4; transform:scale(1.3); }
}

/* ── METRIC CARDS ── */
.metric-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-top: 2px solid var(--orange);
    border-radius: 4px;
    padding: 16px 20px;
    font-family: var(--font-mono);
}
.metric-label {
    font-size: 10px;
    color: var(--text-dim);
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 6px;
}
.metric-value {
    font-size: 24px;
    font-weight: 600;
    color: var(--text-primary);
    line-height: 1.1;
}
.metric-change-pos { color: var(--green); font-size: 12px; }
.metric-change-neg { color: var(--red);   font-size: 12px; }
.metric-change-neu { color: var(--text-secondary); font-size: 12px; }

/* ── SECTION TITLES ── */
.section-title {
    font-family: var(--font-mono);
    font-size: 11px;
    font-weight: 500;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--orange);
    border-bottom: 1px solid var(--border);
    padding-bottom: 8px;
    margin-bottom: 16px;
}

/* ── SIGNAL BADGES ── */
.badge {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 2px;
    font-family: var(--font-mono);
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
}
.badge-bull { background:#003d1a; color:var(--green); border:1px solid var(--green-dim); }
.badge-bear { background:#3d0010; color:var(--red);   border:1px solid var(--red-dim); }
.badge-neu  { background:#1a1a10; color:var(--yellow);border:1px solid var(--yellow); }

/* ── DATA TABLE ── */
.stDataFrame { background: var(--bg-card) !important; }
[data-testid="stDataFrame"] * { font-family: var(--font-mono) !important; }

/* ── TABS ── */
[data-baseweb="tab-list"] {
    background: var(--bg-secondary) !important;
    border-bottom: 1px solid var(--border) !important;
    gap: 0 !important;
}
[data-baseweb="tab"] {
    font-family: var(--font-mono) !important;
    font-size: 11px !important;
    letter-spacing: 2px !important;
    text-transform: uppercase !important;
    color: var(--text-secondary) !important;
    padding: 12px 24px !important;
    border-bottom: 2px solid transparent !important;
}
[aria-selected="true"][data-baseweb="tab"] {
    color: var(--orange) !important;
    border-bottom: 2px solid var(--orange) !important;
    background: var(--bg-card) !important;
}

/* ── INPUTS & SELECTBOXES ── */
[data-testid="stSelectbox"] > div > div,
[data-testid="stTextInput"] > div > div > input,
[data-testid="stNumberInput"] > div > div > input {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-bright) !important;
    color: var(--text-primary) !important;
    font-family: var(--font-mono) !important;
    border-radius: 3px !important;
}

/* ── BUTTONS ── */
.stButton > button {
    background: var(--orange) !important;
    color: #000 !important;
    font-family: var(--font-mono) !important;
    font-weight: 600 !important;
    font-size: 12px !important;
    letter-spacing: 2px !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 2px !important;
    padding: 10px 24px !important;
    width: 100% !important;
}
.stButton > button:hover { background: var(--orange-dim) !important; }

/* ── SLIDER ── */
[data-testid="stSlider"] .st-emotion-cache-1bxuxkg { color: var(--orange) !important; }

/* ── SPINNER ── */
[data-testid="stSpinner"] { color: var(--orange) !important; }

/* ── RISK GAUGE ── */
.risk-bar {
    height: 6px;
    border-radius: 3px;
    background: linear-gradient(90deg, var(--green), var(--yellow), var(--red));
    margin: 8px 0;
    position: relative;
}
.risk-indicator {
    position: absolute;
    top: -4px;
    width: 14px; height: 14px;
    border-radius: 50%;
    background: white;
    border: 2px solid var(--orange);
    transform: translateX(-50%);
}

/* ── HIDE STREAMLIT CHROME ── */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stDecoration"] { display: none; }
.block-container { padding-top: 0 !important; max-width: 100% !important; }

/* ── INFO BOXES ── */
.info-box {
    background: #0d1a2e;
    border: 1px solid var(--cyan-dim);
    border-left: 3px solid var(--cyan);
    border-radius: 3px;
    padding: 12px 16px;
    font-family: var(--font-mono);
    font-size: 12px;
    color: var(--cyan);
    margin: 8px 0;
}
.warn-box {
    background: #1a1400;
    border: 1px solid var(--yellow);
    border-left: 3px solid var(--yellow);
    border-radius: 3px;
    padding: 12px 16px;
    font-family: var(--font-mono);
    font-size: 12px;
    color: var(--yellow);
    margin: 8px 0;
}
</style>
"""
st.markdown(BLOOMBERG_CSS, unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  PLOTLY TEMPLATE — Bloomberg Dark
# ──────────────────────────────────────────────────────────────
PLOTLY_TEMPLATE = dict(
    layout=dict(
        paper_bgcolor="#0a0a0f",
        plot_bgcolor="#0a0a0f",
        font=dict(family="IBM Plex Mono", color="#e8e8f0", size=11),
        xaxis=dict(
            gridcolor="#1e1e2e", linecolor="#2a2a3e",
            tickfont=dict(color="#9090a8", size=10),
            showgrid=True, zeroline=False,
        ),
        yaxis=dict(
            gridcolor="#1e1e2e", linecolor="#2a2a3e",
            tickfont=dict(color="#9090a8", size=10),
            showgrid=True, zeroline=False,
        ),
        legend=dict(
            bgcolor="#111118", bordercolor="#1e1e2e", borderwidth=1,
            font=dict(size=10, color="#9090a8"),
        ),
        margin=dict(l=60, r=20, t=50, b=50),
        hovermode="x unified",
        hoverlabel=dict(bgcolor="#1a1a26", bordercolor="#f7941d",
                        font=dict(family="IBM Plex Mono", size=11)),
    )
)

# ──────────────────────────────────────────────────────────────
#  POPULAR IDX TICKERS
# ──────────────────────────────────────────────────────────────
IDX_POPULAR = [
    "BBCA", "BBRI", "BMRI", "BYAN", "TLKM",
    "ASII", "UNVR", "GOTO", "MDKA", "INDF",
    "PGAS", "ANTM", "PTBA", "ADRO", "ICBP",
    "HMSP", "KLBF", "EXCL", "SIDO", "MAPI",
]

# ──────────────────────────────────────────────────────────────
#  DATA LAYER — Price (yfinance)
# ──────────────────────────────────────────────────────────────
@st.cache_data(ttl=300)
def fetch_price_data(ticker: str, period: str = "6mo") -> pd.DataFrame:
    """Fetch OHLCV from yfinance. Returns empty df on failure."""
    try:
        jk = ticker if ticker.endswith(".JK") else f"{ticker}.JK"
        df = yf.download(jk, period=period, interval="1d", progress=False, auto_adjust=True)
        if df.empty:
            raise ValueError("Empty response from yfinance")
        df.columns = [c[0] if isinstance(c, tuple) else c for c in df.columns]
        df = df.rename(columns={"Open":"open","High":"high","Low":"low",
                                  "Close":"close","Volume":"volume"})
        df.index = pd.to_datetime(df.index)
        return df.dropna()
    except Exception as e:
        st.warning(f"⚠ Price fetch failed for {ticker}: {e}")
        return pd.DataFrame()

@st.cache_data(ttl=600)
def fetch_yf_info(ticker: str) -> dict:
    """Pull yfinance .info dict with graceful fallback."""
    try:
        jk = ticker if ticker.endswith(".JK") else f"{ticker}.JK"
        info = yf.Ticker(jk).info
        return info if info else {}
    except Exception:
        return {}

# ──────────────────────────────────────────────────────────────
#  DATA LAYER — Fundamental (Scraper → fallback yf.info)
# ──────────────────────────────────────────────────────────────
@st.cache_data(ttl=900)
def fetch_fundamental(ticker: str) -> dict:
    """
    Attempt IDNFinancials scrape → fallback to yfinance info.
    Returns standardized fundamental dict.
    """
    result = {
        "market_cap": None, "pe_ratio": None, "pb_ratio": None,
        "eps": None, "div_yield": None, "revenue": None,
        "net_income": None, "roe": None, "debt_equity": None,
        "sector": None, "source": "unknown",
    }

    # ── ATTEMPT 1: IDNFinancials public page ──
    try:
        headers = {
            "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                           "AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"),
            "Accept-Language": "en-US,en;q=0.9",
        }
        url = f"https://www.idnfinancials.com/stock/{ticker.upper()}"
        resp = requests.get(url, headers=headers, timeout=8)
        if resp.status_code == 200:
            soup = BeautifulSoup(resp.text, "html.parser")
            # Extract key-value pairs from summary tables
            tables = soup.find_all("table")
            for tbl in tables:
                rows = tbl.find_all("tr")
                for row in rows:
                    cells = row.find_all(["td", "th"])
                    if len(cells) >= 2:
                        key   = cells[0].get_text(strip=True).lower()
                        val_t = cells[1].get_text(strip=True).replace(",", "")
                        try:
                            val = float(val_t.replace("x", "").replace("%", "")
                                        .replace("T", "e12").replace("B", "e9")
                                        .replace("M", "e6").strip())
                        except ValueError:
                            val = val_t
                        if "p/e" in key or "per" == key:
                            result["pe_ratio"] = val
                        elif "p/b" in key or "pbv" in key:
                            result["pb_ratio"] = val
                        elif "eps" in key:
                            result["eps"] = val
                        elif "yield" in key and "div" in key:
                            result["div_yield"] = val
                        elif "roe" in key:
                            result["roe"] = val
                        elif "market cap" in key or "mktcap" in key:
                            result["market_cap"] = val
            result["source"] = "idnfinancials"
    except Exception:
        pass

    # ── ATTEMPT 2: yfinance info fallback ──
    if result["pe_ratio"] is None:
        try:
            info = fetch_yf_info(ticker)
            mapping = {
                "pe_ratio":   ("trailingPE", "forwardPE"),
                "pb_ratio":   ("priceToBook",),
                "eps":        ("trailingEps",),
                "div_yield":  ("dividendYield",),
                "market_cap": ("marketCap",),
                "revenue":    ("totalRevenue",),
                "net_income": ("netIncomeToCommon",),
                "roe":        ("returnOnEquity",),
                "debt_equity":("debtToEquity",),
                "sector":     ("sector",),
            }
            for field, keys in mapping.items():
                for k in keys:
                    v = info.get(k)
                    if v is not None and v not in (0, "N/A", "None", ""):
                        result[field] = v
                        break
            result["source"] = "yfinance"
        except Exception:
            result["source"] = "unavailable"

    return result

# ──────────────────────────────────────────────────────────────
#  MATH ENGINE — Technical Indicators
# ──────────────────────────────────────────────────────────────
def compute_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """EMA, RSI, MACD, Bollinger Bands, VPT, MFI."""
    if df.empty or len(df) < 30:
        return df

    c = df["close"].astype(float)
    h = df["high"].astype(float)
    l = df["low"].astype(float)
    v = df["volume"].astype(float)

    # EMAs
    df["ema_9"]  = c.ewm(span=9,  adjust=False).mean()
    df["ema_21"] = c.ewm(span=21, adjust=False).mean()
    df["ema_50"] = c.ewm(span=50, adjust=False).mean()

    # RSI(14)
    delta = c.diff()
    gain  = delta.clip(lower=0).rolling(14).mean()
    loss  = (-delta.clip(upper=0)).rolling(14).mean()
    rs    = gain / loss.replace(0, np.nan)
    df["rsi"] = 100 - (100 / (1 + rs))

    # MACD
    ema12 = c.ewm(span=12, adjust=False).mean()
    ema26 = c.ewm(span=26, adjust=False).mean()
    df["macd"]        = ema12 - ema26
    df["macd_signal"] = df["macd"].ewm(span=9, adjust=False).mean()
    df["macd_hist"]   = df["macd"] - df["macd_signal"]

    # Bollinger Bands(20)
    sma20       = c.rolling(20).mean()
    std20       = c.rolling(20).std()
    df["bb_mid"] = sma20
    df["bb_up"]  = sma20 + 2 * std20
    df["bb_lo"]  = sma20 - 2 * std20

    # VPT — Volume Price Trend (Bandarmology proxy)
    price_change = c.pct_change()
    df["vpt"] = (price_change * v).cumsum()

    # MFI(14) — Money Flow Index
    tp  = (h + l + c) / 3
    mf  = tp * v
    pos = mf.where(tp > tp.shift(1), 0).rolling(14).sum()
    neg = mf.where(tp < tp.shift(1), 0).rolling(14).sum()
    mfr = pos / neg.replace(0, np.nan)
    df["mfi"] = 100 - (100 / (1 + mfr))

    # ATR(14)
    tr  = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    df["atr"] = tr.rolling(14).mean()

    return df

# ──────────────────────────────────────────────────────────────
#  MATH ENGINE — Monte Carlo GBM
# ──────────────────────────────────────────────────────────────
class GeometricBrownianMotion:
    """GBM Monte Carlo simulator for equity price paths."""

    def __init__(self, prices: pd.Series, n_days: int = 20, n_sims: int = 1000):
        self.prices  = prices.dropna()
        self.n_days  = n_days
        self.n_sims  = n_sims
        self.S0      = float(prices.iloc[-1])
        log_ret      = np.log(prices / prices.shift(1)).dropna()
        self.mu      = float(log_ret.mean())
        self.sigma   = float(log_ret.std())

    def simulate(self) -> np.ndarray:
        """Returns shape (n_days+1, n_sims) array of simulated paths."""
        dt     = 1.0
        drift  = (self.mu - 0.5 * self.sigma ** 2) * dt
        shock  = self.sigma * np.sqrt(dt)
        Z      = np.random.standard_normal((self.n_days, self.n_sims))
        daily  = np.exp(drift + shock * Z)
        paths  = np.vstack([np.ones(self.n_sims), daily])
        paths  = self.S0 * np.cumprod(paths, axis=0)
        return paths

    def summary(self, paths: np.ndarray) -> dict:
        final = paths[-1]
        return {
            "expected":  float(np.mean(final)),
            "p5":        float(np.percentile(final, 5)),
            "p25":       float(np.percentile(final, 25)),
            "p50":       float(np.median(final)),
            "p75":       float(np.percentile(final, 75)),
            "p95":       float(np.percentile(final, 95)),
            "prob_up":   float(np.mean(final > self.S0) * 100),
            "max_gain":  float((np.max(final) / self.S0 - 1) * 100),
            "max_loss":  float((np.min(final) / self.S0 - 1) * 100),
            "mu_ann":    float(self.mu * 252),
            "vol_ann":   float(self.sigma * np.sqrt(252)),
        }

# ──────────────────────────────────────────────────────────────
#  MATH ENGINE — VaR (Variance-Covariance)
# ──────────────────────────────────────────────────────────────
def compute_var(prices: pd.Series, confidence: float = 0.95,
                horizon: int = 1, position_idr: float = 10_000_000) -> dict:
    """Parametric VaR using variance-covariance method."""
    log_ret   = np.log(prices / prices.shift(1)).dropna()
    mu_daily  = float(log_ret.mean())
    sigma_day = float(log_ret.std())
    sigma_h   = sigma_day * np.sqrt(horizon)
    from scipy import stats
    z         = stats.norm.ppf(1 - confidence)
    var_pct   = -(mu_daily * horizon + z * sigma_h)
    var_idr   = var_pct * position_idr
    cvar_pct  = float(-log_ret[log_ret <= log_ret.quantile(1 - confidence)].mean())
    return {
        "var_pct":     var_pct * 100,
        "var_idr":     var_idr,
        "cvar_pct":    cvar_pct * 100,
        "cvar_idr":    cvar_pct * position_idr,
        "mu_ann":      mu_daily * 252 * 100,
        "vol_ann":     sigma_day * np.sqrt(252) * 100,
        "sharpe":      (mu_daily * 252) / (sigma_day * np.sqrt(252) + 1e-9),
        "max_dd":      _max_drawdown(prices),
    }

def _max_drawdown(prices: pd.Series) -> float:
    roll_max = prices.cummax()
    dd       = (prices - roll_max) / roll_max
    return float(dd.min() * 100)

# ──────────────────────────────────────────────────────────────
#  CHART BUILDERS
# ──────────────────────────────────────────────────────────────
def chart_candlestick(df: pd.DataFrame, ticker: str) -> go.Figure:
    fig = make_subplots(
        rows=4, cols=1, shared_xaxes=True,
        row_heights=[0.50, 0.18, 0.18, 0.14],
        vertical_spacing=0.02,
    )
    # Candles
    fig.add_trace(go.Candlestick(
        x=df.index, open=df["open"], high=df["high"],
        low=df["low"], close=df["close"],
        increasing_line_color="#00e676", decreasing_line_color="#ff3d57",
        increasing_fillcolor="#003d1a", decreasing_fillcolor="#3d0010",
        name="OHLC",
    ), row=1, col=1)
    for col, color, name in [("ema_9","#f7941d","EMA9"),
                              ("ema_21","#00d4ff","EMA21"),
                              ("ema_50","#b388ff","EMA50")]:
        if col in df.columns:
            fig.add_trace(go.Scatter(x=df.index, y=df[col], line=dict(color=color, width=1),
                                     name=name, opacity=0.85), row=1, col=1)
    if "bb_up" in df.columns:
        fig.add_trace(go.Scatter(x=df.index, y=df["bb_up"], line=dict(color="#555568", dash="dot", width=1),
                                 name="BB+2σ", showlegend=False), row=1, col=1)
        fig.add_trace(go.Scatter(x=df.index, y=df["bb_lo"], line=dict(color="#555568", dash="dot", width=1),
                                 name="BB-2σ", fill="tonexty", fillcolor="rgba(85,85,104,0.06)",
                                 showlegend=False), row=1, col=1)
    # Volume
    colors = ["#003d1a" if c >= o else "#3d0010"
              for c, o in zip(df["close"], df["open"])]
    fig.add_trace(go.Bar(x=df.index, y=df["volume"], marker_color=colors,
                         name="Volume", showlegend=False), row=2, col=1)
    if "vpt" in df.columns:
        fig.add_trace(go.Scatter(x=df.index, y=df["vpt"], line=dict(color="#f7941d", width=1.5),
                                  name="VPT"), row=2, col=1)
    # RSI
    if "rsi" in df.columns:
        fig.add_trace(go.Scatter(x=df.index, y=df["rsi"], line=dict(color="#00d4ff", width=1.5),
                                  name="RSI(14)"), row=3, col=1)
        fig.add_hline(y=70, line=dict(color="#ff3d57", dash="dot", width=0.8), row=3, col=1)
        fig.add_hline(y=30, line=dict(color="#00e676", dash="dot", width=0.8), row=3, col=1)
        fig.add_hrect(y0=70, y1=100, fillcolor="rgba(255,61,87,0.05)", line_width=0, row=3, col=1)
        fig.add_hrect(y0=0, y1=30, fillcolor="rgba(0,230,118,0.05)", line_width=0, row=3, col=1)
    # MFI
    if "mfi" in df.columns:
        mfi_colors = ["#ff3d57" if v >= 80 else "#00e676" if v <= 20 else "#9090a8"
                      for v in df["mfi"].fillna(50)]
        fig.add_trace(go.Scatter(x=df.index, y=df["mfi"], line=dict(color="#b388ff", width=1.5),
                                  name="MFI(14)"), row=4, col=1)
        fig.add_hline(y=80, line=dict(color="#ff3d57", dash="dot", width=0.8), row=4, col=1)
        fig.add_hline(y=20, line=dict(color="#00e676", dash="dot", width=0.8), row=4, col=1)

    fig.update_layout(**PLOTLY_TEMPLATE["layout"],
                      title=dict(text=f"🦅  {ticker}  |  Price · Volume · Momentum",
                                 font=dict(size=13, color="#f7941d"), x=0.01),
                      height=680, xaxis_rangeslider_visible=False)
    fig.update_yaxes(title_text="IDR", row=1, col=1, title_font=dict(size=10))
    fig.update_yaxes(title_text="VOL", row=2, col=1, title_font=dict(size=10))
    fig.update_yaxes(title_text="RSI", row=3, col=1, title_font=dict(size=10), range=[0,100])
    fig.update_yaxes(title_text="MFI", row=4, col=1, title_font=dict(size=10), range=[0,100])
    return fig

def chart_gbm_cloud(paths: np.ndarray, df: pd.DataFrame, ticker: str, n_days: int) -> go.Figure:
    fig = go.Figure()
    future_x = pd.date_range(start=df.index[-1] + timedelta(days=1), periods=n_days+1, freq="B")
    full_x   = list(df.index[-60:]) + list(future_x[1:])
    full_hist = list(df["close"].iloc[-60:])

    # Historical price
    fig.add_trace(go.Scatter(x=df.index[-60:], y=df["close"].iloc[-60:],
                              line=dict(color="#e8e8f0", width=2), name="Historical"))

    # Probability cloud bands
    percentiles = [(5, 95, "rgba(247,148,29,0.06)", "P5–P95"),
                   (25, 75, "rgba(247,148,29,0.14)", "P25–P75")]
    for lo, hi, fill, name in percentiles:
        y_lo = np.percentile(paths, lo, axis=1)
        y_hi = np.percentile(paths, hi, axis=1)
        fig.add_trace(go.Scatter(
            x=list(future_x), y=y_hi, mode="lines",
            line=dict(color="rgba(247,148,29,0)", width=0),
            showlegend=False, name=name,
        ))
        fig.add_trace(go.Scatter(
            x=list(future_x), y=y_lo, mode="lines",
            line=dict(color="rgba(247,148,29,0)", width=0),
            fill="tonexty", fillcolor=fill, name=name,
        ))

    # Median path
    median_path = np.median(paths, axis=1)
    fig.add_trace(go.Scatter(x=list(future_x), y=median_path,
                              line=dict(color="#f7941d", width=2, dash="dash"),
                              name="Median (P50)"))
    # P5 / P95 borders
    fig.add_trace(go.Scatter(x=list(future_x), y=np.percentile(paths, 95, axis=1),
                              line=dict(color="#00e676", width=1, dash="dot"), name="P95"))
    fig.add_trace(go.Scatter(x=list(future_x), y=np.percentile(paths, 5, axis=1),
                              line=dict(color="#ff3d57", width=1, dash="dot"), name="P5"))

    # Sample paths (thin)
    n_show = min(80, paths.shape[1])
    for i in range(0, n_show, max(1, n_show // 40)):
        fig.add_trace(go.Scatter(x=list(future_x), y=paths[:, i],
                                  line=dict(color="rgba(247,148,29,0.07)", width=0.6),
                                  showlegend=False))

    fig.add_vline(x=str(df.index[-1]), line=dict(color="#555568", dash="dot", width=1))
    fig.update_layout(**PLOTLY_TEMPLATE["layout"],
                      title=dict(text=f"🎲  Monte Carlo GBM  |  {ticker}  |  {n_days}-Day Probability Cloud",
                                 font=dict(size=13, color="#f7941d"), x=0.01),
                      height=480)
    return fig

def chart_return_dist(log_ret: pd.Series, var_pct: float) -> go.Figure:
    from scipy import stats
    fig = go.Figure()
    hist_vals, bin_edges = np.histogram(log_ret.dropna() * 100, bins=60, density=True)
    bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2
    fig.add_trace(go.Bar(x=bin_centers, y=hist_vals, marker_color="#1a2a3a",
                          marker_line_color="#2a3a4a", name="Empirical Dist."))
    x_fit = np.linspace(bin_centers[0], bin_centers[-1], 200)
    mu, std = log_ret.mean() * 100, log_ret.std() * 100
    y_fit   = stats.norm.pdf(x_fit, mu, std)
    fig.add_trace(go.Scatter(x=x_fit, y=y_fit, line=dict(color="#00d4ff", width=2),
                              name="Normal Fit"))
    fig.add_vline(x=-var_pct, line=dict(color="#ff3d57", dash="dash", width=2),
                  annotation_text=f"VaR ({-var_pct:.2f}%)", annotation_font_color="#ff3d57")
    fig.update_layout(**PLOTLY_TEMPLATE["layout"],
                      title=dict(text="📊  Return Distribution  |  Daily Log Returns (%)",
                                 font=dict(size=13, color="#f7941d"), x=0.01),
                      height=380, xaxis_title="Daily Return (%)", yaxis_title="Density")
    return fig

def chart_drawdown(prices: pd.Series, ticker: str) -> go.Figure:
    roll_max = prices.cummax()
    dd       = (prices - roll_max) / roll_max * 100
    fig      = go.Figure()
    fig.add_trace(go.Scatter(x=prices.index, y=dd, fill="tozeroy",
                              fillcolor="rgba(255,61,87,0.15)",
                              line=dict(color="#ff3d57", width=1.2),
                              name="Drawdown %"))
    fig.update_layout(**PLOTLY_TEMPLATE["layout"],
                      title=dict(text=f"📉  Drawdown Analysis  |  {ticker}",
                                 font=dict(size=13, color="#f7941d"), x=0.01),
                      height=280, yaxis_title="Drawdown (%)")
    return fig

# ──────────────────────────────────────────────────────────────
#  SIGNAL ENGINE
# ──────────────────────────────────────────────────────────────
def generate_signals(df: pd.DataFrame) -> dict:
    """Rule-based signal from RSI, MACD, EMA cross, MFI."""
    if df.empty or len(df) < 30:
        return {"bias": "NEUTRAL", "score": 0, "signals": []}

    last = df.iloc[-1]
    prev = df.iloc[-2] if len(df) > 1 else last
    score, signals = 0, []

    # RSI
    rsi = last.get("rsi", 50)
    if rsi < 30:   score += 2; signals.append(("🟢", "RSI Oversold — Potential Reversal"))
    elif rsi > 70: score -= 2; signals.append(("🔴", "RSI Overbought — Caution"))
    elif rsi > 55: score += 1; signals.append(("🟡", "RSI Bullish Zone"))

    # MACD cross
    if "macd" in df.columns and "macd_signal" in df.columns:
        if last["macd"] > last["macd_signal"] and prev["macd"] <= prev["macd_signal"]:
            score += 2; signals.append(("🟢", "MACD Bullish Crossover"))
        elif last["macd"] < last["macd_signal"] and prev["macd"] >= prev["macd_signal"]:
            score -= 2; signals.append(("🔴", "MACD Bearish Crossover"))

    # EMA trend
    if "ema_9" in df.columns and "ema_21" in df.columns:
        if last["ema_9"] > last["ema_21"]:
            score += 1; signals.append(("🟡", "EMA9 > EMA21 — Short-Term Uptrend"))
        else:
            score -= 1; signals.append(("🟡", "EMA9 < EMA21 — Short-Term Downtrend"))

    # MFI (institutional flow proxy)
    mfi = last.get("mfi", 50)
    if mfi > 80:   score -= 1; signals.append(("🔴", "MFI Overbought — Smart Money Distribution"))
    elif mfi < 20: score += 1; signals.append(("🟢", "MFI Oversold — Possible Accumulation"))

    # VPT trend
    if "vpt" in df.columns and len(df) >= 5:
        vpt_slope = df["vpt"].iloc[-1] - df["vpt"].iloc[-5]
        if vpt_slope > 0: signals.append(("🟡", "VPT Rising — Volume-Backed Buying Pressure"))
        else:             signals.append(("🟡", "VPT Falling — Volume-Backed Selling Pressure"))

    bias = "BULLISH" if score >= 2 else "BEARISH" if score <= -2 else "NEUTRAL"
    return {"bias": bias, "score": score, "signals": signals}

# ──────────────────────────────────────────────────────────────
#  HELPER — FORMAT NUMBERS
# ──────────────────────────────────────────────────────────────
def fmt_idr(val, suffix="") -> str:
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return "—"
    try:
        val = float(val)
        if abs(val) >= 1e12: return f"Rp {val/1e12:.2f}T{suffix}"
        if abs(val) >= 1e9:  return f"Rp {val/1e9:.2f}B{suffix}"
        if abs(val) >= 1e6:  return f"Rp {val/1e6:.2f}M{suffix}"
        return f"Rp {val:,.0f}{suffix}"
    except Exception:
        return str(val)

def fmt_num(val, dec=2, pct=False) -> str:
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return "—"
    try:
        v = float(val)
        if pct: return f"{v:.{dec}f}%"
        return f"{v:,.{dec}f}"
    except Exception:
        return str(val)

# ──────────────────────────────────────────────────────────────
#  HEADER
# ──────────────────────────────────────────────────────────────
now = datetime.now().strftime("%Y-%m-%d  %H:%M:%S")
st.markdown(f"""
<div class="garuda-header">
    <div>
        <div class="garuda-logo">🦅 GARUDA TERMINAL</div>
        <div class="garuda-sub">IDX Open-Source Analytics Platform</div>
    </div>
    <div class="garuda-live">
        <div class="live-dot"></div>
        LIVE  ·  {now}  WIB
    </div>
</div>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  SIDEBAR
# ──────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="section-title">⚙ Configuration</div>', unsafe_allow_html=True)

    custom_ticker = st.text_input("Custom Ticker (IDX)", placeholder="e.g. BBCA, TLKM, GOTO").strip().upper()
    selected_pop  = st.selectbox("— or Pick Popular —", [""] + IDX_POPULAR)
    ticker        = custom_ticker or selected_pop or "BBCA"

    period_map = {"1 Month":"1mo","3 Months":"3mo","6 Months":"6mo",
                  "1 Year":"1y","2 Years":"2y","5 Years":"5y"}
    period_lbl = st.selectbox("Historical Period", list(period_map.keys()), index=2)
    period     = period_map[period_lbl]

    st.markdown('<div class="section-title">🎲 Monte Carlo</div>', unsafe_allow_html=True)
    n_sims = st.slider("Simulations", 200, 5000, 1000, 200)
    n_days = st.slider("Forecast Days", 5, 60, 20, 5)

    st.markdown('<div class="section-title">⚠ Risk Settings</div>', unsafe_allow_html=True)
    confidence  = st.selectbox("VaR Confidence", [0.90, 0.95, 0.99], index=1,
                                format_func=lambda x: f"{int(x*100)}%")
    horizon     = st.selectbox("VaR Horizon (days)", [1, 5, 10], index=0)
    position_m  = st.number_input("Portfolio (IDR Juta)", min_value=1.0, value=10.0, step=1.0)
    position    = position_m * 1_000_000

    st.markdown("---")
    run_btn = st.button("▶  ANALYZE")
    st.markdown("""
    <div style="font-family:'IBM Plex Mono';font-size:9px;color:#555568;margin-top:16px;line-height:1.6;">
    DATA: yfinance · IDNFinancials<br>
    MATH: GBM · VPT · MFI · VaR<br>
    BUILD: Streamlit · Plotly<br>
    © 2025 Garuda Open-Source
    </div>
    """, unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  MAIN CONTENT
# ──────────────────────────────────────────────────────────────
if not run_btn and "df_cache" not in st.session_state:
    st.markdown("""
    <div style="text-align:center;padding:80px 0;font-family:'IBM Plex Mono';">
        <div style="font-size:64px;margin-bottom:16px;">🦅</div>
        <div style="font-size:22px;color:#f7941d;letter-spacing:4px;font-weight:600;">
            GARUDA OPEN-SOURCE
        </div>
        <div style="font-size:12px;color:#555568;letter-spacing:3px;margin-top:8px;">
            SELECT A TICKER · CONFIGURE · CLICK ANALYZE
        </div>
        <div style="margin-top:40px;font-size:11px;color:#2a2a3e;">
            Monte Carlo GBM · VPT · MFI · VaR · Bloomberg Dark
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# ── LOAD DATA ──
if run_btn or "df_cache" not in st.session_state or st.session_state.get("last_ticker") != ticker:
    with st.spinner(f"Fetching {ticker}.JK from markets..."):
        df_raw  = fetch_price_data(ticker, period)
        st.session_state["df_cache"]      = df_raw
        st.session_state["last_ticker"]   = ticker
        st.session_state["fund_cache"]    = fetch_fundamental(ticker)
        st.session_state["info_cache"]    = fetch_yf_info(ticker)

df      = st.session_state["df_cache"]
fund    = st.session_state["fund_cache"]
info    = st.session_state["info_cache"]

if df.empty:
    st.error(f"❌ Could not load data for **{ticker}.JK**. Check the ticker and try again.")
    st.stop()

df = compute_indicators(df)
signals = generate_signals(df)
last    = df.iloc[-1]
prev    = df.iloc[-2] if len(df) > 1 else last
chg_pct = (last["close"] - prev["close"]) / prev["close"] * 100 if prev["close"] else 0
chg_cls = "metric-change-pos" if chg_pct >= 0 else "metric-change-neg"
chg_sym = "▲" if chg_pct >= 0 else "▼"

# ── KPI ROW ──
c1, c2, c3, c4, c5 = st.columns(5)
kpis = [
    ("LAST PRICE", f"Rp {last['close']:,.0f}", f"{chg_sym} {abs(chg_pct):.2f}%", chg_cls),
    ("52W HIGH",   f"Rp {df['high'].max():,.0f}", f"Curr: {(last['close']/df['high'].max()-1)*100:.1f}% off", "metric-change-neu"),
    ("52W LOW",    f"Rp {df['low'].min():,.0f}",  f"Curr: {(last['close']/df['low'].min()-1)*100:.1f}% above","metric-change-pos"),
    ("AVG VOLUME", f"{df['volume'].mean()/1e6:.1f}M", f"Last: {last['volume']/1e6:.1f}M", "metric-change-neu"),
    ("RSI (14)",   f"{last.get('rsi', 0):.1f}",
     "Overbought" if last.get("rsi",50)>70 else "Oversold" if last.get("rsi",50)<30 else "Neutral",
     "metric-change-neg" if last.get("rsi",50)>70 else "metric-change-pos" if last.get("rsi",50)<30 else "metric-change-neu"),
]
for col, (label, val, sub, cls) in zip([c1,c2,c3,c4,c5], kpis):
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{val}</div>
            <div class="{cls}">{sub}</div>
        </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── TABS ──
tab1, tab2, tab3 = st.tabs(["📡  MARKET PULSE", "🎲  PROBABILISTIC FORECAST", "⚠  RISK ANALYTICS"])

# ═══════════════════════════════════════════════════════════════
#  TAB 1 — MARKET PULSE
# ═══════════════════════════════════════════════════════════════
with tab1:
    col_chart, col_signals = st.columns([3, 1])

    with col_chart:
        st.plotly_chart(chart_candlestick(df, ticker), use_container_width=True)

    with col_signals:
        st.markdown('<div class="section-title">🧠 Signal Engine</div>', unsafe_allow_html=True)
        bias  = signals["bias"]
        badge = ("badge-bull" if bias=="BULLISH" else
                 "badge-bear" if bias=="BEARISH" else "badge-neu")
        st.markdown(f"""
        <div style="text-align:center;margin:16px 0;">
            <span class="badge {badge}">{bias}</span>
            <div style="font-family:'IBM Plex Mono';font-size:11px;color:#9090a8;margin-top:8px;">
                Composite Score: <b>{signals['score']:+d}</b>
            </div>
        </div>""", unsafe_allow_html=True)

        for icon, text in signals.get("signals", []):
            st.markdown(f"""
            <div style="background:#13131c;border-left:2px solid #2a2a3e;
                        padding:8px 12px;margin:4px 0;font-family:'IBM Plex Mono';font-size:10px;
                        color:#9090a8;border-radius:2px;">
                {icon} {text}
            </div>""", unsafe_allow_html=True)

        st.markdown('<div class="section-title" style="margin-top:20px;">💼 Fundamentals</div>',
                    unsafe_allow_html=True)

        src_color = "#00e676" if fund["source"]=="idnfinancials" else "#f7941d"
        st.markdown(f"""
        <div style="font-family:'IBM Plex Mono';font-size:9px;color:{src_color};
                    margin-bottom:10px;">SOURCE: {fund['source'].upper()}</div>
        """, unsafe_allow_html=True)

        fund_rows = [
            ("Mkt Cap",   fmt_idr(fund.get("market_cap"))),
            ("P/E Ratio", fmt_num(fund.get("pe_ratio"))),
            ("P/B Ratio", fmt_num(fund.get("pb_ratio"))),
            ("EPS",       fmt_idr(fund.get("eps"))),
            ("Div Yield", fmt_num(fund.get("div_yield"), pct=True) if fund.get("div_yield") and fund.get("div_yield") < 1 else fmt_num(fund.get("div_yield"))),
            ("ROE",       fmt_num(fund.get("roe"), pct=True) if fund.get("roe") and abs(float(fund.get("roe") or 0)) < 10 else fmt_num(fund.get("roe"))),
            ("D/E Ratio", fmt_num(fund.get("debt_equity"))),
            ("Sector",    str(fund.get("sector") or info.get("sector") or "—")),
        ]
        for label, val in fund_rows:
            st.markdown(f"""
            <div style="display:flex;justify-content:space-between;font-family:'IBM Plex Mono';
                        font-size:10px;padding:5px 0;border-bottom:1px solid #1e1e2e;">
                <span style="color:#555568;">{label}</span>
                <span style="color:#e8e8f0;">{val}</span>
            </div>""", unsafe_allow_html=True)

    # OHLCV table
    st.markdown('<div class="section-title" style="margin-top:20px;">📋 Recent OHLCV Data</div>',
                unsafe_allow_html=True)
    show_df = df[["open","high","low","close","volume"]].tail(15).sort_index(ascending=False)
    show_df.index = show_df.index.strftime("%Y-%m-%d")
    st.dataframe(show_df.style.format({
        "open":f"Rp {{:,.0f}}", "high":f"Rp {{:,.0f}}",
        "low":f"Rp {{:,.0f}}", "close":f"Rp {{:,.0f}}",
        "volume": "{:,.0f}",
    }).background_gradient(subset=["close"], cmap="RdYlGn"),
    use_container_width=True, height=380)

# ═══════════════════════════════════════════════════════════════
#  TAB 2 — PROBABILISTIC FORECAST
# ═══════════════════════════════════════════════════════════════
with tab2:
    st.markdown(f"""
    <div class="info-box">
        📌  GBM assumes log-normal returns with constant drift (μ) and volatility (σ).
        This is a <b>probabilistic tool</b>, not a prediction. Always combine with fundamental analysis.
    </div>""", unsafe_allow_html=True)

    with st.spinner(f"Running {n_sims:,} GBM simulations..."):
        gbm   = GeometricBrownianMotion(df["close"], n_days=n_days, n_sims=n_sims)
        paths = gbm.simulate()
        summ  = gbm.summary(paths)

    st.plotly_chart(chart_gbm_cloud(paths, df, ticker, n_days), use_container_width=True)

    # Summary metrics
    s1, s2, s3, s4, s5, s6 = st.columns(6)
    mc_kpis = [
        ("Expected (Mean)", f"Rp {summ['expected']:,.0f}",
         f"{(summ['expected']/gbm.S0-1)*100:+.2f}%", "metric-change-pos" if summ['expected']>=gbm.S0 else "metric-change-neg"),
        ("Bearish P5",      f"Rp {summ['p5']:,.0f}",
         f"{(summ['p5']/gbm.S0-1)*100:+.2f}%", "metric-change-neg"),
        ("P25",             f"Rp {summ['p25']:,.0f}",
         f"{(summ['p25']/gbm.S0-1)*100:+.2f}%", "metric-change-neg" if summ['p25']<gbm.S0 else "metric-change-pos"),
        ("Median P50",      f"Rp {summ['p50']:,.0f}",
         f"{(summ['p50']/gbm.S0-1)*100:+.2f}%", "metric-change-pos" if summ['p50']>=gbm.S0 else "metric-change-neg"),
        ("P75",             f"Rp {summ['p75']:,.0f}",
         f"{(summ['p75']/gbm.S0-1)*100:+.2f}%", "metric-change-pos"),
        ("Bullish P95",     f"Rp {summ['p95']:,.0f}",
         f"{(summ['p95']/gbm.S0-1)*100:+.2f}%", "metric-change-pos"),
    ]
    for col, (label, val, sub, cls) in zip([s1,s2,s3,s4,s5,s6], mc_kpis):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value" style="font-size:16px;">{val}</div>
                <div class="{cls}">{sub}</div>
            </div>""", unsafe_allow_html=True)

    # GBM parameters
    st.markdown("<br>", unsafe_allow_html=True)
    pa, pb, pc, pd_ = st.columns(4)
    params = [
        ("Annual Drift (μ)", f"{summ['mu_ann']*100:+.2f}%"),
        ("Annual Vol (σ)",   f"{summ['vol_ann']*100:.2f}%"),
        ("P(Up) in {n_days}d", f"{summ['prob_up']:.1f}%"),
        ("Scenario Max Gain",   f"{summ['max_gain']:+.2f}%"),
    ]
    params[2] = (f"P(Up) in {n_days}d", f"{summ['prob_up']:.1f}%")
    for col, (label, val) in zip([pa,pb,pc,pd_], params):
        with col:
            st.markdown(f"""
            <div style="background:#13131c;border:1px solid #1e1e2e;border-radius:3px;
                        padding:12px;font-family:'IBM Plex Mono';text-align:center;">
                <div style="font-size:9px;color:#555568;letter-spacing:2px;margin-bottom:6px;">{label}</div>
                <div style="font-size:18px;color:#f7941d;font-weight:600;">{val}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown(f"""
    <div class="warn-box" style="margin-top:16px;">
        ⚠  GBM Parameters: μ_annual = {summ['mu_ann']*100:+.2f}% | σ_annual = {summ['vol_ann']*100:.2f}%
        | S₀ = Rp {gbm.S0:,.0f} | Sims = {n_sims:,} | Horizon = {n_days} days
    </div>""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
#  TAB 3 — RISK ANALYTICS
# ═══════════════════════════════════════════════════════════════
with tab3:
    log_ret = np.log(df["close"] / df["close"].shift(1)).dropna()
    var     = compute_var(df["close"], confidence=confidence,
                          horizon=horizon, position_idr=position)

    # Risk KPIs
    r1, r2, r3, r4 = st.columns(4)
    conf_lbl = f"{int(confidence*100)}%"
    risk_kpis = [
        ("VaR ({conf}% · {h}d)".format(conf=conf_lbl, h=horizon),
         fmt_idr(var["var_idr"]), f"{var['var_pct']:.2f}% of portfolio", "metric-change-neg"),
        ("CVaR (Expected Shortfall)",
         fmt_idr(var["cvar_idr"]), f"{var['cvar_pct']:.2f}% tail loss", "metric-change-neg"),
        ("Annual Volatility",
         f"{var['vol_ann']:.2f}%", f"Daily σ = {var['vol_ann']/16:.2f}%", "metric-change-neu"),
        ("Sharpe Ratio",
         f"{var['sharpe']:.3f}",
         "Good" if var['sharpe']>1 else "Moderate" if var['sharpe']>0.5 else "Poor",
         "metric-change-pos" if var['sharpe']>1 else "metric-change-neg" if var['sharpe']<0.5 else "metric-change-neu"),
    ]
    for col, (label, val, sub, cls) in zip([r1,r2,r3,r4], risk_kpis):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value" style="font-size:18px;">{val}</div>
                <div class="{cls}">{sub}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_dist, col_dd = st.columns([1.6, 1])

    with col_dist:
        st.plotly_chart(chart_return_dist(log_ret, var["var_pct"]), use_container_width=True)

    with col_dd:
        st.markdown('<div class="section-title">📉 Drawdown Metrics</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div style="font-family:'IBM Plex Mono';">
            <div style="background:#13131c;border:1px solid #1e1e2e;border-radius:3px;padding:16px;margin-bottom:8px;">
                <div style="font-size:10px;color:#555568;letter-spacing:2px;margin-bottom:4px;">MAX DRAWDOWN</div>
                <div style="font-size:28px;color:#ff3d57;font-weight:600;">{var['max_dd']:.2f}%</div>
            </div>
            <div style="background:#13131c;border:1px solid #1e1e2e;border-radius:3px;padding:16px;margin-bottom:8px;">
                <div style="font-size:10px;color:#555568;letter-spacing:2px;margin-bottom:4px;">ANNUAL RETURN (HIST)</div>
                <div style="font-size:22px;color:{'#00e676' if var['mu_ann']>=0 else '#ff3d57'};font-weight:600;">
                    {var['mu_ann']:+.2f}%
                </div>
            </div>
            <div style="background:#13131c;border:1px solid #1e1e2e;border-radius:3px;padding:16px;">
                <div style="font-size:10px;color:#555568;letter-spacing:2px;margin-bottom:4px;">VAR INTERPRETATION</div>
                <div style="font-size:11px;color:#9090a8;line-height:1.7;">
                    With {conf_lbl} confidence, the portfolio will not lose more than
                    <span style="color:#ff3d57;">{fmt_idr(var['var_idr'])}</span> in
                    <span style="color:#f7941d;">{horizon} trading day(s)</span>.
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.plotly_chart(chart_drawdown(df["close"], ticker), use_container_width=True)

    # Risk explanation
    st.markdown(f"""
    <div class="info-box">
        📐 <b>Variance-Covariance VaR</b><br>
        Formula: VaR = −(μ·h + z<sub>α</sub>·σ·√h) × Position<br>
        μ_daily = {float(log_ret.mean())*100:.4f}% | σ_daily = {float(log_ret.std())*100:.4f}% |
        z({conf_lbl}) = {abs(float(__import__('scipy').stats.norm.ppf(1-confidence))):.3f} |
        Horizon = {horizon}d | Position = {fmt_idr(position)}
    </div>""", unsafe_allow_html=True)

    # Bandarmology section
    st.markdown('<div class="section-title" style="margin-top:20px;">🔍 Bandarmology (Smart Money Proxy)</div>',
                unsafe_allow_html=True)
    st.markdown("""
    <div class="warn-box">
        ℹ Since direct broker-summary APIs are restricted, Garuda uses VPT (Volume Price Trend)
        and MFI (Money Flow Index) as open-source proxies for institutional activity detection.
    </div>""", unsafe_allow_html=True)

    bc1, bc2 = st.columns(2)
    with bc1:
        if "vpt" in df.columns:
            vpt_trend = "Rising 📈" if df["vpt"].iloc[-1] > df["vpt"].iloc[-5] else "Falling 📉"
            vpt_color = "#00e676" if "Rising" in vpt_trend else "#ff3d57"
            st.markdown(f"""
            <div style="background:#13131c;border:1px solid #1e1e2e;border-radius:3px;padding:16px;">
                <div style="font-size:10px;color:#555568;letter-spacing:2px;margin-bottom:8px;">
                    VPT — VOLUME PRICE TREND
                </div>
                <div style="font-size:20px;color:{vpt_color};font-weight:600;">{vpt_trend}</div>
                <div style="font-size:10px;color:#9090a8;margin-top:6px;">
                    Cumulative: {df['vpt'].iloc[-1]/1e9:.2f}B units<br>
                    Interpretation: {'Buying pressure dominant → possible accumulation' if 'Rising' in vpt_trend else 'Selling pressure dominant → possible distribution'}
                </div>
            </div>""", unsafe_allow_html=True)

    with bc2:
        if "mfi" in df.columns:
            mfi_val   = df["mfi"].iloc[-1]
            mfi_label = "Overbought" if mfi_val>80 else "Oversold" if mfi_val<20 else "Neutral"
            mfi_color = "#ff3d57" if mfi_val>80 else "#00e676" if mfi_val<20 else "#9090a8"
            st.markdown(f"""
            <div style="background:#13131c;border:1px solid #1e1e2e;border-radius:3px;padding:16px;">
                <div style="font-size:10px;color:#555568;letter-spacing:2px;margin-bottom:8px;">
                    MFI — MONEY FLOW INDEX (14)
                </div>
                <div style="font-size:20px;color:{mfi_color};font-weight:600;">{mfi_val:.1f}  [{mfi_label}]</div>
                <div style="font-size:10px;color:#9090a8;margin-top:6px;">
                    {'Smart money likely distributing at high prices' if mfi_val>80 else 'Smart money may be accumulating at low prices' if mfi_val<20 else 'No extreme institutional signal detected'}
                </div>
            </div>""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  FOOTER
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div style="margin-top:40px;padding:16px 24px;background:#111118;
            border-top:1px solid #1e1e2e;font-family:'IBM Plex Mono';
            font-size:9px;color:#2a2a3e;text-align:center;letter-spacing:2px;">
    GARUDA OPEN-SOURCE TERMINAL  ·  FOR EDUCATIONAL & RESEARCH PURPOSES ONLY  ·
    NOT FINANCIAL ADVICE  ·  DATA: YFINANCE / IDNFINANCIALS  ·
    MIT LICENSE 2025
</div>
""", unsafe_allow_html=True)
