def get_agent_memory_slice(agent, memory):
    """
    Returns only the memory relevant to the agent:
    - all of the agent's own past turns
    - the opponent's most recent turn (if any)
    """

    own_turns = [m for m in memory if m["agent"] == agent]
    opponent_turns = [m for m in memory if m["agent"] != agent]

    last_opponent_turn = opponent_turns[-1] if opponent_turns else None

    return {
        "own_turns": own_turns,
        "last_opponent_turn": last_opponent_turn
    }
