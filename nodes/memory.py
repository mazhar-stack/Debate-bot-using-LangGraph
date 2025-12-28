from utils.logger import log_event


def memory_node(state):
    """
    Persists the latest agent response into memory.
    Assumes agent_node has placed the response in state['pending_response'].
    """

    pending = state.get("pending_response")
    if not pending:
        return state

    # Append to full memory
    state["memory"].append(pending)

    # Log memory update
    log_event(
        state["log_path"],
        "memory_update",
        pending
    )

    # Clear pending response
    state["pending_response"] = None

    return state
