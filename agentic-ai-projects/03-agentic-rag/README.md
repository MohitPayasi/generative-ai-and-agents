# 03 — Agentic RAG

Agentic Retrieval-Augmented Generation where an LLM agent autonomously decides **whether** to retrieve documents, **how** to formulate or rewrite queries, and **whether** retrieved chunks are relevant before answering.

## Project Flow

```mermaid
flowchart TD
    Q["User Query"] --> A["Agent Node (LLM + Retriever Tool)"]
    A -->|Needs Retrieval| R["Retriever Tool Node"]
    A -->|No Retrieval Needed| END1["Direct Answer"]
    R --> G{"Grade Relevance"}
    G -->|Relevant| GEN["Generate Grounded Answer"]
    G -->|Not Relevant| RW["Rewrite Query"]
    RW --> A
    GEN --> END2["Final Response"]
```

## Files

- `agentic_rag.ipynb` — Existing interactive LangGraph Agentic RAG notebook.
- `agentic_rag_pipeline.py` — Clean, modular Python reference implementing the Agentic RAG loop (`agent` -> `retrieve` -> `grade_documents` -> `rewrite` / `generate`).
