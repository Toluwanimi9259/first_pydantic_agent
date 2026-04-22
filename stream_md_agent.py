from pydantic_ai import Agent
from dotenv import load_dotenv
from rich.console import Console, ConsoleOptions, RenderResult
from rich.live import Live
from rich.markdown import CodeBlock, Markdown
from rich.syntax import Syntax
from rich.text import Text
import asyncio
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

def prettier_code_blocks():
    """Make rich code blocks prettier and easier to copy.

    From https://github.com/samuelcolvin/aicli/blob/v0.8.0/samuelcolvin_aicli.py#L22
    """

    class SimpleCodeBlock(CodeBlock):
        def __rich_console__(
            self, console: Console, options: ConsoleOptions
        ) -> RenderResult:
            code = str(self.text).rstrip()
            yield Text(self.lexer_name, style='dim')
            yield Syntax(
                code,
                self.lexer_name,
                theme=self.theme,
                background_color='default',
                word_wrap=True,
            )
            yield Text(f'/{self.lexer_name}', style='dim')

    Markdown.elements['fence'] = SimpleCodeBlock


async def main():

    console.print("[italic bold blue]Running formatted agent with OpenRouter...[/italic bold blue]")

    prompt = input("Wtf do you wanna know? : ")


    console.print("\n[bold green]Agent Response: [/bold green]")

        #  md = Markdown(result.output)
        #  console.print(md)

    with Live('', console=console, vertical_overflow='visible') as live:
                async with agent.run_stream(prompt) as result:
                    async for message in result.stream_output():
                        live.update(Markdown(message))
                console.log(result.usage())

if __name__ == "__main__":
    asyncio.run(main())
