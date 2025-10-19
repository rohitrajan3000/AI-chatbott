import streamlit as st
from langchain_community.chat_models import ChatOllama
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
from langchain.callbacks.streaming_stdout import StreamingStdOutCallbackHandler

# --- Streamlit page setup ---
st.set_page_config(page_title="AI Chat Assistant", layout="centered")
st.title("🤖 Personal AI Chat Assistant")
st.caption("Powered by Llama 3 | Runs locally on your system")

# --- Initialize model ---
@st.cache_resource
def get_llm():
    # Use a smaller model (mistral) for faster responses
    return ChatOllama(model="mistral", temperature=0.7, callbacks=[StreamingStdOutCallbackHandler()])

llm = get_llm()

# --- Initialize memory ---
if "memory" not in st.session_state:
    st.session_state.memory = ConversationBufferMemory(return_messages=True)

# --- Initialize conversation chain ---
conversation = ConversationChain(
    llm=llm,
    memory=st.session_state.memory,
    verbose=False
)

# --- Chat UI ---
st.markdown("### 💬 Chat Window")

# Display previous conversation
for msg in st.session_state.memory.chat_memory.messages:
    if msg.type == "human":
        st.markdown(f"**🧑 You:** {msg.content}")
    else:
        st.markdown(f"**🤖 AI:** {msg.content}")

# User input
user_input = st.chat_input("Type your message here...")

if user_input:
    with st.spinner("Thinking..."):
        response = conversation.run(user_input)
    st.rerun()  # re-run to refresh chat with latest messages

# --- Sidebar controls ---
with st.sidebar:
    st.header("🧠 Session Controls")
    if st.button("Clear Chat History"):
        st.session_state.memory.clear()
        st.rerun()

st.markdown("---")
st.caption("Built by Rohit Rajan ⚡ | Offline AI Chat with Ollama")
