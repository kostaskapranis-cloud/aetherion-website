# Aetherion website

Static site published by Netlify from this repo.

- Edit `index.html` (English base), then run `python3 scripts/build_langs.py` to rebuild `/el/` and `/tr/` (title, description, hreflang).
- `availability.json` is refreshed automatically by a scheduled task via `scripts/gen_availability.py`.
