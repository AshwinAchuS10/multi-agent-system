"""
SEO Agent for the Multi-Agent Content Creation System
Specialized in search engine optimization
"""

from .base_agent import BaseAgent
from typing import Dict, Any, List

class SEOAgent(BaseAgent):
    """Specialized agent for SEO optimization"""
    
    def __init__(self):
        super().__init__('seo_specialist')
    
    def process_task(self, task: str, context: str = "") -> str:
        """Process SEO optimization tasks"""
        seo_prompt = f"""
        As an SEO specialist, your task is to:
        
        {task}
        
        Please provide comprehensive SEO optimization that includes:
        1. SEO-optimized title suggestions (3-5 options)
        2. Meta description (150-160 characters)
        3. Key target keywords (primary and secondary)
        4. Internal linking suggestions
        5. Content structure improvements for SEO
        6. An optimized version of the content with SEO best practices applied
        7. Technical SEO recommendations
        8. Content performance predictions
        
        Focus on balancing SEO requirements with user experience and content quality.
        Ensure the optimized content remains engaging while being search-engine friendly.
        """
        
        self.output = self.generate_content(seo_prompt, context)
        return self.output
    
    def get_seo_analysis(self) -> Dict[str, Any]:
        """Get SEO analysis of the optimization work"""
        if not self.output:
            return {'keywords_found': 0, 'seo_score': 0, 'agent': self.name}
        
        # Simple SEO analysis
        keywords_found = self.output.count('keyword') + self.output.count('SEO')
        seo_elements = []
        
        if 'title' in self.output.lower():
            seo_elements.append('title_optimization')
        if 'meta' in self.output.lower():
            seo_elements.append('meta_description')
        if 'keyword' in self.output.lower():
            seo_elements.append('keyword_optimization')
        if 'link' in self.output.lower():
            seo_elements.append('internal_linking')
        if 'structure' in self.output.lower():
            seo_elements.append('content_structure')
        
        seo_score = len(seo_elements) * 20  # Simple scoring system
        
        return {
            'keywords_found': keywords_found,
            'seo_elements': seo_elements,
            'seo_score': min(seo_score, 100),
            'agent': self.name,
            'role': self.role
        }
    
    def extract_keywords(self) -> List[str]:
        """Extract suggested keywords from SEO output"""
        if not self.output:
            return []
        
        # Simple keyword extraction
        lines = self.output.split('\n')
        keywords = []
        
        for line in lines:
            if 'keyword' in line.lower() and ':' in line:
                # Extract text after colon
                keyword_text = line.split(':', 1)[1].strip()
                if keyword_text:
                    keywords.append(keyword_text)
        
        return keywords[:10]  # Limit to top 10 keywords
