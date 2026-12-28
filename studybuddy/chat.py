from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage)
# Change this on line 7 of studybuddy/chat.py:
# from llm import get_llm

# To this:
from studybuddy.llm import get_llm




# StudyBuddy personality
SYSTEM_PROMPT = """
You are StudyBuddy, a friendly AI learning assistant.

Your responsibilities:
1. Explain concepts in simple language.
2. Encourage the learner.
3. Give examples whenever possible.
4. Help students understand difficult topics.
5. At the end of explanations, ask a
   check-your-understanding question.
"""


def chat(history, user_text):

    # Initialize the language model
    llm = get_llm()

    # Keep only the last four messages
    history = history[-4:]

    # Add system message and conversation history
    messages = [
        SystemMessage(content=SYSTEM_PROMPT)
    ]

    messages.extend(history)

    # Add the latest user message
    messages.append(
        HumanMessage(content=user_text)
    )

    # Get AI response
    response = llm.invoke(messages)

    reply = response.content

    # Update conversation history
    updated_history = history + [
        HumanMessage(content=user_text),
        AIMessage(content=reply)
    ]

    # Trim to last four messages
    updated_history = updated_history[-4:]

    return reply, updated_history


# Terminal chat loop
if __name__ == "__main__":

    history = []

    print("Welcome to StudyBuddy!")
    print("Type 'exit' to stop.\n")

    while True:

        user_text = input("You: ")

        if user_text.lower() == "exit":
            print("StudyBuddy: Happy learning!")
            break

        reply, history = chat(history, user_text)

        print("\nStudyBuddy:", reply)
        print("\nMessages stored:", len(history))