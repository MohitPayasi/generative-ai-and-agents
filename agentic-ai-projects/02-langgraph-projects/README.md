# 02 — LangGraph Projects

Stateful, cyclic agent workflows built with LangGraph `StateGraph`, covering typed state schemas, prompt chaining, multi-tool routing, Human-in-the-Loop (HITL) interrupts, and Supervisor Multi-Agent orchestration.

## Project Flow

```mermaid
flowchart TD
    U["User Input"] --> S["Typed State (TypedDict / Pydantic / Dataclass)"]
    S --> N1["Supervisor / Router Node"]
    N1 -->|Tool Needed| T["Tool Node"]
    T --> N1
    N1 -->|Approval Needed| H["Human-in-the-Loop Interrupt"]
    H -->|Approved / Edited| N2["Worker / Synthesizer Node"]
    N1 -->|Direct Reply| N2
    N2 --> C["Checkpointer (MemorySaver)"]
    C --> O["Final Output"]
```

## Subfolders

| Folder | Purpose | Key Files |
| :--- | :--- | :--- |
| `workflows_and_hitl/` | `StateGraph` basics, Pydantic/Dataclass state, prompt chaining, multi-tool & HITL | `simple_langgraph.ipynb`, `prompt_chaining.ipynb`, `chat_with_multipletool.ipynb`, `human_in_loop.ipynb` |
| `multi_agent_supervisor/` | Multi-agent supervisor-worker architectures, LangSmith debugging & standalone script | `main.py`, `multiaiagent.ipynb`, `super_multi_ai_agent.ipynb`, `debug_monitoring.ipynb` |
