import streamlit as st


st.title("Public-sector opportunities", icon=":material/satellite_alt:")
st.caption("02 · Make field operations measurable")

st.markdown(
    "Position the service as a practical government capability: accurate spatial evidence, "
    "repeatable monitoring, and clear audit trails."
)

cards = [
    ("Mining compliance", "Periodic drone surveys, lease-boundary documentation, volumetric assessments, and change comparison."),
    ("Infrastructure intelligence", "Corridor mapping, terrain models, progress measurement, and public-work documentation."),
    ("Environmental oversight", "Spatial records for inspections, land-use observation, waterbody monitoring, and field reporting."),
]

columns = st.columns(3)
for column, (title, text) in zip(columns, cards):
    with column:
        with st.container(border=True, height="stretch"):
            st.markdown(f"#### {title}")
            st.write(text)

st.space("medium")

problem, outcome = st.columns(2)
with problem:
    with st.container(border=True):
        st.markdown("#### Typical public-sector constraints")
        st.write("Manual site records")
        st.progress(88, text="Illustrative process-friction weight")
        st.write("Infrequent updates")
        st.progress(78, text="Illustrative process-friction weight")
        st.write("Scattered evidence")
        st.progress(92, text="Illustrative process-friction weight")
        st.caption("Illustrative design indicators only; not measured department performance.")

with outcome:
    with st.container(border=True):
        st.markdown("#### Proposed service outcomes")
        st.markdown(
            "- Time-stamped geospatial records\n"
            "- Repeatable survey methodology\n"
            "- Consistent review and audit deliverables\n"
            "- Change detection between survey cycles\n"
            "- Clear status visibility for authorized stakeholders"
        )
