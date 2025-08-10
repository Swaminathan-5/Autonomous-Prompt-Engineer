#!/usr/bin/env python3
"""
Test script for APE - Autonomous Prompt Engineer
Tests the core components without requiring API calls
"""

import os
import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

def test_imports():
    """Test that all modules can be imported"""
    print("🧪 Testing module imports...")
    
    try:
        from ape.core.idea_parser import IdeaParser, ProjectSpec
        print("✅ idea_parser imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import idea_parser: {e}")
        return False
    
    try:
        from ape.core.prompt_generator import PromptGenerator, GenerationStep
        print("✅ prompt_generator imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import prompt_generator: {e}")
        return False
    
    try:
        from ape.core.code_generator import CodeGenerator
        print("✅ code_generator imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import code_generator: {e}")
        return False
    
    try:
        from ape.core.orchestrator import APEOrchestrator
        print("✅ orchestrator imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import orchestrator: {e}")
        return False
    
    return True

def test_project_spec():
    """Test ProjectSpec data structure"""
    print("\n🧪 Testing ProjectSpec data structure...")
    
    try:
        from ape.core.idea_parser import ProjectSpec
        
        spec = ProjectSpec(
            title="Test Project",
            description="A test project for APE",
            features=["Feature 1", "Feature 2"],
            technical_requirements=["Req 1", "Req 2"],
            architecture={"frontend": "React", "backend": "Python"},
            tech_stack={"frontend": "React", "backend": "Python"},
            project_structure=["src/", "docs/"],
            development_phases=[{"phase": "Phase 1", "description": "Test", "deliverables": ["Test"]}],
            estimated_complexity="low",
            estimated_timeline="1 week"
        )
        
        print(f"✅ ProjectSpec created: {spec.title}")
        print(f"   Features: {len(spec.features)}")
        print(f"   Tech Stack: {spec.tech_stack}")
        
        return True
        
    except Exception as e:
        print(f"❌ Failed to create ProjectSpec: {e}")
        return False

def test_generation_step():
    """Test GenerationStep data structure"""
    print("\n🧪 Testing GenerationStep data structure...")
    
    try:
        from ape.core.prompt_generator import GenerationStep
        
        step = GenerationStep(
            step_number=1,
            description="Test step",
            prompt="Test prompt",
            expected_output="Test output",
            dependencies=[]
        )
        
        print(f"✅ GenerationStep created: Step {step.step_number}")
        print(f"   Description: {step.description}")
        print(f"   Dependencies: {step.dependencies}")
        
        return True
        
    except Exception as e:
        print(f"❌ Failed to create GenerationStep: {e}")
        return False

def test_file_structure():
    """Test that the expected file structure exists"""
    print("\n🧪 Testing file structure...")
    
    expected_files = [
        "ape/__init__.py",
        "ape/core/__init__.py",
        "ape/core/idea_parser.py",
        "ape/core/prompt_generator.py",
        "ape/core/code_generator.py",
        "ape/core/orchestrator.py",
        "ape.py",
        "requirements.txt",
        "README.md"
    ]
    
    missing_files = []
    for file_path in expected_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)
    
    if missing_files:
        print(f"❌ Missing files: {missing_files}")
        return False
    else:
        print("✅ All expected files present")
        return True

def test_requirements():
    """Test that requirements.txt contains necessary packages"""
    print("\n🧪 Testing requirements.txt...")
    
    try:
        with open("requirements.txt", "r") as f:
            requirements = f.read()
        
        required_packages = [
            "openai",
            "langchain",
            "python-dotenv",
            "rich",
            "fastapi"
        ]
        
        missing_packages = []
        for package in required_packages:
            if package not in requirements:
                missing_packages.append(package)
        
        if missing_packages:
            print(f"❌ Missing packages: {missing_packages}")
            return False
        else:
            print("✅ All required packages listed")
            return True
            
    except FileNotFoundError:
        print("❌ requirements.txt not found")
        return False

def main():
    """Run all tests"""
    print("🤖 APE - Autonomous Prompt Engineer Test Suite")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_project_spec,
        test_generation_step,
        test_file_structure,
        test_requirements
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! APE is ready to use.")
        print("\n🚀 To get started:")
        print("1. Copy env.example to .env")
        print("2. Add your OpenAI API key to .env")
        print("3. Run: python ape.py \"Create a todo app\"")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
