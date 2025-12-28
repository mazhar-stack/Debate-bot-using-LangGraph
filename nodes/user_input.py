def user_input_node(state: dict) -> dict:
    """
    Validates and initializes debate topic.
    This node runs once at the start of the graph.
    """
    topic = state.get("topic", "").strip()

    if not topic:
        raise ValueError("Debate topic cannot be empty.")

    # Normalize topic
    state["topic"] = topic.lower()

    # Initialize round + turn if not already set
    state.setdefault("round", 1)
    state.setdefault("turn", "AgentA")
    state.setdefault("memory", [])
    state.setdefault("finished", False)

    return state
