import streamlit as st


st.title("Start a conversation", icon=":material/mail:")
st.caption("Confidential working draft · Prepared for internal planning")

st.markdown(
    "Share a tender, infrastructure requirement, or geospatial opportunity for an initial discussion."
)

with st.form("inquiry_form", clear_on_submit=True):
    name = st.text_input("Name")
    organization = st.text_input("Organization")
    email = st.text_input("Email")
    interest = st.segmented_control(
        "Primary interest",
        options=["Mining survey", "Infrastructure", "Environmental monitoring", "PPP opportunity", "Tender support"],
        default="Mining survey",
    )
    message = st.text_area("Requirement or tender context")
    consent = st.checkbox("I consent to this information being used to respond to my inquiry.")
    submitted = st.form_submit_button("Submit inquiry", icon=":material/send:", width="stretch")

if submitted:
    if not name.strip() or not organization.strip() or not email.strip() or not consent:
        st.error("Please complete your name, organization, email, and consent before submitting.", icon=":material/error:")
    elif "@" not in email or "." not in email:
        st.error("Please enter a valid email address.", icon=":material/error:")
    else:
        st.session_state.inquiry_submitted = True
        st.success(
            f"Thank you, {name}. Your {interest.lower()} inquiry is recorded for this session.",
            icon=":material/check_circle:",
        )

if st.session_state.inquiry_submitted:
    st.caption("For production delivery, connect this form to a secure CRM or email endpoint.")
