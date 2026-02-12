import os
import argparse
from prompts import system_prompt
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import available_functions, call_function
from config import MAX_ITERS
import sys

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("API Key not found")

    client = genai.Client(api_key=api_key)
    
    parser = argparse.ArgumentParser(description="AI Agent")
    parser.add_argument("user_prompt", type=str, help="Please enter the prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    for _ in range(MAX_ITERS):
        try:
            final_response = generate_content(client, messages, args.verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                return
        except Exception as e:
            print(f"Error in generate_content: {e}")
    print(f"Maximum iterations ({MAX_ITERS}) reached")
    sys.exit(1)
        
def generate_content(client, messages, verbose):
    response = client.models.generate_content(model="gemini-2.5-flash",contents=messages, config=types.GenerateContentConfig(tools=[available_functions],system_instruction=system_prompt, temperature=0))
    
    if response.usage_metadata is None:
        raise RuntimeError("Prompt and Response token could not be fetched")
    
    if verbose:
        print("User prompt:", messages[0].parts[0].text)
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)
    
    if response.candidates:
        for candidate in response.candidates:
            if candidate.content:
                messages.append(candidate.content)
    if not response.function_calls:
        return response.text
    
    function_responses = []
    if response.function_calls:
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, verbose)
            if (not function_call_result.parts or not function_call_result.parts[0].function_response or not function_call_result.parts[0].function_response.response):
                raise RuntimeError((f"Empty function response for {function_call.name}"))
            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
            function_responses.append(function_call_result.parts[0])
    
    messages.append(types.Content(role="user", parts=function_responses))

if __name__ == "__main__":
    main()