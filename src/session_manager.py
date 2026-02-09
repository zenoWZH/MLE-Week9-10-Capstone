"""
Session Manager Module

Manages persistent user sessions and conversation history.
"""

from typing import Dict, List, Optional
import json
from pathlib import Path
from datetime import datetime
import uuid


class SessionManager:
    """Manages user sessions and conversation persistence."""
    
    def __init__(self, storage_dir: str = "data/sessions"):
        """
        Initialize session manager.
        
        Args:
            storage_dir: Directory for session storage
        """
        self.storage_dir = Path(storage_dir)
        self.storage_dir.mkdir(parents=True, exist_ok=True)
        self.active_sessions = {}
    
    def create_session(self, user_id: Optional[str] = None) -> str:
        """
        Create new session.
        
        Args:
            user_id: Optional user identifier
            
        Returns:
            Session ID
        """
        session_id = str(uuid.uuid4())
        
        session = {
            'session_id': session_id,
            'user_id': user_id,
            'created_at': datetime.now().isoformat(),
            'last_active': datetime.now().isoformat(),
            'conversation_history': [],
            'metadata': {}
        }
        
        self.active_sessions[session_id] = session
        self._save_session(session_id)
        
        return session_id
    
    def add_interaction(
        self,
        session_id: str,
        query: str,
        response: str,
        metadata: Dict = None
    ) -> None:
        """
        Add interaction to session.
        
        Args:
            session_id: Session ID
            query: User query
            response: Agent response
            metadata: Additional metadata
        """
        if session_id not in self.active_sessions:
            self._load_session(session_id)
        
        interaction = {
            'timestamp': datetime.now().isoformat(),
            'query': query,
            'response': response,
            'metadata': metadata or {}
        }
        
        self.active_sessions[session_id]['conversation_history'].append(interaction)
        self.active_sessions[session_id]['last_active'] = datetime.now().isoformat()
        
        self._save_session(session_id)
    
    def get_session(self, session_id: str) -> Optional[Dict]:
        """
        Get session data.
        
        Args:
            session_id: Session ID
            
        Returns:
            Session data
        """
        if session_id in self.active_sessions:
            return self.active_sessions[session_id]
        
        return self._load_session(session_id)
    
    def get_conversation_history(
        self,
        session_id: str,
        last_n: Optional[int] = None
    ) -> List[Dict]:
        """
        Get conversation history.
        
        Args:
            session_id: Session ID
            last_n: Return last N interactions
            
        Returns:
            Conversation history
        """
        session = self.get_session(session_id)
        if not session:
            return []
        
        history = session['conversation_history']
        
        if last_n:
            return history[-last_n:]
        return history
    
    def update_metadata(
        self,
        session_id: str,
        key: str,
        value: any
    ) -> None:
        """
        Update session metadata.
        
        Args:
            session_id: Session ID
            key: Metadata key
            value: Metadata value
        """
        if session_id not in self.active_sessions:
            self._load_session(session_id)
        
        self.active_sessions[session_id]['metadata'][key] = value
        self._save_session(session_id)
    
    def list_sessions(self, user_id: Optional[str] = None) -> List[Dict]:
        """
        List all sessions.
        
        Args:
            user_id: Filter by user ID
            
        Returns:
            List of session summaries
        """
        sessions = []
        
        for session_file in self.storage_dir.glob("*.json"):
            try:
                with open(session_file, 'r') as f:
                    session = json.load(f)
                
                if user_id and session.get('user_id') != user_id:
                    continue
                
                sessions.append({
                    'session_id': session['session_id'],
                    'user_id': session.get('user_id'),
                    'created_at': session['created_at'],
                    'last_active': session['last_active'],
                    'interaction_count': len(session['conversation_history'])
                })
            except:
                continue
        
        # Sort by last active
        sessions.sort(key=lambda x: x['last_active'], reverse=True)
        
        return sessions
    
    def delete_session(self, session_id: str) -> bool:
        """
        Delete session.
        
        Args:
            session_id: Session ID
            
        Returns:
            True if deleted
        """
        # Remove from active sessions
        if session_id in self.active_sessions:
            del self.active_sessions[session_id]
        
        # Delete file
        session_file = self.storage_dir / f"{session_id}.json"
        if session_file.exists():
            session_file.unlink()
            return True
        
        return False
    
    def cleanup_old_sessions(self, days: int = 30) -> int:
        """
        Cleanup sessions older than N days.
        
        Args:
            days: Age threshold in days
            
        Returns:
            Number of sessions deleted
        """
        from datetime import timedelta
        
        cutoff = datetime.now() - timedelta(days=days)
        deleted = 0
        
        for session_file in self.storage_dir.glob("*.json"):
            try:
                with open(session_file, 'r') as f:
                    session = json.load(f)
                
                last_active = datetime.fromisoformat(session['last_active'])
                
                if last_active < cutoff:
                    session_file.unlink()
                    deleted += 1
            except:
                continue
        
        return deleted
    
    def _save_session(self, session_id: str) -> None:
        """Save session to disk."""
        if session_id not in self.active_sessions:
            return
        
        session_file = self.storage_dir / f"{session_id}.json"
        with open(session_file, 'w') as f:
            json.dump(self.active_sessions[session_id], f, indent=2)
    
    def _load_session(self, session_id: str) -> Optional[Dict]:
        """Load session from disk."""
        session_file = self.storage_dir / f"{session_id}.json"
        
        if not session_file.exists():
            return None
        
        with open(session_file, 'r') as f:
            session = json.load(f)
        
        self.active_sessions[session_id] = session
        return session
    
    def export_session(
        self,
        session_id: str,
        format_type: str = "json"
    ) -> str:
        """
        Export session for external use.
        
        Args:
            session_id: Session ID
            format_type: Export format ('json', 'markdown')
            
        Returns:
            Formatted export
        """
        session = self.get_session(session_id)
        if not session:
            return ""
        
        if format_type == "markdown":
            export = f"# Session {session_id}\n\n"
            export += f"Created: {session['created_at']}\n\n"
            export += "## Conversation\n\n"
            
            for i, interaction in enumerate(session['conversation_history'], 1):
                export += f"### Interaction {i}\n\n"
                export += f"**User:** {interaction['query']}\n\n"
                export += f"**Assistant:** {interaction['response']}\n\n"
            
            return export
        else:
            return json.dumps(session, indent=2)
