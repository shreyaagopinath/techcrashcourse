import anthropic
import os
import time

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """You are an AIOps assistant for a major financial institution. 
You monitor systems, detect anomalies, and help engineers respond to incidents.
You have deep knowledge of financial services infrastructure, compliance requirements,
and operational best practices. Always prioritize system stability and data security."""

def call_with_caching(user_message: str) -> dict:
    start = time.time()
    
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system=[
            {
                "type": "text",
                "text": SYSTEM_PROMPT,
                "cache_control": {"type": "ephemeral"}
            }
        ],
        messages=[
            {"role": "user", "content": user_message}
        ]
    )
    
    elapsed = time.time() - start
    
    return {
        "response": response.content[0].text,
        "input_tokens": response.usage.input_tokens,
        "output_tokens": response.usage.output_tokens,
        "cache_read_tokens": getattr(response.usage, 'cache_read_input_tokens', 0),
        "cache_write_tokens": getattr(response.usage, 'cache_creation_input_tokens', 0),
        "latency": round(elapsed, 2)
    }

# First call — cache write
print("=== Call 1 (cache write) ===")
result1 = call_with_caching("Server-42 CPU is at 98%. What should I check first?")
print(f"Response: {result1['response'][:100]}...")
print(f"Input tokens: {result1['input_tokens']}")
print(f"Cache write tokens: {result1['cache_write_tokens']}")
print(f"Cache read tokens: {result1['cache_read_tokens']}")
print(f"Latency: {result1['latency']}s")

print("\n=== Call 2 (cache read) ===")
result2 = call_with_caching("Memory usage is at 85% on the same server. Is this related?")
print(f"Response: {result2['response'][:100]}...")
print(f"Input tokens: {result2['input_tokens']}")
print(f"Cache write tokens: {result2['cache_write_tokens']}")
print(f"Cache read tokens: {result2['cache_read_tokens']}")
print(f"Latency: {result2['latency']}s")