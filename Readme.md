# Multi-Agent Debate System using LangGraph





## &nbsp;Overview:-
This project implements a structured multi-agent debate system using LangGraph, where two AI agents debate a given topic over a fixed number of rounds.

The system enforces turn control, memory slicing, validation checks, and logging, and concludes with a JudgeNode that summarizes the debate and declares a winner.

The debate is executed entirely through a CLI interface, follows a Directed Acyclic Graph (DAG) workflow, and logs every state transition for transparency and auditability.







## &nbsp;Key Features:-

Two debating agents (AgentA and AgentB) with opposing stances

Exactly 8 debate rounds (4 turns per agent, alternating)

Memory preservation and slicing per agent

Turn validation and repetition prevention

Logical coherence checks

LLM-based JudgeNode for final verdict

Fully node-driven LangGraph workflow

Persistent structured logs

Static DAG diagram representing the workflow

## System Architecture

The system is implemented as a LangGraph DAG, where each node represents a logical stage in the debate.

### High-Level Flow

UserInputNode

&nbsp;     ↓

AgentNode → MemoryNode → CoordinatorNode

&nbsp;    ↑                        ↓

&nbsp;    └────── continue ────────┘

CoordinatorNode ── finished ──→ JudgeNode


## &nbsp;Node Responsibilities:-

#### 1️⃣ UserInputNode:

Validates the debate topic
Normalizes input
Initializes debate state
Ensures invalid debates never start


#### 2️⃣ AgentNode:

Generates arguments using an LLM (Ollama + Mistral)
Receives only relevant memory:
Its own previous turns
Opponent’s most recent turn
Enforces:
No repeated arguments
Logical coherence
Response length and structure


#### 3️⃣ MemoryNode:

Persists agent outputs into shared debate memory
Stores:
Round number
Agent identity
Generated text
Ensures debate history is preserved correctly


#### 4️⃣ CoordinatorNode:

Controls debate flow
Enforces:
Turn alternation
Round count (exactly 8 rounds)
Decides whether to:
Continue the debate
End and invoke the JudgeNode


#### 5️⃣ JudgeNode:

Reviews the full debate transcript
Produces:
A concise debate summary
Declares a winner
Provides a reasoned justification
Logs final verdict


### &nbsp;Debate Flow (Step-by-Step):-

1.User enters a topic via CLI
2.UserInputNode validates and initializes state
3.Agents alternate turns for exactly 8 rounds
4.Each agent:
&nbsp; .Sees only scoped memory
&nbsp; .Responds under strict constraints
5.Coordinator enforces turn order and stopping condition
6.Judge evaluates debate and declares winner
7.Debate ends cleanly

## How to Run:-

## &nbsp;Prerequisites:

Python 3.10+
Ollama installed and running
Mistral model pulled: *ollama pull mistral*

#### Run the Debate:-

*python run\_debate.py*

You will be prompted to enter a debate topic.

### &nbsp;Project Structure:-


debate-bot/

├── run\_debate.py

├── graph.py

├── state.py

├── export\_dag.py

├── personas/

│   ├── agent\_a.txt

│   └── agent\_b.txt

├── llm/

│   ├── ollama\_llm.py

│   ├── ollama\_judge.py

│   └── \_\_init\_\_.py

├── nodes/

│   ├── user\_input.py

│   ├── agent.py

│   ├── memory.py

│   ├── coordinator.py

│   ├── judge.py

│   └── \_\_init\_\_.py

├── utils/

│   ├── logger.py

│   ├── memory\_slice.py

│   ├── repetition\_check.py

│   ├── coherence\_check.py

│   └── \_\_init\_\_.py

├── logs/

│   └── debate\_YYYYMMDD\_HHMMSS.jsonl

└── diagrams/

&nbsp;   └── debate\_dag.png


### Memory Handling:-

Each agent receives:

&nbsp;.Its own past turns

&nbsp;.The opponent’s most recent turn only
This prevents:
&nbsp;.Information leakage
&nbsp;.Repetition
&nbsp;.Over-conditioning
Memory slicing is handled via utility helpers for clarity and testability


### Validation \& Safeguards:-

The system enforces:
>No repeated arguments
>Topic relevance
>Logical coherence
>Strict turn order
>Fixed round count
>Invalid responses are detected and regenerated automatically.


### Logging:-

Every debate produces a structured log file:

📁 logs/debate\_YYYYMMDD\_HHMMSS.jsonl

Logs include:
>Node execution
>Agent responses
>Memory updates
>Validation events
>Judge verdict
This ensures auditability and reproducibility.


### Design Decisions:-


>LangGraph chosen for explicit DAG control
>UserInputNode added for fully node-driven flow
>External persona files for modularity
>Scoped memory for realistic agent behavior
>Manual DAG diagram for version-independent clarity
>CLI-only interface for simplicity and reproducibility

### 

### &nbsp;Future Improvements:-

>Multi-agent extensions (3+ agents)
>Configurable debate length
>Scoring-based judging
>Web or API interface
>Persistent debate database
>Agent persona selection via CLI

### 

### Conclusion:-

This project demonstrates a robust, modular, and well-structured multi-agent debate system, fully compliant with the assignment requirements.

It emphasizes clear control flow, validation, explainability, and auditability, making it suitable for both academic evaluation and real-world extension.

