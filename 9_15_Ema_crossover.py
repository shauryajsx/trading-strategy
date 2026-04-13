import pandas as pd
import numpy as np
import requests

# =========================
# FETCH DATA (BINANCE)
# =========================
def fetch_data(symbol="BTCUSDT", interval="1h", limit=500):
    url = "https://api.binance.com/api/v3/klines"
    params = {"symbol": symbol, "interval": interval, "limit": limit}
    data = requests.get(url, params=params).json()

    df = pd.DataFrame(data, columns=[
        "time","open","high","low","close","volume",
        "close_time","qav","trades","tbbav","tbqav","ignore"
    ])

    df["close"] = df["close"].astype(float)
    df["open"] = df["open"].astype(float)
    df["high"] = df["high"].astype(float)
    df["low"] = df["low"].astype(float)
    df["volume"] = df["volume"].astype(float)

    return df

df = fetch_data()

# =========================
# INDICATORS
# =========================
def ema(series, period):
    return series.ewm(span=period, adjust=False).mean()

def rsi(series, period=14):
    delta = series.diff()
    gain = np.where(delta > 0, delta, 0)
    loss = np.where(delta < 0, -delta, 0)

    gain = pd.Series(gain).rolling(period).mean()
    loss = pd.Series(loss).rolling(period).mean()

    rs = gain / loss
    return 100 - (100 / (1 + rs))

def atr(df, period=14):
    high_low = df["high"] - df["low"]
    high_close = np.abs(df["high"] - df["close"].shift())
    low_close = np.abs(df["low"] - df["close"].shift())

    tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    return tr.rolling(period).mean()

# Indicators
df["ema9"] = ema(df["close"], 9)
df["ema15"] = ema(df["close"], 15)
df["ema200"] = ema(df["close"], 200)

df["rsi"] = rsi(df["close"])
df["vol_avg"] = df["volume"].rolling(10).mean()
df["atr"] = atr(df)

# =========================
# CONDITIONS
# =========================

# Crossovers
df["bull_cross"] = (df["ema9"] > df["ema15"]) & (df["ema9"].shift() <= df["ema15"].shift())
df["bear_cross"] = (df["ema9"] < df["ema15"]) & (df["ema9"].shift() >= df["ema15"].shift())

# Trend
df["above_trend"] = df["close"] > df["ema200"]
df["below_trend"] = df["close"] < df["ema200"]

# Candle
df["bull_candle"] = df["close"] > df["open"]
df["bear_candle"] = df["close"] < df["open"]

# Volume
df["high_volume"] = df["volume"] > df["vol_avg"]

# RSI filter
df["valid_long_rsi"] = df["rsi"] < 70
df["valid_short_rsi"] = df["rsi"] > 30

# Trend strength (EMA slope)
df["ema_slope"] = df["ema9"] - df["ema9"].shift(5)
df["strong_trend"] = abs(df["ema_slope"]) > 0.05

# Volatility filter
df["min_atr"] = df["atr"].rolling(20).mean()
df["good_volatility"] = df["atr"] > df["min_atr"] * 0.8

# =========================
# SIGNALS
# =========================
df["buy"] = (
    df["bull_cross"] &
    df["bull_candle"] &
    df["above_trend"] &
    df["high_volume"] &
    df["valid_long_rsi"] &
    df["strong_trend"] &
    df["good_volatility"]
)

df["sell"] = (
    df["bear_cross"] &
    df["bear_candle"] &
    df["below_trend"] &
    df["high_volume"] &
    df["valid_short_rsi"] &
    df["strong_trend"] &
    df["good_volatility"]
)

# =========================
# TP / SL (ATR BASED)
# =========================
ATR_MULTIPLIER = 1.5
RR = 2

df["sl_long"] = df["close"] - df["atr"] * ATR_MULTIPLIER
df["tp_long"] = df["close"] + df["atr"] * ATR_MULTIPLIER * RR

df["sl_short"] = df["close"] + df["atr"] * ATR_MULTIPLIER
df["tp_short"] = df["close"] - df["atr"] * ATR_MULTIPLIER * RR

# =========================
# OUTPUT
# =========================
signals = df[df["buy"] | df["sell"]][[
    "close", "buy", "sell", "tp_long", "sl_long", "tp_short", "sl_short"
]]

print(signals.tail(10))