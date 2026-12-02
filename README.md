# Running Local LLMs with Ollama and LangGraph

## 📌 Project Overview

This project demonstrates how to integrate a locally running Large Language Model (LLM) with LangGraph using Ollama.

It uses **Llama 2** as the language model, which runs locally through Ollama, and **LangGraph** to define and execute the workflow.

The project demonstrates how a user query is passed through a graph node, processed by the local LLM, and returned as a response.

## 🛠️ Technologies Used

- **Python** – Programming language
- **Ollama** – Runs LLMs locally
- **Llama 2** – Local language model
- **LangChain** – Connects Python applications with LLMs
- **LangGraph** – Builds and manages graph-based workflows

## ⚙️ Project Architecture

```text
User Query
    |
    v
Initial State
    |
    v
LangGraph
    |
    v
Generate Node
    |
    v
ChatOllama
    |
    v
Llama 2 (Local LLM)
    |
    v
Generated Response
    |
    v
Final Output
```

## 📂 Project Structure

```text
Running-Ollama-in-Local/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 🚀 Getting Started

### 1. Install Python

Install Python on your system if it is not already installed.

### 2. Install Ollama

Download and install Ollama from:

https://ollama.com/

### 3. Download the Llama 2 Model

Open PowerShell and execute:

```powershell
ollama pull llama2:latest
```

Verify the downloaded model:

```powershell
ollama list
```

### 4. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Running-Ollama-in-Local
```

### 5. Create a Virtual Environment

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

### 6. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 7. Run the Application

```powershell
python app.py
```

## 📦 Requirements

The project dependencies are listed in `requirements.txt`:

```text
langchain-ollama
langgraph
```

## 🧠 How It Works

1. **Model Initialization:** ChatOllama initializes the Llama 2 model through Ollama.
2. **State Definition:** A TypedDict defines the shared state containing user messages and the generated response.
3. **Node Creation:** The generate node receives the user query and invokes the LLM.
4. **Graph Construction:** StateGraph creates the workflow and connects the generate node to the END node.
5. **Execution:** The graph is compiled and executed using `app.invoke()`.
6. **Output:** The generated response is extracted from the final state and displayed.

## 💡 Key Concepts Learned

- Running Large Language Models locally using Ollama.
- Integrating Ollama with LangChain.
- Defining shared state using TypedDict.
- Creating nodes using LangGraph.
- Building workflows using StateGraph.
- Invoking a local LLM through a graph workflow.

## 📝 Note

- The Llama 2 model must be downloaded separately through Ollama.
- Ollama must be running before executing the Python application.
- Model performance depends on available RAM, GPU, and system configuration.
- This project runs locally and does not require a paid OpenAI or Gemini API key.

## 👩‍💻 Author

**Pavithra B.**

B.Tech – Artificial Intelligence and Data Science
