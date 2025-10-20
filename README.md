🤖 Personal AI Chat Assistant

🧩 Overview

This chatbot acts as an intelligent conversational assistant, capable of responding to general queries like ChatGPT, without relying on external APIs such as OpenAI.
It leverages LangChain for conversation management, Ollama as the LLM inference engine, and Streamlit for an interactive chat-style web interface.

🚀 Features

✅ Offline AI Chat – Powered by locally hosted models through Ollama (no API keys or internet required).
✅ LangChain Memory – Retains chat context and maintains a natural back-and-forth conversation.
✅ Streamlit Chat UI – Clean, user-friendly interface for conversation flow.
✅ Session Control – Clear chat history at any time with one click.
✅ Fast Response (Optimized) – Uses lightweight LLMs like Mistral for snappy interactions.
✅ Fully Open-Source – No proprietary dependencies.

graph TD
    A[User Input via Streamlit UI] --> B[LangChain ConversationChain]
    B --> C[Ollama (Local LLM Engine)]
    C --> D[Model Generates Response]
    D --> E[LangChain Memory Buffer]
    E --> F[Streamlit UI Updates]

faq-chatbot/
│
├── app.py                        # Main Streamlit app
├── requirements.txt              # Dependencies
├── utils/
│   └── data_loader.py            # (Optional) Data utilities if expanding with FAQs
├── data/
│   └── faqs.txt                  # (Optional) Custom knowledge base file
└── README.md                     # Project documentation

🛠️ Installation & Setup

1️ Clone the Repository

git clone https://github.com/rohitrajan3000/AI-chatbott.git
cd faq-chatbot


2️ Create and Activate Virtual Environment
 python -m venv venv
venv\Scripts\activate        # Windows
# or
source venv/bin/activate     # macOS/Linux

3️ Install Dependencies
pip install -r requirements.txt

4️ Install and Run Ollama

Download Ollama from https://ollama.ai
 and install it for your platform.
Then pull your preferred model:

ollama pull mistral


(Optional for larger model)

ollama pull llama3

5️ Run Ollama Server

Start Ollama in the background:

ollama serve

6️ Run the Chatbot

In a new terminal window:

streamlit run app.py

The chatbot will open in your browser at: http://localhost:8501

💬 How It Works

The user types a message in the Streamlit chat interface.

The message is passed to the LangChain ConversationChain.

LangChain sends the prompt to the Ollama LLM (running locally).

The model generates a natural language response.
git add .
git commit -m "Initial commit - FAQ Chatbot using Ollama + LangChain + Streamlit"

The ConversationBufferMemory stores the dialogue so the AI can remember previous context.

Streamlit refreshes the UI, displaying the full conversation like a chat window.

🧩 Example Interaction

User: Hi, what can you do?
AI: Hello! I’m your local AI assistant. I can answer questions, explain concepts, and help with topics like technology, science, and more.

User: What is LangChain?
AI: LangChain is a Python framework that simplifies building applications powered by large language models, such as chatbots, reasoning tools, or data pipelines.

⚡ Performance Optimization

Use smaller models like mistral or llama3:instruct for faster responses.

Start Ollama server before launching Streamlit to avoid reload lag.

Optionally add streaming callbacks to show typing output in real time.

Warm-up the model at startup with a dummy prompt (llm.invoke("Hello!")).

🧰 Future Enhancements

💾 Persistent chat storage (save conversations locally or in a database).

🎨 Chat bubbles UI using st.chat_message() API.

🔉 Voice input and TTS for spoken responses.

🧠 Knowledge-base retrieval (connect with custom company documents).

🌐 Multi-model support (switch between Mistral, Llama 3, Gemma, etc.).

🧑‍💻 Author

👨‍💻 D. Rohit Rajan
📍 Hyderabad, India



