import streamlit as st
from studybuddy.chat import chat
from studybuddy.chains import explain_chain, make_flashcards
from studybuddy.loaders import load_all

st.set_page_config(page_title="StudyBuddy AI", page_icon="📚", layout="centered")
st.title("📚 StudyBuddy AI")

tab_chat, tab_explain, tab_cards, tab_docs = st.tabs(
    ["💬 Chat", "📖 Explain Topic", "🗂️ Flashcards", "📄 Load Docs"]
)

# --- Tab 1: Chat ---
with tab_chat:
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "display_messages" not in st.session_state:
        st.session_state.display_messages = []

    for msg in st.session_state.display_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_input = st.chat_input("Ask StudyBuddy anything...")
    if user_input:
        st.session_state.display_messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply, updated_history = chat(st.session_state.chat_history, user_input)
                st.markdown(reply)

        st.session_state.chat_history = updated_history
        st.session_state.display_messages.append({"role": "assistant", "content": reply})

# --- Tab 2: Explain Topic ---
with tab_explain:
    topic = st.text_input("Topic to explain", placeholder="e.g., Neural Networks")
    level = st.selectbox("Student level", ["School", "College", "Professional"])

    if st.button("Explain", type="primary") and topic.strip():
        with st.spinner("Generating explanation..."):
            explanation = explain_chain.invoke({"topic": topic, "level": level})
            st.markdown(explanation)

# --- Tab 3: Flashcards ---
with tab_cards:
    card_input = st.text_area(
        "Paste notes or enter a topic for flashcards",
        height=150,
        placeholder="e.g., Photosynthesis or paste lecture notes...",
    )
    if st.button("Generate Flashcards", type="primary") and card_input.strip():
        with st.spinner("Creating flashcards..."):
            cards = make_flashcards(card_input)
            st.markdown(cards)

# --- Tab 4: Load Documents ---
with tab_docs:
    folder = st.text_input("Data folder path", value="data")
    if st.button("Load Files"):
        with st.spinner("Loading documents..."):
            docs = load_all(folder)
            st.success(f"Loaded {len(docs)} document page(s) from '{folder}'.")
            if docs:
                with st.expander("Preview first page"):
                    st.write(docs[0].page_content[:500])
