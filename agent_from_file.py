from dotenv import load_dotenv
from pydantic_ai import Agent
from rich.console import Console
from rich.markdown import Markdown


# Load environment variables from .env
load_dotenv()

# Initialize Rich console
console = Console()

agent = Agent.from_file("Agent.yaml")

# 2. Add a tool in Python that wasn't in the YAML
@agent.tool_plain
def calculate_tax(amount: float) -> float:
    """Calculate 10% tax on an amount."""
    return amount * 0.1


# 3. Add more instructions in Python
@agent.instructions
def add_legal_disclaimer() -> str:
    return "Always include a legal disclaimer at the end of financial advice."


def main():
    try:
        console.print("[bold blue]Loading agent from YAML file...[/bold blue]")

        # Load the agent from the YAML spec
        # This automatically handles the model, instructions, and capabilities defined in the file
        agent = Agent.from_file("Agent.yaml")

        console.print("[green]Agent successfully loaded![/green]")

        result = agent.run_sync()

        console.print("\n[bold green]Agent Response:[/bold green]")
        console.print(Markdown(result.output))


    except Exception as e :
        console.print("Errar")

if __name__ == "__main__":
    main()