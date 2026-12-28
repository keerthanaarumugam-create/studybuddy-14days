from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from studybuddy.llm import get_llm

llm = get_llm(temperature=0)

# Explanation chain
explain_prompt = ChatPromptTemplate.from_template(
    """You are StudyBuddy, a helpful tutor.
Explain the topic "{topic}" clearly for a {level} student.
Use simple language, bullet points, and a short real-world example."""
)
explain_chain = explain_prompt | llm | StrOutputParser()

# Flashcard generation chain
flashcard_prompt = ChatPromptTemplate.from_template(
    """Create 5 concise study flashcards based on the following topic or text.
Format each flashcard strictly as:
**Q:** [Question]
**A:** [Short, clear answer]

Content/Topic:
{content}"""
)
flashcard_chain = flashcard_prompt | llm | StrOutputParser()


def make_flashcards(content: str) -> str:
    return flashcard_chain.invoke({"content": content})



# Load local LLM
llm = ChatOllama(
    model="llama3.2:1b",
    temperature=0
)

parser = StrOutputParser()


# Stuff summarisation prompt
stuff_prompt = ChatPromptTemplate.from_template("""
Summarise the following document.

Include:
1. Main topic
2. Important points
3. Key information
4. Conclusion

Document:
{context}
""")

stuff_chain = stuff_prompt | llm | parser


def summarise_stuff(documents):
    """Summarise short documents using Stuff."""

    if not documents:
        return "No documents found."

    context = "\n\n".join(
        doc.page_content for doc in documents
    )

    return stuff_chain.invoke({
        "context": context
    })


# Map prompt
map_prompt = ChatPromptTemplate.from_template("""
Summarise this section of a document.
Include only the important points.

Section:
{text}
""")

map_chain = map_prompt | llm | parser


# Reduce prompt
reduce_prompt = ChatPromptTemplate.from_template("""
Combine the following section summaries into one
complete and meaningful summary.

Avoid repetition.
Include the main ideas and important details.

Section summaries:
{text}
""")

reduce_chain = reduce_prompt | llm | parser


def summarise_map_reduce(documents):
    """Summarise long documents using Map-Reduce."""

    if not documents:
        return "No documents found."

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1200,
        chunk_overlap=150
    )

    chunks = splitter.split_documents(documents)

    # MAP: Summarise each chunk
    summaries = []

    for chunk in chunks:
        result = map_chain.invoke({
            "text": chunk.page_content
        })
        summaries.append(result)

    # REDUCE: Combine all summaries
    combined_text = "\n\n".join(summaries)

    final_summary = reduce_chain.invoke({
        "text": combined_text
    })

    return final_summary