#!/usr/bin/env python3
"""
AI Interview Preparation Agent
Main entry point for the CLI application.
Conducts mock interviews with AI-powered evaluation and feedback.
"""
import sys
import signal
from typing import List, Optional

from rich.prompt import Prompt, Confirm
from rich.console import Console

from config import CATEGORIES, PROGRAMMING_LANGUAGES, MAX_QUESTIONS_PER_SESSION
from models.interview_models import Category
from services.interview_engine import InterviewEngine
from utils.display import (
    print_welcome, print_category_selection, print_language_selection,
    print_separator, print_error, print_info, print_success, console as display_console,
    print_typing_indicator, print_user_input_prompt
)

console = Console()


def signal_handler(sig, frame):
    """Handle Ctrl+C gracefully."""
    console.print("\n\n[yellow]⚠️  Interview interrupted by user.[/yellow]")
    console.print("[yellow]Thank you for practicing. Good luck with your interviews! 🎯[/yellow]")
    sys.exit(0)


signal.signal(signal.SIGINT, signal_handler)


def get_user_input(prompt_text: str, default: str = "") -> str:
    """Get user input with a prompt."""
    return Prompt.ask(prompt_text, default=default) if default else Prompt.ask(prompt_text)


def get_multiple_choice(prompt_text: str, options: List[str], allow_multiple: bool = False) -> List[str]:
    """Get user selection from multiple options."""
    while True:
        response = get_user_input(prompt_text)
        if allow_multiple:
            # Parse comma-separated input
            selections = [s.strip() for s in response.split(",")]
            valid = []
            invalid = []
            for sel in selections:
                if sel.lower() == "all":
                    return options
                if sel.isdigit():
                    idx = int(sel) - 1
                    if 0 <= idx < len(options):
                        valid.append(options[idx])
                    else:
                        invalid.append(sel)
                else:
                    invalid.append(sel)

            if invalid:
                print_error(f"Invalid selections: {', '.join(invalid)}. Please try again.")
            elif valid:
                return valid
        else:
            if response.isdigit():
                idx = int(response) - 1
                if 0 <= idx < len(options):
                    return [options[idx]]
            print_error(f"Please enter a valid number between 1 and {len(options)}.")


def setup_interview() -> tuple:
    """Setup the interview session by gathering user preferences."""
    print_welcome()

    # Get candidate name
    name = get_user_input("[bold cyan]Enter your name[/bold cyan]")
    if not name:
        name = "Candidate"

    # Get job role
    role = get_user_input("[bold cyan]Enter the job role you're preparing for[/bold cyan]")
    if not role:
        role = "Software Engineer"

    # Get custom topics
    custom_topics_str = get_user_input(
        "[bold cyan]Any specific topics you want to focus on? (comma-separated, or press Enter to skip)[/bold cyan]",
        default=""
    )
    custom_topics = [t.strip() for t in custom_topics_str.split(",") if t.strip()] if custom_topics_str else []

    # Category selection
    print_category_selection(CATEGORIES)
    cat_keys = list(CATEGORIES.keys())

    console.print("\n[bold yellow]Select interview categories:[/bold yellow]")
    console.print("(Enter comma-separated numbers, e.g., 1,3 or 'all' for all categories)\n")

    for i, key in enumerate(cat_keys, 1):
        cat = CATEGORIES[key]
        console.print(f"  [cyan]{i}.[/cyan] {cat['icon']} {cat['name']}")

    selected_keys = get_multiple_choice(
        "\n[bold cyan]Your selection:[/bold cyan] ",
        cat_keys,
        allow_multiple=True
    )

    selected_categories = [Category(key) for key in selected_keys]

    # Programming languages (if PROGRAMMING is selected)
    programming_languages = []
    if Category.PROGRAMMING in selected_categories:
        print_language_selection(PROGRAMMING_LANGUAGES)
        selected_langs = get_multiple_choice(
            "\n[bold cyan]Select programming languages (numbers or 'all'):[/bold cyan] ",
            PROGRAMMING_LANGUAGES,
            allow_multiple=True
        )
        programming_languages = selected_langs
        print_success(f"Selected languages: {', '.join(programming_languages)}")

    # Summary before starting
    print_separator()
    console.print("[bold yellow]📋 Interview Setup Summary[/bold yellow]")
    console.print(f"  [cyan]Name:[/cyan] {name}")
    console.print(f"  [cyan]Role:[/cyan] {role}")
    console.print(f"  [cyan]Categories:[/cyan] {', '.join(CATEGORIES[k]['name'] for k in selected_keys)}")
    if custom_topics:
        console.print(f"  [cyan]Custom Topics:[/cyan] {', '.join(custom_topics)}")
    if programming_languages:
        console.print(f"  [cyan]Languages:[/cyan] {', '.join(programming_languages)}")
    print_separator()

    if not Confirm.ask("[bold yellow]Ready to start the interview?[/bold yellow]", default=True):
        console.print("[yellow]Interview cancelled. Feel free to restart when you're ready![/yellow]")
        sys.exit(0)

    return name, role, selected_categories, custom_topics, programming_languages


