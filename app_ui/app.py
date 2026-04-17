import streamlit as st

from agent.graph import stream_agent
from agent.tools import PROJECT_ROOT, init_project_root
from app_ui.rendering import (
    render_current_activity,
    render_execution_dag,
    render_section_heading,
    render_stage_flow,
)
from app_ui.state import merge_stream_state
from app_ui.styles import apply_styles


def configure_app() -> None:
    st.set_page_config(
        page_title="AI Code Generator",
        page_icon=":computer:",
        layout="wide",
    )
    init_project_root()
    apply_styles()


def render_header() -> None:
    st.title("AI Code Generator")
    st.caption("Describe an app or feature, then generate files into `output-code/`.")


def render_sidebar() -> int:
    with st.sidebar:
        st.subheader("Settings")
        recursion_limit = st.slider("Recursion limit", min_value=10, max_value=200, value=100, step=10)
        st.markdown(f"Output folder: `{PROJECT_ROOT}`")
    return recursion_limit


def render_prompt_form() -> tuple[str, bool]:
    user_prompt = st.text_area(
        "What should we build?",
        height=180,
        placeholder="Build a colourful modern todo app in HTML, CSS, and JavaScript with local storage.",
    )
    generate = st.button("Generate project", type="primary", use_container_width=True)
    return user_prompt, generate


def render_generation_view(state: dict, stage_flow_area, current_activity_area, dag_area) -> None:
    with stage_flow_area.container():
        render_section_heading("Workflow")
        render_stage_flow(state)

    with current_activity_area.container():
        render_section_heading("Current activity")
        render_current_activity(state)

    with dag_area.container():
        render_section_heading("Execution DAG")
        render_execution_dag(state)


def run_generation(user_prompt: str, recursion_limit: int) -> None:
    progress = st.empty()
    logs = st.container()
    result = None
    ui_state = {}

    try:
        progress.info("Planning and generating files...")
        stage_flow_area = logs.empty()
        current_activity_area = logs.empty()
        dag_area = logs.empty()

        for state in stream_agent(user_prompt=user_prompt, recursion_limit=recursion_limit):
            ui_state = merge_stream_state(ui_state, state)
            result = ui_state
            render_generation_view(ui_state, stage_flow_area, current_activity_area, dag_area)

        if result is None:
            raise RuntimeError("The agent did not return a final state.")

        progress.success("Generation complete.")
    except Exception as exc:
        progress.error(f"Generation failed: {exc}")


def render_app() -> None:
    configure_app()
    render_header()
    recursion_limit = render_sidebar()
    user_prompt, generate = render_prompt_form()

    if not generate:
        return

    if not user_prompt.strip():
        st.warning("Enter a prompt so the generator knows what to build.")
        return

    run_generation(user_prompt=user_prompt, recursion_limit=recursion_limit)
