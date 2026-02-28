
# 🤖 AI Research Assistant

### Powered by Groq + LangChain + Tavily + Streamlit

An intelligent research assistant that uses **Groq’s Llama 3.3 70B model** with live web search to provide accurate, research-backed answers.

Built with modern AI tools and designed for both **CLI usage** and a clean **Streamlit web interface**.

---

## 🚀 Features

✅ Uses **Llama 3.3 70B (Groq)** for powerful responses
✅ Real-time web search using **Tavily API**
✅ Agent-based architecture using **LangChain 1.x**
✅ Interactive CLI mode
✅ Clean and modern Streamlit UI
✅ Session-based chat history
✅ Beginner-friendly structure

---

## 🧠 How It Works

1. User asks a question
2. The AI Agent decides if web search is needed
3. Tavily fetches relevant search results
4. Groq LLM generates a structured, clear response
5. Answer is displayed in CLI or Web UI

---

## 📂 Project Structure

```
.
├── app.py              # Streamlit web interface
├── main.py             # CLI version of the assistant
├── .env                # Environment variables (API keys)
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

---

## 🛠️ Tech Stack

* **Groq API** – Llama 3.3 70B Model
* **LangChain 1.x** – Agent Framework
* **Tavily API** – Web Search Tool
* **Streamlit** – Web UI
* **Python 3.10+**

---

## 🔑 Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

---

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate:

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Add API Keys

Create a `.env` file in the root folder:

```
GROQ_API_KEY=your_groq_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

You can get:

* Groq API key from Groq Console
* Tavily API key from Tavily website

---

## ▶️ Running the Project

### 🖥️ Run CLI Version

```bash
python main.py
```

Interactive mode:

```bash
python main.py --interactive
```

---

### 🌐 Run Web App (Streamlit)

```bash
streamlit run app.py
```

Then open the local URL shown in terminal (usually `http://localhost:8501`)

---

## 📌 Example Usage

**User:**

> What is Artificial Intelligence?

**Assistant:**
Provides a structured explanation and performs web search if necessary.

---

## 🎯 Use Cases

* Research assistant
* Student learning tool
* Quick topic summarizer
* Tech concept explainer
* Content research helper

---

## 🔒 Environment Variables

| Variable       | Description                |
| -------------- | -------------------------- |
| GROQ_API_KEY   | Required for LLM responses |
| TAVILY_API_KEY | Required for web search    |

---

## 📈 Future Improvements

* Conversation memory across sessions
* Source citation formatting
* Deploy to Streamlit Cloud / Render
* Add PDF export feature
* Multi-language support

