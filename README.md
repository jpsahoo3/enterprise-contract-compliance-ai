# Enterprise Contract Compliance & Risk Analysis Assistant

Production-grade Generative AI system for legal contract analysis using RAG, LangChain, LangGraph, FAISS, Ollama, and FastAPI.

## Features

* Clause Retrieval using RAG
* Risk Clause Detection
* Missing Compliance Section Detection
* Executive Risk Reports
* Grounded Q&A
* Guardrails against hallucination
* Retrieval + Answer Evaluation

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python run.py
```

## API Docs

[http://127.0.0.1:8500/docs](http://127.0.0.1:8500/docs)

## Run Tests

```bash
pytest
```

## Stack

Python 3.11, FastAPI, LangChain, LangGraph, FAISS, Ollama, Llama3, Mistral, BGE Embeddings
