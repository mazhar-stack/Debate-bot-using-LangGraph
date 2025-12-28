# nodes/coordinator.py

MAX_ROUNDS = 8

def coordinator_node(state):
    if state["round"] > MAX_ROUNDS:
        state["finished"] = True
    else:
        state["finished"] = False
    return state

