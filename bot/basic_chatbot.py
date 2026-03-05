import chainlit as cl
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize client (as we did in Module 2)
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

@cl.on_chat_start
async def start():
    await cl.Message(content="Welcome to Benchmarrk. How can I assist you today?").send()

@cl.on_message
async def main(message: cl.Message):
    # This is where we call the LLM
    response = client.chat.completions.create(
        model="nvidia/nemotron-3-nano-30b-a3b:free",
        messages=[{"role": "user", "content": message.content}]
    )
    
    answer = response.choices[0].message.content
    if not answer:
        answer = "No response content."

    await cl.Message(content=answer).send()