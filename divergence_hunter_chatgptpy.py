import pandas as pd
import numpy as np
import time
import logging
import yfinance as yf
from dataclasses import dataclass

# ==============================
# CONFIG
# ==============================

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

@dataclass
class Config:
    symbol: str = "BTC-USD"
    interval: str = "1h"
    lookback: str = "7d"
    rsi_period: int = 14
    ema_period: int = 50
    rr_ratio: float = 2.0
    loop_seconds: int = 60  # cada cuánto corre

config = Config()

# ==============================
# DATA
# ==============================

def get_data():
    df = yf.download(
        config.symbol,
        interval=config.interval,
        period=config.lookback,
        progress=False
    )

    df = df.rename(columns={
        "Close": "close",
        "High": "high",
        "Low": "low"
    })

    return df.dropna()

# ==============================
# INDICADORES
# ==============================

def rsi(series, period):
    delta = series.diff()
    gain = delta.clip(lower=0).rolling(period).mean()
    loss = -delta.clip(upper=0).rolling(period).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))


def ema(series, period):
    return series.ewm(span=period, adjust=False).mean()

# ==============================
# PIVOTS
# ==============================

def pivots(series, left=3, right=3):
    highs, lows = [], []

    for i in range(left, len(series) - right):
        window = series[i-left:i+right+1]
        if series[i] == window.max():
            highs.append(i)
        if series[i] == window.min():
            lows.append(i)

    return highs, lows

# ==============================
# DIVERGENCIAS
# ==============================

def bullish(price, rsi_vals, lows):
    signals = []
    for i in range(1, len(lows)):
        p1, p2 = lows[i-1], lows[i]
        if price[p2] < price[p1] and rsi_vals[p2] > rsi_vals[p1]:
            signals.append(p2)
    return signals


def bearish(price, rsi_vals, highs):
    signals = []
    for i in range(1, len(highs)):
        p1, p2 = highs[i-1], highs[i]
        if price[p2] > price[p1] and rsi_vals[p2] < rsi_vals[p1]:
            signals.append(p2)
    return signals

# ==============================
# ESTRATEGIA
# ==============================

def run_strategy(df):
    df["rsi"] = rsi(df["close"], config.rsi_period)
    df["ema"] = ema(df["close"], config.ema_period)

    highs, lows = pivots(df["close"])

    bull = bullish(df["close"], df["rsi"], lows)
    bear = bearish(df["close"], df["rsi"], highs)

    signals = []

    for i in bull:
        if df["close"].iloc[i] > df["ema"].iloc[i]:
            signals.append(("LONG", df.index[i], df["close"].iloc[i]))

    for i in bear:
        if df["close"].iloc[i] < df["ema"].iloc[i]:
            signals.append(("SHORT", df.index[i], df["close"].iloc[i]))

    return signals

# ==============================
# BOT LOOP
# ==============================

def run_bot():
    logging.info("Bot iniciado...")

    while True:
        try:
            df = get_data()

            signals = run_strategy(df)

            if signals:
                logging.info(f"Señales detectadas: {signals[-3:]}")
            else:
                logging.info("Sin señales")

        except Exception as e:
            logging.error(f"Error: {e}")

        time.sleep(config.loop_seconds)

# ==============================
# MAIN
# ==============================

if __name__ == "__main__":
    run_bot()
