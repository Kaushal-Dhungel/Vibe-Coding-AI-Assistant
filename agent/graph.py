from langgraph.constants import END
from langgraph.graph import StateGraph
from agent.nodes import architect_agent, coder_agent, planner_agent


graph = StateGraph(dict)

graph.add_node("planner", planner_agent)
graph.add_node("architect", architect_agent)
graph.add_node("coder", coder_agent)

graph.add_edge("planner", "architect")
graph.add_edge("architect", "coder")
graph.add_conditional_edges(
    "coder",
    lambda s: "END" if s.get("status") == "DONE" else "coder",
    {"END": END, "coder": "coder"}
)

graph.set_entry_point("planner")
agent = graph.compile()


def run_agent(user_prompt: str, recursion_limit: int = 100) -> dict:
    """Run the compiled graph and return the final state."""
    return agent.invoke(
        {"user_prompt": user_prompt},
        {"recursion_limit": recursion_limit},
    )


def stream_agent(user_prompt: str, recursion_limit: int = 100):
    """Yield the full graph state as it evolves."""
    yield from agent.stream(
        {"user_prompt": user_prompt},
        {"recursion_limit": recursion_limit},
        stream_mode="values",
    )


if __name__ == "__main__":
    result = run_agent("Build a colourful modern todo app in html css and js", recursion_limit=100)
    print("Final State:", result)
