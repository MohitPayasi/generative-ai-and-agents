"""Corrective RAG (CRAG) graph implementation using LangGraph."""

from __future__ import annotations

import os
from typing import Literal, TypedDict

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
from langgraph.graph import END, START, StateGraph

load_dotenv()


class CRAGState(TypedDict):
    """State passed across Corrective RAG nodes."""

    question: str
    documents: list[str]
    web_search_needed: bool
    generation: str


class RelevanceGrade(BaseModel):
    """Binary relevance score for retrieved documents."""

    binary_score: Literal["yes", "no"] = Field(
        description="Whether the document is relevant to the user question ('yes' or 'no')."
    )


def retrieve_node(state: CRAGState) -> dict:
    """Fetch candidate chunks from the local vector store."""
    # Replace with FAISS / Chroma retriever.invoke(state["question"])
    docs = [
        "Corrective RAG evaluates retrieved documents and triggers web search when relevance is low."
    ]
    return {"documents": docs}


def grade_documents_node(state: CRAGState) -> dict:
    """Filter irrelevant documents and flag whether web search fallback is required."""
    llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"), temperature=0)
    structured_grader = llm.with_structured_output(RelevanceGrade)
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "Assess whether the retrieved document helps answer the question."),
            ("human", "Question: {question}\n\nDocument:\n{document}"),
        ]
    )
    chain = prompt | structured_grader

    relevant_docs: list[str] = []
    web_search_needed = False
    for doc in state["documents"]:
        score = chain.invoke({"question": state["question"], "document": doc})
        if score.binary_score == "yes":
            relevant_docs.append(doc)
        else:
            web_search_needed = True

    if not relevant_docs:
        web_search_needed = True

    return {"documents": relevant_docs, "web_search_needed": web_search_needed}


def decide_to_generate(state: CRAGState) -> Literal["transform_query", "generate"]:
    """Route to query rewrite + web search if documents were filtered out."""
    return "transform_query" if state["web_search_needed"] else "generate"


def transform_query_node(state: CRAGState) -> dict:
    """Rewrite the question for better web search recall."""
    llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"), temperature=0)
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "Rewrite the user question into a concise web search query."),
            ("human", "{question}"),
        ]
    )
    better_question = (prompt | llm).invoke({"question": state["question"]}).content
    return {"question": str(better_question)}


def web_search_node(state: CRAGState) -> dict:
    """Fetch fallback context from web search (plug in TavilySearchResults here)."""
    fallback_snippet = f"[Web Fallback Context for '{state['question']}']: Verified external reference."
    return {"documents": [*state["documents"], fallback_snippet]}


def generate_node(state: CRAGState) -> dict:
    """Synthesize final answer from verified internal + web documents."""
    llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"), temperature=0)
    context = "\n\n".join(state["documents"])
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "Answer concisely using only the provided context."),
            ("human", "Question: {question}\n\nContext:\n{context}"),
        ]
    )
    answer = (prompt | llm).invoke({"question": state["question"], "context": context}).content
    return {"generation": str(answer)}


def build_crag_graph():
    """Compile the Corrective RAG StateGraph."""
    graph = StateGraph(CRAGState)
    graph.add_node("retrieve", retrieve_node)
    graph.add_node("grade_documents", grade_documents_node)
    graph.add_node("transform_query", transform_query_node)
    graph.add_node("web_search", web_search_node)
    graph.add_node("generate", generate_node)

    graph.add_edge(START, "retrieve")
    graph.add_edge("retrieve", "grade_documents")
    graph.add_conditional_edges(
        "grade_documents",
        decide_to_generate,
        {"transform_query": "transform_query", "generate": "generate"},
    )
    graph.add_edge("transform_query", "web_search")
    graph.add_edge("web_search", "generate")
    graph.add_edge("generate", END)
    return graph.compile()


if __name__ == "__main__":
    app = build_crag_graph()
    out = app.invoke(
        {
            "question": "How does Corrective RAG handle low-quality retrieval?",
            "documents": [],
            "web_search_needed": False,
            "generation": "",
        }
    )
    print(out["generation"])
