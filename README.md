# Chatbot With LangChain 🦜🔗

> 🌐 **Live Demo:** [Streamlit App](https://chatbot-with-langchain.streamlit.app/) | 

**Repository:** [GitHub](https://github.com/nensisenjaliya01/Chatbot-With-Langchain)

Welcome to the **Chatbot With LangChain** repository! **This entire project is built using LangChain.** It demonstrates how LangChain acts as the central orchestrator for building modern generative AI applications. From deploying web interfaces and APIs, to seamlessly integrating Retrieval-Augmented Generation (RAG) with vector databases, LangChain handles it all.

## 💡 What We Built in This Project

This project is a multi-faceted AI learning and implementation repository. Here is a breakdown of what was achieved:

1. **Interactive UI with Streamlit (`app.py`)**: Built a simple, user-friendly graphical interface where users can ask questions and get instant AI-generated responses.
2. **API Deployment with LangServe (`api/`)**: Exposed our LangChain logic as a robust RESTful API using FastAPI and LangServe. This allows other applications to easily consume our AI backend.
3. **Retrieval-Augmented Generation (RAG) (`rag/`)**: Implemented advanced RAG workflows inside Jupyter Notebooks. We experimented with integrating Vector Databases (like Chroma) and Embedding Models (like HuggingFace) to give the AI access to external, custom data.
4. **LLM Integration**: Integrated high-speed open-source models using **Groq** (`langchain-groq`), maximizing inference performance.

---

## ⚙️ How It Works

This project is split into three main components:

- **Frontend (Streamlit)**: When a user types a message in the Streamlit UI, it is formatted using a `ChatPromptTemplate` and sent to the LLM (via Groq) using LangChain. The response is parsed by a `StrOutputParser` and printed on the screen.
- **Backend (FastAPI & LangServe)**: The `api/app.py` script serves our LangChain chains. It creates fully functional API routes (`/invoke`, `/batch`, `/stream`) automatically, and we have a `client.py` to test hitting these endpoints.
- **Data Layer (RAG)**: The `data.ipynb` notebook handles taking text documents, converting them to numerical vectors using Embeddings, storing them in ChromaDB, and retrieving the most relevant context when a user asks a question.

---

## 🚀 Getting Started

Follow these instructions to run the project locally on your machine.

### 1. Prerequisites

Make sure you have Python installed. You will also need an API key for the LLM providers (e.g., Groq, OpenAI).

### 2. Setup the Environment

1. Clone this repository (or download it to your local machine).
2. Create and activate a Python virtual environment:
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *(If you are running the Jupyter Notebooks for RAG, you may also need `pip install jupyter chromadb langchain-huggingface`)*

### 3. Environment Variables

Create a file named `.env` in the root directory and add your API keys:
```env
GROQ_API_KEY="your_groq_api_key_here"
```

### 4. Running the Applications

**To run the Streamlit Web Interface:**
```bash
streamlit run app.py
```
This will open the chatbot UI in your default web browser (usually `http://localhost:8501`).

**To run the FastAPI/LangServe API Backend:**
```bash
python api/app.py
```
This will start the local server on `http://localhost:8000`. You can visit `http://localhost:8000/docs` to see the interactive Swagger API documentation.

---

## 🛠️ Tech Stack
* **Framework:** [LangChain](https://python.langchain.com/)
* **Frontend:** [Streamlit](https://streamlit.io/)
* **Backend API:** [FastAPI](https://fastapi.tiangolo.com/) & LangServe
* **Vector Database:** [ChromaDB](https://www.trychroma.com/)
* **LLM Provider:** [Groq](https://groq.com/) / Google GenAI

---

*Built with ❤️ using LangChain.*
