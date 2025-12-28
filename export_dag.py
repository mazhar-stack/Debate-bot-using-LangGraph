from graphviz import Digraph
import os


def export_dag():
    os.makedirs("diagrams", exist_ok=True)

    dot = Digraph(
        comment="Multi-Agent Debate DAG",
        format="png"
    )

    # Nodes
    dot.node("Agent", "Agent Node")
    dot.node("Memory", "Memory Node")
    dot.node("Coordinator", "Coordinator Node")
    dot.node("Judge", "Judge Node")

    # Edges
    dot.edge("Agent", "Memory")
    dot.edge("Memory", "Coordinator")
    dot.edge("Coordinator", "Agent", label="continue")
    dot.edge("Coordinator", "Judge", label="finished")

    output_path = "diagrams/debate_dag"
    dot.render(output_path, cleanup=True)

    print(f"DAG diagram saved to {output_path}.png")


if __name__ == "__main__":
    export_dag()
