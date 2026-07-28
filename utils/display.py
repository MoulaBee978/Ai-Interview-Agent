"""
Rich CLI display utilities for the Interview Agent.
"""
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.progress import Progress, BarColumn, TextColumn
from rich.layout import Layout
from rich.live import Live
from rich.text import Text
from rich import box
from typing import Dict, List, Optional
from datetime import datetime

console = Console()


def print_welcome():
    """Display the welcome banner."""
    welcome_text = """
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║            🎯 AI INTERVIEW PREPARATION AGENT                  ║
║           Your Personal Mock Interview Coach                  ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """
    console.print(welcome_text, style="bold cyan")
    console.print("\nWelcome to your AI-powered mock interview session!", style="white")
    console.print("I'll help you practice and improve your interview skills.\n", style="dim white")


def print_category_selection(categories: Dict):
    """Display available interview categories."""
    console.print("\n📋 [bold yellow]Available Interview Categories:[/bold yellow]\n")
    table = Table(show_header=True, header_style="bold magenta", box=box.ROUNDED)
    table.add_column("Option", style="cyan", width=6)
    table.add_column("Category", style="green", width=20)
    table.add_column("Description", style="white", width=50)

    for key, cat in categories.items():
        table.add_row(key, f"{cat['icon']} {cat['name']}", cat['description'])

    console.print(table)


def print_language_selection(languages: List[str]):
    """Display programming language options."""
    console.print("\n[bold yellow]Select Programming Languages:[/bold yellow]")
    console.print("(Enter comma-separated numbers, e.g., 1,3,5 or 'all' for all)\n")

    table = Table(show_header=True, header_style="bold magenta", box=box.SIMPLE)
    table.add_column("#", style="cyan", width=4)
    table.add_column("Language", style="green", width=20)

    for i, lang in enumerate(languages, 1):
        table.add_row(str(i), lang)

    console.print(table)


def print_question(question_text: str, question_num: int, total: int, category: str, difficulty: str, hint: str = ""):
    """Display an interview question."""
    header = Text()
    header.append(f"\n📝 Question {question_num}/{total}", style="bold yellow")
    header.append(f"  |  📂 {category}", style="cyan")
    header.append(f"  |  ⭐ {difficulty}", style="magenta")

    console.print(header)

    question_panel = Panel(
        Text(question_text, style="bold white"),
        title="[bold cyan]Question[/bold cyan]",
        border_style="cyan",
        padding=(1, 2),
        width=80
    )
    console.print(question_panel)

    if hint:
        console.print(f"💡 [dim]Hint: {hint}[/dim]\n")


def print_feedback(score: float, strengths: List[str], improvements: List[str], suggested_answer: str):
    """Display evaluation feedback."""
    score_color = "green" if score >= 7 else "yellow" if score >= 5 else "red"

    # Score panel
    score_panel = Panel(
        Text(f"{score:.1f} / 10", style=f"bold {score_color}", justify="center"),
        title="[bold]Score[/bold]",
        border_style=score_color,
        padding=(1, 4),
        width=40
    )
    console.print(score_panel)

    # Strengths
    if strengths:
        console.print("\n[bold green]✅ Strengths:[/bold green]")
        for s in strengths:
            console.print(f"  • {s}")

    # Improvements
    if improvements:
        console.print("\n[bold yellow]📈 Areas for Improvement:[/bold yellow]")
        for imp in improvements:
            console.print(f"  • {imp}")

    # Suggested answer
    if suggested_answer:
        console.print("\n[bold blue]💡 Suggested Answer:[/bold blue]")
        console.print(Panel(suggested_answer, border_style="blue", padding=(1, 2)))


def print_session_summary(summary: Dict):
    """Display the final interview summary."""
    console.print("\n" + "═" * 60)
    console.print("[bold cyan]📊 INTERVIEW SUMMARY REPORT[/bold cyan]".center(60))
    console.print("═" * 60 + "\n")

    # Basic info
    console.print(f"👤 [bold]Candidate:[/bold] {summary['candidate_name']}")
    console.print(f"💼 [bold]Job Role:[/bold] {summary['job_role']}")
    console.print(f"📚 [bold]Categories:[/bold] {', '.join(summary['categories'])}")
    console.print(f"❓ [bold]Total Questions:[/bold] {summary['total_questions']}")
    console.print(f"⏱️  [bold]Duration:[/bold] {summary['duration_minutes']} minutes\n")

    # Overall Score
    overall = summary['overall_score']
    score_color = "green" if overall >= 7 else "yellow" if overall >= 5 else "red"
    console.print(f"[bold]Overall Score:[/bold] ", end="")
    console.print(f"[bold {score_color}]{overall}/10[/bold {score_color}]\n")

    # Category scores
    if summary.get('category_scores'):
        console.print("[bold yellow]📊 Category Performance:[/bold yellow]")
        cat_table = Table(show_header=True, header_style="bold", box=box.ROUNDED)
        cat_table.add_column("Category", style="cyan", width=20)
        cat_table.add_column("Score", style="green", width=15)
        cat_table.add_column("Status", width=20)

        for cat, score in summary['category_scores'].items():
            status = "✅ Excellent" if score >= 8 else "⚠️ Good" if score >= 6 else "🔴 Needs Work"
            cat_table.add_row(cat, f"{score}/10", status)

        console.print(cat_table)

    console.print("\n" + "─" * 60)
    console.print("[bold cyan]📝 Detailed Evaluation:[/bold cyan]\n")

    for i, eval_data in enumerate(summary.get('evaluations', []), 1):
        score = eval_data['score']
        color = "green" if score >= 7 else "yellow" if score >= 5 else "red"
        console.print(f"{i}. {eval_data['question']}")
        console.print(f"   Score: [{color}]{score}/10[/{color}]")
        console.print(f"   Feedback: {eval_data['feedback']}\n")

    console.print("═" * 60)
    console.print("[bold green]🎉 Interview complete! Great job practicing![/bold green]")
    console.print("═" * 60)


def print_typing_indicator():
    """Show typing indicator."""
    console.print("[dim]⏳ Processing your response...[/dim]")


def print_user_input_prompt():
    """Show input prompt."""
    console.print("\n[bold cyan]✏️  Your Response:[/bold cyan] ", end="")


def print_separator():
    """Print a separator line."""
    console.print("\n" + "─" * 60 + "\n")


def print_error(message: str):
    """Print an error message."""
    console.print(f"[bold red]❌ Error:[/bold red] {message}")


def print_info(message: str):
    """Print an info message."""
    console.print(f"[bold blue]ℹ️  {message}[/bold blue]")


def print_success(message: str):
    """Print a success message."""
    console.print(f"[bold green]✅ {message}[/bold green]")


def print_categories_progress(category_scores: Dict[str, float]):
    """Display category progress during interview."""
    console.print("\n[bold]📊 Current Progress by Category:[/bold]")
    for cat, score in category_scores.items():
        bar_width = 30
        filled = int(score / 10 * bar_width)
        bar = "█" * filled + "░" * (bar_width - filled)
        console.print(f"  {cat:15s} |{bar}| {score:.1f}/10")
    console.print()
