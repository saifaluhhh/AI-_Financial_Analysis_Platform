from langgraph.graph import StateGraph, END
from typing import TypedDict, Dict, Any
from agents.data_agent import data_agent_node
from agents.research_agent import research_agent_node
from agents.risk_agent import risk_agent_node
from agents.report_agent import report_agent_node

class AgentState(TypedDict):
    ticker: str
    stock_data: Dict[str, Any]
    financials: Dict[str, Any]
    news_sentiment: float
    research_summary: str
    risk_score: float
    risk_metrics: Dict[str, Any]
    final_report_path: str
    recommendation: str

def run_analysis_workflow(ticker: str) -> Dict[str, Any]:
    workflow = StateGraph(AgentState)

    workflow.add_node("data_agent", data_agent_node)
    workflow.add_node("research_agent", research_agent_node)
    workflow.add_node("risk_agent", risk_agent_node)
    workflow.add_node("report_agent", report_agent_node)

    workflow.add_edge("data_agent", "research_agent")
    workflow.add_edge("research_agent", "risk_agent")
    workflow.add_edge("risk_agent", "report_agent")
    workflow.add_edge("report_agent", END)

    workflow.set_entry_point("data_agent")
    app = workflow.compile()

    inputs = {"ticker": ticker}
    result = app.invoke(inputs)
    
    return {
        "ticker": result["ticker"],
        "risk_score": result.get("risk_score"),
        "recommendation": result.get("recommendation"),
        "report_path": result.get("final_report_path")
    }
