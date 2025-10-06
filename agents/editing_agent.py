"""
Editing Agent for the Multi-Agent Content Creation System
Specialized in content editing and quality assurance
"""

from .base_agent import BaseAgent
from typing import Dict, Any

class EditingAgent(BaseAgent):
    """Specialized agent for editing and quality assurance"""
    
    def __init__(self):
        super().__init__('editor')
    
    def process_task(self, task: str, context: str = "") -> str:
        """Process editing tasks with focus on quality and clarity"""
        editing_prompt = f"""
        As an editor, your task is to:
        
        {task}
        
        Please provide a comprehensive editing review that includes:
        1. Grammar and style corrections
        2. Clarity improvements and simplification where needed
        3. Consistency checks (tone, terminology, formatting)
        4. Flow and structure improvements
        5. Final polished version of the content
        6. Quality assessment with specific recommendations
        7. Suggestions for further improvements
        
        Focus on ensuring the content is professional, clear, and ready for publication.
        Provide both the edited version and detailed feedback on what was changed and why.
        """
        
        self.output = self.generate_content(editing_prompt, context)
        return self.output
    
    def get_editing_report(self) -> Dict[str, Any]:
        """Get a report on the editing work completed"""
        if not self.output:
            return {'corrections_made': 0, 'improvements': [], 'agent': self.name}
        
        # Simple analysis of editing output
        corrections_made = self.output.count('correction') + self.output.count('improved') + self.output.count('changed')
        improvements = []
        
        if 'grammar' in self.output.lower():
            improvements.append('grammar')
        if 'clarity' in self.output.lower():
            improvements.append('clarity')
        if 'consistency' in self.output.lower():
            improvements.append('consistency')
        if 'flow' in self.output.lower():
            improvements.append('flow')
        
        return {
            'corrections_made': corrections_made,
            'improvements': improvements,
            'agent': self.name,
            'role': self.role,
            'output_length': len(self.output)
        }
