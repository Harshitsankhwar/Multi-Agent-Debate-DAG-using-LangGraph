from langgraph.func import task
from langchain_core.messages import SystemMessage, HumanMessage
from typing import List, Dict
from dataclasses import dataclass
from .logger import log

def _is_repeat(new_text: str, previous_texts: List[str]) -> bool:
    return any(new_text.strip().lower() == p.strip().lower() for p in previous_texts)

@dataclass
class Memory:
    transcript: List[str]
    summary: str

@task
def user_input_node(topic: str):
    log("UserInputNode", f"Topic received: {topic}")
    mem = {
        "Scientist": Memory(transcript=[], summary=""),
        "Philosopher": Memory(transcript=[], summary=""),
        "public": []
    }
    return {"topic": topic, "memory": mem}

@task
def agent_node(role: str, turn_number: int, topic: str, memory: Dict, persona_prompt: str):
    expected_role = "Scientist" if (turn_number % 2 == 1) else "Philosopher"
    if role != expected_role:
        raise RuntimeError(f"Turn violation: expected {expected_role} but got {role}")
    own_mem = memory[role].summary
    public = memory["public"][-1] if memory["public"] else ""
    try:
        from langchain.chat_models import init_chat_model
        llm = init_chat_model("gpt-4o-mini", temperature=0.2)
        response = llm.invoke([
            SystemMessage(content=f"You are {role}. {persona_prompt}"),
            HumanMessage(content=f"Topic: {topic}\nRound {turn_number}\nMemory: {own_mem}\nOpponent: {public}")
        ])
        content = response.content
    except Exception:
        content = f"({role} argument round {turn_number}) On topic '{topic}', {role} emphasizes a key point."
    if _is_repeat(content, memory[role].transcript):
        raise RuntimeError("Argument repetition detected")
    log(role, content)
    return {"role": role, "content": content, "turn": turn_number}

@task
def memory_node(state: dict, agent_output: dict):
    role = agent_output["role"]
    content = agent_output["content"]
    mem = state["memory"]
    mem[role].transcript.append(content)
    mem["public"].append(content)
    if len(mem["public"]) > 4:
        mem["public"] = mem["public"][-4:]
    mem[role].summary = " ".join(mem[role].transcript[-3:])
    log("MemoryNode", f"Updated memory for {role}. Transcript length: {len(mem[role].transcript)}")
    return {"memory": mem}

@task
def validation_node(state: dict, agent_output: dict):
    content = agent_output["content"]
    role = agent_output["role"]
    if _is_repeat(content, state["memory"][role].transcript[:-1]):
        raise RuntimeError("Repeat detected in validation")
    if len(content.split()) < 3:
        raise RuntimeError("Argument too short or incoherent")
    log("ValidationNode", f"Validated turn {agent_output['turn']} for {role}")
    return {"valid": True}

@task
def judge_node(state: dict):
    mem = state["memory"]
    def score_agent(role: str):
        transcript = mem[role].transcript
        relevance = min(5, len([t for t in transcript if len(t.split()) > 5]))
        novelty = min(5, len(set(t.strip().lower() for t in transcript)))
        evidence = min(5, sum(1 for t in transcript if any(word in t.lower() for word in ["data","study","evidence","history","risk"])))
        coherence = min(5, max(0, 5 - sum(1 for t in transcript if len(t.split()) < 6)))
        total = relevance + novelty + evidence + coherence
        return {"role": role, "score": total, "breakdown": {"relevance": relevance,"novelty": novelty,"evidence": evidence,"coherence": coherence}}
    scores = [score_agent("Scientist"), score_agent("Philosopher")]
    winner = max(scores, key=lambda s: s["score"]) if scores[0]["score"] != scores[1]["score"] else None
    summary_text = "\n".join([f"{r}: {len(mem[r].transcript)} turns. Last: {mem[r].transcript[-1] if mem[r].transcript else 'N/A'}" for r in ["Scientist","Philosopher"]])
    if winner: verdict = f"Winner: {winner['role']} (score {winner['score']}). Breakdown: {winner['breakdown']}"
    else: verdict = "Tie. Scores: " + ", ".join([f"{s['role']}={s['score']}" for s in scores])
    log("Judge", summary_text)
    log("Judge", verdict)
    return {"summary": summary_text, "verdict": verdict}
