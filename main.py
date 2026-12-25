import os
import argparse
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("The openrouter api key was not found")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    messages = [
        {"role":"system", "content":system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    #we need a limit for the loop to avoid burning innecesary tokens
    ans = False
    for _ in range(20):
        final_ans, ans = generate_content(client,messages,args.verbose)
        if ans:
            print(final_ans)
            break

    if not ans:
        print("It was not possible to answer your question")
        exit(1)
    
    

def generate_content(client:OpenAI ,messages:list[dict], verbose:bool) -> tuple[str,bool]:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions
    )
    if response.usage is None:
        raise RuntimeError("There was an error with the llm response") 

    if verbose:
        print(f"User prompt: {response.usage.prompt_tokens}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

    message = response.choices[0].message
    messages.append(message)
    if not message.tool_calls:
        print("Response:")
        print(message.content)
        return message.content,True

    for tool_call in message.tool_calls:
        if tool_call.type != "function":
            continue

        tool_message_result = call_function(tool_call, verbose)
        if not tool_message_result["content"]:
            raise Exception("Tool calling failed")
        if verbose:
            print(f"-> {tool_message_result['content']}")
        messages.append(tool_message_result)

    return "",False


if __name__ == "__main__":
    main()
