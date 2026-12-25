# GEOTechnoValley B2G & PPP Strategy App

## Study guide

**Purpose:** explain what the website is for, how it is organized, what each page does, how its interactive controls behave, and how the project is built and hosted.

**Live website:** https://geotechnovalley-app-bhyvj8vjfyj4crbk8rjsmd.streamlit.app/  
**Source repository:** https://github.com/Sibyraj1412/geotechnovalley-streamlit

> **Public visibility:** the Streamlit app and its GitHub repository are public. Do not put confidential business details, credentials, personal information, or secrets in the app or repository.

## 1. What this app is for

This app is a public-facing strategy website and lightweight planning aid for GEOTechnoValley’s business-to-government (B2G) and public-private partnership (PPP) positioning. It turns the source business-plan HTML into a navigable Streamlit site.

Its goals are to:

- Explain a proposed geospatial-services position for government, public infrastructure, and public-sector opportunities.
- Present possible service areas such as mining surveys, volumetric analysis, infrastructure mapping, and environmental monitoring.
- Organize procurement preparation, go-to-market actions, and a 90-day work plan.
- Let a visitor explore the strategy and download a short PDF summary.

It is **not** a verified company profile, tender submission system, live financial forecast, CRM, or official regulatory guidance. Company credentials, registrations, equipment, qualifications, project references, eligibility, and tender requirements must be independently verified before external use.

## 2. How to study the website

Recommended reading order:

1. **Overview** — understand the positioning, opportunity areas, delivery pipeline, and downloadable files.
2. **Company profile** — note which company details still require verification.
3. **Opportunities** — see how proposed geospatial services relate to public-sector needs.
4. **Business model** — review revenue channels and understand the sample financial inputs.
5. **Tender readiness** — use the checklist to identify preparation work.
6. **Go-to-market** — review suggested acquisition channels and bid proof materials.
7. **90-day roadmap** — follow the staged sequence from readiness to market activation.
8. **Contact** — inspect the inquiry form and understand its current limitations.

The top navigation changes pages. Page links on Overview provide shortcuts to the company profile and tender checklist.

## 3. Page-by-page guide

### Overview

Introduces the message “Mapping the future. Delivering public value.” It summarizes the B2G focus, public-sector service opportunities, and a four-stage delivery sequence:

1. Plan scope, permissions, control points, and safety.
2. Capture field data using appropriately qualified staff and approved methods.
3. Process GIS data and perform quality checks.
4. Deliver maps, measurements, evidence, metadata, and controlled reports.

The page also offers a strategy-summary PDF and an export of the current tender-checklist values as JSON.

### Company profile

Provides a concise company overview, service-line summary, and initial market focus. It explicitly flags the legal entity and other facts as items to verify. Use this page as a content checklist, not as evidence that any listed registration or capability is already held.

### Public-sector opportunities

Groups potential use cases into mining compliance, infrastructure intelligence, and environmental oversight. The process-friction bars are **illustrative visual elements**, not department measurements or research results. Proposed outcomes are framed as potential service outcomes, not guaranteed performance.

### Business model

Describes three possible revenue channels: project contracts, recurring monitoring where procurement permits, and data/advisory services. The three annual revenue inputs can be edited in the page and are used to calculate the displayed total, illustrative CAGR, and bar chart.

The defaults (₹60 lakh, ₹100 lakh, and ₹160 lakh) are **sample planning placeholders only**. They are not company revenue, a forecast, a target commitment, or an investment representation. The collection range is also illustrative; actual contract terms control.

### Tender readiness

Contains six preparation areas: registrations, procurement profiles, technical credentials, quality and safety, drone-operation documents, and financial eligibility evidence. Checking a box recalculates the completion count and progress bar.

The checklist is not linked to any procurement portal and does not determine eligibility. Every bid must be checked against its own official notice and applicable rules.

### Go-to-market

Suggests department research, formal procurement engagement, capability materials, sample technical reports, and acquisition channels such as GeM/e-tenders, empanelment, pilots, and invited PPP opportunities. These are strategic suggestions, not evidence that an opportunity exists or that a department has endorsed the company.

### 90-day roadmap

