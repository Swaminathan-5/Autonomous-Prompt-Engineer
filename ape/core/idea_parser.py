"""
Idea Parser Module
Expands simple user ideas into detailed project specifications
"""

import json
from typing import Dict, List, Any
from dataclasses import dataclass
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass
class ProjectSpec:
    """Project specification data structure"""
    title: str
    description: str
    features: List[str]
    technical_requirements: List[str]
    architecture: Dict[str, Any]
    tech_stack: Dict[str, str]
    project_structure: List[str]
    development_phases: List[Dict[str, Any]]
    estimated_complexity: str
    estimated_timeline: str

class IdeaParser:
    """Parses and expands user ideas into detailed project specifications"""
    
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
    def parse_idea(self, idea: str) -> ProjectSpec:
        """
        Takes a simple idea and expands it into a comprehensive project specification
        
        Args:
            idea: Natural language description of the project
            
        Returns:
            ProjectSpec: Detailed project specification
        """
        print(f"🔍 Parsing idea: {idea}")
        
        # Generate detailed specification using OpenAI
        spec_prompt = self._create_spec_prompt(idea)
        response = self.client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "system", "content": "You are an expert software architect and project manager. Your task is to take a simple project idea and expand it into a comprehensive, detailed project specification that can be used to automatically generate code."},
                {"role": "user", "content": spec_prompt}
            ],
            temperature=0.7
        )
        
        spec_content = response.choices[0].message.content
        
        # Parse the response into structured data
        try:
            spec_data = json.loads(spec_content)
            return self._create_project_spec(spec_data)
        except json.JSONDecodeError:
            # Fallback: create a basic spec if JSON parsing fails
            return self._create_fallback_spec(idea, spec_content)
    
    def _create_spec_prompt(self, idea: str) -> str:
        """Creates the prompt for generating project specifications"""
        return f"""
        Please analyze the following project idea and create a comprehensive project specification in JSON format:
        
        IDEA: {idea}
        
        Return a JSON object with the following structure:
        {{
            "title": "Project title",
            "description": "Detailed project description",
            "features": ["feature1", "feature2", "feature3"],
            "technical_requirements": ["req1", "req2", "req3"],
            "architecture": {{
                "frontend": "description",
                "backend": "description", 
                "database": "description",
                "deployment": "description"
            }},
            "tech_stack": {{
                "frontend": "technology",
                "backend": "technology",
                "database": "technology",
                "deployment": "technology"
            }},
            "project_structure": ["folder1/", "folder2/", "folder3/"],
            "development_phases": [
                {{
                    "phase": "Phase 1",
                    "description": "description",
                    "deliverables": ["deliverable1", "deliverable2"]
                }}
            ],
            "estimated_complexity": "low/medium/high",
            "estimated_timeline": "X weeks/months"
        }}
        
        Make sure the specification is detailed enough to generate working code automatically.
        """
    
    def _create_project_spec(self, spec_data: Dict[str, Any]) -> ProjectSpec:
        """Creates a ProjectSpec object from parsed data"""
        return ProjectSpec(
            title=spec_data.get("title", "Untitled Project"),
            description=spec_data.get("description", ""),
            features=spec_data.get("features", []),
            technical_requirements=spec_data.get("technical_requirements", []),
            architecture=spec_data.get("architecture", {}),
            tech_stack=spec_data.get("tech_stack", {}),
            project_structure=spec_data.get("project_structure", []),
            development_phases=spec_data.get("development_phases", []),
            estimated_complexity=spec_data.get("estimated_complexity", "medium"),
            estimated_timeline=spec_data.get("estimated_timeline", "2-4 weeks")
        )
    
    def _create_fallback_spec(self, idea: str, content: str) -> ProjectSpec:
        """Creates a basic project spec when JSON parsing fails"""
        return ProjectSpec(
            title=f"Project: {idea[:50]}...",
            description=content,
            features=["Basic functionality"],
            technical_requirements=["Working code", "Basic documentation"],
            architecture={"frontend": "Web interface", "backend": "API service"},
            tech_stack={"frontend": "HTML/CSS/JS", "backend": "Python"},
            project_structure=["src/", "docs/", "tests/"],
            development_phases=[{"phase": "Phase 1", "description": "Core development", "deliverables": ["Working application"]}],
            estimated_complexity="medium",
            estimated_timeline="2-3 weeks"
        )
    
    def generate_project_plan(self, spec: ProjectSpec) -> str:
        """Generates a human-readable project plan from the specification"""
        plan = f"""
# Project Plan: {spec.title}

## Overview
{spec.description}

## Features
{chr(10).join(f"- {feature}" for feature in spec.features)}

## Technical Requirements
{chr(10).join(f"- {req}" for req in spec.technical_requirements)}

## Architecture
- **Frontend**: {spec.architecture.get('frontend', 'Not specified')}
- **Backend**: {spec.architecture.get('backend', 'Not specified')}
- **Database**: {spec.architecture.get('database', 'Not specified')}
- **Deployment**: {spec.architecture.get('deployment', 'Not specified')}

## Tech Stack
- **Frontend**: {spec.tech_stack.get('frontend', 'Not specified')}
- **Backend**: {spec.tech_stack.get('backend', 'Not specified')}
- **Database**: {spec.tech_stack.get('database', 'Not specified')}
- **Deployment**: {spec.tech_stack.get('deployment', 'Not specified')}

## Project Structure
{chr(10).join(f"- {folder}" for folder in spec.project_structure)}

## Development Phases
"""
        for phase in spec.development_phases:
            plan += f"""
### {phase.get('phase', 'Phase')}
{phase.get('description', 'No description')}

**Deliverables:**
{chr(10).join(f"- {deliverable}" for deliverable in phase.get('deliverables', []))}
"""
        
        plan += f"""
## Estimates
- **Complexity**: {spec.estimated_complexity}
- **Timeline**: {spec.estimated_timeline}
"""
        
        return plan
