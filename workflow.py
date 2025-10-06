"""
Workflow management for the Multi-Agent Content Creation System
"""

from typing import Dict, Any, List
from datetime import datetime
import json
import os

class WorkflowManager:
    """Manages the multi-agent workflow execution"""
    
    def __init__(self):
        self.workflow_results = {}
        self.workflow_phases = [
            'research',
            'writing',
            'seo_optimization', 
            'editing'
        ]
        self.current_phase = 0
        self.workflow_start_time = None
        self.workflow_end_time = None
    
    def start_workflow(self, topic: str, content_type: str) -> Dict[str, Any]:
        """Initialize a new workflow"""
        self.workflow_start_time = datetime.now()
        self.current_phase = 0
        self.workflow_results = {
            'topic': topic,
            'content_type': content_type,
            'phases': {},
            'metadata': {
                'start_time': self.workflow_start_time.isoformat(),
                'total_phases': len(self.workflow_phases)
            }
        }
        
        return self.workflow_results
    
    def add_phase_result(self, phase: str, agent_name: str, result: str, metrics: Dict[str, Any] = None) -> None:
        """Add results from a workflow phase"""
        if phase not in self.workflow_results['phases']:
            self.workflow_results['phases'][phase] = {}
        
        self.workflow_results['phases'][phase] = {
            'agent': agent_name,
            'result': result,
            'metrics': metrics or {},
            'timestamp': datetime.now().isoformat(),
            'phase_number': self.current_phase + 1
        }
        
        self.current_phase += 1
    
    def complete_workflow(self) -> Dict[str, Any]:
        """Mark workflow as complete and generate summary"""
        self.workflow_end_time = datetime.now()
        
        if self.workflow_start_time:
            duration = (self.workflow_end_time - self.workflow_start_time).total_seconds()
        else:
            duration = 0
        
        self.workflow_results['metadata'].update({
            'end_time': self.workflow_end_time.isoformat(),
            'duration_seconds': duration,
            'completed_phases': self.current_phase,
            'status': 'completed'
        })
        
        return self.workflow_results
    
    def get_workflow_summary(self) -> Dict[str, Any]:
        """Get a summary of the workflow execution"""
        completed_phases = len(self.workflow_results.get('phases', {}))
        total_phases = len(self.workflow_phases)
        
        return {
            'topic': self.workflow_results.get('topic', 'Unknown'),
            'content_type': self.workflow_results.get('content_type', 'Unknown'),
            'progress': f"{completed_phases}/{total_phases} phases completed",
            'completion_percentage': (completed_phases / total_phases) * 100,
            'duration': self.workflow_results.get('metadata', {}).get('duration_seconds', 0),
            'status': self.workflow_results.get('metadata', {}).get('status', 'in_progress')
        }
    
    def save_workflow_log(self, filename: str = None) -> str:
        """Save workflow results to a JSON file"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"workflow_log_{timestamp}.json"
        
        filepath = os.path.join("outputs", filename)
        os.makedirs("outputs", exist_ok=True)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.workflow_results, f, indent=2, ensure_ascii=False)
        
        return filepath
    
    def get_phase_results(self, phase: str) -> Dict[str, Any]:
        """Get results for a specific phase"""
        return self.workflow_results.get('phases', {}).get(phase, {})
    
    def get_all_agent_outputs(self) -> List[Dict[str, Any]]:
        """Get all agent outputs from the workflow"""
        outputs = []
        for phase, data in self.workflow_results.get('phases', {}).items():
            outputs.append({
                'phase': phase,
                'agent': data.get('agent', 'Unknown'),
                'result': data.get('result', ''),
                'timestamp': data.get('timestamp', ''),
                'metrics': data.get('metrics', {})
            })
        return outputs
