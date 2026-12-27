
from scanner import analyze_market
from news import analyze_news
from entry import check_entry
from risk import calculate_risk
from telegram_bot import send_signal

def run_analysis(data):
    trend = analyze_market(
        data["price"],
        data["ema50"],
        data["ema200"]
    )

    news = analyze_news(data["usd_impact"])

    entry = check_entry(
        trend["signal"],
        data["liquidity_sweep"],
        data["bos"],
        data["order_block"]
    )

    risk = calculate_risk(data["balance"], 1)

    final_signal = entry["signal"]

    if news["gold_bias"] != "WAIT":
        if news["gold_bias"] != final_signal:
            final_signal = "WAIT"

    result = {
        "symbol": "XAUUSD",
        "signal": final_signal,
        "risk": risk,
        "news": news
    }

    send_signal(
        f"XAUUSD SIGNAL: {final_signal}\n"
        f"Risk: {risk['max_loss']}"
    )

    return result
