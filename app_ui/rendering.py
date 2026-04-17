import streamlit as st

from app_ui.state import get_stage_statuses


def shorten_text(value: str, limit: int = 110) -> str:
    compact = " ".join(value.split())
    if len(compact) <= limit:
        return compact
    return f"{compact[: limit - 3].rstrip()}..."


def render_html_block(html: str) -> None:
    if hasattr(st, "html"):
        st.html(html)
    else:
        st.markdown(html, unsafe_allow_html=True)


def render_section_heading(title: str) -> None:
    render_html_block(
        f"""
        <div class="section-heading">
            <span>{title}</span>
        </div>
        """
    )


def render_stage_flow(state: dict) -> None:
    statuses = get_stage_statuses(state)
    stages = [("planner", "Planner"), ("architect", "Architect"), ("coder", "Coder")]
    parts = []
    for index, (key, label) in enumerate(stages):
        status = statuses[key]
        badge = "&#10003;" if status == "done" else ("&#8594;" if status == "active" else "&#9675;")
        parts.append(
            f"""
            <div class="flow-step {status}">
                <div class="flow-badge">{badge}</div>
                <div class="flow-label">{label}</div>
            </div>
            """
        )
        if index < len(stages) - 1:
            next_key = stages[index + 1][0]
            connector_class = "done" if statuses[next_key] in {"active", "done"} and status == "done" else "pending"
            parts.append(f'<div class="flow-connector {connector_class}"></div>')
    render_html_block(f'<div class="panel-shell"><div class="flow-wrap">{"".join(parts)}</div></div>')


def render_execution_dag(state: dict) -> None:
    task_plan = state.get("task_plan")
    coder_state = state.get("coder_state")
    if task_plan is None:
        render_html_block(
            """
            <div class="panel-shell panel-scroll muted-panel">
                Waiting for the architect to prepare the execution graph.
            </div>
            """
        )
        return

    completed_count = 0 if coder_state is None else max(0, coder_state.current_step_idx)
    items = []
    steps = task_plan.implementation_steps
    for index, step in enumerate(steps, start=1):
        zero_based = index - 1
        if zero_based < min(completed_count, len(steps)):
            status = "done"
            icon = "&#10003;"
        elif zero_based == completed_count and completed_count < len(steps):
            status = "active"
            icon = "&#8594;"
        else:
            status = "pending"
            icon = "&#9675;"
        connector = '<div class="dag-link"></div>' if index < len(steps) else ""
        items.append(
            f"""
            <div class="dag-item {status}">
                <div class="dag-node">{icon}</div>
                <div class="dag-card">
                    <div class="dag-file">{step.filepath}</div>
                    <div class="dag-detail">{shorten_text(step.task_description, 92)}</div>
                </div>
            </div>
            {connector}
            """
        )
    render_html_block(f'<div class="panel-shell panel-scroll dag-wrap">{"".join(items)}</div>')


def render_current_activity(state: dict) -> None:
    task_plan = state.get("task_plan")
    coder_state = state.get("coder_state")
    planner_summary = state.get("planner_summary")
    architect_summary = state.get("architect_summary")

    if coder_state is not None and task_plan is not None and state.get("architect_summary") is not None:
        total_steps = len(task_plan.implementation_steps)
        current_idx = coder_state.current_step_idx
        if current_idx >= total_steps:
            title = "Execution completed"
            detail = "All planned implementation steps have finished."
            meta = f"Completed {total_steps} of {total_steps} steps"
        else:
            current_step = task_plan.implementation_steps[current_idx]
            title = f"Working on step {current_idx + 1}"
            detail = current_step.task_description
            meta = current_step.filepath
    elif architect_summary is not None:
        title = "Architect preparing execution graph"
        detail = architect_summary.bullets[0] if architect_summary.bullets else architect_summary.title
        meta = architect_summary.title
    elif planner_summary is not None:
        title = "Planner shaping the project"
        detail = planner_summary.bullets[0] if planner_summary.bullets else planner_summary.title
        meta = planner_summary.title
    else:
        title = "Initializing workflow"
        detail = "The planner is getting the request into shape."
        meta = "Preparing run"

    render_html_block(
        f"""
        <div class="panel-shell panel-scroll activity-panel">
            <div class="activity-kicker">{meta}</div>
            <div class="activity-title">{title}</div>
            <div class="activity-detail">{shorten_text(detail, 220)}</div>
        </div>
        """
    )
