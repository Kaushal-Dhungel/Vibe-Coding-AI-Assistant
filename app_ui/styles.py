import streamlit as st


APP_STYLES = """
<style>
.section-heading {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin: 0.4rem 0 0.7rem 0;
    font-size: 0.95rem;
    font-weight: 700;
    letter-spacing: 0.01em;
    color: #1e293b;
}
.section-heading::after {
    content: "";
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, rgba(37,99,235,0.30), rgba(148,163,184,0.08));
}
.panel-shell {
    border: 1px solid rgba(37, 99, 235, 0.14);
    border-radius: 16px;
    background: linear-gradient(180deg, rgba(255,255,255,0.97), rgba(248,250,252,0.98));
    box-shadow: 0 14px 32px rgba(15, 23, 42, 0.06);
    padding: 0.95rem 1rem;
}
.panel-scroll {
    overflow-y: auto;
    max-height: 340px;
}
.muted-panel {
    color: #64748b;
    font-size: 0.95rem;
}
.flow-wrap {
    display: flex;
    align-items: center;
    gap: 0.7rem;
    overflow-x: auto;
    padding-bottom: 0.1rem;
}
.flow-step {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    padding: 0.55rem 0.7rem;
    border-radius: 999px;
    border: 1px solid rgba(148, 163, 184, 0.24);
    background: rgba(248, 250, 252, 0.92);
    white-space: nowrap;
}
.flow-step.done {
    border-color: rgba(34, 197, 94, 0.28);
    background: rgba(240, 253, 244, 0.96);
}
.flow-step.active {
    border-color: rgba(37, 99, 235, 0.28);
    background: rgba(239, 246, 255, 0.96);
}
.flow-badge {
    width: 24px;
    height: 24px;
    border-radius: 999px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.8rem;
    font-weight: 700;
    background: #cbd5e1;
    color: white;
}
.flow-step.done .flow-badge {
    background: #16a34a;
}
.flow-step.active .flow-badge {
    background: #2563eb;
}
.flow-label {
    font-size: 0.9rem;
    font-weight: 700;
    color: #0f172a;
}
.flow-connector {
    min-width: 40px;
    height: 2px;
    border-radius: 999px;
    background: rgba(148, 163, 184, 0.25);
}
.flow-connector.done {
    background: linear-gradient(90deg, rgba(34,197,94,0.65), rgba(37,99,235,0.35));
}
.dag-wrap {
    padding-right: 0.45rem;
}
.dag-item {
    display: flex;
    align-items: center;
    gap: 0.8rem;
}
.dag-link {
    width: 2px;
    height: 18px;
    margin: 0.1rem 0 0.2rem 0.8rem;
    background: linear-gradient(180deg, rgba(34,197,94,0.26), rgba(148,163,184,0.18));
}
.dag-node {
    width: 30px;
    height: 30px;
    min-width: 30px;
    border-radius: 999px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.82rem;
    font-weight: 700;
    color: white;
    background: #cbd5e1;
    margin-top: 0.15rem;
}
.dag-item.done .dag-node {
    background: #16a34a;
}
.dag-item.active .dag-node {
    background: #2563eb;
    box-shadow: 0 0 0 8px rgba(37, 99, 235, 0.10);
}
.dag-card {
    flex: 1;
    padding: 0.72rem 0.82rem;
    border-radius: 12px;
    background: white;
    border: 1px solid rgba(148, 163, 184, 0.18);
}
.dag-item.active .dag-card {
    border-color: rgba(37, 99, 235, 0.24);
    box-shadow: 0 10px 26px rgba(37, 99, 235, 0.08);
}
.dag-item.done .dag-card {
    border-color: rgba(34, 197, 94, 0.20);
    background: rgba(240, 253, 244, 0.82);
}
.dag-file {
    font-weight: 700;
    color: #0f172a;
    font-size: 0.92rem;
}
.dag-detail {
    color: #334155;
    margin-top: 0.18rem;
    font-size: 0.88rem;
    line-height: 1.35;
}
.activity-panel {
    background: linear-gradient(135deg, rgba(239,246,255,0.96), rgba(255,255,255,0.98));
}
.activity-kicker {
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #2563eb;
    font-weight: 700;
}
.activity-title {
    margin-top: 0.35rem;
    font-size: 1.05rem;
    font-weight: 700;
    color: #0f172a;
}
.activity-detail {
    margin-top: 0.3rem;
    font-size: 0.92rem;
    color: #334155;
    line-height: 1.45;
}
</style>
"""


def apply_styles() -> None:
    st.markdown(APP_STYLES, unsafe_allow_html=True)
