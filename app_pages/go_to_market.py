import streamlit as st


st.title("Go-to-market", icon=":material/trending_up:")
st.caption("05 · Earn trust through proof")

st.markdown(
    "Government sales cycles reward compliance, documentation, delivery reliability, "
    "and credible references—not demonstrations alone."
)

left, right = st.columns(2)
with left:
    with st.container(border=True, height="stretch"):
        st.markdown("#### Department engagement")
        st.markdown(
            "- Map department functions and procurement calendars\n"
            "- Prepare a capability statement and sample report\n"
            "- Demonstrate a workflow using clearly labelled sample data\n"
            "- Follow formal procurement channels\n"
            "- Convert successful assignments into completion credentials"
        )
with right:
    with st.container(border=True, height="stretch"):
        st.markdown("#### Proof pack")
        st.markdown(
            "- Company profile and statutory documents\n"
            "- Equipment and operating methodology\n"
            "- Sample orthomosaic, DSM or DTM, contours, and volume report\n"
            "- Quality-control checklist and accuracy statement\n"
            "- Project schedule, team plan, and escalation matrix"
        )

st.space("large")
st.subheader("Government acquisition channels")

channels = [
    ("GeM and e-tenders", "Track relevant categories, notices, corrigenda, and eligibility conditions."),
    ("Empanelment", "Qualify for approved vendor or service-provider lists."),
    ("Pilot projects", "Demonstrate measurable outcomes through permitted pilots."),
    ("PPP opportunities", "Assess concession, service-fee, or revenue-share structures when invited."),
]
channel_columns = st.columns(4)
for column, (title, text) in zip(channel_columns, channels):
    with column:
        with st.container(border=True, height="stretch"):
            st.markdown(f"#### {title}")
            st.write(text)
