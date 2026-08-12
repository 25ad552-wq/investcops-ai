"""
Base Agent Class
All agents inherit from this class
"""

from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseAgent(ABC):
    """
    Abstract base class for all investigation agents.
    
    Each agent must implement the run() method to process the investigation state.
    """
    
    name: str = "base_agent"
    description: str = "Base agent for investigation"
    
    @abstractmethod
    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute agent logic.
        
        Args:
            state: Current investigation state
            
        Returns:
            Updated state with agent results
        """
        raise NotImplementedError
