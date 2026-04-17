def merge_stream_state(accumulated_state: dict, incoming_state: dict) -> dict:
    merged = dict(accumulated_state)
    for key, value in incoming_state.items():
        if value is None:
            continue
        merged[key] = value
    return merged


def get_stage_statuses(state: dict) -> dict[str, str]:
    planner_done = state.get("planner_summary") is not None
    architect_done = state.get("architect_summary") is not None
    coder_state = state.get("coder_state")

    statuses = {
        "planner": "active",
        "architect": "pending",
        "coder": "pending",
    }

    if planner_done:
        statuses["planner"] = "done"
        statuses["architect"] = "active"

    if architect_done:
        statuses["architect"] = "done"
        statuses["coder"] = "active"

    if coder_state is not None and architect_done:
        total_steps = len(coder_state.task_plan.implementation_steps)
        if coder_state.current_step_idx >= total_steps:
            statuses["coder"] = "done"
        else:
            statuses["coder"] = "active"
    elif coder_state is not None and not architect_done:
        statuses["coder"] = "pending"

    return statuses
