from rich.markdown import Markdown
import os
import httpx
import psycopg
from dataclasses import dataclass
from dotenv import load_dotenv
from pydantic_ai import Agent, RunContext
from rich.console import Console
from rich.panel import Panel

# Load environment variables from .env
load_dotenv()

# Initialize Rich console
console = Console()

# 1. Define the Dependency type
@dataclass
class AgentDependencies:
    http_client: httpx.Client
    db_conn_str: str

# 2. Configure the Agent with deps_type
agent = Agent(
    'openrouter:openrouter/elephant-alpha',
    deps_type=AgentDependencies,
    instructions='You are a customer support agent. Use the provided tools to help the customer with their account.',
)

# 3. Define tools using @agent.tool (requires RunContext)
@agent.tool
def get_external_status(ctx: RunContext[AgentDependencies]) -> str:
    """Fetch the status of the external service via HTTP."""
    console.print(f"[italic gray](Tool called: get_external_status)[/italic gray]")
    try:
        # Use the client from dependencies
        response = ctx.deps.http_client.get("https://httpbin.org/get")
        if response.status_code == 200:
            return "External service is healthy and reachable."
        return f"External service returned status {response.status_code}."
    except Exception as e:
        return f"Failed to reach external service: {e}"

@agent.tool
def get_db_info(ctx: RunContext[AgentDependencies]) -> str:
    """Check the connection to the internal database and get version info."""
    console.print(f"[italic gray](Tool called: get_db_info)[/italic gray]")
    try:
        # Connect to the DB using settings in deps
        with psycopg.connect(ctx.deps.db_conn_str) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT version();")
                version = cur.fetchone()[0]
                return f"Successfully connected to Database. Version: {version}"
    except Exception as e:
        return f"Database connection failed: {e}. (Ensure a PostgreSQL server is running on localhost:5432)"

def main():
    console.print("[bold blue]Running Agent with Dependencies...[/bold blue]")
    
    try:
        # 4. Create the dependency instance (with an HTTP client)
        with httpx.Client() as client:
            ag_deps = AgentDependencies(
                http_client=client,
                db_conn_str="postgresql://myuser:mypassword@localhost:5432/mydb"
            )
            
            # 5. Run the agent, passing the deps
            user_query = "Can you check if the system is up and also tell me what database version we are using?"
            
            result = agent.run_sync(user_query, deps=ag_deps)
            
            console.print("\n[bold green]Agent Response:[/bold green]")
            console.print(Panel(Markdown(result.output), title="Customer Support", border_style="cyan"))
        
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")

if __name__ == "__main__":
    main()
