"""
Módulo de agentes para el sistema de email-sender.

Todos los agentes heredan de BaseAgent y proporcionan
funcionalidades especializadas.
"""

from .base_agent import BaseAgent, AgentConfig
from .planner_agent import PlannerAgent
from .search_agent import SearchAgent
from .email_agent import EmailAgent
from .writer_agent import WriterAgent

__all__ = [
    "BaseAgent",
    "AgentConfig",
    "PlannerAgent",
    "SearchAgent",
    "EmailAgent",
    "WriterAgent",
]
