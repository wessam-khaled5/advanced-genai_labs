import os
from dotenv import load_dotenv
from openai import OpenAI
from agent import run_agent


load_dotenv()


client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))



system_prompt = """
You are an intelligent AI agent.

You have access to:
- search_files
- search_db
- search_online

Use the correct tool based on the question.
"""


def main():
    print("AI Agent Started (type 'exit' to quit)")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        response = run_agent(user_input)
        print("Agent:", response)


if __name__ == "__main__":
    main()