#!/usr/bin/env python3
"""
Multi-Agent Content Creation System
A collaborative system where specialized agents work together to create comprehensive content.
"""

import os
import json
from datetime import datetime
from typing import Dict, List, Any
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class ContentAgent:
    """Base class for all content creation agents"""
    
    def __init__(self, name: str, role: str, goal: str, backstory: str):
        self.name = name
        self.role = role
        self.goal = goal
        self.backstory = backstory
        self.output = ""
        
        # Configure Gemini API
        api_key = os.getenv('GOOGLE_API_KEY')
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-pro')
    
    def generate_content(self, prompt: str, context: str = "") -> str:
        """Generate content using Gemini"""
        full_prompt = f"""
        You are {self.name}, a {self.role}.
        
        Your goal: {self.goal}
        Your backstory: {self.backstory}
        
        Context from other agents: {context}
        
        Task: {prompt}
        
        Please provide your response in a clear, professional manner that aligns with your role and expertise.
        """
        
        try:
            response = self.model.generate_content(full_prompt)
            return response.text
        except Exception as e:
            return f"Error generating content: {str(e)}"
    
    def process_task(self, task: str, context: str = "") -> str:
        """Process a task and return the result"""
        self.output = self.generate_content(task, context)
        return self.output

class ResearchAgent(ContentAgent):
    """Specialized agent for research and fact-finding"""
    
    def __init__(self):
        super().__init__(
            name="Dr. Sarah Chen",
            role="Research Specialist",
            goal="To gather comprehensive, accurate information and identify key insights",
            backstory="A meticulous researcher with 15 years of experience in data analysis and fact-checking. Known for her attention to detail and ability to synthesize complex information into clear, actionable insights."
        )

class WritingAgent(ContentAgent):
    """Specialized agent for content writing and structure"""
    
    def __init__(self):
        super().__init__(
            name="Marcus Rodriguez",
            role="Content Writer",
            goal="To create engaging, well-structured content that resonates with the target audience",
            backstory="An award-winning content writer with expertise in multiple industries. Known for his ability to transform complex information into compelling narratives that engage and inform readers."
        )

class EditingAgent(ContentAgent):
    """Specialized agent for editing and quality assurance"""
    
    def __init__(self):
        super().__init__(
            name="Elena Kowalski",
            role="Editor",
            goal="To ensure content quality, clarity, and consistency",
            backstory="A seasoned editor with 20 years of experience in publishing and content management. Known for her sharp eye for detail and ability to improve content flow and readability."
        )

class SEOAgent(ContentAgent):
    """Specialized agent for SEO optimization"""
    
    def __init__(self):
        super().__init__(
            name="Alex Kim",
            role="SEO Specialist",
            goal="To optimize content for search engines and improve discoverability",
            backstory="A digital marketing expert with deep knowledge of SEO best practices and search algorithm optimization. Known for balancing technical SEO requirements with user experience."
        )

