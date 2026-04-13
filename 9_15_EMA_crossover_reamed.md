Crypto Trading Strategy – EMA 9/15 + Multi-Factor Filters

Overview

This project implements a systematic crypto trading strategy that combines:

- Trend-following (EMA crossover)
- Momentum filtering (RSI)
- Volume confirmation
- Volatility filtering (ATR)
- Risk management (ATR-based SL/TP)

The goal is to generate high-probability trade signals by filtering out low-quality market conditions.

⚙️ Strategy Components

1. 📈 Trend Identification
EMA 9 (Fast)
EMA 15 (Slow)
EMA 200 (Trend Filter)

Logic:
Bullish trend → Price above EMA 200
Bearish trend → Price below EMA 200

-- Ensures trades are taken in the direction of the broader trend

2. 🔁 Entry Trigger (EMA Crossover)

Buy Signal: EMA 9 crosses above EMA 15
Sell Signal: EMA 9 crosses below EMA 15

-- Captures momentum shifts

3. 🕯 Candle Confirmation

Buy → Bullish candle (close > open)
Sell → Bearish candle (close < open)

-- Avoids weak or indecisive entries

4. 📊 Volume Filter

Volume must be greater than its 10-period moving average

-- Confirms market participation

5. 📉 RSI Filter

RSI < 70 → Valid for long
RSI > 30 → Valid for short

-- Prevents entering overbought/oversold extremes

6. ⚡ Trend Strength (EMA Slope)

EMA 9 slope over last 5 candles:

slope = EMA9(current) - EMA9(5 candles ago)

Strong trend if:

|slope| > threshold

-- Filters out sideways markets

7. 🌊 Volatility Filter (ATR)

ATR compared with its 20-period average

Valid if:

ATR > 0.8 * ATR_mean

-- Ensures sufficient price movement for profitability

🎯 Entry Conditions

✅ Long Entry

All conditions must be true:

- EMA 9 crosses above EMA 15
- Price above EMA 200
- Bullish candle
- High volume
- RSI < 70
- Strong trend (EMA slope)
- Good volatility

❌ Short Entry

All conditions must be true:

- EMA 9 crosses below EMA 15
- Price below EMA 200
- Bearish candle
- High volume
- RSI > 30
- Strong trend (EMA slope)
- Good volatility

🛡 Risk Management

Stop Loss (SL)

Based on ATR:

SL = Entry Price ± (ATR × 1.5)
Take Profit (TP)

Risk-Reward Ratio = 1:2

TP = SL × 2

-- Maintains consistent risk discipline

📊 Output

The script outputs:

Buy/Sell signals
Entry price
Stop Loss
Take Profit

Example:

Price: 67000
Signal: BUY
SL: 66000
TP: 69000

🧪 Use Cases:

Backtesting trading strategies
Signal generation
Strategy prototyping
Educational understanding of multi-factor trading systems