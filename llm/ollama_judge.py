import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"


def ollama_judge_evaluate(topic, memory):
    """
    Uses Ollama to judge a debate fairly and concisely.
    """

    # Build a clean transcript
    transcript = "\n".join(
        [f"Round {m['round']} - {m['agent']}: {m['text']}" for m in memory]
    )

    prompt = f"""
You are a neutral debate judge.

Debate topic:
{topic}

Debate transcript:
{transcript}

Your task:
1. Briefly summarize the debate (3–4 sentences max)
2. Decide a winner (AgentA or AgentB)
3. Explain the decision based on argument quality, rebuttals, and consistency

Rules:
- Be neutral
- Be concise
- No moral preaching
- No disclaimers

Output format:
Summary:
Winner:
Reason:
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "options": {
                "num_predict": 200,
                "temperature": 0.3
            }
        },
        timeout=180
    )

    response.raise_for_status()
    return response.json()["response"].strip()
