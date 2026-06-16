import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def report_agent_node(state):
    ticker = state["ticker"]
    print(f"--- Report Agent: Generating report for {ticker} ---")
    
    risk_score = state.get("risk_score", 50)
    sentiment = state.get("news_sentiment", 0.5)
    stock_data = state.get("stock_data", {})
    
    recommendation = "HOLD"
    if risk_score < 40 and sentiment >= 0.5:
        recommendation = "BUY"
    elif risk_score > 70 or sentiment < 0.3:
        recommendation = "SELL"
        
    os.makedirs("reports", exist_ok=True)
    report_path = f"reports/{ticker}_analysis_report.pdf"
    
    try:
        c = canvas.Canvas(report_path, pagesize=letter)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(100, 750, f"Financial Analysis Report: {ticker}")
        
        c.setFont("Helvetica", 12)
        c.drawString(100, 700, f"Recommendation: {recommendation}")
        c.drawString(100, 680, f"Risk Score: {risk_score}/100")
        c.drawString(100, 660, f"News Sentiment: {sentiment:.2f}")
        c.drawString(100, 640, f"Latest Close: ${stock_data.get('latest_close', 0):.2f}")
        
        c.drawString(100, 600, "Recent News Summary:")
        y = 580
        for line in state.get("research_summary", "").split("\n"):
            c.drawString(120, y, line[:80] + ("..." if len(line) > 80 else ""))
            y -= 20
            if y < 100:
                break
                
        c.save()
    except Exception as e:
        print(f"Error generating PDF: {e}")
        report_path = ""

    return {"recommendation": recommendation, "final_report_path": report_path}
