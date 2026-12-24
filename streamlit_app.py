import streamlit as st


st.set_page_config(
    page_title="GEOTechnoValley | B2G & PPP Strategy",
    page_icon=":material/public:",
    layout="wide",
)

if "tender_readiness" not in st.session_state:
    st.session_state.tender_readiness = {
        "Business registrations": False,
        "GeM and e-procurement registration": False,
        "Technical credentials dossier": False,
        "Quality and safety SOPs": False,
        "Drone operations documentation": False,
        "Financial eligibility evidence": False,
    }

if "roadmap_progress" not in st.session_state:
    st.session_state.roadmap_progress = {}

if "inquiry_submitted" not in st.session_state:
    st.session_state.inquiry_submitted = False

pages = [
    st.Page("app_pages/overview.py", title="Overview", icon=":material/home:", url_path="overview"),
    st.Page("app_pages/company.py", title="Company profile", icon=":material/domain:", url_path="company"),
    st.Page("app_pages/opportunities.py", title="Opportunities", icon=":material/satellite_alt:", url_path="opportunities"),
    st.Page("app_pages/business_model.py", title="Business model", icon=":material/account_tree:", url_path="business-model"),
    st.Page("app_pages/tender_readiness.py", title="Tender readiness", icon=":material/task_alt:", url_path="tender-readiness"),
    st.Page("app_pages/go_to_market.py", title="Go-to-market", icon=":material/trending_up:", url_path="go-to-market"),
    st.Page("app_pages/roadmap.py", title="90-day roadmap", icon=":material/timeline:", url_path="roadmap"),
    st.Page("app_pages/contact.py", title="Contact", icon=":material/mail:", url_path="contact"),
]

page = st.navigation(pages, position="top")
page.run()
