from typing import List

from pydantic_ai import Agent
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from pydantic import BaseModel, Field
from rich.panel import Panel
from rich.table import Table


load_dotenv()

# Rich Text Formatting
console = Console()

# Custom Output Schema
class Ingredient(BaseModel):
    name: str
    amount: str = Field(description="Amount of ingredients e.g 4 cups, 2 bowls etc")

class Recipe(BaseModel):
    name: str = Field(description="Name of the recipe")
    time: str = Field(description="Cooking time in minutes")
    ingredients: List[Ingredient] = Field(description="List of ingredients needed")
    instructions: List[str] = Field(description="Step-by-step cooking instructions")

agent = Agent(
    model='openrouter:mistralai/mistral-small-3.2-24b-instruct',
    description='Agent with custom output parser',
    output_type=Recipe,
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

         # Cast the agent's output
         extracted_recipe: Recipe = result.output

         console.print(f"\n[bold green]Extracted Recipe: {extracted_recipe.name}[/bold green]")
         console.print(f"Total Time: {extracted_recipe.time} minutes\n")

         # Display ingredients in a table
         table = Table(title="Ingredients")
         table.add_column("Name", style="cyan")
         table.add_column("Amount", style="magenta")
        
         for ing in extracted_recipe.ingredients:
            table.add_row(ing.name, ing.amount)
        
         console.print(table)

         # Display instructions in a panel
         instr_text = "\n".join([f"{i+1}. {step}" for i, step in enumerate(extracted_recipe.instructions)])
         console.print(Panel(instr_text, title="Instructions", border_style="yellow"))


    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")

if __name__ == "__main__":
    main()
