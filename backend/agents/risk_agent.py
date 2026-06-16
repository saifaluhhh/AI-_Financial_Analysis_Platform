def risk_agent_node(state):
    ticker = state["ticker"]
    print(f"--- Risk Agent: Calculating risk for {ticker} ---")
    
    sentiment = state.get("news_sentiment", 0.5)
    financials = state.get("financials", {})
    pe_ratio = financials.get("pe_ratio", 15)
    
    risk_score = 50
    if pe_ratio and pe_ratio > 30:
        risk_score += 20
    if sentiment < 0.4:
        risk_score += 20
    elif sentiment > 0.7:
        risk_score -= 20
        
    risk_score = max(0, min(100, risk_score))
    
    metrics = {
        "volatility_est": "High" if risk_score > 70 else ("Low" if risk_score < 30 else "Medium"),
        "beta_est": 1.2 if risk_score > 60 else 0.8
    }

    return {"risk_score": risk_score, "risk_metrics": metrics}
