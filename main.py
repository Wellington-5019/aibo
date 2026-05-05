import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from prompts import system_prompt
from call_function import available_functions

import argparse


### open the door with the API key
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None: raise RuntimeError("key doesn'work :(")

### init "conversation"
client = genai.Client(api_key=api_key)

### define prompt and verbosity
# the parser looks at *args left behind the init of main()
parser = argparse.ArgumentParser(description="stupid little ask-a-tron")
# these are the args the parser understands. literally any string that is then "asked"
parser.add_argument("stupid_little_ask", type=str, help="Ask away, stupid")
# and a chattiness toggle. Set to false unless flagged
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")


args = parser.parse_args()

### remember stuff
messages = [types.Content(role="user", parts=[types.Part(text=args.stupid_little_ask)])]

### start "conversing"
def main():
    response = client.models.generate_content(
        model='gemini-2.5-flash', 
        contents=messages,
        config=types.GenerateContentConfig( tools=[available_functions],
                                            system_instruction=system_prompt, 
                                            temperature=0)
        
    )
    if response.usage_metadata is None: raise RuntimeError("no response :(")
    if args.verbose:
        print("User prompt: ", args.stupid_little_ask)
        print("Prompt tokens: ", response.usage_metadata.prompt_token_count)
        print("Response tokens: ", response.usage_metadata.candidates_token_count)
    
    print("Response: \n", response.text)


if __name__ == "__main__":
    main()
