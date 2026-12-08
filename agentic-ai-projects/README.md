# Agentic AI Projects — End-to-End Architecture & Learning Roadmap

A structured, progressive repository covering **Agentic AI Engineering** from foundational LangChain pipelines and LangGraph state machines to advanced RAG architectures, production guardrails, LLM gateways, MCP integrations, Claude Code workflows, and long-horizon Deep Agents.

---

## Repository Structure

```text
agentic-ai-projects/
│
├── 01-langchain-projects/      # Ingestion, embeddings, vector DBs, LCEL, tools & FastAPI serving
├── 02-langgraph-projects/      # StateGraph workflows, prompt chaining, HITL & multi-agent supervisor
├── 03-agentic-rag/             # Agent-driven retrieval, query rewriting & tool selection
├── 04-corrective-rag/          # CRAG: relevance grading + web-search fallback + knowledge refinement
├── 05-adaptive-rag/            # Adaptive RAG: query complexity routing + self-correction loops
├── 06-guardrails/              # Input/output safety, PII filtering, deterministic & LLM guardrails
├── 07-llm-gateways/            # LiteLLM multi-provider routing, fallbacks, token & cost tracking
├── 08-mcp-projects/            # Model Context Protocol (MCP) servers, tools, resources & clients
├── 09-claude-code/             # Claude Code project memory (CLAUDE.md), hooks & coding agent loops
├── 10-deep-agents/             # Long-horizon planning, virtual workspace state & sub-agent delegation
│
├── README.md
└── requirements.txt
```

---

## End-to-End Project Flow

Each module builds directly on the previous layers—moving from single-turn LLM chains to production-hardened, protocol-connected autonomous agents:

```mermaid
flowchart TD
    A["01. LangChain Projects<br/>(Ingestion, Embeddings, LCEL, Tools)"] --> B["02. LangGraph Projects<br/>(StateGraph, Memory, HITL, Multi-Agent)"]
    B --> C["03. Agentic RAG<br/>(Agent Decides When & What to Retrieve)"]
    C --> D["04. Corrective RAG (CRAG)<br/>(Document Grader + Web Search Fallback)"]
    D --> E["05. Adaptive RAG<br/>(Query Complexity Router + Hallucination Check)"]

    E --> F["06. Guardrails<br/>(Input/Output Safety, PII & Policy Checks)"]
    E --> G["07. LLM Gateways<br/>(LiteLLM Routing, Fallbacks, Cost Tracking)"]

    F --> H["08. MCP Projects<br/>(Standardized Tools, Resources & Prompts)"]
    G --> H

    H --> I["09. Claude Code<br/>(CLAUDE.md, Subagents, Hooks & Repo Automation)"]
    I --> J["10. Deep Agents<br/>(Task Decomposition, Scratchpad FS & Long-Horizon Loops)"]
```

### How Data & Control Flow in Production

1. **Gateway & Safety Perimeter (`07-llm-gateways` + `06-guardrails`)**: Every user request enters through input guardrails (PII, prompt-injection, policy checks) and routes through a unified LLM gateway with provider fallbacks and cost telemetry.
2. **Orchestration Core (`01-langchain-projects` + `02-langgraph-projects`)**: `StateGraph` manages typed state, tool execution, human-in-the-loop (HITL) interrupts, and supervisor-worker delegation.
3. **Intelligent Retrieval (`03-agentic-rag` → `04-corrective-rag` → `05-adaptive-rag`)**: Agents dynamically pick between direct answers, vector-store retrieval, query rewriting, and web-search fallbacks while verifying groundedness.
4. **External Tooling & Autonomy (`08-mcp-projects` → `09-claude-code` → `10-deep-agents`)**: MCP standardizes external integrations; coding agents apply repo-level instructions and hooks; Deep Agents coordinate multi-step planning, workspace files, and subagents.

---

## Modules Overview

| Track | Focus Area | Key Contents | Status |
| :--- | :--- | :--- | :--- |
| [01-langchain-projects](./01-langchain-projects/README.md) | Foundations & LCEL | Data loaders, splitters, FAISS/Chroma, tools, middleware, FastAPI serving | Mapped from existing notebooks & scripts |
| [02-langgraph-projects](./02-langgraph-projects/README.md) | Stateful & Multi-Agent Graphs | State schemas, prompt chaining, HITL interrupts, supervisor multi-agent | Mapped from existing notebooks & `main.py` |
| [03-agentic-rag](./03-agentic-rag/README.md) | Agent-Controlled Retrieval | `agentic_rag.ipynb` + `agentic_rag_pipeline.py` | Existing notebook + runnable reference |
| [04-corrective-rag](./04-corrective-rag/README.md) | Self-Correcting Retrieval | `crag_graph.py` (relevance grader + web search fallback) | Starter template |
| [05-adaptive-rag](./05-adaptive-rag/README.md) | Complexity-Aware Routing | `adaptive_rag_graph.py` (router + vector/web + hallucination check) | Starter template |
| [06-guardrails](./06-guardrails/README.md) | Safety & Policy Layer | `guardrails.ipynb` + `guardrails_pipeline.py` | Existing notebook + runnable reference |
| [07-llm-gateways](./07-llm-gateways/README.md) | Multi-Provider Gateway | `gate_way.ipynb` + `gateway_router.py` (LiteLLM fallback & cost logs) | Existing notebook + runnable reference |
| [08-mcp-projects](./08-mcp-projects/README.md) | Model Context Protocol | `mcp_server.py` + `mcp_client_agent.py` (stdio tools & resources) | Starter template |
| [09-claude-code](./09-claude-code/README.md) | Coding Agent Workflows | `CLAUDE.md` + `agent_coding_workflow.py` | Starter template |
| [10-deep-agents](./10-deep-agents/README.md) | Long-Horizon Agents | `deep_agent.py` (planner, todo list, scratchpad & subagents) | Starter template |

---

## Quick Start

### 1. Create & Activate Virtual Environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Configure Environment Variables
Create a `.env` file in the root (never commit `.env` to Git):
```env
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
GROQ_API_KEY=your_groq_key
GOOGLE_API_KEY=your_gemini_key
TAVILY_API_KEY=your_tavily_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_key
```

### 3. Run Starter Modules
```powershell
# Example: check Python syntax across all starter scripts
python -m py_compile 03-agentic-rag/agentic_rag_pipeline.py 04-corrective-rag/crag_graph.py
```

---

## Recommended Build Sequence

1. Start with **`01-langchain-projects`** to master ingestion, embeddings, vector stores, and LCEL.
2. Move to **`02-langgraph-projects`** for stateful graphs, conditional edges, and HITL checkpoints.
3. Progress through **`03-agentic-rag` -> `04-corrective-rag` -> `05-adaptive-rag`** to upgrade static RAG into self-evaluating retrieval.
4. Add production reliability with **`06-guardrails`** and **`07-llm-gateways`**.
5. Scale capability and autonomy with **`08-mcp-projects`**, **`09-claude-code`**, and **`10-deep-agents`**.
