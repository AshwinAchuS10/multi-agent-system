"""
Writing Agent for the Multi-Agent Content Creation System
Specialized in creating engaging, well-structured content
"""

from .base_agent import BaseAgent
from typing import Dict, Any

class WritingAgent(BaseAgent):
    """Specialized agent for content writing and structure"""
    
    def __init__(self):
        super().__init__('writer')
    
    def process_task(self, task: str, context: str = "") -> str:
        """Process writing tasks with focus on engagement and structure"""
        writing_prompt = f"""
        As a content writer, your task is to:
        
        {task}
        
        Please create compelling content that:
        1. Has an engaging introduction that hooks the reader
        2. Develops well-structured main sections with clear flow
        3. Includes relevant examples and insights from the research
        4. Uses storytelling techniques to make the content engaging
        5. Has a compelling conclusion that summarizes key points
        6. Maintains consistent tone and voice throughout
        7. Is optimized for the target audience
        
        Focus on creating content that is both informative and engaging, transforming research into compelling narratives.
        """
        
        self.output = self.generate_content(writing_prompt, context)
        return self.output
    
    def get_writing_metrics(self) -> Dict[str, Any]:
        """Get metrics about the writing output"""
        if not self.output:
            return {'word_count': 0, 'paragraph_count': 0, 'sections': 0}
        
        word_count = len(self.output.split())
        paragraph_count = len([p for p in self.output.split('\n\n') if p.strip()])
        sections = len([s for s in self.output.split('\n') if s.strip().startswith('#') or s.strip().startswith('##')])
        
        return {
            'word_count': word_count,
            'paragraph_count': paragraph_count,
            'sections': sections,
            'agent': self.name,
            'role': self.role
        }
