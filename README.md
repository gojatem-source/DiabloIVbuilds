# Diablo 4 Builds Board

A public, read-only builds board for Diablo 4, Season 16 — Lord of Hatred,
hosted on GitHub Pages. Anyone with the Pages URL can open it — no login,
no Muse account needed.

## What it shows

`index.html` renders `builds.json`: build cards with class, tier/category,
skills (where the source page listed them), a short description, and a link
to each build's own guide on the source's site. Filters: class, tier,
source, and text search. The page also shows per-source verified counts,
the last-verified time, a tier explainer and a glossary.

## Coverage — read this before calling it a three-source board

The counts in `builds.json` were verified by fetching each source
separately on 2026-12-03:

- **Mobalytics: 5 verified records** (1 S, 4 A), each with its own
  Season 16 guide URL on mobalytics.gg.
- **D4Builds: 6 verified records** under its "Meta Builds" category, each
  with its own guide URL on d4builds.gg. D4Builds does not assign S/A/B
  letters on its homepage, so these are shown as "Meta", not as a tier
  letter.
- **Maxroll: 0 verified records.** A direct fetch returned only a stale
  crawl dated 2025-11-18 with no build names; a fresh-copy retry failed;
  and three searches returned no maxroll.gg guide URL. Secondary
  summaries describing Maxroll's lists were not counted, because they
  are not Maxroll's own pages.

So this board is **partial coverage (2 of 3 sources)** and says so on the
page. Maxroll is named as missing, with what was tried. No build name,
tier or guide URL was invented: every record links to its own guide.

## Setup (manual steps — the connector could not create the repository)

The GitHub connector returned `403 Resource not accessible by integration`
when creating the repository, so the repo must be created by the account
owner first:

1. On github.com, create a new **public** repository named
   `diablo-4-builds` under `gojatem-source` (no README, no .gitignore —
   this repo's files provide them). If that name is taken by unrelated
   work, use `diablo-4-builds-site` instead and update the Pages URL.
2. In the Muse GitHub App installation settings, make sure the new
   repository is selected (or "All repositories"), so the connector can
   push to it.
3. Push the contents of this directory to the `main` branch (root of
   the repo, including the hidden `.github/` and `.nojekyll` files).
4. Enable Pages: repository **Settings > Pages > Build and deployment >
   Deploy from a branch**, branch `main`, folder `/ (root)`. Save. The
   site then serves at
   `https://gojatem-source.github.io/diablo-4-builds/` (or
   `.../diablo-4-builds-site/` if the alternate name was used). It may
   take a few minutes after the first deploy.
5. Optionally run the workflow once manually: **Actions > Daily builds
   coverage re-check > Run workflow**. Its result is recorded in
   `last-check.json`. Note: the gate currently fails because Mobalytics
   returns HTTP 403 to plain fetches and Maxroll's raw page exposes no
   build-guide links — see "Daily refresh and the gate" above. The
   failure is expected and keeps the verified snapshot untouched; do
   not treat a failed run as proof the sources changed.

## Daily refresh and the gate

`.github/workflows/refresh.yml` runs daily (07:09 America/Sao_Paulo) and
on manual dispatch. `scripts/refresh.py` re-fetches the three tier-list
pages separately, retries once, and counts own-domain build/guide links
on each page. The gate requires at least one such link from **every**
source; if any source returns zero, the script exits without touching
`builds.json`, so the previous verified snapshot stays live. On a pass,
only the verification timestamp and re-check counts are updated — the
human-verified build records are preserved, because tier letters and
guide details cannot be reliably re-extracted from these JS-heavy pages
in Actions.

## Sources

- D4Builds: https://d4builds.gg/
- Maxroll tier lists: https://maxroll.gg/d4/tierlists
- Mobalytics tier list: https://mobalytics.gg/diablo-4/tier-list

Unofficial fan summary. Not affiliated with or endorsed by Blizzard
Entertainment, D4Builds, Maxroll or Mobalytics. Diablo 4 is a game by
Blizzard Entertainment.
