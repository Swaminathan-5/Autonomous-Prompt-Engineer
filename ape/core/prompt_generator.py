"""
Prompt Generator Module
Creates optimized, multi-step prompts for autonomous code generation
"""

from typing import Dict, List, Any
from dataclasses import dataclass
from openai import OpenAI
import os
from dotenv import load_dotenv
from .idea_parser import ProjectSpec

load_dotenv()

@dataclass
class GenerationStep:
    """Represents a single step in the code generation process"""
    step_number: int
    description: str
    prompt: str
    expected_output: str
    dependencies: List[int]  # Step numbers this step depends on

class PromptGenerator:
    """Generates optimized prompts for autonomous code generation"""
    
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
    def generate_development_plan(self, spec: ProjectSpec) -> List[GenerationStep]:
        """
        Generates a step-by-step development plan with optimized prompts
        
        Args:
            spec: Project specification
            
        Returns:
            List of generation steps
        """
        print(f"📋 Generating development plan for: {spec.title}")
        
        # Create the development plan prompt
        plan_prompt = self._create_plan_prompt(spec)
        
        response = self.client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "system", "content": "You are an expert software development planner. Create a detailed, step-by-step development plan with specific prompts for each step."},
                {"role": "user", "content": plan_prompt}
            ],
            temperature=0.5
        )
        
        plan_content = response.choices[0].message.content
        
        # Parse the plan and create generation steps
        return self._parse_development_plan(plan_content, spec)
    
    def _create_plan_prompt(self, spec: ProjectSpec) -> str:
        """Creates the prompt for generating the development plan"""
        return f"""
        Based on the following project specification, create a detailed step-by-step development plan.
        Each step should have a clear description, specific prompt for code generation, and expected output.
        
        PROJECT: {spec.title}
        DESCRIPTION: {spec.description}
        FEATURES: {', '.join(spec.features)}
        TECH STACK: {spec.tech_stack}
        
        Return the plan in this exact format:
        
        STEP 1: [Step Description]
        PROMPT: [Specific prompt for this step]
        OUTPUT: [Expected output format]
        DEPENDENCIES: [List of step numbers this depends on, or NONE]
        
        STEP 2: [Step Description]
        PROMPT: [Specific prompt for this step]
        OUTPUT: [Expected output format]
        DEPENDENCIES: [List of step numbers this depends on, or NONE]
        
        Continue for all necessary steps. Focus on:
        1. Project structure and setup
        2. Core functionality implementation
        3. Testing and validation
        4. Documentation and deployment
        
        Make each prompt specific enough to generate working code.
        """
    
    def _parse_development_plan(self, plan_content: str, spec: ProjectSpec) -> List[GenerationStep]:
        """Parses the development plan and creates GenerationStep objects"""
        steps = []
        current_step = None
        
        lines = plan_content.split('\n')
        for line in lines:
            line = line.strip()
            
            if line.startswith('STEP'):
                if current_step:
                    steps.append(current_step)
                
                step_num = int(line.split(':')[0].split()[1])
                current_step = GenerationStep(
                    step_number=step_num,
                    description="",
                    prompt="",
                    expected_output="",
                    dependencies=[]
                )
                
            elif line.startswith('PROMPT:') and current_step:
                current_step.prompt = line.split(':', 1)[1].strip()
                
            elif line.startswith('OUTPUT:') and current_step:
                current_step.expected_output = line.split(':', 1)[1].strip()
                
            elif line.startswith('DEPENDENCIES:') and current_step:
                deps_str = line.split(':', 1)[1].strip()
                if deps_str.upper() != 'NONE':
                    try:
                        current_step.dependencies = [int(d.strip()) for d in deps_str.split(',')]
                    except ValueError:
                        current_step.dependencies = []
                        
            elif line.startswith('DESCRIPTION:') and current_step:
                current_step.description = line.split(':', 1)[1].strip()
        
        # Add the last step
        if current_step:
            steps.append(current_step)
        
        # If parsing failed, create a default plan
        if not steps:
            steps = self._create_default_plan(spec)
        
        return steps
    
    def _create_default_plan(self, spec: ProjectSpec) -> List[GenerationStep]:
        """Creates a default development plan if parsing fails"""
        return [
            GenerationStep(
                step_number=1,
                description="Project setup and structure",
                prompt=f"Create the basic project structure for {spec.title}. Set up the main directories, configuration files, and basic scaffolding.",
                expected_output="Project directory structure with basic files",
                dependencies=[]
            ),
            GenerationStep(
                step_number=2,
                description="Core functionality implementation",
                prompt=f"Implement the core features for {spec.title}: {', '.join(spec.features)}",
                expected_output="Working application with core features",
                dependencies=[1]
            ),
            GenerationStep(
                step_number=3,
                description="Testing and validation",
                prompt=f"Create comprehensive tests for {spec.title} and ensure all functionality works correctly",
                expected_output="Test suite with passing tests",
                dependencies=[2]
            ),
            GenerationStep(
                step_number=4,
                description="Documentation and deployment",
                prompt=f"Create comprehensive documentation for {spec.title} and prepare it for deployment",
                expected_output="README, documentation, and deployment configuration",
                dependencies=[3]
            )
        ]
    
    def optimize_prompt(self, base_prompt: str, context: str = "") -> str:
        """
        Optimizes a base prompt for better code generation
        
        Args:
            base_prompt: The original prompt
            context: Additional context or requirements
            
        Returns:
            Optimized prompt
        """
        optimization_prompt = f"""
        Optimize the following prompt for code generation. Make it more specific, clear, and actionable:
        
        ORIGINAL PROMPT:
        {base_prompt}
        
        ADDITIONAL CONTEXT:
        {context}
        
        Return only the optimized prompt, making it:
        1. More specific about expected output format
        2. Clearer about requirements and constraints
        3. More actionable for autonomous code generation
        4. Include specific examples where helpful
        """
        
        response = self.client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "system", "content": "You are an expert at optimizing prompts for autonomous code generation."},
                {"role": "user", "content": optimization_prompt}
            ],
            temperature=0.3
        )
        
        return response.choices[0].message.content.strip()
    
    def create_chained_prompt(self, steps: List[GenerationStep], current_step: int) -> str:
        """
        Creates a prompt that includes context from previous steps
        
        Args:
            steps: All generation steps
            current_step: Current step number
            
        Returns:
            Chained prompt with context
        """
        if current_step <= 1:
            return steps[current_step - 1].prompt
        
        # Get dependencies and their outputs
        dependencies = steps[current_step - 1].dependencies
        context = ""
        
        for dep_num in dependencies:
            if dep_num <= len(steps):
                dep_step = steps[dep_num - 1]
                context += f"\n\nCONTEXT FROM STEP {dep_num} ({dep_step.description}):\n{dep_step.expected_output}"
        
        base_prompt = steps[current_step - 1].prompt
        return f"{base_prompt}\n\n{context}"
