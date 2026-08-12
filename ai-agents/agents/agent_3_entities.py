"""
Agent 3: Entity Extraction

Responsibilities:
- Extract entities (people, places, objects, etc.)
- Normalize entity data
- Tag entity types and attributes
"""

from typing import Any, Dict

from core.base_agent import BaseAgent


class Agent3Entities(BaseAgent):
    """Entity Extraction Agent"""
    
    name = "agent_3_entities"
    description = "Entity Extraction"
    
    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute entity extraction.
        
        Args:
            state: Investigation state
            
        Returns:
            Updated state with entities
        """
        # Implementation will follow
        return state
