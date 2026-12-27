from langchain_core.prompts import ChatPromptTemplate
from llm import get_llm

from studybuddy.schemas import FlashcardSet, QuizSet
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from llm import get_llm


# Initialize language model
llm = get_llm(temperature=0)

# Output parser
parser = StrOutputParser()

# 1. EXPLAIN CHAIN
explain_prompt = ChatPromptTemplate.from_template("""
You are a helpful teacher.
Explain the following topic at {level} level.

Topic: {topic}

Use:
1. Simple language
2. Clear explanations
3. Real-life examples
""")

explain_chain = explain_prompt | llm | parser

# 2. REVISION CHAIN
revision_prompt = ChatPromptTemplate.from_template("""
You are a study assistant.

Topic: {topic}
Explanation: {explanation}

Prepare exactly THREE important revision points based on the explanation.
Use simple and easy-to-remember language.
""")

revision_chain = revision_prompt | llm | parser

# 3. RUN CHAINS
if __name__ == "__main__":
  topics = [
      {"topic": "Artificial Intelligence", "level": "college"},
      {"topic": "Python Programming", "level": "school"},
      {"topic": "Machine Learning", "level": "professional"},
  ]

  print("\n========== EXPLAIN CHAIN ==========\n")
  explain_results = explain_chain.batch(topics)

  for item, result in zip(topics, explain_results):
    print("\nTOPIC:", item["topic"])
    print(result)
    print("-" * 50)

  print("\n========== STUDY CHAIN ==========\n")
  # Reuse the explanations generated above instead of calling the LLM twice
  revision_inputs = [
      {"topic": item["topic"], "explanation": exp}
      for item, exp in zip(topics, explain_results)
  ]

  study_results = revision_chain.batch(revision_inputs)

  for item, result in zip(topics, study_results):
    print("\nTOPIC:", item["topic"])
    print(result)
    print("-" * 50)
# Day 05 - Generate Flashcards

def make_flashcards(topic):

    llm = get_llm(temperature=0)

    structured_llm = llm.with_structured_output(
        FlashcardSet
    )

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a helpful study assistant. "
            "Create exactly five educational flashcards. "
            "Each flashcard must have a question and answer."
        ),
        (
            "human",
            "Create five flashcards about {topic}."
        )
    ])

    chain = prompt | structured_llm

    result = chain.invoke({"topic": topic})

    return result


# Day 05 - Generate Quiz

def make_quiz(topic):

    llm = get_llm(temperature=0)

    structured_llm = llm.with_structured_output(
        QuizSet
    )

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a quiz generator. "
            "Create exactly three multiple choice questions. "
            "Each question must have exactly four options. "
            "correct_index must be between 0 and 3. "
            "The index must identify the correct option."
        ),
        (
            "human",
            "Create three quiz questions about {topic}."
        )
    ])

    chain = prompt | structured_llm

    result = chain.invoke({"topic": topic})

    return result    