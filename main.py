import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse

def main():
    print("Hello from aiagent!")

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("API Key not found")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()

    

    completion = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {
                "role": "user",
                "content": args.user_prompt
            }
        ]
    )

    if completion.usage is None:
        raise RuntimeError("Usage metadata not found in the response")
    
    print(f"User Prompt: {args.user_prompt}")
    print(f"Prompt tokens: {completion.usage.prompt_tokens}")
    print(f"Response tokens: {completion.usage.completion_tokens}")
    print(f"Response: {completion.choices[0].message.content}")


if __name__ == "__main__":
    main()
