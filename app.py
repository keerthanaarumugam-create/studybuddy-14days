import streamlit as st

from langchain_core.messages import HumanMessage, AIMessage

from studybuddy.chat import chat
from studybuddy.chains import explain_chain,make_flashcards


# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="🤖",
    layout="wide"
)


# -------------------------------
# APPLICATION TITLE
# -------------------------------

st.title("🤖 StudyBuddy AI")
st.subheader("Your Personal AI Learning Assistant")

st.write(
    "Learn new topics, ask questions and "
    "practice using AI-generated flashcards."
)


# -------------------------------
# SESSION STATE
# -------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = []


# -------------------------------
# SIDEBAR
# -------------------------------

st.sidebar.title("📚 StudyBuddy Menu")

st.sidebar.write("Choose your learning activity.")

topic = st.sidebar.text_input(
    "Enter a topic",
    placeholder="Example: Python"
)


# -------------------------------
# EXPLAIN FEATURE
# -------------------------------

if st.sidebar.button("📖 Explain", use_container_width=True):

    if topic.strip():

        with st.spinner("Generating explanation..."):

            try:

                result = explain_chain.invoke({
                    "topic": topic,
                    "level": "beginner"
                })

                st.session_state.explanation = result

            except Exception as e:

                st.error(f"Explanation error: {e}")

    else:

        st.sidebar.warning("Please enter a topic.")


# -------------------------------
# FLASHCARDS FEATURE
# -------------------------------

if st.sidebar.button("🃏 Flashcards", use_container_width=True):

    if topic.strip():

        with st.spinner("Generating flashcards..."):

            try:

                result = make_flashcards(topic)

                st.session_state.flashcards = result.flashcards

            except Exception as e:

                st.error(f"Flashcard error: {e}")

    else:

        st.sidebar.warning("Please enter a topic.")


# -------------------------------
# DISPLAY EXPLANATION
# -------------------------------

if st.session_state.explanation is not None:

    st.header("📖 Topic Explanation")

    st.write(st.session_state.explanation)


# -------------------------------
# DISPLAY FLASHCARDS
# -------------------------------

if st.session_state.flashcards:

    st.header("🃏 Generated Flashcards")

    for i, card in enumerate(
        st.session_state.flashcards, start=1
    ):

        with st.expander(f"Flashcard {i}"):

            st.write("Question:")
            st.write(card.question)

            st.write("Answer:")
            st.write(card.answer)


# -------------------------------
# CHAT FEATURE
# -------------------------------

st.divider()

st.header("💬 Chat with StudyBuddy")

st.write("Ask me anything. I am here to help you learn!")


# Display previous messages

for message in st.session_state.history:

    if isinstance(message, HumanMessage):

        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant"):
            st.write(message.content)


# Chat input

user_text = st.chat_input(
    "Ask your question here..."
)


# Generate response

if user_text:

    with st.chat_message("user"):
        st.write(user_text)

    with st.chat_message("assistant"):

        with st.spinner("StudyBuddy is thinking..."):

            try:

                reply, updated_history = chat(
                    st.session_state.history,
                    user_text
                )

                st.session_state.history = updated_history

                st.write(reply)

            except Exception as e:

                st.error(f"Chat error: {e}")


# -------------------------------
# CLEAR CHAT
# -------------------------------

if st.sidebar.button("🗑️ Clear Chat"):

    st.session_state.history = []

    st.rerun()