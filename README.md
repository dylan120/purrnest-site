# PurrNest Site

Zero-dependency static product, privacy, and support pages for **PurrNest: Focus & Relax**, including Morning alarm compatibility, local-data handling, 10 crafted material toys, and 32 photo scenes.

## Public paths

- `/` — product overview
- `/privacy/` — privacy policy
- `/support/` — support and purchase-restore guidance

## Preview and validate

```bash
python3 -m http.server 8080
python3 scripts/validate_site.py
```

Open `http://localhost:8080/`. The verified contact is `dylan120liu@gmail.com`, and the copyright notice is `© 2026 Dylan Liu`.

## Deployment

Publish this directory from a dedicated public repository over HTTPS. After deployment, verify all three public paths without authentication, then record the canonical URLs in `docs/AI_HANDOFF.md` and the PurrNest iOS release manifest before entering them in App Store Connect.
