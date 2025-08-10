"""
APE Orchestrator
Main coordinator for the Autonomous Prompt Engineer system
"""

import os
import json
import time
from typing import Dict, List, Any, Optional
from pathlib import Path
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.panel import Panel
from rich.text import Text

from .idea_parser import IdeaParser, ProjectSpec
from .prompt_generator import PromptGenerator, GenerationStep
from .code_generator import CodeGenerator

console = Console()

class APEOrchestrator:
    """Main orchestrator for the Autonomous Prompt Engineer system"""
    
    def __init__(self, project_dir: str = "generated_projects"):
        self.idea_parser = IdeaParser()
        self.prompt_generator = PromptGenerator()
        self.code_generator = CodeGenerator(project_dir)
        self.project_dir = Path(project_dir)
        self.project_dir.mkdir(exist_ok=True)
        
        # Learning and improvement tracking
        self.build_history = []
        self.performance_metrics = {}
        
    def create_project(self, idea: str, auto_deploy: bool = False) -> Dict[str, Any]:
        """
        Main method to create a project from an idea
        
        Args:
            idea: Natural language description of the project
            auto_deploy: Whether to automatically deploy the project
            
        Returns:
            Dictionary with project results and metadata
        """
        start_time = time.time()
        
        console.print(Panel.fit(
            f"[bold blue]🤖 APE - Autonomous Prompt Engineer[/bold blue]\n"
            f"[yellow]Creating project from idea:[/yellow]\n"
            f"[white]{idea}[/white]",
            border_style="blue"
        ))
        
        try:
            # Step 1: Parse and expand the idea
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console
            ) as progress:
                task = progress.add_task("Parsing idea...", total=None)
                spec = self.idea_parser.parse_idea(idea)
                progress.update(task, completed=True)
            
            console.print(f"✅ [green]Idea parsed successfully[/green]")
            console.print(f"📋 [blue]Project:[/blue] {spec.title}")
            console.print(f"📝 [blue]Description:[/blue] {spec.description[:100]}...")
            
            # Step 2: Generate development plan
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console
            ) as progress:
                task = progress.add_task("Generating development plan...", total=None)
                steps = self.prompt_generator.generate_development_plan(spec)
                progress.update(task, completed=True)
            
            console.print(f"✅ [green]Development plan generated[/green]")
            console.print(f"📊 [blue]Steps:[/blue] {len(steps)} development phases")
            
            # Step 3: Generate code
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console
            ) as progress:
                task = progress.add_task("Generating code...", total=None)
                project_path = self.code_generator.generate_project(spec, steps)
                progress.update(task, completed=True)
            
            console.print(f"✅ [green]Code generation completed[/green]")
            console.print(f"📁 [blue]Project location:[/blue] {project_path}")
            
            # Step 4: Generate project plan document
            project_plan = self.idea_parser.generate_project_plan(spec)
            plan_path = Path(project_path) / "PROJECT_PLAN.md"
            with open(plan_path, "w", encoding="utf-8") as f:
                f.write(project_plan)
            
            console.print(f"✅ [green]Project plan generated[/green]")
            
            # Step 5: Create project summary
            summary = self._create_project_summary(spec, steps, project_path, start_time)
            
            # Step 6: Learn from this build
            self._learn_from_build(idea, spec, steps, summary)
            
            # Step 7: Auto-deploy if requested
            if auto_deploy:
                console.print("🚀 [yellow]Auto-deployment requested...[/yellow]")
                # TODO: Implement auto-deployment
                console.print("⚠️ [yellow]Auto-deployment not yet implemented[/yellow]")
            
            # Display final results
            self._display_results(summary)
            
            return summary
            
        except Exception as e:
            console.print(f"❌ [red]Error during project creation: {str(e)}[/red]")
            raise
    
    def _create_project_summary(self, spec: ProjectSpec, steps: List[GenerationStep], 
                               project_path: str, start_time: float) -> Dict[str, Any]:
        """Creates a comprehensive project summary"""
        
        end_time = time.time()
        duration = end_time - start_time
        
        summary = {
            "project_name": spec.title,
            "description": spec.description,
            "features": spec.features,
            "tech_stack": spec.tech_stack,
            "architecture": spec.architecture,
            "development_steps": len(steps),
            "project_path": project_path,
            "generation_time": duration,
            "estimated_complexity": spec.estimated_complexity,
            "estimated_timeline": spec.estimated_timeline,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "ape_version": "0.1.0"
        }
        
        # Save summary to project directory
        summary_path = Path(project_path) / "APE_SUMMARY.json"
        with open(summary_path, "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2)
        
        return summary
    
    def _learn_from_build(self, idea: str, spec: ProjectSpec, steps: List[GenerationStep], 
                          summary: Dict[str, Any]):
        """Learns from the current build to improve future performance"""
        
        build_record = {
            "idea": idea,
            "spec": {
                "title": spec.title,
                "complexity": spec.estimated_complexity,
                "features_count": len(spec.features),
                "tech_stack": spec.tech_stack
            },
            "steps_count": len(steps),
            "generation_time": summary["generation_time"],
            "timestamp": summary["timestamp"]
        }
        
        self.build_history.append(build_record)
        
        # Update performance metrics
        complexity = spec.estimated_complexity.lower()
        if complexity not in self.performance_metrics:
            self.performance_metrics[complexity] = []
        
        self.performance_metrics[complexity].append({
            "time": summary["generation_time"],
            "steps": len(steps),
            "features": len(spec.features)
        })
        
        # Save learning data
        self._save_learning_data()
        
        console.print(f"🧠 [blue]Learning from build - {len(self.build_history)} projects completed[/blue]")
    
    def _save_learning_data(self):
        """Saves learning data for future improvements"""
        
        learning_data = {
            "build_history": self.build_history,
            "performance_metrics": self.performance_metrics,
            "last_updated": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        
        learning_path = self.project_dir / "ape_learning_data.json"
        with open(learning_path, "w", encoding="utf-8") as f:
            json.dump(learning_data, f, indent=2)
    
    def _display_results(self, summary: Dict[str, Any]):
        """Displays the final project results"""
        
        console.print("\n" + "="*60)
        console.print(Panel.fit(
            f"[bold green]🎉 PROJECT CREATION COMPLETED![/bold green]\n\n"
            f"[blue]Project:[/blue] {summary['project_name']}\n"
            f"[blue]Location:[/blue] {summary['project_path']}\n"
            f"[blue]Generation Time:[/blue] {summary['generation_time']:.2f} seconds\n"
            f"[blue]Features:[/blue] {len(summary['features'])}\n"
            f"[blue]Tech Stack:[/blue] {', '.join(summary['tech_stack'].values())}\n"
            f"[blue]Complexity:[/blue] {summary['estimated_complexity']}\n"
            f"[blue]Timeline:[/blue] {summary['estimated_timeline']}",
            border_style="green"
        ))
        
        console.print("\n[bold blue]📁 Project Files:[/bold blue]")
        project_path = Path(summary['project_path'])
        self._display_project_structure(project_path, max_depth=3)
        
        console.print("\n[bold blue]🚀 Next Steps:[/bold blue]")
        console.print("1. Navigate to the project directory")
        console.print("2. Review the generated code")
        console.print("3. Install dependencies")
        console.print("4. Run the application")
        console.print("5. Customize as needed")
        
        console.print("\n[bold blue]📚 Documentation:[/bold blue]")
        console.print(f"- Project Plan: {project_path / 'PROJECT_PLAN.md'}")
        console.print(f"- README: {project_path / 'README.md'}")
        console.print(f"- APE Summary: {project_path / 'APE_SUMMARY.json'}")
    
    def _display_project_structure(self, path: Path, max_depth: int = 3, current_depth: int = 0):
        """Displays the project file structure"""
        
        if current_depth >= max_depth:
            return
        
        try:
            items = sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name))
            
            for item in items:
                if item.name.startswith('.'):
                    continue
                    
                indent = "  " * current_depth
                if item.is_dir():
                    console.print(f"{indent}📁 {item.name}/")
                    if current_depth < max_depth - 1:
                        self._display_project_structure(item, max_depth, current_depth + 1)
                else:
                    icon = "📄" if item.suffix in ['.py', '.js', '.html', '.css'] else "📋"
                    console.print(f"{indent}{icon} {item.name}")
                    
        except PermissionError:
            console.print(f"{'  ' * current_depth}⚠️ Permission denied")
    
    def get_build_statistics(self) -> Dict[str, Any]:
        """Returns statistics about all builds"""
        
        if not self.build_history:
            return {"message": "No builds completed yet"}
        
        total_builds = len(self.build_history)
        total_time = sum(build["generation_time"] for build in self.build_history)
        avg_time = total_time / total_builds
        
        complexity_stats = {}
        for complexity, builds in self.performance_metrics.items():
            complexity_stats[complexity] = {
                "count": len(builds),
                "avg_time": sum(build["time"] for build in builds) / len(builds),
                "avg_steps": sum(build["steps"] for build in builds) / len(builds)
            }
        
        return {
            "total_builds": total_builds,
            "total_generation_time": total_time,
            "average_generation_time": avg_time,
            "complexity_breakdown": complexity_stats,
            "last_build": self.build_history[-1]["timestamp"] if self.build_history else None
        }
    
    def improve_prompts(self):
        """Uses learning data to improve future prompts"""
        
        if len(self.build_history) < 2:
            console.print("⚠️ [yellow]Need at least 2 builds to improve prompts[/yellow]")
            return
        
        console.print("🧠 [blue]Analyzing build history to improve prompts...[/blue]")
        
        # Analyze patterns in successful builds
        successful_builds = [b for b in self.build_history if b["generation_time"] < 300]  # Less than 5 minutes
        
        if successful_builds:
            console.print(f"✅ [green]Found {len(successful_builds)} successful builds to learn from[/green]")
            # TODO: Implement prompt improvement logic
            console.print("🔧 [yellow]Prompt improvement not yet implemented[/yellow]")
        else:
            console.print("⚠️ [yellow]No successful builds found for prompt improvement[/yellow]")
