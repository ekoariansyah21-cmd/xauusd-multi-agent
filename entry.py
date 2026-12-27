
def check_entry(trend, liquidity_sweep, bos, order_block):
    if (
        trend == "BUY"
        and liquidity_sweep == "BUY"
        and bos == "BUY"
        and order_block == "BUY"
    ):
        signal = "BUY"

    elif (
        trend == "SELL"
        and liquidity_sweep == "SELL"
        and bos == "SELL"
        and order_block == "SELL"
    ):
        signal = "SELL"

    else:
        signal = "WAIT"

    return {
        "agent": "ENTRY AI",
        "signal": signal,
        "confirmation": "ICT"
    }
