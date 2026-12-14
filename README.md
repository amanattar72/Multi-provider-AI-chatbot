# 🤖 Chatbot with Memory – Multi-LLM AI Assistant

A conversational AI chatbot built using **Python and Streamlit**, supporting multiple Large Language Model (LLM) providers: Ollama, OpenAI, and Google Gemini.

The application maintains conversation history and sends previous messages to the selected AI model, allowing it to understand conversational context and provide more relevant responses.

## 🚀 Features

- **Multiple LLM Providers:** Supports Ollama, OpenAI, and Google Gemini.
- **Local AI Integration:** Run models locally using Ollama without requiring a paid API.
- **Conversation Memory:** Maintains chat history throughout the active Streamlit session.
- **Provider Switching:** Select the AI provider through environment configuration.
- **Custom System Prompt:** Customize the chatbot's behavior and response style.
- **Error Handling:** Handles API failures and connection issues.
- **Simple User Interface:** Interactive chatbot interface built with Streamlit.
- **Modular Architecture:** Separate configuration, LLM integration, and application logic.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Chatbot user interface |
| Ollama | Local LLM integration |
| OpenAI API | GPT model integration |
| Google Gemini API | Gemini model integration |
| Requests | HTTP communication |
| Python-dotenv | Environment configuration |

## 📁 Project Structure

```text
chatbot-with-memory/
│
├── app.py                 # Streamlit application
├── config.py              # Environment configuration
├── llm_client.py          # LLM provider integrations
│
├── requirements.txt       # Python dependencies
├── .gitignore             # Git ignored files
│
└── README.md              # Project documentation
```

## 🧠 How Conversation Memory Works

The application maintains conversation history using Streamlit session state.

When a user sends a message:

1. The application retrieves previous conversation messages.
2. It combines the system prompt, conversation history, and new user message.
3. The selected LLM provider receives the complete message history.
4. The model generates a response.
5. The user message and AI response are stored in session state.

This allows the chatbot to maintain conversational context during the active session.

**Note:** This is session-based conversational memory, not permanent database storage. Conversation history is lost when the session is reset or cleared.

## 🔄 Supported LLM Providers

| Provider | Model | Execution |
|---|---|---|
| Ollama | Mistral | Local |
| OpenAI | GPT-4o | Cloud API |
| Google Gemini | Gemini 2.0 Flash | Cloud API |
