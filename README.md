# GenAI Practice: LLMs, RAG, LangChain, LangGraph & AI Agents

A hands-on learning repository where I practice the core concepts of building applications with Large Language Models. It contains small, focused experiments that progress from basic prompts to agent workflows.

## 📚 Topics

- **LLMs:** Prompting, model parameters, structured output and streaming.
- **RAG (Retrieval-Augmented Generation):** Document loading, chunking, embeddings, vector stores and retrieval, so answers are grounded in your own data.
- **LangChain:** Prompt templates, chains, tools, memory and retrievers.
- **LangGraph:** Stateful workflows with nodes, edges, conditional routing and human-in-the-loop steps.
- **AI Agents:** Tool calling, reasoning loops and multi-agent collaboration.

## 🗺️ Learning Path

- [ ] LLM basics and prompt engineering
- [ ] LangChain fundamentals
- [ ] Build a RAG pipeline
- [ ] LangGraph workflows
- [ ] Build AI agents
- [ ] Mini projects combining all of the above

## 🚀 Getting Started

Requires Python 3.10 or later.

```bash
git clone https://github.com/Imran-Khattak/AI-Engineering.git
cd AI-Engineering
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file with the API key for your model provider:

```
OPENAI_API_KEY=your_key_here
```

Keep `.env` in your `.gitignore` so your key is never committed.

## 🎯 Goal

To understand how these pieces work by building them, and to grow these experiments into complete AI applications.

## 🤝 Contributing

This is a personal learning project, but suggestions and feedback are welcome.
