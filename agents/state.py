from pydantic import BaseModel, Field
from typing import List, Optional, Literal
from datetime import datetime


class IncidentState(BaseModel):

    # Start of graph 
    table_name: str
    timestamp: datetime 
    error_log: str 

    # For Agent 1
    upstream_table: Optional[List[str]] = None
    affected_models: Optional[List[str]] = None
    triage_summary: str = ""

    # For Agent 2
    queries_executed: Optional[List[str]] = None
    sql_findings: str = "" 
    suspect_table: Optional[List[str]] = None
    suspect_columns: Optional[List[str]] = None

    # For Agent 3
    is_code_bug: bool = False
    suspect_commit_hash: str = ""
    relevant_git_diff: str = ""

    # For Agent 4
    root_cause_explanation: str = ""
    proposed_solution: str = ""
    confidence_score: float = 0.0
    human_approval_status: Optional[Literal["pending", "approved", "rejected"]] = "pending"