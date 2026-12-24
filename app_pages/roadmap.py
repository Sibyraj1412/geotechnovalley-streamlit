import streamlit as st


st.title("90-day roadmap", icon=":material/timeline:")
st.caption("09 · Move from capability to contract")

st.markdown("Tick milestones as they are completed. Adapt dates to active tender windows and department processes.")

phases = [
    (
        "01–30",
        "Foundation and readiness",
        [
            "Verify entity, GST, Udyam, and procurement registrations",
            "Assemble credentials and project evidence",
            "Finalize service catalogue and rate-card logic",
            "Create sample mining report and QA SOP",
        ],
    ),
    (
        "31–60",
        "Market activation",
        [
            "Map priority departments and tender categories",
            "Build a tender and empanelment tracker",
            "Conduct compliant capability presentations",
            "Submit qualified bids or pilot proposals",
        ],
    ),
    (
        "61–90",
        "Conversion and scale",
        [
            "Complete bid clarifications and technical demos",
            "Secure an award or empanelment where feasible",
            "Mobilize delivery team and project controls",
            "Review margin, cash flow, and pipeline",
        ],
    ),
]

phase_columns = st.columns(3)
all_items = []
for column, (number, title, items) in zip(phase_columns, phases):
    with column:
        with st.container(border=True, height="stretch"):
            st.badge(number, color="blue")
            st.markdown(f"#### {title}")
            for index, item in enumerate(items):
                key = f"{number}_{index}"
                all_items.append(key)
                st.session_state.roadmap_progress.setdefault(key, False)
                st.session_state.roadmap_progress[key] = st.checkbox(item, value=st.session_state.roadmap_progress[key], key=f"roadmap_{key}")

completed = sum(st.session_state.roadmap_progress.get(key, False) for key in all_items)
progress = completed / len(all_items)

st.space("medium")
st.subheader("Execution progress")
st.progress(progress, text=f"{completed} of {len(all_items)} milestones completed")
