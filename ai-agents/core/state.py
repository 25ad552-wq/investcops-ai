"""
Shared Investigation State
Defines the state schema passed between agents in the investigation graph
"""

from typing import Any, Dict, List, TypedDict


class InvestigationState(TypedDict, total=False):
    """
    Shared state for the investigation workflow.
    
    Fields are optional (total=False) to allow agents to conditionally populate them.
    """
    
    # Core investigation metadata
    case_id: str
    
    # Evidence pipeline
    evidence: List[Dict[str, Any]]
    validated_evidence: List[Dict[str, Any]]
    raw_texts: List[Dict[str, Any]]
    cleaned_documents: List[Dict[str, Any]]
    
    # Entity and relationship extraction
    entities: List[Dict[str, Any]]
    relationships: List[Dict[str, Any]]
    correlated_entities: List[Dict[str, Any]]
    
    # Investigation outputs
    timeline: List[Dict[str, Any]]
    contradictions: List[Dict[str, Any]]
    risk_score: Dict[str, Any]
    insights_summary: Dict[str, Any]
    
    # Q&A and mentoring
    qa_history: List[Dict[str, Any]]
    mentor_recommendations: List[Dict[str, Any]]
    readiness: Dict[str, Any]
    fir_draft: Dict[str, Any]
    
    # Agent tracking
    agent_results: Dict[str, Any]
    errors: List[Dict[str, Any]]
