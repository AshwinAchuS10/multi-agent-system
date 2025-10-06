"""
Research Agent for the Multi-Agent Content Creation System
Specialized in gathering comprehensive information and insights
"""

from .base_agent import BaseAgent
from typing import Dict, Any

class ResearchAgent(BaseAgent):
    """Specialized agent for research and fact-finding"""
    
    def __init__(self):
        super().__init__('researcher')
    
    def process_task(self, task: str, context: str = "") -> str:
        """Process research tasks with focus on accuracy and comprehensiveness"""
        research_prompt = f"""
        As a research specialist, your task is to:
        
        {task}
        
        Please provide a comprehensive research report that includes:
        1. Key facts and statistics (with emphasis on accuracy)
        2. Current trends and developments
        3. Expert opinions and insights
        4. Relevant examples and case studies
        5. Potential challenges or considerations
        6. Sources and references where applicable
        
        Format your research in a structured, easy-to-understand way that will help other agents in the workflow.
        Focus on providing factual, well-researched information that forms a solid foundation for content creation.
        """
        
        self.output = self.generate_content(research_prompt, context)
        return self.output
    
    def get_research_summary(self) -> Dict[str, Any]:
        """Get a summary of the research conducted"""
        return {
            'agent': self.name,
            'role': self.role,
            'research_completed': bool(self.output),
            'output_length': len(self.output) if self.output else 0,
            'focus_areas': self._extract_focus_areas()
        }
    
    def _extract_focus_areas(self) -> list:
        """Extract key focus areas from the research output"""
        if not self.output:
            return []
        
        # Simple keyword extraction for focus areas
        focus_keywords = ['trends', 'statistics', 'experts', 'examples', 'challenges', 'insights']
        found_areas = [keyword for keyword in focus_keywords if keyword.lower() in self.output.lower()]
        return found_areas
