from src.graph_app import run_debate, export_debate_diagram

if __name__ == "__main__":
    topic = "Is artificial intelligence beneficial for humanity?"
    persona_prompts = {
        "Scientist": "You are a scientist. Use evidence, logic, and research to argue your points.",
        "Philosopher": "You are a philosopher. Use reasoning, ethics, and abstract thinking to argue your points."
    }

    # 1. Export the diagram as PNG
    export_debate_diagram("diagram.png")

    # 2. Run the debate
    result = run_debate(topic, persona_prompts)
    print("Debate Result:", result)
