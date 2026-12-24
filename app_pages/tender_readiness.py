import streamlit as st


st.title("Tender readiness", icon=":material/task_alt:")
st.caption("04 · Be bid-ready before the notice")

st.markdown(
    "Use each tender's eligibility conditions and technical specifications as the controlling checklist."
)

items = [
    ("Business registrations", "Incorporation or LLP records, PAN, GST, and Udyam if eligible."),
    ("GeM and e-procurement registration", "Seller profile, DSC, portal accounts, and renewal status."),
    ("Technical credentials dossier", "Work orders, completion certificates, methodology, and staff CVs."),
    ("Quality and safety SOPs", "Applicable ISO certification status and safety, QA, and data records."),
    ("Drone operations documentation", "Applicable DGCA, Drone Rules, aircraft, and pilot documentation."),
    ("Financial eligibility evidence", "Audited statements, turnover, solvency, EMD, and PBG capacity."),
]

for label, detail in items:
    current = st.session_state.tender_readiness.get(label, False)
    checked = st.checkbox(label, value=current, key=f"tender_{label}")
    st.session_state.tender_readiness[label] = checked
    st.caption(detail)

completed = sum(st.session_state.tender_readiness.values())
total = len(st.session_state.tender_readiness)
progress = completed / total

st.space("medium")
st.subheader("Readiness score")
st.progress(progress, text=f"{completed} of {total} work areas prepared")

if completed == total:
    st.success("All listed work areas are marked prepared. Final tender-specific verification is still required.", icon=":material/check_circle:")
else:
    st.info("Continue preparing the remaining work areas before bid submission.", icon=":material/pending:")
