#!/usr/bin/env python3
"""
APE Demo Script
Demonstrates how to use the Autonomous Prompt Engineer programmatically
"""

import os
import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

def demo_basic_usage():
    """Demonstrates basic APE usage"""
    print("🚀 APE Demo - Basic Usage")
    print("=" * 40)
    
    try:
        from ape.core.orchestrator import APEOrchestrator
        
        # Initialize APE
        ape = APEOrchestrator(project_dir="demo_projects")
        
        # Example project idea
        idea = "Create a simple calculator web app with basic arithmetic operations"
        
        print(f"💡 Idea: {idea}")
        print("\n🤖 APE will now:")
        print("1. Parse and expand your idea")
        print("2. Generate a development plan")
        print("3. Create working code")
        print("4. Generate documentation")
        print("5. Save everything to a project directory")
        
        print(f"\n📁 Projects will be saved to: {ape.project_dir}")
        
        # Note: This would require an OpenAI API key to actually run
        print("\n⚠️  Note: This demo shows the structure but doesn't make API calls")
        print("   To actually run APE, you need:")
        print("   1. Copy env.example to .env")
        print("   2. Add your OpenAI API key")
        print("   3. Run: python ape.py \"{idea}\"")
        
        return True
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        return False

def demo_project_structure():
    """Demonstrates the project structure APE creates"""
    print("\n📁 APE Project Structure Demo")
    print("=" * 40)
    
    try:
        from ape.core.idea_parser import ProjectSpec
        from ape.core.prompt_generator import GenerationStep
        
        # Create a sample project specification
        spec = ProjectSpec(
            title="Calculator Web App",
            description="A simple web-based calculator with basic arithmetic operations",
            features=[
                "Basic arithmetic operations (+, -, *, /)",
                "Clean, responsive web interface",
                "Input validation and error handling",
                "History of calculations"
            ],
            technical_requirements=[
                "HTML5/CSS3 frontend",
                "JavaScript for calculations",
                "Responsive design for mobile",
                "Cross-browser compatibility"
            ],
            architecture={
                "frontend": "Single-page web application",
                "backend": "None (client-side only)",
                "database": "Local storage for history",
                "deployment": "Static hosting (GitHub Pages, Vercel)"
            },
            tech_stack={
                "frontend": "HTML/CSS/JavaScript",
                "backend": "None",
                "database": "Local Storage",
                "deployment": "Static Hosting"
            },
            project_structure=[
                "index.html",
                "styles/",
                "scripts/",
                "assets/",
                "docs/"
            ],
            development_phases=[
                {
                    "phase": "Phase 1",
                    "description": "Core calculator functionality",
                    "deliverables": ["Working calculator", "Basic UI"]
                },
                {
                    "phase": "Phase 2", 
                    "description": "Enhanced features and styling",
                    "deliverables": ["History feature", "Responsive design"]
                }
            ],
            estimated_complexity="low",
            estimated_timeline="1-2 days"
        )
        
        print("📋 Sample Project Specification:")
        print(f"   Title: {spec.title}")
        print(f"   Features: {len(spec.features)}")
        print(f"   Tech Stack: {spec.tech_stack['frontend']}")
        print(f"   Complexity: {spec.estimated_complexity}")
        print(f"   Timeline: {spec.estimated_timeline}")
        
        # Create sample development steps
        steps = [
            GenerationStep(
                step_number=1,
                description="Project setup and HTML structure",
                prompt="Create the basic HTML structure for a calculator web app",
                expected_output="index.html with calculator layout",
                dependencies=[]
            ),
            GenerationStep(
                step_number=2,
                description="CSS styling and responsive design",
                prompt="Create CSS styles for the calculator with responsive design",
                expected_output="styles/main.css with responsive calculator styles",
                dependencies=[1]
            ),
            GenerationStep(
                step_number=3,
                description="JavaScript calculator logic",
                prompt="Implement the calculator functionality in JavaScript",
                expected_output="scripts/calculator.js with working calculator",
                dependencies=[1, 2]
            )
        ]
        
        print(f"\n📊 Development Steps: {len(steps)}")
        for step in steps:
            print(f"   Step {step.step_number}: {step.description}")
            if step.dependencies:
                print(f"     Dependencies: Steps {step.dependencies}")
        
        return True
        
    except Exception as e:
        print(f"❌ Project structure demo failed: {e}")
        return False

def demo_learning_capabilities():
    """Demonstrates APE's learning capabilities"""
    print("\n🧠 APE Learning Capabilities Demo")
    print("=" * 40)
    
    try:
        from ape.core.orchestrator import APEOrchestrator
        
        # Initialize APE
        ape = APEOrchestrator(project_dir="demo_projects")
        
        print("🤖 APE learns from every build to improve future performance:")
        print("   • Tracks generation time and success rates")
        print("   • Analyzes patterns in successful builds")
        print("   • Optimizes prompts based on performance data")
        print("   • Improves code generation quality over time")
        
        # Show current statistics (will be empty for new installations)
        stats = ape.get_build_statistics()
        if "message" in stats:
            print(f"\n📊 Current Status: {stats['message']}")
        else:
            print(f"\n📊 Build History: {stats['total_builds']} projects completed")
            print(f"   Average Generation Time: {stats['average_generation_time']:.2f}s")
        
        print("\n🔮 Future Learning Features:")
        print("   • Automatic prompt optimization")
        print("   • Code quality improvement")
        print("   • Deployment strategy optimization")
        print("   • Technology stack recommendations")
        
        return True
        
    except Exception as e:
        print(f"❌ Learning capabilities demo failed: {e}")
        return False

def main():
    """Run all demos"""
    print("🤖 APE - Autonomous Prompt Engineer Demo")
    print("=" * 60)
    
    demos = [
        demo_basic_usage,
        demo_project_structure,
        demo_learning_capabilities
    ]
    
    print("This demo shows how APE works without requiring API calls.")
    print("It demonstrates the system architecture and capabilities.\n")
    
    for demo in demos:
        try:
            demo()
        except Exception as e:
            print(f"❌ Demo failed: {e}")
    
    print("\n" + "=" * 60)
    print("🎉 Demo completed!")
    print("\n🚀 To actually use APE:")
    print("1. Copy env.example to .env")
    print("2. Add your OpenAI API key to .env")
    print("3. Run: python ape.py \"Create a todo app\"")
    print("\n📚 For more information, see README.md")

if __name__ == "__main__":
    main()
