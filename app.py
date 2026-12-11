
import streamlit as st
from rag import get_answer

st.set_page_config(
    page_title="MRV Mall Assistant",
    page_icon="🏬",
    layout="centered"
)


st.markdown("""
<style>
.stApp {
    background: #0f172a;
    color: white;
}

[data-testid="stChatMessage"] {
    border-radius: 15px;
    padding: 12px;
}

h1 {
    text-align: center;
    color: #60a5fa;
}

.subtitle {
    text-align: center;
    color: #94a3b8;
    margin-bottom: 30px;
}

.stChatInput textarea {
    color: white;
}

</style>
""", unsafe_allow_html=True)


st.markdown("# 🏬 MRV mall Assistant")

st.markdown(
    '<p class="subtitle">Your smart shopping mall assistant</p>',
    unsafe_allow_html=True
)


if "messages" not in st.session_state:
    st.session_state.messages = []


with st.sidebar:

    st.title("⚙️ Settings")

    st.write("Mall AI Assistant")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.caption("Powered by RAG + AI")


for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


user_input = st.chat_input("Ask anything about the mall...")

if user_input:

    previous_history = st.session_state.messages.copy()

    
    with st.chat_message("user"):
        st.markdown(user_input)

    
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                answer = get_answer(
                    user_input,
                    previous_history
                )

                st.markdown(answer)

            except Exception as e:

                answer = "Sorry, something went wrong. Please try again."

                st.error(answer)
                st.caption(str(e))

    
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
