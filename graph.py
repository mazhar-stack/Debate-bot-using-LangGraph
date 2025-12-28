from langgraph.graph import StateGraph

from nodes.user_input import user_input_node
from nodes.agent import agent_node
from nodes.memory import memory_node
from nodes.coordinator import coordinator_node
from nodes.judge import judge_node

from state import DebateState


def build_graph():
    graph = StateGraph(DebateState)

    # Nodes
    graph.add_node("user_input", user_input_node)
    graph.add_node("agent", agent_node)
    graph.add_node("memory", memory_node)
    graph.add_node("coordinator", coordinator_node)
    graph.add_node("judge", judge_node)

    # Entry point
    graph.set_entry_point("user_input")

    # Edges
    graph.add_edge("user_input", "agent")
    graph.add_edge("agent", "memory")
    graph.add_edge("memory", "coordinator")

    graph.add_conditional_edges(
        "coordinator",
        lambda state: "judge" if state["finished"] else "agent",
        {
            "agent": "agent",
            "judge": "judge"
        }
    )

    return graph.compile()

