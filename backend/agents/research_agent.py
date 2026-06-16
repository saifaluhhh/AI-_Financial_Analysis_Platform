from duckduckgo_search import DDGS

def research_agent_node(state):
    ticker = state["ticker"]
    print(f"--- Research Agent: Analyzing news for {ticker} ---")
    
    results = []
    try:
        with DDGS() as ddgs:
            news = ddgs.news(f"{ticker} stock news", max_results=5)
            results = list(news)
    except Exception as e:
        print(f"Error fetching news: {e}")
        
    summary = "\n".join([f"- {r['title']}" for r in results]) if results else "No recent news found."
    
    sentiment = 0.5
    if "up" in summary.lower() or "growth" in summary.lower() or "buy" in summary.lower():
        sentiment = 0.8
    elif "down" in summary.lower() or "crash" in summary.lower() or "sell" in summary.lower():
        sentiment = 0.2
        
    return {"research_summary": summary, "news_sentiment": sentiment}
