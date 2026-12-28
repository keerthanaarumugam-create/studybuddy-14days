from studybuddy.llm import get_llm

llm = get_llm()

response = llm.invoke(
    "Explain AI agents with a simple real-life example."
)

print("\nAI Response:")
print(response.content)