# Notes

- Broken: `min_years` read the max number (`nums[-1]`), `normalize_city` was case-sensitive on aliases, and `dedupe` was case-sensitive.
- Fixes: Used `min()` in `min_years`, lowercased alias lookups in `normalize_city`, and normalized company/title/city keys in `dedupe`.
- Backend: Added `search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py` (non-mutating, sorted newest first).
- API: Added `GET /jobs` in `app.py` using Flask (`city`, `q`, and optional `fresher_only` query params).
- Discarded: Skipped the frontend track per assignment scope (backend track only).
- Limitations: Not deployed to a live host; runs locally via `python app.py` and verified with `pytest -q`.
