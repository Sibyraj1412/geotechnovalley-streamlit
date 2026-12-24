import streamlit as st


st.title("Company at a glance", icon=":material/domain:")
st.caption("01 · Company profile")

col1, col2, col3 = st.columns(3)
with col1:
    with st.container(border=True, height="stretch"):
        st.markdown("#### GEOTechnoValley")
        st.write("Geospatial intelligence and drone-enabled survey services.")
        st.badge("Geospatial", color="blue")
        st.badge("Drone solutions", color="gray")
        st.caption("Legal entity and group structure: to be verified")

with col2:
    with st.container(border=True, height="stretch"):
        st.markdown("#### Core service lines")
        st.write(
            "Drone-based surveys, volumetric analysis, extended lease-area mapping, "
            "survey-grade GIS processing, and technical reporting."
        )

with col3:
    with st.container(border=True, height="stretch"):
        st.markdown("#### Initial market focus")
        st.write(
            "Tamil Nadu government departments and other state or local public bodies, "
            "infrastructure agencies, and public-sector undertakings."
        )

st.space("large")
st.subheader("Strategic narrative")
narrative, verification = st.columns([1.25, 0.75])
with narrative:
    st.markdown(
        "GEOTechnoValley is positioned to move from individual drone operations "
        "to a repeatable public-sector delivery partner. The value proposition "
        "combines field acquisition, coordinate discipline, GIS processing, "
        "quality assurance, and revision-controlled reporting."
    )
    st.markdown(
        "The target is not survey data alone. It is **decision-ready spatial evidence** "
        "that supports compliance, audit, monitoring, and project governance."
    )
with verification:
    st.warning(
        "Confirm company name, incorporation status, GST, PAN, Udyam eligibility, "
        "licenses, certifications, staff qualifications, equipment, and client references.",
        icon=":material/verified_user:",
    )
