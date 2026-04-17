from agent.services import architect_step, build_llm, coder_step, planner_step
from agent.states import CoderState, Plan

llm = build_llm()


def planner_agent(state: dict) -> dict:
    """Converts user prompt into a structured Plan."""
    user_prompt = state["user_prompt"]
    plan, summary, trace = planner_step(llm, user_prompt)
    return {
        "plan": plan,
        "planner_summary": summary,
        "execution_trace": [*state.get("execution_trace", []), trace],
    }


def architect_agent(state: dict) -> dict:
    """Creates TaskPlan from Plan."""
    plan: Plan = state["plan"]
    task_plan, summary, trace = architect_step(llm, plan)
    return {
        "task_plan": task_plan,
        "architect_summary": summary,
        "execution_trace": [*state.get("execution_trace", []), trace],
    }


def coder_agent(state: dict) -> dict:
    """LangGraph tool-using coder agent."""
    coder_state: CoderState = state.get("coder_state")
    if coder_state is None:
        coder_state = CoderState(task_plan=state["task_plan"], current_step_idx=0)
    updated_state, status, trace = coder_step(llm, coder_state)
    return {
        "coder_state": updated_state,
        "status": "DONE" if status == "DONE" else None,
        "execution_trace": [*state.get("execution_trace", []), trace],
    }
