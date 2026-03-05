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
    # Initialize chat history
    cl.user_session.set("messages", [])
    await cl.Message(content="Welcome to Benchmarrk. How can I assist you today?").send()

@cl.on_message
async def main(message: cl.Message):
    # Retrieve chat history
    messages = cl.user_session.get("messages")
    messages.append({"role": "user", "content": message.content})

    # This is where we call the LLM
    response = client.chat.completions.create(
        model="stepfun/step-3.5-flash:free", # Using the model with reasoning capabilities
        messages=messages,
        extra_body={"reasoning": {"enabled": True}}
    )
    
    response_message = response.choices[0].message
    
    # Handle Reasoning outputs
    if hasattr(response_message, 'reasoning') and response_message.reasoning:
        async with cl.Step(name="Reasoning") as step:
            step.output = response_message.reasoning

    # Preserve the assistant message with reasoning_details
    assistant_message = {
        "role": "assistant",
        "content": response_message.content,
    }
    
    # Pass back unmodified reasoning detail for future context
    if hasattr(response_message, 'reasoning_details') and response_message.reasoning_details is not None:
        assistant_message["reasoning_details"] = response_message.reasoning_details

    # Append assistant's response to history
    messages.append(assistant_message)
    cl.user_session.set("messages", messages)

    answer = response_message.content
    if not answer:
        answer = "No response content."

    await cl.Message(content=answer).send()
