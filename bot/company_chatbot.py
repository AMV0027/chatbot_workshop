import chainlit as cl
from openai import OpenAI
import os
from dotenv import load_dotenv
import sys
from pathlib import Path
# sys.path.append(str(Path(__file__).parent.parent))
from prompts.benchmarrk_prompt import companyData

load_dotenv()

# Initialize client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

@cl.on_chat_start
async def start():
    # Initialize conversation history with the system prompt describing Benchmarrk
    message_history = [
        {"role": "system", "content": companyData}
    ]
    cl.user_session.set("message_history", message_history)
    
    welcome_message = "Welcome to Benchmarrk! How can I assist you with our Legal-Tech and Compliance solutions today?"
    await cl.Message(content=welcome_message).send()

@cl.on_message
async def main(message: cl.Message):
    # Retrieve the message history
    message_history = cl.user_session.get("message_history")
    
    # Append the latest user message
    message_history.append({"role": "user", "content": message.content})
    
    # Call the LLM with the system prompt and conversation history
    response = client.chat.completions.create(
        model="nvidia/nemotron-3-nano-30b-a3b:free", # Same model as basic_chatbot
        messages=message_history
    )
    
    answer = response.choices[0].message.content
    
    if not answer:
        answer = "No response content."
    
    # Append assistant's response to history
    message_history.append({"role": "assistant", "content": answer})
    cl.user_session.set("message_history", message_history)

    # Send the response back to the user
    await cl.Message(content=answer).send()
