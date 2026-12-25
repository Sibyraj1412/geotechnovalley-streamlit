# GEOTechnoValley B2G & PPP Strategy

A deployment-ready Streamlit website based on the GEOTechnoValley B2G and PPP strategy blueprint.

## Run locally

```powershell
& ".\.venv\Scripts\python.exe" -m streamlit run streamlit_app.py
```

Then open `http://localhost:8501`.

## Deployment

1. Push the project to a GitHub repository.
2. Open Streamlit Community Cloud.
3. Select the repository and set the main file to `streamlit_app.py`.
4. Use `requirements.txt` for dependencies.
5. Add secrets only if a backend or email integration is later added.

## Project structure

- `streamlit_app.py` — navigation entrypoint and shared session state
- `app_pages/` — website pages
- `.streamlit/config.toml` — dark GEOTechnoValley theme
- `requirements.txt` — Python dependencies
- `docs/GEOTechnoValley_App_Study_Guide.md` — purpose, page guide, technical format, limitations, and publishing workflow

## Content updates

Update page copy directly in the files under `app_pages/`. Verify company credentials, registrations,
certifications, staff qualifications, equipment, financial figures, and tender requirements before
external circulation.
