from typing import TypedDict, List, Annotated
from operator import add
from langchain_core.messages import BaseMessage
from langgraph.graph import StateGraph, END
from src.nodes import user_input_node, agent_node, memory_node, validation_node, judge_node

class State(TypedDict):
    """Represents the state of the debate."""
    messages: Annotated[List[BaseMessage], add]
    turn: int
    topic: str

def build_debate_graph():
    workflow = StateGraph(State)
    # Add nodes
    workflow.add_node("user_input", user_input_node)
    workflow.add_node("agent", agent_node)
    workflow.add_node("memory", memory_node)
    workflow.add_node("validation", validation_node)
    workflow.add_node("judge", judge_node)
    # Define edges
    workflow.add_edge("user_input", "agent")
    workflow.add_edge("agent", "validation")
    workflow.add_edge("validation", "memory")
    workflow.add_edge("memory", "agent")  # loop back
    workflow.add_edge("agent", "judge")
    workflow.add_edge("judge", END)
    workflow.set_entry_point("user_input")
    return workflow.compile()

def export_debate_diagram(output_file="diagram.png"):
    """
    Export the graph structure as PNG without running the debate.
    """
    graph = build_debate_graph()
    # Get the graphviz object from the langgraph graph
    # The get_graph() method returns a graphviz.Digraph object.
    dot_graph = graph.get_graph()
    # Use the graphviz object to render the image.
    dot_graph.render(output_file, format='png', view=False, cleanup=True)
    print(f"✅ Debate graph exported to {output_file}")

def run_debate(topic: str, persona_prompts: dict):
    """Run the actual debate."""
    graph = build_debate_graph()
    result = graph.invoke({"topic": topic, "persona_prompts": persona_prompts})
    return result
