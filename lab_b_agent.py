import anthropic
import os
import json

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# Define tools the agent can use
tools = [
    {
        "name": "get_system_metrics",
        "description": "Get current CPU, memory, and disk usage for a server",
        "input_schema": {
            "type": "object",
            "properties": {
                "server_id": {
                    "type": "string",
                    "description": "The server ID to check"
                }
            },
            "required": ["server_id"]
        }
    },
    {
        "name": "create_alert",
        "description": "Create an incident alert when a critical issue is detected",
        "input_schema": {
            "type": "object",
            "properties": {
                "severity": {
                    "type": "string",
                    "enum": ["low", "medium", "high", "critical"]
                },
                "message": {
                    "type": "string",
                    "description": "Alert message describing the issue"
                }
            },
            "required": ["severity", "message"]
        }
    }
]

# Simulated tool execution
def execute_tool(tool_name: str, tool_input: dict) -> str:
    if tool_name == "get_system_metrics":
        # Simulated metrics
        return json.dumps({
            "server_id": tool_input["server_id"],
            "cpu_percent": 94,
            "memory_percent": 87,
            "disk_percent": 45,
            "status": "degraded"
        })
    elif tool_name == "create_alert":
        print(f"\n🚨 ALERT CREATED: [{tool_input['severity'].upper()}] {tool_input['message']}")
        return json.dumps({"alert_id": "ALT-2026-001", "status": "created"})

# Agent loop
def run_agent(user_message: str):
    print(f"User: {user_message}\n")
    messages = [{"role": "user", "content": user_message}]
    
    while True:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            tools=tools,
            messages=messages
        )
        
        # Check if agent wants to use a tool
        if response.stop_reason == "tool_use":
            # Find the tool call
            tool_use = next(b for b in response.content if b.type == "tool_use")
            tool_name = tool_use.name
            tool_input = tool_use.input
            
            print(f"Agent calling tool: {tool_name}({tool_input})")
            
            # Execute the tool
            tool_result = execute_tool(tool_name, tool_input)
            
            # Add the tool result back to messages
            messages.append({"role": "assistant", "content": response.content})
            messages.append({
                "role": "user",
                "content": [{
                    "type": "tool_result",
                    "tool_use_id": tool_use.id,
                    "content": tool_result
                }]
            })
            
        else:
            # Agent is done — print final response
            final_text = next(b for b in response.content if b.type == "text")
            print(f"\nAgent: {final_text.text}")
            break

run_agent("Check server-42 and create an alert if anything looks wrong")