# 04 — Corrective RAG (CRAG)

Corrective RAG evaluates retrieved documents **before** generation. If retrieved context fails relevance grading, CRAG rewrites the query and falls back to external web search, then distills relevant knowledge strips into the final prompt.

## Project Flow

```mermaid
flowchart TD
    Q["User Query"] --> RET["Retrieve from Vector Store"]
    RET --> GRADE["Grade Each Document (Relevant / Irrelevant)"]
    GRADE -->|All Relevant| GEN["Generate Final Answer"]
    GRADE -->|Irrelevant / Ambiguous| TRANS["Transform / Rewrite Query"]
    TRANS --> WEB["Web Search Fallback (Tavily / DuckDuckGo)"]
    WEB --> GEN
    GEN --> OUT["Grounded Response"]
```

## Files

- `crag_graph.py` — LangGraph Corrective RAG implementation with retrieval, document relevance grading, query rewriting, web-search fallback, and grounded generation.