Organizes suggested milestones into three periods: days 1–30 (foundation), 31–60 (market activation), and 61–90 (conversion and scale). The checkboxes let a visitor track work during the current Streamlit session.

### Contact

Collects name, organization, email, inquiry type, context, and consent. The current version only validates required fields and email shape, then displays a confirmation. It does **not** send an email, save a lead to a database, or notify GEOTechnoValley.

## 4. Project format and code map

The app is built as a Python Streamlit multipage application:

```text
streamlit_app.py                 App entrypoint, navigation, shared session state
app_pages/
  overview.py                    Landing page, summary PDF and JSON export
  company.py                     Company profile and verification reminders
  opportunities.py               Public-sector use cases
  business_model.py              Revenue channels and editable sample inputs
  tender_readiness.py            Tender-preparation checklist
  go_to_market.py                Sales approach and acquisition channels
  roadmap.py                     90-day milestone tracker
  contact.py                     Inquiry form and validation
.streamlit/config.toml           Dark navy/cyan theme configuration
requirements.txt                 Python package dependencies
README.md                        Short developer setup and deployment notes
docs/GEOTechnoValley_App_Study_Guide.md   This guide
.gitignore                       Excludes local environment/cache files
```

### Main technical pieces

- **Streamlit** provides pages, navigation, forms, buttons, input controls, and interactive reruns.
- **Session state** holds checklist, roadmap, and form state for the current browser session. It is not durable storage.
- **Plotly** renders the editable illustrative revenue bar chart.
- **ReportLab** generates the one-page strategy summary PDF in memory when the visitor clicks download.
- **JSON** is used to export the six tender-readiness booleans; it does not contain a complete copy of the site strategy.
- **GitHub** stores the source code. Streamlit Community Cloud builds and runs the app from the repository’s `main` branch.

## 5. What happens when someone interacts

Streamlit reruns the relevant Python page when a user changes most controls. State values in `st.session_state` are used to restore checkbox or planning inputs during that session. A new session, app restart, or some navigation/session changes can clear those values.

Downloads are generated by the app when requested:

- The PDF is a short static summary, not a full export of every site page.
- The JSON file represents checklist completion values only.

The inquiry form is currently a front-end demonstration. Do not expect real inquiries to reach an inbox.

## 6. Important terms

- **B2G:** business-to-government sales and services.
- **PPP:** public-private partnership; a contractual structure involving a public authority and a private party.
- **GIS:** geographic information system, used to manage, analyze, and present spatial data.
- **DGPS/GNSS:** positioning methods used to establish survey locations/control; required methods depend on the assignment.
- **DSM/DTM:** digital surface/terrain models derived from spatial data.
- **GeM:** Government e-Marketplace, an Indian public procurement platform. Applicability and vendor requirements must be checked officially.
- **EMD/PBG:** bid security and performance security instruments where required by a tender.
- **CAGR:** compound annual growth rate. The app’s value is a mathematical result from editable sample inputs, not a business forecast.

## 7. Current boundaries and recommended next steps

Before using this as an operational business tool:

1. Verify and approve public copy, and remove any sensitive or confidential details.
2. Replace illustrative planning figures with approved assumptions or remove them.
3. Connect the inquiry form to an authorized secure CRM/email endpoint and define retention/consent handling.
4. Add durable storage and user access controls if checklist or roadmap progress must persist between sessions or users.
5. Review the PDF wording/layout and expand it if a full capability statement is required.
6. Have a qualified procurement/regulatory reviewer confirm tender and drone-rule references.
7. Test the actual live app after material updates.

## 8. Editing and publishing updates

Edit page content in the corresponding `.py` file under `app_pages/`. Update visual theme values in `.streamlit/config.toml`; update Python packages in `requirements.txt` only when dependencies change.

After review, commit and push changes to the repository’s `main` branch. Streamlit Community Cloud watches the configured GitHub branch and rebuilds the app when new commits arrive. Check the Cloud app logs if a build fails.

For local development, create/use a Python environment, install dependencies from `requirements.txt`, then run:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

The public deployment is hosted at the live website link above. Localhost is only for development on the developer’s own machine.
