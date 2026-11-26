from llm_config import llm

response = llm.call(
    messages=[
        {
            "role": "user",
            "content": "Explain what a multi-agent AI system is in 3 simple sentences."
        }
    ]
)

print("\n--- OLLAMA RESPONSE ---\n")
print(response)