from pydantic_ai import Agent
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown

load_dotenv()

# Rich Text Formatting
console = Console()

agent = Agent(
    model='openrouter:openrouter/elephant-alpha',
    description='My First Agent',
    system_prompt=(
        """
            You're a helpful assistant
        """
    )
)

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
