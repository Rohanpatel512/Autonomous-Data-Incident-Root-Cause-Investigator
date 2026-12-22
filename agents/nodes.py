from agents.state import IncidentState
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from tools import * 

def triage_agent(state: IncidentState):
    """
    This agent is responsible for finding out which tables were impacted
    and identifying upstream tables that feed broken tables.

    Parameters:
        state (IncidentState) - The current shared state 
    """

    pass

def sql_agent(state: IncidentState):

    """
    This agent is responsible for isolating bad data 
    and pinpointing the exact anomaly by executing read-only 
    SQL queries.

    Parameters:
        state (IncidentState) - The current shared state
    
    """

    pass 

def code_auditor_agent(state: IncidentState):
    """
    This agent is responsible for finding out who and what caused
    the issue.

    Parameters:
        state (IncidentState) - The current shared state
    """

    pass

def hitl_agent(state: IncidentState):
    """
    This agent is responsible for propsing a fix safely and then
    drafting a root cause analysis and a suggested fix.

    Parameters:
        state (IncidentState) - The current shared state
    """

    pass 