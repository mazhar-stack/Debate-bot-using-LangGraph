# state.py
from typing import List, Dict, TypedDict


class DebateState(TypedDict):
    topic: str
    round: int
    turn: str
    memory: List[Dict]
    finished: bool
    log_path: str

