"""
Week 9-10: Capstone - Complete Research Agent

This package provides the integrated research agent combining all components.
"""

from .research_agent import ResearchAgent
from .session_manager import SessionManager
from .notion_sync import NotionSync

__version__ = "1.0.0"
__all__ = [
    'ResearchAgent',
    'SessionManager',
    'NotionSync'
]
