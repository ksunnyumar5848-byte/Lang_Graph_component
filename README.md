

# 🚀 LangGraph Project

## 📖 What is LangGraph?

**LangGraph** is a framework from the LangChain team for building AI applications as a **graph**. Work is split into steps, and the graph decides which step runs next. It supports loops, decisions, memory and human approval.

## 🧩 Core Components

### 🗂️ State
The shared memory of the graph. Every step reads from it and writes updates to it.

### ⚙️ Node
A single unit of work, such as calling an LLM, searching the web or processing data.

### ➡️ Edge
A fixed path that connects one node to the next.

### 🔀 Conditional Edge
A decision point that picks the next node based on the current state.

### 🏁 START and END
The entry and exit points of the graph.

### 🏗️ StateGraph
The blueprint where nodes and edges are put together.

### 📦 Compile
The step that turns the blueprint into a runnable application.

### ➕ Reducer
A rule for merging a new update with existing state, for example adding a message to the chat history.

### 🛠️ Tools
External abilities the AI can use, such as search, a calculator or an API.

### 🧰 ToolNode
A ready-made node that runs the tools requested by the AI.

### 💾 Checkpointer
Saves progress so a conversation can continue from where it stopped.

### 🙋 Human-in-the-Loop
Pauses the graph so a person can review, approve or correct a step.

### 📡 Streaming
Shows output live while the graph is still running.

## 🔄 How It Works

```mermaid
flowchart LR
    S([🏁 START]) --> C[🤖 Chatbot]
    C -- needs a tool --> T[🛠️ Tools]
    T --> C
    C -- answer ready --> E([✅ END])
    C <-.-> M[(💾 Memory)]
```

## 📁 Project Structure

| Item | Purpose |
|---|---|
| ⚙️ `config/` | Settings and configuration |
| 📓 `notebooks/` | Experiments and practice |
| 🧠 `src/nodes/` | Work done at each step |
| 🗂️ `src/states/` | State definitions |
| 🛠️ `src/tools/` | Tools for the agent |
| 🔧 `src/utils/` | Helper functions |
| 🔐 `.env` | Secret API keys (never share) |
| 🚫 `.gitignore` | Files Git should ignore |
| 📋 `requirements.txt` | Required libraries |
| 🏗️ `template.py` | Creates the project structure |

## 🎯 Use Cases

- 💬 Chatbots with memory
- 🔎 Research assistants
- 📚 Question answering over documents (RAG)
- 👥 Multiple agents working together

## 🔗 Resources

- 📘 [LangGraph Documentation](https://docs.langchain.com/oss/python/langgraph/overview)
- 🐙 [LangGraph GitHub](https://github.com/langchain-ai/langgraph)