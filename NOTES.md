# Notes

- Broken: `min_years` read the max number (`nums[-1]`), `normalize_city` was case-sensitive on aliases, and `dedupe` was case-sensitive.
- Fixes: Used `min()` in `min_years`, lowercased alias lookups in `normalize_city`, and normalized company/title/city keys in `dedupe`.
- Backend: Added `search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py` (non-mutating, sorted newest first by `posted_on`).
- API & Frontend: Added `GET /jobs` and a mobile-first UI at `/` using Flask (`app.py`, `templates/index.html`) with Gunicorn for Render.
- Discarded: Avoided heavy frontend build tools; kept the UI as a single zero-dependency HTML template.
- Deployment: Configured for Render free tier (`gunicorn app:app`); verified locally via `pytest -q` and `python app.py`.