class MultiAgentContentSystem:
    """Main system that coordinates multiple agents"""
    
    def __init__(self):
        self.agents = {
            'researcher': ResearchAgent(),
            'writer': WritingAgent(),
            'editor': EditingAgent(),
            'seo_specialist': SEOAgent()
        }
        self.workflow_results = {}
        self.final_output = ""
    
    def run_workflow(self, topic: str, content_type: str = "blog post") -> Dict[str, Any]:
        """Execute the multi-agent workflow"""
        print(f"🚀 Starting Multi-Agent Content Creation for: {topic}")
        print("=" * 60)
        
        # Step 1: Research Phase
        print("\n📚 Phase 1: Research")
        research_task = f"""
        Research the topic: "{topic}"
        
        Please provide:
        1. Key facts and statistics
        2. Current trends and developments
        3. Expert opinions and insights
        4. Relevant examples and case studies
        5. Potential challenges or considerations
        
        Format your research in a structured way that will help other agents understand the topic thoroughly.
        """
        
        research_output = self.agents['researcher'].process_task(research_task)
        self.workflow_results['research'] = research_output
        print(f"✅ Research completed by {self.agents['researcher'].name}")
        
        # Step 2: Writing Phase
        print("\n✍️ Phase 2: Content Writing")
        writing_task = f"""
        Using the research provided below, create a comprehensive {content_type} about "{topic}".
        
        Research Context:
        {research_output}
        
        Requirements:
        1. Create an engaging introduction
        2. Develop well-structured main sections
        3. Include relevant examples and insights from the research
        4. Write a compelling conclusion
        5. Ensure the content flows logically and is engaging to read
        
        Target length: 800-1200 words
        """
        
        writing_output = self.agents['writer'].process_task(writing_task, research_output)
        self.workflow_results['writing'] = writing_output
        print(f"✅ Writing completed by {self.agents['writer'].name}")
        
        # Step 3: SEO Optimization
        print("\n🔍 Phase 3: SEO Optimization")
        seo_task = f"""
        Optimize the following content for search engines:
        
        Content:
        {writing_output}
        
        Please provide:
        1. SEO-optimized title suggestions
        2. Meta description
        3. Key target keywords
        4. Internal linking suggestions
        5. Content structure improvements for SEO
        6. An optimized version of the content with SEO best practices applied
        """
        
        seo_output = self.agents['seo_specialist'].process_task(seo_task, writing_output)
        self.workflow_results['seo'] = seo_output
        print(f"✅ SEO optimization completed by {self.agents['seo_specialist'].name}")
        
        # Step 4: Editing and Quality Assurance
        print("\n📝 Phase 4: Editing and Quality Assurance")
        editing_task = f"""
        Review and edit the following content for quality, clarity, and consistency:
        
        Original Content:
        {writing_output}
        
        SEO Optimized Version:
        {seo_output}
        
        Please provide:
        1. Grammar and style corrections
        2. Clarity improvements
        3. Consistency checks
        4. Final polished version
        5. Quality assessment and recommendations
        """
        
        editing_output = self.agents['editor'].process_task(editing_task, f"{writing_output}\n\n{seo_output}")
        self.workflow_results['editing'] = editing_output
        print(f"✅ Editing completed by {self.agents['editor'].name}")
        
        # Generate final output
        self.final_output = self._generate_final_output()
        
        print("\n🎉 Multi-Agent Workflow Complete!")
        print("=" * 60)
        
        return {
            'topic': topic,
            'content_type': content_type,
            'agents_used': list(self.agents.keys()),
            'workflow_results': self.workflow_results,
            'final_output': self.final_output,
            'timestamp': datetime.now().isoformat()
        }
    
    def _generate_final_output(self) -> str:
        """Generate the final consolidated output"""
        final_prompt = f"""
        Create a comprehensive final document that consolidates all the work from our multi-agent system:
        
        Research Findings:
        {self.workflow_results.get('research', '')}
        
        Written Content:
        {self.workflow_results.get('writing', '')}
        
        SEO Optimization:
        {self.workflow_results.get('seo', '')}
        
        Final Editing:
        {self.workflow_results.get('editing', '')}
        
        Please create a polished, professional final document that represents the collaborative work of all agents.
        """
        
        # Use the editor agent for final consolidation
        return self.agents['editor'].generate_content(final_prompt)
    
    def save_output(self, filename: str = None) -> str:
        """Save the final output to a file"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"content_output_{timestamp}.txt"
        
        filepath = os.path.join("outputs", filename)
        os.makedirs("outputs", exist_ok=True)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("MULTI-AGENT CONTENT CREATION SYSTEM OUTPUT\n")
            f.write("=" * 50 + "\n\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write("FINAL OUTPUT:\n")
            f.write("-" * 20 + "\n")
            f.write(self.final_output)
            f.write("\n\n" + "=" * 50 + "\n")
            f.write("AGENT CONTRIBUTIONS:\n")
            f.write("-" * 20 + "\n")
            
            for agent_name, result in self.workflow_results.items():
                f.write(f"\n{agent_name.upper()}:\n")
                f.write("-" * 10 + "\n")
                f.write(result)
                f.write("\n\n")
        
        return filepath

def main():
    """Main execution function"""
    print("🤖 Multi-Agent Content Creation System")
    print("=" * 50)
    
    # Check for API key
    if not os.getenv('GOOGLE_API_KEY'):
        print("❌ Error: GOOGLE_API_KEY not found in environment variables")
        print("Please set your Google API key in a .env file")
        return
    
    # Initialize the system
    system = MultiAgentContentSystem()
    
    # Example usage
    topic = "The Future of Artificial Intelligence in Healthcare"
    content_type = "comprehensive blog post"
    
    print(f"Creating {content_type} about: {topic}")
    
    # Run the workflow
    results = system.run_workflow(topic, content_type)
    
    # Save output
    output_file = system.save_output()
    print(f"\n💾 Output saved to: {output_file}")
    
    # Display summary
    print(f"\n📊 Workflow Summary:")
    print(f"   Topic: {results['topic']}")
    print(f"   Content Type: {results['content_type']}")
    print(f"   Agents Used: {', '.join(results['agents_used'])}")
    print(f"   Timestamp: {results['timestamp']}")

if __name__ == "__main__":
    main()
