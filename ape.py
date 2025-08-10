#!/usr/bin/env python3
"""
APE - Autonomous Prompt Engineer
Main entry point for the autonomous software development system
"""

import sys
import argparse
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from ape.core.orchestrator import APEOrchestrator

console = Console()

def main():
    """Main entry point for APE"""
    
    parser = argparse.ArgumentParser(
        description="APE - Autonomous Prompt Engineer",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python ape.py "Create a todo app with user authentication"
  python ape.py "Build a weather API with caching"
  python ape.py "Develop a social media platform for photographers"
  python ape.py --stats
  python ape.py --improve
        """
    )
    
    parser.add_argument(
        "idea",
        nargs="?",
        help="Natural language description of the project to create"
    )
    
    parser.add_argument(
        "--auto-deploy",
        action="store_true",
        help="Automatically deploy the project after generation"
    )
    
    parser.add_argument(
        "--stats",
        action="store_true",
        help="Show build statistics"
    )
    
    parser.add_argument(
        "--improve",
        action="store_true",
        help="Improve prompts based on build history"
    )
    
    parser.add_argument(
        "--project-dir",
        default="generated_projects",
        help="Directory to store generated projects (default: generated_projects)"
    )
    
    args = parser.parse_args()
    
    # Display APE banner
    console.print(Panel.fit(
        "[bold blue]🤖 APE - Autonomous Prompt Engineer[/bold blue]\n"
        "[yellow]Building software from ideas, autonomously[/yellow]\n"
        "[white]Version 0.1.0[/white]",
        border_style="blue"
    ))
    
    try:
        # Initialize APE orchestrator
        ape = APEOrchestrator(project_dir=args.project_dir)
        
        if args.stats:
            # Show build statistics
            stats = ape.get_build_statistics()
            display_statistics(stats)
            
        elif args.improve:
            # Improve prompts
            ape.improve_prompts()
            
        elif args.idea:
            # Create a new project
            console.print(f"\n[bold green]🚀 Starting project creation...[/bold green]")
            console.print(f"[blue]Idea:[/blue] {args.idea}")
            
            summary = ape.create_project(args.idea, auto_deploy=args.auto_deploy)
            
            console.print(f"\n[bold green]✅ Project created successfully![/bold green]")
            console.print(f"[blue]Location:[/blue] {summary['project_path']}")
            
        else:
            # No arguments provided, show help
            console.print("\n[bold yellow]No project idea provided![/bold yellow]")
            console.print("Use --help to see available options.")
            console.print("\n[bold blue]Example:[/bold blue]")
            console.print("python ape.py \"Create a todo app with user authentication\"")
            
    except KeyboardInterrupt:
        console.print("\n[bold red]❌ Operation cancelled by user[/bold red]")
        sys.exit(1)
        
    except Exception as e:
        console.print(f"\n[bold red]❌ Error: {str(e)}[/bold red]")
        console.print("\n[bold yellow]Troubleshooting:[/bold yellow]")
        console.print("1. Check your OpenAI API key in .env file")
        console.print("2. Ensure you have sufficient API credits")
        console.print("3. Check your internet connection")
        console.print("4. Review the error details above")
        sys.exit(1)

def display_statistics(stats):
    """Displays build statistics in a nice format"""
    
    if "message" in stats:
        console.print(f"[yellow]{stats['message']}[/yellow]")
        return
    
    console.print("\n[bold blue]📊 APE Build Statistics[/bold blue]")
    
    # Overall stats
    overall_table = Table(title="Overall Statistics")
    overall_table.add_column("Metric", style="cyan")
    overall_table.add_column("Value", style="green")
    
    overall_table.add_row("Total Builds", str(stats["total_builds"]))
    overall_table.add_row("Total Generation Time", f"{stats['total_generation_time']:.2f}s")
    overall_table.add_row("Average Generation Time", f"{stats['average_generation_time']:.2f}s")
    overall_table.add_row("Last Build", stats["last_build"] or "Never")
    
    console.print(overall_table)
    
    # Complexity breakdown
    if stats["complexity_breakdown"]:
        console.print("\n[bold blue]📈 Complexity Breakdown[/bold blue]")
        
        complexity_table = Table(title="Performance by Complexity")
        complexity_table.add_column("Complexity", style="cyan")
        complexity_table.add_column("Builds", style="green")
        complexity_table.add_column("Avg Time", style="yellow")
        complexity_table.add_column("Avg Steps", style="magenta")
        
        for complexity, data in stats["complexity_breakdown"].items():
            complexity_table.add_row(
                complexity.title(),
                str(data["count"]),
                f"{data['avg_time']:.2f}s",
                f"{data['avg_steps']:.1f}"
            )
        
        console.print(complexity_table)
    
    console.print(f"\n[blue]Data stored in:[/blue] generated_projects/ape_learning_data.json")

if __name__ == "__main__":
    main()
