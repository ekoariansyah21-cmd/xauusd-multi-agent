
def calculate_risk(balance, risk_percent=1):
    if balance <= 0:
        return {
            "valid": False,
            "message": "Invalid balance"
        }

    risk_amount = balance * risk_percent / 100

    return {
        "agent": "RISK MANAGER",
        "balance": balance,
        "risk_percent": risk_percent,
        "max_loss": round(risk_amount, 2),
        "valid": True
    }
