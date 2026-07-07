import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from functions.call_function import available_functions
import json

from functions.call_function import call_function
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
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages: list[dict[str, str]] = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": args.user_prompt
        },
    ]

    for _ in range(20):
        completion = generate_content(client, messages)

        if completion.usage is None:
            raise RuntimeError("Usage metadata not found in the response")
        
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {completion.usage.prompt_tokens}")
            print(f"Response tokens: {completion.usage.completion_tokens}")

        message = completion.choices[0].message

        messages.append(message) # type: ignore

        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, verbose=args.verbose)

                if not result_message.get("content"):
                    raise RuntimeError("Function execution returned empty content")
                
                messages.append(result_message)

                if args.verbose:
                    print(f"-> {result_message['content']}")
        else:
            if message.content:
                print(message.content)
            return
    print("Error: Agent exceeded maximum iterations without a final response.")
    exit(1)

def generate_content(client, messages):
    completion = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )
    return completion

if __name__ == "__main__":
    main()