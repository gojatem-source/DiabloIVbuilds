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

## Coverage — read this before calling it a four-source board

The counts in `builds.json` were verified by fetching each source
separately on 2026-12-06, against the live board snapshot fetched
2026-12-06T22:18:02Z (37 builds):

- **Mobalytics: 10 verified records** (7 S, 2 A, 1 B), each with its own
  Season 16 guide URL on mobalytics.gg; three guide pages were opened
  and verified.
- **D4Builds: 8 verified records** (7 S, 1 A) under its "Meta Builds"
  category, each with its own guide URL on d4builds.gg. Tier letters
  come from Rob2628's Season 16 tier list; the homepage itself lists
  these builds as "Meta Builds" without letters.
- **InfinityBuilds: 9 verified records** (3 S, 4 A, 2 B) from its
  Season 16 builds page, each with its own guide URL on
  infinitybuilds.gg.
- **Maxroll: 0 verified records.** A direct fetch returned only a stale
  crawl dated 2025-11-18 with no build names; a fresh-copy retry failed;
  the build-guides hub returned the same stale crawl with no guide
  links; and four targeted searches returned no maxroll.gg guide URL.
  Secondary summaries describing Maxroll's lists were not counted,
  because they are not Maxroll's own pages.

So this board is **partial coverage (3 of 4 sources)**: 27 verified
records before merging, shown as 19 display cards. Maxroll is named as
missing, with what was tried, and the 4 builds only Maxroll listed
(Firewall, Shield Charge, Stinger, Death Blow) are not on the board.
No build name, tier or guide URL was invented: every record links to
its own guide.

## Setup (repo already exists — upload the files, then enable Pages)

The public repository `gojatem-source/DiabloIVbuilds` already exists (created
2026-12-03) and already holds the Dec 3 snapshot of these files. The Muse
GitHub connector cannot push to it (`403 Resource not accessible by
integration`), so files go in through the GitHub web UI with the owner's
own session:

1. Upload the contents of this directory to the `main` branch (root of
   the repo, including the hidden `.github/` and `.nojekyll` files),
   replacing the older files.
2. Enable Pages: repository **Settings > Pages > Build and deployment >
   Deploy from a branch**, branch `main`, folder `/ (root)`. Save. The
   site then serves at
   `https://gojatem-source.github.io/DiabloIVbuilds/`. It may
   take a few minutes after the first deploy.
3. Optionally run the workflow once manually: **Actions > Daily builds
   coverage re-check > Run workflow**. Its result is recorded in
   `last-check.json`. Note: the gate currently fails because Mobalytics
   returns HTTP 403 to plain fetches and Maxroll's raw page exposes no
   build-guide links — see "Daily refresh and the gate" below. The
   failure is expected and keeps the verified snapshot untouched; do
   not treat a failed run as proof the sources changed.

## Daily refresh and the gate

`.github/workflows/refresh.yml` runs daily (07:09 America/Sao_Paulo) and
on manual dispatch. `scripts/refresh.py` re-fetches the three original
tier-list pages separately (D4Builds, Maxroll, Mobalytics), retries once,
and counts own-domain build/guide links on each page. InfinityBuilds was
added to the board by manual verification on 2026-12-06 and is not yet
covered by the automated re-check script. The gate requires at least one
such link from **every** source it checks; if any source returns zero,
the script exits without touching `builds.json`, so the previous verified
snapshot stays live. On a pass, only the verification timestamp and
re-check counts are updated — the human-verified build records are
preserved, because tier letters and guide details cannot be reliably
re-extracted from these JS-heavy pages in Actions.

## Sources

- D4Builds: https://d4builds.gg/
- Maxroll tier lists: https://maxroll.gg/d4/tierlists
- Mobalytics tier list: https://mobalytics.gg/diablo-4/tier-list
- InfinityBuilds: https://infinitybuilds.gg/en

Unofficial fan summary. Not affiliated with or endorsed by Blizzard
Entertainment, D4Builds, Maxroll, Mobalytics or InfinityBuilds. Diablo 4
is a game by Blizzard Entertainment.
