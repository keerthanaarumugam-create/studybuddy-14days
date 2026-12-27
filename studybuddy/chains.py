from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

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


# 2. STUDY CHAIN

revision_prompt = ChatPromptTemplate.from_template("""
You are a study assistant.

Topic: {topic}

Explanation:
{explanation}

Prepare exactly THREE important revision points
based on the explanation.

Use simple and easy-to-remember language.
""")

study_chain = (
    RunnablePassthrough.assign(
        explanation=explain_chain
    )
    | revision_prompt
    | llm
    | parser
)


# 3. RUN EXPLAIN CHAIN

if __name__ == "__main__":

    topics = [
        {"topic": "Artificial Intelligence", "level": "college"},
        {"topic": "Python Programming", "level": "school"},
        {"topic": "Machine Learning", "level": "professional"}
    ]

    print("\n========== EXPLAIN CHAIN ==========\n")

    explain_results = explain_chain.batch(topics)

    for topic, result in zip(topics, explain_results):
        print("\nTOPIC:", topic["topic"])
        print(result)
        print("-" * 50)

    print("\n========== STUDY CHAIN ==========\n")

    study_results = study_chain.batch(topics)

    for topic, result in zip(topics, study_results):
        print("\nTOPIC:", topic["topic"])
        print(result)
        print("-" * 50)