def run_interview():
    """Main interview loop."""
    try:
        # Setup
        name, role, categories, custom_topics, programming_languages = setup_interview()

        # Create engine and session
        engine = InterviewEngine()
        session = engine.create_session(
            candidate_name=name,
            job_role=role,
            categories=categories,
            custom_topics=custom_topics,
            programming_languages=programming_languages
        )

        console.print(f"\n[bold green]🎯 Starting interview for {role} position[/bold green]")
        console.print(f"[dim]Let's begin! I'll ask you questions one at a time. Take your time to respond.[/dim]\n")

        question_num = 0
        total_questions = min(
            MAX_QUESTIONS_PER_SESSION,
            max(len(categories) * 3, 5)  # At least 5 questions, default 3 per category
        )

        # Main interview loop
        while engine.should_continue():
            question = engine.get_next_question()
            if not question:
                console.print("[yellow]No more questions available for the selected categories.[/yellow]")
                break

            question_num += 1
            print_separator()

            # Display the question
            engine.display_question(question, question_num, total_questions)

            # Get user response
            print_user_input_prompt()
            response = input()

            if response.lower() in ["exit", "quit"]:
                console.print("\n[yellow]Ending interview early...[/yellow]")
                break

            if not response.strip():
                console.print("[yellow]Empty response. Please provide your answer.[/yellow]")
                continue

            # Process and evaluate
            print_typing_indicator()
            evaluation = engine.process_response(response)

            # Display feedback
            engine.display_evaluation(evaluation)

            # Show progress
            engine.display_progress()

        # End session and show summary
        console.print("\n[bold green]🎉 Interview Complete![/bold green]")
        summary = engine.end_session()

        # Save summary to file
        save_option = Confirm.ask(
            "\n[bold yellow]Would you like to save the interview report?[/bold yellow]",
            default=True
        )
        if save_option:
            import json
            from datetime import datetime
            filename = f"interview_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(filename, "w") as f:
                json.dump(summary, f, indent=2, default=str)
            print_success(f"Report saved to {filename}")

        console.print("\n[bold cyan]🌟 Best of luck with your real interview! You've got this! 🌟[/bold cyan]")

    except KeyboardInterrupt:
        console.print("\n\n[yellow]Interview terminated by user.[/yellow]")
        sys.exit(0)
    except Exception as e:
        print_error(f"An unexpected error occurred: {str(e)}")
        console.print("[yellow]Please check your setup and try again.[/yellow]")
        console.print("[yellow]Make sure you have:\n"
                     "  1. Installed all dependencies: pip install -r requirements.txt\n"
                     "  2. Set your GEMINI_API_KEY in .env file[/yellow]")
        sys.exit(1)


def main():
    """Application entry point."""
    # Check for API key
    from config import GEMINI_API_KEY
    if not GEMINI_API_KEY or GEMINI_API_KEY == "your_gemini_api_key_here":
        print_error("Gemini API key not configured!")
        console.print("\n[yellow]To set up your API key:[/yellow]")
        console.print("  1. Open the [bold].env[/bold] file in the project root")
        console.print("  2. Replace [bold]your_gemini_api_key_here[/bold] with your actual Gemini API key")
        console.print("  3. Get your free API key from: [bold cyan]https://aistudio.google.com/app/apikey[/bold cyan]\n")
        sys.exit(1)

    run_interview()


if __name__ == "__main__":
    main()
