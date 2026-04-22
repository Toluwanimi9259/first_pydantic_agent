import random

from pydantic_ai import Agent
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown

load_dotenv()

# Rich Text Formatting
console = Console()

agent = Agent(
    model='openrouter:openrouter/elephant-alpha',
    description='Tools Agent',
    system_prompt=(
        """
            You're a helpful assistant
        """
    )
)


@agent.tool_plain
def calculate_tax(amount: float) -> float:
    """Calculate 10% tax on an amount."""
    return amount * 0.1

@agent.tool_plain
def roll_die() -> str:
    """Roll a single six-sided die and return the result."""
    result = random.randint(1, 6)
    console.print(f"[italic gray](Tool called: roll_die -> {result})[/italic gray]")
    return str(result)

def main():

    console.print("[italic bold blue]Running formatted agent with OpenRouter...[/italic bold blue]")

    prompt = input("Wtf do you wanna know? : ")

    try:
         result = agent.run_sync(prompt)

         console.print("\n[bold green]Agent Response: [/bold green]")

         md = Markdown(result.output)
         console.print(md)

    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")

if __name__ == "__main__":
    main()
