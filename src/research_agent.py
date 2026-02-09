"""
Research Agent Module

Complete research agent integrating all Weeks 2-8 components.
"""

from typing import Dict, List, Optional, Any
import sys

# Import from previous weeks
sys.path.append('../../Week2_Homework/src')
sys.path.append('../../Week3_Homework/src')
sys.path.append('../../Week4_Homework/src')
sys.path.append('../../Week5_Homework/src')
sys.path.append('../../Week6_Homework/src')


class ResearchAgent:
    """
    Complete research agent integrating:
    - Week 2: OCR & Document Processing
    - Week 3: Voice Interface (ASR + TTS)
    - Week 4: RAG with arXiv
    - Week 5: Hybrid Retrieval
    - Week 6: Function Calling & Tools
    - Week 7: Fine-tuned LLM (optional)
    - Week 8: Reward Model (optional)
    """
    
    def __init__(
        self,
        enable_voice: bool = True,
        enable_tools: bool = True,
        enable_hybrid_search: bool = True,
        llm_client=None
    ):
        """
        Initialize complete research agent.
        
        Args:
            enable_voice: Enable voice interface
            enable_tools: Enable function calling
            enable_hybrid_search: Use hybrid retrieval
            llm_client: LLM client for generation
        """
        self.enable_voice = enable_voice
        self.enable_tools = enable_tools
        self.enable_hybrid_search = enable_hybrid_search
        self.llm_client = llm_client
        
        # Initialize components
        self._init_components()
    
    def _init_components(self):
        """Initialize all agent components."""
        # Voice components (Week 3)
        if self.enable_voice:
            try:
                from voice_agent import VoiceAgent
                self.voice_agent = VoiceAgent()
            except:
                self.voice_agent = None
                print("⚠ Voice agent not available")
        
        # RAG components (Week 4)
        try:
            from rag_system import RAGSystem
            self.rag_system = RAGSystem()
        except:
            self.rag_system = None
            print("⚠ RAG system not available")
        
        # Hybrid retrieval (Week 5)
        if self.enable_hybrid_search:
            try:
                from hybrid_retriever import HybridRetriever
                self.hybrid_retriever = HybridRetriever()
            except:
                self.hybrid_retriever = None
                print("⚠ Hybrid retriever not available")
        
        # Tools (Week 6)
        if self.enable_tools:
            try:
                from agent_with_tools import AgentWithTools
                self.tool_agent = AgentWithTools(llm_client=self.llm_client)
            except:
                self.tool_agent = None
                print("⚠ Tool agent not available")
    
    def process_query(
        self,
        query: str,
        mode: str = "text",
        use_tools: bool = False,
        search_method: str = "hybrid"
    ) -> Dict[str, Any]:
        """
        Process user query through complete pipeline.
        
        Args:
            query: User query (text or audio path if mode='voice')
            mode: 'text' or 'voice'
            use_tools: Whether to use function calling
            search_method: 'dense', 'sparse', or 'hybrid'
            
        Returns:
            Processing result
        """
        result = {
            'query': query,
            'mode': mode,
            'steps': []
        }
        
        # Step 1: Voice input (if applicable)
        if mode == 'voice' and self.voice_agent:
            query_text = self.voice_agent.transcribe(query)
            result['transcribed_query'] = query_text
            result['steps'].append('ASR transcription')
        else:
            query_text = query
        
        # Step 2: Function calling (if needed)
        if use_tools and self.tool_agent:
            tool_result = self.tool_agent.process_query(query_text)
            result['tool_result'] = tool_result
            result['steps'].append('Function calling')
            
            # If tools were used, return their result
            if tool_result.get('used_tools'):
                result['response'] = tool_result['response']
                return self._finalize_result(result, mode)
        
        # Step 3: Retrieval
        if self.enable_hybrid_search and self.hybrid_retriever:
            retrieved = self.hybrid_retriever.search(
                query_text,
                k=5,
                method=search_method
            )
            result['steps'].append(f'{search_method} retrieval')
        elif self.rag_system:
            retrieved = self.rag_system.search(query_text, k=5)
            result['steps'].append('RAG retrieval')
        else:
            retrieved = []
        
        result['retrieved_count'] = len(retrieved)
        
        # Step 4: Generate response
        if self.llm_client and retrieved:
            context = self._format_context(retrieved)
            prompt = self._build_prompt(query_text, context)
            response = self.llm_client.generate(prompt)
            result['steps'].append('LLM generation')
        else:
            response = f"Found {len(retrieved)} relevant documents."
            if retrieved:
                response += f" Top result: {retrieved[0].get('text', '')[:200]}..."
        
        result['response'] = response
        
        return self._finalize_result(result, mode)
    
    def _format_context(self, retrieved: List[Dict]) -> str:
        """Format retrieved documents as context."""
        context = ""
        for i, doc in enumerate(retrieved, 1):
            context += f"Document {i}: {doc.get('text', '')}\n\n"
        return context
    
    def _build_prompt(self, query: str, context: str) -> str:
        """Build prompt with retrieved context."""
        return f"""Based on the following context, answer the question.

Context:
{context}

Question: {query}

Answer:"""
    
    def _finalize_result(self, result: Dict, mode: str) -> Dict:
        """Finalize result with voice output if needed."""
        if mode == 'voice' and self.voice_agent:
            self.voice_agent.speak(result['response'])
            result['steps'].append('TTS output')
        
        return result
    
    def process_document(
        self,
        document_path: str,
        extract_method: str = "ocr"
    ) -> Dict:
        """
        Process document using OCR pipeline (Week 2).
        
        Args:
            document_path: Path to document
            extract_method: Extraction method
            
        Returns:
            Extracted content
        """
        try:
            from ocr_processor import OCRProcessor
            processor = OCRProcessor()
            
            if extract_method == "ocr":
                text = processor.extract_text(document_path)
            else:
                text = "Document processing not available"
            
            return {
                'document': document_path,
                'text': text,
                'method': extract_method
            }
        except Exception as e:
            return {
                'document': document_path,
                'error': str(e)
            }
    
    def get_capabilities(self) -> Dict:
        """Get agent capabilities."""
        return {
            'voice_input': self.voice_agent is not None,
            'voice_output': self.voice_agent is not None,
            'rag_search': self.rag_system is not None,
            'hybrid_retrieval': self.hybrid_retriever is not None,
            'function_calling': self.tool_agent is not None,
            'ocr_processing': True,
            'multimodal': False
        }
    
    def get_statistics(self) -> Dict:
        """Get usage statistics."""
        stats = {
            'components_loaded': 0,
            'capabilities': self.get_capabilities()
        }
        
        stats['components_loaded'] = sum(
            1 for v in stats['capabilities'].values() if v
        )
        
        return stats
