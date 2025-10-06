"""
Configuration settings for the Multi-Agent Content Creation System
"""

import os
from typing import Dict, Any

class Config:
    """Configuration class for the multi-agent system"""
    
    # API Configuration
    GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
    MODEL_NAME = 'gemini-1.5-pro'
    
    # Agent Configuration
    AGENT_CONFIGS = {
        'researcher': {
            'name': 'Dr. Sarah Chen',
            'role': 'Research Specialist',
            'goal': 'To gather comprehensive, accurate information and identify key insights',
            'backstory': 'A meticulous researcher with 15 years of experience in data analysis and fact-checking. Known for her attention to detail and ability to synthesize complex information into clear, actionable insights.',
            'temperature': 0.3,  # Lower temperature for more factual responses
            'max_tokens': 2000
        },
        'writer': {
            'name': 'Marcus Rodriguez',
            'role': 'Content Writer',
            'goal': 'To create engaging, well-structured content that resonates with the target audience',
            'backstory': 'An award-winning content writer with expertise in multiple industries. Known for his ability to transform complex information into compelling narratives that engage and inform readers.',
            'temperature': 0.7,  # Higher temperature for more creative responses
            'max_tokens': 3000
        },
        'editor': {
            'name': 'Elena Kowalski',
            'role': 'Editor',
            'goal': 'To ensure content quality, clarity, and consistency',
            'backstory': 'A seasoned editor with 20 years of experience in publishing and content management. Known for her sharp eye for detail and ability to improve content flow and readability.',
            'temperature': 0.4,  # Medium temperature for balanced editing
            'max_tokens': 2500
        },
        'seo_specialist': {
            'name': 'Alex Kim',
            'role': 'SEO Specialist',
            'goal': 'To optimize content for search engines and improve discoverability',
            'backstory': 'A digital marketing expert with deep knowledge of SEO best practices and search algorithm optimization. Known for balancing technical SEO requirements with user experience.',
            'temperature': 0.5,  # Medium temperature for technical optimization
            'max_tokens': 2000
        }
    }
    
    # Workflow Configuration
    WORKFLOW_PHASES = [
        'research',
        'writing', 
        'seo_optimization',
        'editing'
    ]
    
    # Output Configuration
    OUTPUT_DIR = 'outputs'
    DEFAULT_FILENAME_FORMAT = 'content_output_{timestamp}.txt'
    
    # Content Configuration
    DEFAULT_CONTENT_LENGTH = {
        'blog_post': (800, 1200),
        'article': (1000, 1500),
        'report': (1500, 2500),
        'summary': (300, 500)
    }
    
    @classmethod
    def get_agent_config(cls, agent_name: str) -> Dict[str, Any]:
        """Get configuration for a specific agent"""
        return cls.AGENT_CONFIGS.get(agent_name, {})
    
    @classmethod
    def validate_config(cls) -> bool:
        """Validate that all required configuration is present"""
        if not cls.GOOGLE_API_KEY:
            print("❌ Error: GOOGLE_API_KEY not found in environment variables")
            return False
        return True
