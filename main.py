import os
import sys
from google import genai
from google.genai import types
from dotenv import load_dotenv
from functions.call_function import call_function
from functions.declarations import available_functions
from config import MAX_ITER, MODEL
from prompts import system_prompt


def generate_content(client, messages, verbose):
    response = client.models.generate_content(
        model=MODEL,
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[available_functions],
        ),
    )

    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    if response.candidates:
        for candidate in response.candidates:
            if candidate.content:
                messages.append(candidate.content)

    if not response.function_calls:
        return response.text

    if response.function_calls:
        for call in response.function_calls:
            function_call_result = call_function(call, verbose)
            messages.append(
                types.Content(role="user", parts=function_call_result.parts)
            )

            if function_call_result.parts[0].function_response.response:
                if verbose:
                    print(
                        f"-> {function_call_result.parts[0].function_response.response}"
                    )
            else:
                raise Exception(f"No response for function call {call}")


def main():
    args = sys.argv
    if len(args) > 1:
        prompt = args[1]
    else:
        print("Errror - prompt not provided!")
        os._exit(1)

    verbose = False
    if len(args) > 2:
        if args[2] == "--verbose":
            verbose = True

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)]),
    ]

    iter = 0
    while True:
        iter += 1
        if iter > MAX_ITER:
            print(f"Max iterations {MAX_ITER} reached")
            sys.exit(1)

        try:
            final_response = generate_content(client, messages, verbose)
            if final_response:
                print(final_response)
                break
        except Exception as e:
            print(f"Error in generate content: {e}")


if __name__ == "__main__":
    main()
