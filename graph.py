from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from nodes import research_node, summarize_node


class ResearchState(TypedDict):
    question: str
    research: str
    answer: str


def build_graph():

    graph = StateGraph(ResearchState)

    # Add nodes
    graph.add_node("research", research_node)
    graph.add_node("summarize", summarize_node)

    # Add edges
    graph.add_edge(START, "research")
    graph.add_edge("research", "summarize")
    graph.add_edge("summarize", END)

    return graph.compile()