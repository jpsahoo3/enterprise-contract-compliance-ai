                    ┌─────────────────────────────┐
                    │        User / API Client    │
                    │  (Legal / Procurement Team) │
                    └─────────────┬───────────────┘
                                  │
                                  ▼
                    ┌─────────────────────────────┐
                    │      FastAPI Layer          │
                    │ /upload /ask /report        │
                    │ /compliance-check /health   │
                    └─────────────┬───────────────┘
                                  │
                                  ▼
                    ┌─────────────────────────────┐
                    │     LangGraph Workflow      │
                    │ Stateful Workflow Engine    │
                    └─────────────┬───────────────┘
                                  │
      ┌───────────────────────────┼───────────────────────────┐
      │                           │                           │
      ▼                           ▼                           ▼

┌───────────────┐       ┌────────────────┐       ┌──────────────────┐
│ Document      │       │ Retrieval      │       │ Compliance       │
│ Ingestion     │       │ Engine         │       │ Intelligence     │
│               │       │                │       │                  │
│ PDF/DOCX/TXT  │       │ FAISS Search   │       │ Risk Detection   │
│ Parsing       │       │ Re-ranking     │       │ Missing Clauses  │
│ Metadata      │       │ Top-K Context  │       │ Executive Report │
└──────┬────────┘       └──────┬─────────┘       └────────┬─────────┘
       │                       │                          │
       ▼                       ▼                          ▼

┌───────────────┐       ┌────────────────┐       ┌──────────────────┐
│ Chunking      │       │ Prompt Layer   │       │ Evaluation Layer │
│ Engine        │       │                │       │                  │
│               │       │ System Prompt  │       │ Faithfulness     │
│ Recursive     │       │ Grounded QA    │       │ Precision        │
│ Semantic      │       │ Risk Prompt    │       │ Hallucination    │
│ Parent-Child  │       │ Report Prompt  │       │ Grounding Score  │
└──────┬────────┘       └──────┬─────────┘       └────────┬─────────┘
       │                       │                          │
       ▼                       ▼                          ▼

┌───────────────┐       ┌────────────────┐       ┌──────────────────┐
│ Embeddings    │       │ LLM Layer      │       │ Guardrails       │
│ BGE Model     │       │                │       │                  │
│               │       │ Llama3 Primary │       │ Injection Filter │
│ Vectorization │       │ Mistral Backup │       │ Response Ground  │
└──────┬────────┘       └──────┬─────────┘       │ No-Answer Fallback│
       │                       │                 └────────┬─────────┘
       ▼                       ▼                          ▼

                ┌─────────────────────────────────┐
                │      Final Safe Response        │
                │  Grounded + Cited + Validated   │
                └─────────────────────────────────┘