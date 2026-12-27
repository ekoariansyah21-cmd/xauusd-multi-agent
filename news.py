
def analyze_news(usd_impact):
    if usd_impact == "BULLISH":
        gold_bias = "SELL"
    elif usd_impact == "BEARISH":
        gold_bias = "BUY"
    else:
        gold_bias = "WAIT"

    return {
        "agent": "NEWS AI",
        "usd_impact": usd_impact,
        "gold_bias": gold_bias
    }
