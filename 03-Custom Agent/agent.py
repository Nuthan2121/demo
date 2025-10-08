
"""
This module implements a custom agent workflow that interacts with an LLM,
utilizes defined tools, and processes responses to generate a final answer.
"""

import json
import sys
import os
from tools import AVAILABLE_FUNCTIONS  # Import the tools we defined
from litellm import completion

# Initialize LiteLLM
client = completion

# Add the parent directory to sys.path to allow importing from tools.py
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


# --- Scaffolding Setup ---
# Assume 'client' is initialized and the 'model_name' is defined (e.g., 'gpt-3.5-turbo')


def run_agent_workflow(messages, model_name="gemini/gemini-2.5-flash"):
    """
    Runs the agent workflow to process user messages and execute tools when needed.
    
    Args:
        messages: A list of message dictionaries containing the conversation history.
        model_name: The name of the model to use for processing (default: "gemini/gemini-2.5-flash").
    
    Returns:
        The final response content from the agent after processing all tool calls.
    """
    # 1. Provide the LLM with the list of tools it can use.
    # The 'tools' list contains the JSON schema for each function.
    tools_schema = [
        {
            "type": "function",
            "function": {
                "name": "get_current_time",
                "description": "Returns the current time and date for a specified city or timezone.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "city": {
                            "type": "string",
                            "description": "The city name, e.g., Hyderabad",
                        }
                    },
                    "required": ["city"],
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "calculate_square_root",
                "description": "Calculates the square root of a positive number.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "number": {
                            "type": "number",
                            "description": "The positive number",
                        }
                    },
                    "required": ["number"],
                },
            },
        },
    ]

    # --- FIRST API CALL: Agent Decides ---
    response = client(
        model=model_name,
        messages=messages,
        tools=tools_schema,
        tool_choice="auto",  # Let the model decide whether to call a tool or just reply
    )
    # Convert response to dictionary if needed
    response_dict = response if isinstance(response, dict) else response.__dict__
    response_message = response_dict["choices"][0]["message"]
    # 2. Check if the LLM decided to call a function/tool
    if response_message.tool_calls:
        # --- TOOL CALLING LOOP ---
        messages.append(response_message)  # Extend the conversation with the tool call

        for tool_call in response_message.tool_calls:
            function_name = tool_call.function.name
            function_to_call = AVAILABLE_FUNCTIONS.get(function_name)
            # Convert the arguments (JSON string) into a Python dictionary
            function_args = json.loads(tool_call.function.arguments)

            # Call the actual Python function with the arguments provided by the LLM
            # Check if function_to_call is not None before calling it
            if function_to_call is not None:
                function_response = function_to_call(**function_args)
            else:
                function_response = "Error: Function not found"

            # 3. Add the function response back to the messages list
            messages.append(
                {
                    "tool_call_id": tool_call.id,
                    "role": "tool",
                    "name": function_name,
                    "content": function_response,  # The output of our Python function
                }
            )

        # --- SECOND API CALL: Agent Generates Final Answer ---
        # The model sees the original request + the tool call + the tool's output.
        # It uses all this context to formulate a natural language answer.
        second_response = client(
            model=model_name,
            messages=messages,
        )

        # Convert second_response to dictionary if needed
        second_response_dict = (
            second_response
            if isinstance(second_response, dict)
            else second_response.__dict__
        )
        return second_response_dict["choices"][0]["message"]["content"]

    # If no tool call was made, just return the standard text response
    return response_message.content


# --- Main Execution Loop (For testing) ---
# Example user message that requires a tool call
initial_messages = [
    {
        "role": "user",
        "content": "What is the square root of 625 and what is the current time in London?",
    }
]

# Uncomment the following lines to run the agent
result = run_agent_workflow(initial_messages)
print(result)
