# Oxford-ZEISS Centre of Excellence, Bioimage Analysis Service

Source of the public site <https://oxford-zeiss-centre-of-excellence.github.io/>:
the bioimage analysis service, software, data infrastructure and HPC access of the
Oxford-ZEISS Centre of Excellence (OZCoE) and the Biophysical Immunology (BPI) Lab.

Python + Markdown only (MkDocs Material, managed by [pixi](https://pixi.sh)). No Node.js.

## Quick start

```bash
pixi run docs-serve      # live preview on port 8770
pixi run check           # everything CI runs: tests, data validation, strict build, content gate
pixi run install-hooks   # once per clone: run validation + content gate before each commit
```

## Where things live

| Path | What |
|---|---|
| `docs/` | Pages (Markdown). Inner pages use native Material components. |
| `data/*.yml` | Software catalogue and people. Rendered into cards by `main.py`. |
| `schemas/models.py` | Schema for `data/*.yml` (types, allowed values, required fields). |
| `overrides/` | The only custom templates: `home.html` and `partials/footer.html`. |
| `docs/stylesheets/bpi.css` | BPI palette and fonts, home hero, footer. |
| `scripts/check_public_content.py` | Public-content gate. |

### Add a tool

Add an entry to `data/software.yml` (the schema explains each field), then `pixi run check`.
Only list repositories that are already public. Tools that are not released yet use
`status: in-development` and must have no `repo` link (a public `docs` link is fine).

## Publishing rules (read before committing)

**Everything in this repository is public, including its git history.**

- Unpublished results, internal hostnames, unapproved hardware details and contacts never
  enter this repo, not even on a branch. Hardware pages are prepared in the private
  `bia-site-staging` repository and copied here only after the managers approve.
- `public: false` in `data/*.yml` means "cleared, but not featured yet". It is not a way
  to hide confidential information.
- The content gate fails on generic leak patterns. Specific sensitive terms are kept out
  of the repo: CI reads them from the `CONTENT_DENYLIST` Actions secret, and the local hook
  reads `.denylist.local` (gitignored, one term per line).

## Deployment

`.github/workflows/site.yml` checks every pull request (the built site is attached as an
artifact for review) and deploys `main` to GitHub Pages.
