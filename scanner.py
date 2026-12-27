
def analyze_market(price, ema50, ema200):
    if ema50 > ema200 and price > ema50:
        signal = "BUY"
    elif ema50 < ema200 and price < ema50:
        signal = "SELL"
    else:
        signal = "WAIT"

    return {
        "symbol": "XAUUSD",
        "signal": signal,
        "price": price,
        "strategy": "EMA Trend Scanner"
    }
