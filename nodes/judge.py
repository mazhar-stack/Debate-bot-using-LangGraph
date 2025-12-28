from llm.ollama_judge import ollama_judge_evaluate
from utils.logger import log_event


def judge_node(state):
    print("\n👨‍⚖️ Judge reviewing debate...\n")

    result = ollama_judge_evaluate(
        topic=state["topic"],
        memory=state["memory"]
    )

    print(result)

    # ✅ LOG JUDGE RESULT
    log_event(
        state["log_path"],
        "judge_result",
        {
            "result": result
        }
    )

    return state

