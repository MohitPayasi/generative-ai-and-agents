# 01 — LangChain Projects

Foundational LangChain engineering modules covering data ingestion, text splitting, embeddings, vector databases, LCEL chains, custom tools, middleware callbacks, and FastAPI/LangServe serving.

## Project Flow

```mermaid
flowchart LR
    A["1. Data Ingestion<br/>(PDF, Text, Web)"] --> B["2. Chunking<br/>(Recursive / Character)"]
    B --> C["3. Embeddings<br/>(OpenAI / HuggingFace)"]
    C --> D["4. Vector Store<br/>(FAISS / ChromaDB)"]
    D --> E["5. LCEL & Tools<br/>(Prompt | Model | Parser)"]
    E --> F["6. API Serving<br/>(FastAPI + LangServe)"]
```

## Subfolders

| Folder | Purpose | Key Files |
| :--- | :--- | :--- |
| `basics_ingestion_vectordb/` | Document loaders, text splitters, OpenAI & HF embeddings, FAISS & ChromaDB | `data_ingestion.ipynb`, `data_spitter.ipynb`, `faiss_vector_db.ipynb`, `croma_vector_db.ipynb` |
| `core_and_lcel/` | LCEL pipelines, structured output, tools, callbacks/middleware, memory chatbot | `simple_llm_lcel.ipynb`, `structured_output.ipynb`, `tools_creation.ipynb`, `middleware.ipynb`, `serve.py` |
| `rag_pipeline/` | End-to-end RAG Q&A pipeline with Groq LLM and FAISS | `rag_groq_faiss.ipynb` |
| `api_serving/` | REST API deployment with FastAPI and LangServe | `fast_api.py`, `chat_bot.py`, `chatbot.ipynb` |
