import sys
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types



def main(user_prompt, verbose=False):
	load_dotenv()
	verbose = "--verbose" in sys.argv
	api_key = os.environ.get("GEMINI_API_KEY")
	messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)]),]
	client = genai.Client(api_key=api_key)
	response = client.models.generate_content(model = 'gemini-2.0-flash-001', contents = messages)
	print(response.text)
	promptoken = response.usage_metadata.prompt_token_count
	candiatestoken = response.usage_metadata.candidates_token_count
	if verbose:
		print(f"User prompt: {user_prompt}")
		print(f"Prompt tokens: {promptoken}")
		print(f"Response tokens: {candiatestoken}")

if __name__ == "__main__":
	if len(sys.argv) < 2:
		print("Error: no prompt")
		raise SystemExit(1)
	prompt = sys.argv[1]
	main(prompt)
