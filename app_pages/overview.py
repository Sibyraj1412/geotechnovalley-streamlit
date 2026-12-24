import json
from io import BytesIO

import streamlit as st
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


st.title("Mapping the future.", icon=":material/public:")
st.subheader("Delivering public value.")

st.markdown(
    "An investor- and tender-oriented growth blueprint for GEOTechnoValley: "
    "scaling drone-enabled surveying, geospatial intelligence, and digital "
    "monitoring into dependable government and PPP services."
)

primary, secondary = st.columns([1, 1])
with primary:
    st.page_link("app_pages/company.py", label="Explore company profile", icon=":material/domain:", width="stretch")
with secondary:
    st.page_link("app_pages/tender_readiness.py", label="Review tender readiness", icon=":material/task_alt:", width="stretch")

st.space("medium")

left, center, right = st.columns(3)
with left:
    st.metric("Public-sector focus", "B2G")
with center:
    st.metric("Delivery model", "Data-led")
with right:
    st.metric("Commercial aim", "Recurring")

st.space("medium")

st.subheader("Public-sector opportunity")
card1, card2, card3 = st.columns(3)
with card1:
    with st.container(border=True, height="stretch"):
        st.markdown("#### Mining compliance")
        st.write("Periodic drone surveys, lease-boundary records, volumetric assessment, and repeatable site comparisons.")
with card2:
    with st.container(border=True, height="stretch"):
        st.markdown("#### Infrastructure intelligence")
        st.write("Corridor mapping, terrain models, progress measurement, and geospatial documentation.")
with card3:
    with st.container(border=True, height="stretch"):
        st.markdown("#### Environmental oversight")
        st.write("Spatial evidence to support inspections, land-use observation, waterbody monitoring, and reporting.")

st.space("medium")
st.subheader("One accountable delivery pipeline")

steps = st.columns(4)
pipeline = [
    ("01 · Plan", "Scope and permissions", "TOR, boundary data, access, approvals, control points, and safety."),
    ("02 · Capture", "Field acquisition", "Qualified personnel, approved drone or DGPS methods, and survey controls."),
    ("03 · Process", "GIS and QA", "Coordinate validation, accuracy review, processing, and completeness checks."),
    ("04 · Deliver", "Report and archive", "Maps, volumes, evidence, metadata, and revision-controlled reports."),
]
for column, (number, title, text) in zip(steps, pipeline):
    with column:
        with st.container(border=True, height="stretch"):
            st.badge(number, color="blue")
            st.markdown(f"#### {title}")
            st.write(text)

st.space("medium")
st.info(
    "Planning discipline: Verify legal name, registrations, certifications, turnover, team strength, "
    "equipment inventory, project credentials, and funding requirements before tender or investor circulation.",
    icon=":material/info:",
)

st.space("medium")

def build_pdf() -> bytes:
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    pdf.setTitle("GEOTechnoValley | B2G & PPP Strategy")
    pdf.setFillColorRGB(0.027, 0.067, 0.122)
    pdf.rect(0, 0, width, height, fill=1, stroke=0)
    pdf.setFillColorRGB(0.337, 0.827, 0.867)
    pdf.setFont("Helvetica-Bold", 22)
    pdf.drawString(48, height - 70, "GEOTechnoValley")
    pdf.setFillColorRGB(0.933, 0.965, 1)
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(48, height - 105, "B2G & PPP Strategy")
    pdf.setFont("Helvetica", 10)
    text = pdf.beginText(48, height - 145)
    text.setLeading(16)
    lines = [
        "Strategic positioning",
        "",
        "Move from drone operator to trusted geospatial delivery partner",
        "for government and public-sector stakeholders.",
        "",
        "Priority services:",
        "- Mining compliance and volumetric assessments",
        "- Infrastructure corridor mapping and progress measurement",
        "- Environmental observation and spatial reporting",
        "",
        "Commercial channels:",
        "- GeM and public e-tenders",
        "- Departmental empanelment",
        "- Pilot projects",
        "- Eligible PPP opportunities",
        "",
        "Confidential working draft. Verify official requirements and",
        "company credentials before external circulation.",
    ]
    for line in lines:
        text.textLine(line)
    pdf.drawText(text)
    pdf.save()
    return buffer.getvalue()

download, export = st.columns([1, 1])
with download:
    st.download_button(
        "Download strategy PDF",
        data=build_pdf(),
        file_name="GEOTechnoValley_B2G_PPP_Strategy.pdf",
        mime="application/pdf",
        icon=":material/download:",
        width="stretch",
    )
with export:
    data = json.dumps(st.session_state.tender_readiness, indent=2)
    st.download_button(
        "Export readiness JSON",
        data=data,
        file_name="geotechnovalley_tender_readiness.json",
        mime="application/json",
        icon=":material/data_object:",
        width="stretch",
    )
