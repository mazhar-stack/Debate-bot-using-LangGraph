from utils.memory_slice import get_agent_memory_slice
from utils.repetition_check import is_repeated_argument
from utils.coherence_check import is_coherent_response
from utils.logger import log_event
from llm.ollama_llm import ollama_llm_generate


def agent_node(state):
    agent = state["turn"]
    round_no = state["round"]
    log_path = state["log_path"]

    # 1️⃣ Get agent-specific memory slice
    memory_slice = get_agent_memory_slice(agent, state["memory"])

    # 2️⃣ Collect agent's past arguments (for repetition & coherence checks)
    past_texts = [
        m["text"] for m in state["memory"] if m["agent"] == agent
    ]

    # 3️⃣ Generate response using Ollama
    response = ollama_llm_generate(
        agent=agent,
        topic=state["topic"],
        memory_slice=memory_slice,
        round_no=round_no
    )

    # 4️⃣ Repetition check
    if is_repeated_argument(response, past_texts):
        log_event(
            log_path,
            "repetition_detected",
            {
                "round": round_no,
                "agent": agent,
                "response": response
            }
        )

        # Regenerate once
        response = ollama_llm_generate(
            agent=agent,
            topic=state["topic"],
            memory_slice=memory_slice,
            round_no=round_no
        )

    # 5️⃣ Logical coherence check
    is_valid, reason = is_coherent_response(
        response=response,
        topic=state["topic"],
        agent=agent,
        memory=state["memory"]
    )

    if not is_valid:
        log_event(
            log_path,
            "coherence_violation",
            {
                "round": round_no,
                "agent": agent,
                "reason": reason,
                "response": response
            }
        )

        # Regenerate once
        response = ollama_llm_generate(
            agent=agent,
            topic=state["topic"],
            memory_slice=memory_slice,
            round_no=round_no
        )

    # 6️⃣ Output to CLI
    print(f"[Round {round_no}] {agent}: {response}")

    # 7️⃣ Log accepted agent turn
    log_event(
        log_path,
        "agent_turn",
        {
            "round": round_no,
            "agent": agent,
            "response": response
        }
    )

    # 8️⃣ Store response for MemoryNode (DO NOT write to memory directly)
    state["pending_response"] = {
        "round": round_no,
        "agent": agent,
        "text": response
    }

    # 9️⃣ Switch turn and advance round
    state["turn"] = "AgentB" if agent == "AgentA" else "AgentA"
    state["round"] += 1

    return state




