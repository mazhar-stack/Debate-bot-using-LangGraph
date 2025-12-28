# run_debate.py

from graph import build_graph
from datetime import datetime


def main():
    topic = input("Enter topic for debate: ").strip()

    # create unique log file per debate
    log_path = f"logs/debate_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jsonl"

    # minimal initial state
    state = {
        "topic": topic,
        "log_path": log_path
    }

    app = build_graph()
    app.invoke(state, config={"recursion_limit": 50})



if __name__ == "__main__":
    main()



