import requests
from pathlib import Path

# Ollama configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"

# Resolve project root safely (…/debate-bot)
PROJECT_ROOT = Path(__file__).resolve().parents[1]
PERSONA_DIR = PROJECT_ROOT / "personas"


def load_persona(agent: str) -> str:
    """
    Load persona prompt from external file.
    Uses absolute path to avoid LangGraph CWD issues.
    """
    if agent == "AgentA":
        persona_path = PERSONA_DIR / "agent_a.txt"
    else:
        persona_path = PERSONA_DIR / "agent_b.txt"

    if not persona_path.exists():
        raise FileNotFoundError(f"Persona file not found: {persona_path}")

    return persona_path.read_text(encoding="utf-8")


def ollama_llm_generate(agent, topic, memory_slice, round_no):
    persona = load_persona(agent)

    own_turns = [m["text"] for m in memory_slice.get("own_turns", [])]
    last_opponent = (
        memory_slice["last_opponent_turn"]["text"]
        if memory_slice.get("last_opponent_turn")
        else "None"
    )

    prompt = f"""
{persona}

Topic: {topic}
Round: {round_no}

Your previous arguments:
{own_turns}

Opponent's last argument:
{last_opponent}

Rules:
- Respond ONLY in bullet points
- Exactly 2 or 3 bullet points
- Each bullet must be ONE short sentence
- Max 15 words per bullet
- No introductions or conclusions
- No numbering, use '-' bullets only
- Do not repeat earlier arguments
- Directly rebut the opponent

Your response:
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.3,
                "num_predict": 80
            }
        },
        timeout=180
    )

    response.raise_for_status()
    return response.json()["response"].strip()




