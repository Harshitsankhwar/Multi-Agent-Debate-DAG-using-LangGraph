import argparse
from .graph_app import run_debate
from .logger import log

PERSONA_PROMPTS = {
    "Scientist": "Speak as an empirical scientist: emphasize data, risk, policy, public safety.",
    "Philosopher": "Speak as a philosopher: emphasize autonomy, ethics, freedom, conceptual critique."
}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--topic", type=str, help="Topic for debate", required=False)
    args = parser.parse_args()
    topic = args.topic if args.topic else input("Enter topic for debate: ")
    log("CLI", f"Starting debate between Scientist and Philosopher on: {topic}")
    result = run_debate(topic, PERSONA_PROMPTS)
    print("\n[Judge] Summary of debate:\n")
    print(result["summary"])
    print("\n[Judge] Final verdict:\n")
    print(result["verdict"])

if __name__ == "__main__":
    main()
