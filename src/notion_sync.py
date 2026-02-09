"""
Notion Sync Module

Syncs research agent sessions to Notion databases.
"""

from typing import Dict, List, Optional
from datetime import datetime


class NotionSync:
    """Syncs sessions to Notion for persistence."""
    
    def __init__(self, notion_token: Optional[str] = None, database_id: Optional[str] = None):
        """
        Initialize Notion sync.
        
        Args:
            notion_token: Notion API token
            database_id: Notion database ID
        """
        self.notion_token = notion_token
        self.database_id = database_id
        self.client = None
        
        if notion_token:
            self._init_client()
    
    def _init_client(self):
        """Initialize Notion client."""
        try:
            from notion_client import Client
            self.client = Client(auth=self.notion_token)
            print("✓ Notion client initialized")
        except ImportError:
            print("⚠ notion-client not installed")
        except Exception as e:
            print(f"⚠ Notion client error: {e}")
    
    def sync_session(self, session: Dict) -> Optional[str]:
        """
        Sync session to Notion.
        
        Args:
            session: Session data
            
        Returns:
            Notion page ID
        """
        if not self.client or not self.database_id:
            print("⚠ Notion not configured")
            return None
        
        try:
            # Create page in database
            page = self.client.pages.create(
                parent={"database_id": self.database_id},
                properties={
                    "Session ID": {
                        "title": [
                            {
                                "text": {
                                    "content": session['session_id'][:100]
                                }
                            }
                        ]
                    },
                    "Created": {
                        "date": {
                            "start": session['created_at']
                        }
                    },
                    "Interactions": {
                        "number": len(session['conversation_history'])
                    }
                }
            )
            
            # Add conversation as page content
            self._add_conversation_blocks(page['id'], session['conversation_history'])
            
            return page['id']
        except Exception as e:
            print(f"Error syncing to Notion: {e}")
            return None
    
    def _add_conversation_blocks(self, page_id: str, history: List[Dict]) -> None:
        """Add conversation blocks to Notion page."""
        if not self.client:
            return
        
        try:
            blocks = []
            
            for i, interaction in enumerate(history, 1):
                # User query
                blocks.append({
                    "object": "block",
                    "type": "heading_3",
                    "heading_3": {
                        "rich_text": [
                            {
                                "text": {
                                    "content": f"Interaction {i}"
                                }
                            }
                        ]
                    }
                })
                
                blocks.append({
                    "object": "block",
                    "type": "paragraph",
                    "paragraph": {
                        "rich_text": [
                            {
                                "text": {
                                    "content": f"User: {interaction['query'][:2000]}"
                                }
                            }
                        ]
                    }
                })
                
                # Assistant response
                blocks.append({
                    "object": "block",
                    "type": "paragraph",
                    "paragraph": {
                        "rich_text": [
                            {
                                "text": {
                                    "content": f"Assistant: {interaction['response'][:2000]}"
                                }
                            }
                        ]
                    }
                })
            
            # Add blocks to page
            if blocks:
                self.client.blocks.children.append(page_id, children=blocks)
        except Exception as e:
            print(f"Error adding blocks: {e}")
    
    def sync_query_result(
        self,
        query: str,
        response: str,
        metadata: Dict = None
    ) -> Optional[str]:
        """
        Sync single query-response to Notion.
        
        Args:
            query: User query
            response: Agent response
            metadata: Additional metadata
            
        Returns:
            Notion page ID
        """
        if not self.client or not self.database_id:
            return None
        
        try:
            page = self.client.pages.create(
                parent={"database_id": self.database_id},
                properties={
                    "Query": {
                        "title": [
                            {
                                "text": {
                                    "content": query[:100]
                                }
                            }
                        ]
                    },
                    "Timestamp": {
                        "date": {
                            "start": datetime.now().isoformat()
                        }
                    }
                }
            )
            
            # Add response as content
            self.client.blocks.children.append(
                page['id'],
                children=[
                    {
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": [
                                {
                                    "text": {
                                        "content": response[:2000]
                                    }
                                }
                            ]
                        }
                    }
                ]
            )
            
            return page['id']
        except Exception as e:
            print(f"Error syncing query: {e}")
            return None
    
    def create_database(self, title: str = "Research Agent Sessions") -> Optional[str]:
        """
        Create Notion database for sessions.
        
        Args:
            title: Database title
            
        Returns:
            Database ID
        """
        if not self.client:
            return None
        
        try:
            # This would require a parent page ID
            # Placeholder for actual implementation
            print(f"Create database: {title}")
            print("Note: Requires parent page ID")
            return None
        except Exception as e:
            print(f"Error creating database: {e}")
            return None
    
    def get_synced_sessions(self) -> List[Dict]:
        """
        Get list of synced sessions from Notion.
        
        Returns:
            List of session summaries
        """
        if not self.client or not self.database_id:
            return []
        
        try:
            results = self.client.databases.query(database_id=self.database_id)
            
            sessions = []
            for page in results.get('results', []):
                sessions.append({
                    'notion_id': page['id'],
                    'session_id': page['properties'].get('Session ID', {}).get('title', [{}])[0].get('text', {}).get('content', ''),
                    'created': page.get('created_time')
                })
            
            return sessions
        except Exception as e:
            print(f"Error querying database: {e}")
            return []
