"""LangGraph workflow with a branch and a safe retry limit. No API key needed."""
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

MAX_TRIES = 3


class State(TypedDict):
    question: str
    draft: str
    tries: int
    ok: bool


def write(state: State) -> dict:
    tries = state["tries"] + 1
    # Replace this line with a real LLM call
    draft = "Too short" if tries == 1 else "RAG finds facts first, then the LLM answers."
    return {"draft": draft, "tries": tries}


def validate(state: State) -> dict:
    return {"ok": len(state["draft"]) > 20}


def next_step(state: State) -> str:
    return "done" if state["ok"] or state["tries"] >= MAX_TRIES else "retry"


builder = StateGraph(State)
builder.add_node("write", write)
builder.add_node("validate", validate)
builder.add_edge(START, "write")
builder.add_edge("write", "validate")
builder.add_conditional_edges("validate", next_step, {"retry": "write", "done": END})
graph = builder.compile()

if __name__ == "__main__":
    print(graph.invoke({"question": "What is RAG?", "draft": "", "tries": 0, "ok": False}))
