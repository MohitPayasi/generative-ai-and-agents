"""Modular Agentic RAG workflow built with LangGraph."""

from __future__ import annotations

import os
from typing import Annotated, Literal, TypedDict

from dotenv import load_dotenv
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

load_dotenv()


class AgenticRAGState(TypedDict):
    """Graph state holding conversation messages and rewrite attempts."""

    messages: Annotated[list[BaseMessage], add_messages]
    rewrite_count: int


@tool
def search_knowledge_base(query: str) -> str:
    """Search the internal vector store for domain knowledge."""
    # Replace with a real FAISS/Chroma retriever call in production.
    return (
        f"[Knowledge Base Match for '{query}']: "
        "LangGraph uses StateGraph, nodes, edges, and checkpointers for cyclic agent workflows."
    )


def agent_node(state: AgenticRAGState) -> dict:
    """Decide whether to call the retriever tool or respond directly."""
    llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"), temperature=0)
    llm_with_tools = llm.bind_tools([search_knowledge_base])
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}


def grade_documents(state: AgenticRAGState) -> Literal["generate", "rewrite"]:
    """Route to generation if retrieved context is sufficient, else rewrite query."""
    last_message = state["messages"][-1]
    content = str(getattr(last_message, "content", "")).lower()
    if "stategraph" in content or state.get("rewrite_count", 0) >= 2:
        return "generate"
    return "rewrite"


def rewrite_node(state: AgenticRAGState) -> dict:
    """Refine the user query when retrieved context is insufficient."""
    first_question = state["messages"][0].content
    rewritten = HumanMessage(content=f"Clarify and search specifically for: {first_question}")
    return {
        "messages": [rewritten],
        "rewrite_count": state.get("rewrite_count", 0) + 1,
    }


def generate_node(state: AgenticRAGState) -> dict:
    """Generate the final grounded answer from retrieved tool output."""
    llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"), temperature=0)
    response = llm.invoke(state["messages"])
    return {"messages": [response]}


def build_agentic_rag_graph():
    """Compile the Agentic RAG StateGraph."""
    graph = StateGraph(AgenticRAGState)
    graph.add_node("agent", agent_node)
    graph.add_node("retrieve", ToolNode([search_knowledge_base]))
    graph.add_node("rewrite", rewrite_node)
    graph.add_node("generate", generate_node)

    graph.add_edge(START, "agent")
    graph.add_conditional_edges(
        "agent",
        tools_condition,
        {"tools": "retrieve", END: END},
    )
    graph.add_conditional_edges(
        "retrieve",
        grade_documents,
        {"generate": "generate", "rewrite": "rewrite"},
    )
    graph.add_edge("rewrite", "agent")
    graph.add_edge("generate", END)
    return graph.compile()


if __name__ == "__main__":
    app = build_agentic_rag_graph()
    result = app.invoke({"messages": [HumanMessage(content="How does LangGraph manage state?")], "rewrite_count": 0})
    print(result["messages"][-1].content)
