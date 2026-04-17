from __future__ import annotations

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

from agent.prompts import architect_prompt, coder_system_prompt, planner_prompt
from agent.states import CoderState, Plan, StageSummary, TaskPlan, TraceEvent
from agent.tools import get_current_directory, list_files, read_file, write_file

_ = load_dotenv()


def build_llm() -> ChatOpenAI:
    return ChatOpenAI(model="gpt-5.4-mini")


def shorten_text(value: str, limit: int = 120) -> str:
    compact = " ".join(value.split())
    if len(compact) <= limit:
        return compact
    return f"{compact[: limit - 3].rstrip()}..."


def build_planner_summary(plan: Plan) -> StageSummary:
    bullets = [
        f"App: {plan.name}",
        f"Tech stack: {plan.techstack}",
        f"Goal: {shorten_text(plan.description, 100)}",
        f"Planned files: {len(plan.files)}",
    ]
    bullets.extend(f"Feature: {shorten_text(feature, 80)}" for feature in plan.features[:3])
    return StageSummary(title="Project plan ready", bullets=bullets)


def build_architect_summary(task_plan: TaskPlan) -> StageSummary:
    bullets = [f"Implementation steps: {len(task_plan.implementation_steps)}"]
    bullets.extend(
        f"{step.filepath}: {shorten_text(step.task_description, 90)}"
        for step in task_plan.implementation_steps[:5]
    )
    return StageSummary(title="Implementation plan ready", bullets=bullets)


def planner_step(llm: ChatOpenAI, user_prompt: str) -> tuple[Plan, StageSummary, TraceEvent]:
    plan = llm.with_structured_output(Plan).invoke(planner_prompt(user_prompt))
    if plan is None:
        raise ValueError("Planner did not return a valid response.")

    summary = build_planner_summary(plan)
    trace = TraceEvent(
        stage="planner",
        title="Planner created project plan",
        detail=f"Selected {plan.techstack} and proposed {len(plan.files)} files.",
    )
    return plan, summary, trace


def architect_step(llm: ChatOpenAI, plan: Plan) -> tuple[TaskPlan, StageSummary, TraceEvent]:
    task_plan = llm.with_structured_output(TaskPlan).invoke(
        architect_prompt(plan=plan.model_dump_json())
    )
    if task_plan is None:
        raise ValueError("Architect did not return a valid response.")
    if not task_plan.implementation_steps:
        raise ValueError("Architect returned an empty implementation plan.")

    summary = build_architect_summary(task_plan)
    trace = TraceEvent(
        stage="architect",
        title="Architect expanded implementation steps",
        detail=f"Prepared {len(task_plan.implementation_steps)} execution steps.",
    )
    return task_plan, summary, trace


def coder_step(llm: ChatOpenAI, coder_state: CoderState) -> tuple[CoderState, str, TraceEvent]:
    steps = coder_state.task_plan.implementation_steps
    if not steps:
        raise ValueError("Coder received no implementation steps to execute.")
    if coder_state.current_step_idx >= len(steps):
        return (
            coder_state,
            "DONE",
            TraceEvent(
                stage="coder",
                title="Coder completed all steps",
                detail="All implementation steps have been processed.",
            ),
        )

    current_task = steps[coder_state.current_step_idx]
    existing_content = read_file.run(current_task.filepath)

    user_prompt = (
        f"Task: {current_task.task_description}\n"
        f"File: {current_task.filepath}\n"
        f"Existing content:\n{existing_content}\n"
        "Use write_file(path, content) to save your changes. "
        "IMPORTANT: path must be relative to the project root. "
        "Do not use absolute paths. "
        "Do not prefix with 'output-code/'."
    )

    react_agent = create_react_agent(
        llm,
        [read_file, write_file, list_files, get_current_directory],
    )
    react_agent.invoke(
        {
            "messages": [
                {"role": "system", "content": coder_system_prompt()},
                {"role": "user", "content": user_prompt},
            ]
        }
    )

    updated_state = coder_state.model_copy(
        update={"current_step_idx": coder_state.current_step_idx + 1}
    )
    trace = TraceEvent(
        stage="coder",
        title=f"Completed step {updated_state.current_step_idx}",
        detail=f"{current_task.filepath}: {shorten_text(current_task.task_description, 100)}",
    )
    return updated_state, "IN_PROGRESS", trace
