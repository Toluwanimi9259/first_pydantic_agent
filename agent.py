from pydantic_ai import Agent
from dotenv import load_dotenv

load_dotenv()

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

    print("Hello from first-agent!")

    try:
         result = agent.run_sync("What does transpiration mean")
         print("\nAgent Response:")
         print(result.output)
    except Exception as e:
        print(f"\nError: {e}")

if __name__ == "__main__":
    main()
