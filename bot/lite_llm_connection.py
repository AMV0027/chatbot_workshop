import os
import litellm
from dotenv import load_dotenv

# Load environment variables from ..\.env
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

# Set the OpenRouter API Key
# LiteLLM can pick this up from the environment or you can set it explicitly
os.environ["OPENROUTER_API_KEY"] = os.getenv("OPENROUTER_API_KEY")

def get_completion(prompt, model="openrouter/nvidia/nemotron-3-nano-30b-a3b:free"):
    """
    Get a completion from OpenRouter using LiteLLM.
    """
    try:
        response = litellm.completion(
            model=model,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    # Test the connection
    print("Testing OpenRouter connection via LiteLLM...")
    test_prompt = "Hello, tell me a short joke about AI."
    result = get_completion(test_prompt)
    print(f"\nPrompt: {test_prompt}")
    print(f"Response: {result}")
