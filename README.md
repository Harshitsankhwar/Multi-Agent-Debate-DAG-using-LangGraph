# ATG Technical Assignment — Multi-Agent Debate DAG (LangGraph)

This repository implements the Multi-Agent Debate DAG using LangGraph as requested in the assignment. It contains a CLI-driven debate between two persona agents (Scientist vs Philosopher), 8 rounds total, memory per agent, state validation, logging, a judge node, and a programmatic DAG diagram generation step.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

## Run

```bash
python src/cli.py --topic "Should AI be regulated like medicine?"
```

Outputs:
- Full debate log → `debate_log.txt`
- DAG diagram → `dag.png`
