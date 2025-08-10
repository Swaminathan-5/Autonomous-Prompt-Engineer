"""
Code Generator Module
Autonomously generates working code based on prompts and specifications
"""

import os
import json
from typing import Dict, List, Any, Optional
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv
from .idea_parser import ProjectSpec
from .prompt_generator import GenerationStep

load_dotenv()

class CodeGenerator:
    """Generates production-ready code autonomously"""
    
    def __init__(self, project_dir: str = "generated_projects"):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.project_dir = Path(project_dir)
        self.project_dir.mkdir(exist_ok=True)
        
    def generate_project(self, spec: ProjectSpec, steps: List[GenerationStep]) -> str:
        """
        Generates a complete project by executing all generation steps
        
        Args:
            spec: Project specification
            steps: Generation steps to execute
            
        Returns:
            Path to the generated project
        """
        print(f"🚀 Starting code generation for: {spec.title}")
        
        # Create project directory
        project_name = self._sanitize_name(spec.title)
        project_path = self.project_dir / project_name
        project_path.mkdir(exist_ok=True)
        
        print(f"📁 Project directory: {project_path}")
        
        # Execute each step in order
        for step in steps:
            print(f"⚡ Executing Step {step.step_number}: {step.description}")
            
            try:
                # Generate code for this step
                code_output = self._generate_code_for_step(step, spec, project_path)
                
                # Save the output
                self._save_step_output(step, code_output, project_path)
                
                print(f"✅ Step {step.step_number} completed successfully")
                
            except Exception as e:
                print(f"❌ Error in Step {step.step_number}: {str(e)}")
                # Try to recover or continue with next step
                continue
        
        # Generate project-level files
        self._generate_project_files(spec, project_path)
        
        print(f"🎉 Project generation completed: {project_path}")
        return str(project_path)
    
    def _generate_code_for_step(self, step: GenerationStep, spec: ProjectSpec, project_path: Path) -> str:
        """Generates code for a specific step"""
        
        # Create the full prompt with context
        full_prompt = self._create_full_prompt(step, spec, project_path)
        
        # Generate code using OpenAI
        response = self.client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "system", "content": "You are an expert software developer. Generate production-ready, working code based on the requirements. Return only the code and necessary files, no explanations."},
                {"role": "user", "content": full_prompt}
            ],
            temperature=0.3,
            max_tokens=4000
        )
        
        return response.choices[0].message.content
    
    def _create_full_prompt(self, step: GenerationStep, spec: ProjectSpec, project_path: Path) -> str:
        """Creates a comprehensive prompt for code generation"""
        
        prompt = f"""
        PROJECT: {spec.title}
        DESCRIPTION: {spec.description}
        
        CURRENT STEP: {step.description}
        STEP PROMPT: {step.prompt}
        EXPECTED OUTPUT: {step.expected_output}
        
        TECH STACK:
        - Frontend: {spec.tech_stack.get('frontend', 'Not specified')}
        - Backend: {spec.tech_stack.get('backend', 'Not specified')}
        - Database: {spec.tech_stack.get('database', 'Not specified')}
        
        PROJECT STRUCTURE: {', '.join(spec.project_structure)}
        
        REQUIREMENTS:
        {chr(10).join(f"- {req}" for req in spec.technical_requirements)}
        
        FEATURES TO IMPLEMENT:
        {chr(10).join(f"- {feature}" for feature in spec.features)}
        
        Generate the complete code for this step. Include:
        1. All necessary source files
        2. Configuration files
        3. Dependencies and package files
        4. Clear file structure
        
        Return the code in a format that can be directly saved to files.
        """
        
        return prompt
    
    def _save_step_output(self, step: GenerationStep, output: str, project_path: Path):
        """Saves the output from a generation step"""
        
        # Create step output directory
        step_dir = project_path / f"step_{step.step_number}"
        step_dir.mkdir(exist_ok=True)
        
        # Save the raw output
        with open(step_dir / "output.txt", "w", encoding="utf-8") as f:
            f.write(output)
        
        # Try to parse and save individual files
        self._parse_and_save_files(output, step_dir)
        
        # Save step metadata
        step_meta = {
            "step_number": step.step_number,
            "description": step.description,
            "prompt": step.prompt,
            "expected_output": step.expected_output,
            "dependencies": step.dependencies
        }
        
        with open(step_dir / "metadata.json", "w", encoding="utf-8") as f:
            json.dump(step_meta, f, indent=2)
    
    def _parse_and_save_files(self, output: str, step_dir: Path):
        """Attempts to parse the output and save individual files"""
        
        # Look for file markers in the output
        lines = output.split('\n')
        current_file = None
        current_content = []
        
        for line in lines:
            # Look for file path indicators
            if line.startswith('```') and ':' in line:
                # Save previous file if exists
                if current_file and current_content:
                    self._save_file(current_file, current_content, step_dir)
                
                # Start new file
                file_path = line.split(':', 1)[1].strip().strip('`')
                current_file = file_path
                current_content = []
                
            elif line.startswith('```') and not ':' in line:
                # End of file content
                if current_file and current_content:
                    self._save_file(current_file, current_content, step_dir)
                    current_file = None
                    current_content = []
                    
            elif current_file is not None:
                current_content.append(line)
        
        # Save the last file
        if current_file and current_content:
            self._save_file(current_file, current_content, step_dir)
    
    def _save_file(self, file_path: str, content: List[str], step_dir: Path):
        """Saves a single file"""
        try:
            # Create directory structure if needed
            file_path_obj = step_dir / file_path
            file_path_obj.parent.mkdir(parents=True, exist_ok=True)
            
            # Save the file
            with open(file_path_obj, "w", encoding="utf-8") as f:
                f.write('\n'.join(content))
                
            print(f"📄 Saved: {file_path}")
            
        except Exception as e:
            print(f"⚠️ Could not save {file_path}: {str(e)}")
    
    def _generate_project_files(self, spec: ProjectSpec, project_path: Path):
        """Generates project-level files like README, requirements, etc."""
        
        # Generate README
        readme_content = self._generate_readme(spec)
        with open(project_path / "README.md", "w", encoding="utf-8") as f:
            f.write(readme_content)
        
        # Generate requirements.txt if Python project
        if spec.tech_stack.get('backend') == 'Python':
            requirements = self._generate_requirements(spec)
            with open(project_path / "requirements.txt", "w", encoding="utf-8") as f:
                f.write(requirements)
        
        # Generate package.json if Node.js project
        if spec.tech_stack.get('frontend') == 'React' or spec.tech_stack.get('backend') == 'Node.js':
            package_json = self._generate_package_json(spec)
            with open(project_path / "package.json", "w", encoding="utf-8") as f:
                f.write(package_json)
        
        # Generate .gitignore
        gitignore = self._generate_gitignore(spec)
        with open(project_path / ".gitignore", "w", encoding="utf-8") as f:
            f.write(gitignore)
    
    def _generate_readme(self, spec: ProjectSpec) -> str:
        """Generates a comprehensive README file"""
        readme = f"""# {spec.title}

{spec.description}

## Features

{chr(10).join(f"- {feature}" for feature in spec.features)}

## Tech Stack

- **Frontend**: {spec.tech_stack.get('frontend', 'Not specified')}
- **Backend**: {spec.tech_stack.get('backend', 'Not specified')}
- **Database**: {spec.tech_stack.get('database', 'Not specified')}
- **Deployment**: {spec.tech_stack.get('deployment', 'Not specified')}

## Project Structure

{chr(10).join(f"- {folder}" for folder in spec.project_structure)}

## Installation

This project was generated by the Autonomous Prompt Engineer (APE) system.

### Prerequisites

- Python 3.8+
- Node.js 16+ (if using React/Node.js)
- Database system as specified above

### Setup

1. Clone the repository
2. Install dependencies (see specific files below)
3. Configure environment variables
4. Run the application

## Development

This project follows the development phases outlined in the specification:

"""
        
        for i, phase in enumerate(spec.development_phases, 1):
            readme += f"""
### Phase {i}: {phase.get('phase', f'Phase {i}')}

{phase.get('description', 'No description')}

**Deliverables:**
{chr(10).join(f"- {deliverable}" for deliverable in phase.get('deliverables', []))}
"""
        
        readme += f"""
## Testing

Run the test suite to ensure all functionality works correctly.

## Deployment

{spec.architecture.get('deployment', 'Deployment instructions will be added here.')}

## Contributing

This project was autonomously generated and may be enhanced with additional features.

## License

MIT License

---

*Generated by APE - Autonomous Prompt Engineer*
"""
        
        return readme
    
    def _generate_requirements(self, spec: ProjectSpec) -> str:
        """Generates Python requirements.txt"""
        return """# Generated by APE - Autonomous Prompt Engineer
# Core dependencies
fastapi>=0.104.0
uvicorn>=0.24.0
python-dotenv>=1.0.0
requests>=2.31.0

# Database
sqlalchemy>=2.0.0
alembic>=1.12.0
psycopg2-binary>=2.9.0
pymongo>=4.5.0

# Testing
pytest>=7.4.0
pytest-asyncio>=0.21.0

# Development
black>=23.0.0
flake8>=6.0.0
"""
    
    def _generate_package_json(self, spec: ProjectSpec) -> str:
        """Generates Node.js package.json"""
        return f"""{{
  "name": "{self._sanitize_name(spec.title).lower().replace(' ', '-')}",
  "version": "1.0.0",
  "description": "{spec.description}",
  "main": "index.js",
  "scripts": {{
    "start": "node index.js",
    "dev": "nodemon index.js",
    "test": "jest",
    "build": "webpack --mode production"
  }},
  "keywords": ["generated", "ape", "autonomous"],
  "author": "APE System",
  "license": "MIT",
  "dependencies": {{
    "express": "^4.18.0",
    "cors": "^2.8.5",
    "dotenv": "^16.0.0"
  }},
  "devDependencies": {{
    "nodemon": "^3.0.0",
    "jest": "^29.0.0"
  }}
}}
"""
    
    def _generate_gitignore(self, spec: ProjectSpec) -> str:
        """Generates .gitignore file"""
        return """# Generated by APE - Autonomous Prompt Engineer

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Node.js
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*
.npm
.yarn-integrity

# Environment variables
.env
.env.local
.env.development.local
.env.test.local
.env.production.local

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log
logs/

# Runtime data
pids
*.pid
*.seed
*.pid.lock

# Coverage directory used by tools like istanbul
coverage/

# Dependency directories
jspm_packages/

# Optional npm cache directory
.npm

# Optional REPL history
.node_repl_history

# Output of 'npm pack'
*.tgz

# Yarn Integrity file
.yarn-integrity
"""
    
    def _sanitize_name(self, name: str) -> str:
        """Sanitizes project name for file system"""
        # Remove special characters and replace spaces with underscores
        sanitized = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_'))
        sanitized = sanitized.replace(' ', '_')
        return sanitized[:50]  # Limit length
