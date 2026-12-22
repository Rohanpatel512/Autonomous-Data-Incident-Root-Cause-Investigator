from langgraph.graph import StateGraph, START, END 
from langgraph.graph.message import add_message 
from state import IncidentState
from nodes import triage_agent, sql_agent, code_auditor_agent, hitl_agent

graph = StateGraph(IncidentState)

# Add all nodes (Agents) to the graph 
graph.add_node("triage_agent", triage_agent)
graph.add_node("sql_agent", sql_agent)
graph.add_node("code_auditor_agent", code_auditor_agent)
graph.add_node("hitl_agent", hitl_agent)


# Add edges to the graph 
graph.add_edge(START, "triage_agent")
graph.add_edge("triage_agent", "sql_agent")
graph.add_edge("sql_agent", "code_auditor_agent")
graph.add_edge("code_auditor_agent", "hitl_agent")
graph.add_edge("hitl_agent", END)

multi_agent_graph = graph.compile()
