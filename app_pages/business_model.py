import plotly.graph_objects as go
import streamlit as st


st.title("Commercial architecture", icon=":material/account_tree:")
st.caption("03 · Build a balanced revenue engine")

columns = st.columns(3)
offers = [
    ("Project contracts", "Competitive tenders, work orders, EPC or survey packages, and approved engagements.", "Milestone billing"),
    ("Monitoring subscriptions", "Periodic site updates and annual service agreements where procurement permits.", "Recurring revenue"),
    ("Data and advisory", "GIS analysis, volumetric reports, dashboards, documentation, and specialist consulting.", "Value-added"),
]
for column, (title, text, badge) in zip(columns, offers):
    with column:
        with st.container(border=True, height="stretch"):
            st.markdown(f"#### {title}")
            st.write(text)
            st.badge(badge, color="blue")

st.space("large")
st.subheader("Illustrative planning inputs")

year1 = st.session_state.get("year1", 60)
year2 = st.session_state.get("year2", 100)
year3 = st.session_state.get("year3", 160)

input1, input2, input3 = st.columns(3)
with input1:
    year1 = st.number_input("Year 1 planning revenue (₹ lakh)", min_value=0, value=year1, step=10, key="year1")
with input2:
    year2 = st.number_input("Year 2 planning revenue (₹ lakh)", min_value=0, value=year2, step=10, key="year2")
with input3:
    year3 = st.number_input("Year 3 planning revenue (₹ lakh)", min_value=0, value=year3, step=10, key="year3")

total = year1 + year2 + year3
growth = ((year3 / year1) ** 0.5 - 1) * 100 if year1 > 0 else 0
metric1, metric2, metric3 = st.columns(3)
metric1.metric("3-year planning total", f"₹{total:,} lakh")
metric2.metric("Illustrative Y1–Y3 CAGR", f"{growth:.1f}%" if year1 else "—")
metric3.metric("Collection planning range", "60–120 days")

figure = go.Figure()
figure.add_trace(go.Bar(
    x=["Year 1", "Year 2", "Year 3"],
    y=[year1, year2, year3],
    marker_color=["#56D3DD", "#568EFF", "#75E0B1"],
))
figure.update_layout(
    title="Editable planning targets (₹ lakh)",
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    margin=dict(l=20, r=20, t=60, b=20),
)
st.plotly_chart(
    figure,
    alt="Editable three-year planning revenue chart showing year 1, year 2, and year 3 targets.",
)

st.warning(
    "These values are editable planning placeholders, not company financials or forecasts.",
    icon=":material/warning:",
)
