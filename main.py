from studybuddy.llm import get_llm
from langchain_core.messages import SystemMessage, HumanMessage

question = "What is Artificial Intelligence?"

# Three different system messages
roles = {
    "Patient Teacher": "Explain AI in simple words with examples.",
    "Strict Examiner": "Explain AI formally and precisely.",
    "Cricket Friend": "Explain AI using cricket examples."
}

# Run all three roles at two temperatures
for role, instruction in roles.items():

    print("\n==============================")
    print("ROLE:", role)

    for temp in [0, 1]:

        print("\nTemperature:", temp)

        llm = get_llm(temperature=temp)

        messages = [
            SystemMessage(content=instruction),
            HumanMessage(content=question)
        ]

        response = llm.invoke(messages)

        print("\nAI RESPONSE:")
        print(response.content)

print("\nDay 2 experiment completed!")