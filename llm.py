import os
import json
from dotenv import load_dotenv
from groq import Groq
from tools import calculator, web_search

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

tools = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Calculate  mathemmatical expressions.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "The mathematical expression to calculate."
                    }
                },
                "required": ["expression"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "web_search",
            "discription": "Search the web for current or up-to-date information with real time current data.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The Search query."
                    }
                },
                "required": ["query"]
            }
        }
    }
]

# Put this OUTSIDE ask_llm()
messages = [
    {
        "role": "system",
        "content": (
            "You are a helpful assistant. "
            "Use tools when needed. "
            "Do not repeat a tool call if you already have its result."
        )
    }
]


def ask_llm(question):

    messages.append({
        "role": "user",
        "content": question
    })

    # rest of your existing ask_llm code...

    # -------------------------
    # STEP 1: Ask LLM
    # -------------------------

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        tools=tools,
        tool_choice="auto",
        temperature=0.2
    )

    message = response.choices[0].message

    if not message.tool_calls:
        return message.content

    # Add assistant message
    messages.append(message)

    # -------------------------
    # STEP 2: Execute tool
    # -------------------------

    for tool_call in message.tool_calls:

        print("Tool called:", tool_call.function.name)

        arguments = json.loads(tool_call.function.arguments)

        if tool_call.function.name == "calculator":

            result = calculator(
                arguments["expression"]
            )

        elif tool_call.function.name == "web_search":

            result = web_search(
                arguments["query"]
            )

        else:

            result = "Unknown tool"

        print("Tool result:", result)

        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "name": tool_call.function.name,
            "content": str(result)
        })


    # STEP 3: Ask LLM again
    # BUT DON'T ALLOW WEB SEARCH
    

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        tools=[tools[0]],
        tool_choice="none",
        temperature=0
    )

    message = response.choices[0].message

    # -------------------------
    # STEP 4: Calculator
    # -------------------------

    if message.tool_calls:

        messages.append(message)

        for tool_call in message.tool_calls:

            print("Tool called:", tool_call.function.name)
            print("Arguments:", tool_call.function.arguments)

            arguments = json.loads(
                tool_call.function.arguments
            )

            result = calculator(
                arguments["expression"]
            )

            print("Tool result:", result)

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "name": tool_call.function.name,
                "content": str(result)
            })

        # -------------------------
        # STEP 5: Final answer
        # -------------------------

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            tools=tools,
            tool_choice="none",
            temperature=0.2
        )

        return response.choices[0].message.content

    return message.content