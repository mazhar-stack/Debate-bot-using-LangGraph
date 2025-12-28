def is_coherent_response(response, topic, agent, memory):
    """
    Lightweight logical coherence checks.
    Returns (is_valid: bool, reason: str | None)
    """

    # 1️⃣ Empty or too short
    if not response or len(response.strip()) < 10:
        return False, "response_too_short"

    # 2️⃣ Topic drift (topic keyword missing)
    topic_keywords = topic.lower().split()
    if not any(word in response.lower() for word in topic_keywords):
        return False, "topic_drift"

    # 3️⃣ Self-contradiction (very lightweight)
    agent_past = [
        m["text"].lower()
        for m in memory
        if m["agent"] == agent
    ]

    contradiction_markers = ["however", "but", "on the contrary"]

    for past in agent_past:
        for marker in contradiction_markers:
            if marker in response.lower() and marker in past:
                return False, "possible_self_contradiction"

    return True, None
