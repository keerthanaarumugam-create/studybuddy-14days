import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

# Create three AI models
models = {
    "Groq Large": ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0
    ),

    "Groq Small": ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0
    ),

    "Ollama Local": ChatOllama(
        model="llama3.2:1b",
        temperature=0
    )
}

# Three common prompts
prompts = [
    "What is Artificial Intelligence? Explain with an example.",

    "What is the difference between an AI agent and a chatbot?",

    "What is Python? Explain five advantages for beginners."
]

# Compare all models
for i, prompt in enumerate(prompts, 1):

    print("\n" + "=" * 60)
    print(f"PROMPT {i}: {prompt}")

    for name, model in models.items():

        print("\nMODEL:", name)

        try:
            start = time.perf_counter()

            response = model.invoke(prompt)

            elapsed = time.perf_counter() - start

            print("ANSWER:")
            print(response.content)

            print("TIME:", round(elapsed, 2), "seconds")

        except Exception as e:
            print("ERROR:", e)