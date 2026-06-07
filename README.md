# 🍳 AI Recipe Agent

> An intelligent cooking assistant powered by LangChain, Ollama, and Streamlit.
> Built as a portfolio project demonstrating AI Agent architecture with tool-calling.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1.x-1C3C3C?style=for-the-badge&logo=chainlink&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.40+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Qwen3:8b-000000?style=for-the-badge)

---

## 📸 Preview

```
![AI Recipe Agent Screenshot](https://raw.githubusercontent.com/Vender906/recipe-agent/main/Assets/preview.png)
```

---

## 🤖 What is an AI Agent?

Unlike a simple chatbot that just sends messages to an LLM, this is a **real AI Agent**:

```
User message
     ↓
  Agent (LLM) — decides what to do
     ↓
  Picks a Tool automatically
     ↓
  Tool executes & returns result
     ↓
  Agent forms final answer
     ↓
  Streamed response to user
```

The agent **autonomously decides** which tool to call based on the user's intent — no hardcoded `if/else` logic.

---

## ✨ Features

- 🧠 **Real AI Agent** — uses LangChain tool-calling, not just a chatbot
- 🔧 **5 Custom Tools** — agent picks the right one automatically
- 🌊 **Streaming responses** — text appears word by word like ChatGPT
- 💾 **Conversation memory** — remembers context across messages
- 📌 **Save recipes** — bookmark your favourite responses
- ⚡ **Quick prompts** — one-click common requests
- 🎨 **Glassmorphism UI** — dark theme with sidebar

---

## 🔧 Tools Available

| Tool | Trigger | Description |
|------|---------|-------------|
| `search_recipe` | "I have eggs and cheese..." | Suggests recipes from ingredients |
| `check_calories` | "How many calories in pasta?" | Returns nutrition info |
| `find_substitute` | "I don't have butter..." | Finds ingredient replacements |
| `generate_shopping_list` | "What do I need for lasagna?" | Creates a shopping list |
| `cooking_tip` | "How do I caramelize onions?" | Professional cooking advice |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- [Ollama](https://ollama.com) installed and running

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/recipe-agent.git
cd recipe-agent
```

### 2. Create virtual environment
```bash
python -m venv venv

# Windows
.\venv\Scripts\Activate.ps1

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Pull the AI model
```bash
ollama pull qwen3:8b
```

### 5. Run the app
```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501` 🎉

---

## 📁 Project Structure

```
recipe-agent/
├── app.py                  # Streamlit UI + streaming
├── agent.py                # LangChain Agent logic
├── tools/
│   ├── __init__.py
│   └── recipe_tools.py     # 5 custom agent tools
├── utils/
│   ├── __init__.py
│   └── prompts.py          # System prompt
├── requirements.txt
└── README.md
```

---

## 🧠 Tech Stack

| Technology | Role |
|-----------|------|
| **Python 3.10+** | Core language |
| **LangChain 1.x** | Agent framework & tool-calling |
| **Ollama** | Local LLM inference (no API key needed) |
| **Qwen3:8b** | Language model |
| **Streamlit** | Web UI framework |

---

## 💼 Key Concepts Demonstrated

- ✅ **AI Agent architecture** with autonomous tool selection
- ✅ **LangChain tool-calling** with custom `@tool` decorators
- ✅ **LLM streaming** for real-time response rendering
- ✅ **Conversation memory** via message history
- ✅ **Error handling** for robust production-like behaviour
- ✅ **Clean project structure** with separated concerns

---

## 🔮 Potential Improvements

- [ ] Connect to real recipe API (Spoonacular)
- [ ] Add user authentication
- [ ] Export recipes to PDF
- [ ] Deploy to Hugging Face Spaces / Railway

---

## 👨‍💻 Author

Built by **[Your Name]** as a portfolio project.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin)](https://linkedin.com/in/YOUR_PROFILE)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github)](https://github.com/YOUR_USERNAME)
