#!/usr/bin/env python3
"""
Lab B: Minimal Tool-Using Agent
================================
A simple agent with a calculator (add, multiply) that loops to solve math problems.
Requires: pip install anthropic
"""

import anthropic
import json
import sys


def run_agent_lab(goal: str, api_key: str = None):
    """
    Run a simple agent loop with two calculator tools.

    Args:
        goal: What the agent should accomplish (e.g., "Calculate (5 + 3) * 2")
        api_key: Anthropic API key (uses ANTHROPIC_API_KEY env var if not provided)
    """

    # Initialize client
    client = anthropic.Anthropic(api_key=api_key)

    # Define our tools
    tools = [
        {
            "name": "add",
            "description": "Add two numbers together",
            "input_schema": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "number",
                        "description": "First number"
                    },
                    "b": {
                        "type": "number",
                        "description": "Second number"
                    }
                },
                "required": ["a", "b"]
            }
        },
        {
            "name": "multiply",
            "description": "Multiply two numbers",
            "input_schema": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "number",
                        "description": "First number"
                    },
                    "b": {
                        "type": "number",
                        "description": "Second number"
                    }
                },
                "required": ["a", "b"]
            }
        }
    ]

    def execute_tool(name: str, inputs: dict) -> float:
        """Execute a calculator tool"""
        if name == "add":
            return inputs["a"] + inputs["b"]
        elif name == "multiply":
            return inputs["a"] * inputs["b"]
        else:
            raise ValueError(f"Unknown tool: {name}")

    # Start the agent loop
    print(f"\n🎯 Goal: {goal}\n")
    print("=" * 60)

    messages = [{"role": "user", "content": goal}]
    step = 0

    while True:
        step += 1
        print(f"\n[Step {step}] Agent thinking...")

        # Call Claude with tools
        response = client.messages.create(
            model="claude-opus-4-8",
            max_tokens=1024,
            tools=tools,
            messages=messages
        )

        print(f"Stop reason: {response.stop_reason}")

        # Process response
        if response.stop_reason == "tool_use":
            # Agent wants to use a tool
            tool_calls = [block for block in response.content if block.type == "tool_use"]

            if not tool_calls:
                print("⚠️  No tool calls found despite stop_reason='tool_use'")
                break

            # Add assistant's response to messages
            messages.append({"role": "assistant", "content": response.content})

            # Execute each tool call
            tool_results = []
            for tool_call in tool_calls:
                result = execute_tool(tool_call.name, tool_call.input)
                print(f"  🔧 {tool_call.name}({tool_call.input}) = {result}")

                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": tool_call.id,
                    "content": str(result)
                })

            # Add tool results back to messages
            messages.append({"role": "user", "content": tool_results})

        elif response.stop_reason == "end_turn":
            # Agent is done—extract final answer
            print(f"\n✅ Agent finished!")
            for block in response.content:
                if hasattr(block, "text"):
                    print(f"\nAgent says: {block.text}")
            break

        else:
            print(f"Unexpected stop reason: {response.stop_reason}")
            break

    print("\n" + "=" * 60)


if __name__ == "__main__":
    # Test cases
    test_goals = [
        "Calculate (5 + 3) * 2",
        "What is 100 multiplied by 7, then add 50?",
        "Add 15 and 25, then multiply by 3"
    ]

    if len(sys.argv) > 1:
        goal = " ".join(sys.argv[1:])
    else:
        goal = test_goals[0]

    try:
        run_agent_lab(goal)
    except KeyboardInterrupt:
        print("\n\nAgent interrupted.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
