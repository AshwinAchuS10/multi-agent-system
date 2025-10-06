"""
Base agent class for the Multi-Agent Content Creation System
"""

import os
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import google.generativeai as genai
from config import Config

class BaseAgent(ABC):
    """Abstract base class for all content creation agents"""
    
    def __init__(self, agent_name: str):
        self.agent_name = agent_name
        self.config = Config.get_agent_config(agent_name)
        self.name = self.config.get('name', 'Unknown Agent')
        self.role = self.config.get('role', 'Content Agent')
        self.goal = self.config.get('goal', 'To assist with content creation')
        self.backstory = self.config.get('backstory', 'A helpful AI assistant')
        self.temperature = self.config.get('temperature', 0.5)
        self.max_tokens = self.config.get('max_tokens', 2000)
        self.output = ""
        
        # Configure Gemini API
        if not Config.validate_config():
            raise ValueError("Configuration validation failed")
        
        genai.configure(api_key=Config.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel(Config.MODEL_NAME)
    
    def generate_content(self, prompt: str, context: str = "") -> str:
        """Generate content using Gemini with agent-specific configuration"""
        full_prompt = self._build_prompt(prompt, context)
        
        try:
            # Configure generation parameters
            generation_config = genai.types.GenerationConfig(
                temperature=self.temperature,
                max_output_tokens=self.max_tokens,
            )
            
            response = self.model.generate_content(
                full_prompt,
                generation_config=generation_config
            )
            return response.text
        except Exception as e:
            return f"Error generating content: {str(e)}"
    
    def _build_prompt(self, task: str, context: str = "") -> str:
        """Build the full prompt with agent identity and context"""
        return f"""
        You are {self.name}, a {self.role}.
        
        Your goal: {self.goal}
        Your backstory: {self.backstory}
        
        Context from other agents: {context}
        
        Task: {task}
        
        Please provide your response in a clear, professional manner that aligns with your role and expertise.
        """
    
    @abstractmethod
    def process_task(self, task: str, context: str = "") -> str:
        """Process a task specific to this agent's expertise"""
        pass
    
    def get_status(self) -> Dict[str, Any]:
        """Get current agent status and configuration"""
        return {
            'name': self.name,
            'role': self.role,
            'goal': self.goal,
            'agent_name': self.agent_name,
            'temperature': self.temperature,
            'max_tokens': self.max_tokens,
            'has_output': bool(self.output)
        }
