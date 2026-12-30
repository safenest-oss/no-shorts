# Project guide for AI assistants and contributors

This file gives any coding assistant (GitHub Copilot, Claude, others) the context needed to work on No Shorts. Humans may find it useful too.

## What this is

No Shorts is a Chrome extension (Manifest V3) that removes YouTube Shorts. It is the first project of **SafeNest** (`safenest-oss` on GitHub), a collection of small open source tools that protect children online (ages 5-18). The main audience is non-technical parents.

## Principles (do not break these)

- **Privacy first:** no tracking, telemetry, accounts, remote code or network requests. Request no extra permissions.
- **Small and readable:** parents and reviewers should be able to understand the code.
- **Age-aware protection:** strict for young children, lighter for teenagers.
- **Honest limits:** document what the tool cannot do (e.g. a child can disable an extension).
- **Transparency:** open source (MIT), public decisions and roadmap in GitHub issues, plain-language docs for non-technical parents, sources for every claim we make.
- **Community first:** small tools anyone can understand, fork and improve; welcome contributions, reviews and recommendations; credit contributors.
- **Safety and education:** protect children and teenagers online and help families talk about it. Teach, don't scare.
- **Security by design:** least privilege, minimal dependencies, no collected data, responsible disclosure via SECURITY.md. Innovate carefully: new ideas must not weaken privacy or security.
- **Funding later, trust now:** build good products and a community first. Any future funding (investors, sponsors, partner organisations) must not compromise the principles above, especially privacy and openness.

## Branching and releases

- `main` is always what is released (the Chrome Web Store version and the latest GitHub release). Never commit directly to it once branch protection is on.
- `develop` is the integration branch. Branch from it: `feat/<topic>`, `fix/<topic>`, `docs/<topic>`, then open a pull request into `develop`.
- Release: open a pull request `develop` -> `main`, bump `version` in `manifest.json`, merge, then publish a GitHub release tagged `v<version>` with **Target: `main`** (the default branch is `develop`, so pick `main` explicitly in the release form). The workflow builds the install and Safari zips. Upload the store zip (`scripts/build-store.sh`) to the Chrome Web Store.
- Urgent fix of a released version: branch from `main` (`fix/<topic>`), pull request into `main`, then merge `main` back into `develop`.
- Use Conventional Commits. Commits are authored by the repo owner (see below).

## Layout

| Path | Purpose |
|---|---|
| `manifest.json` | Extension manifest. `version` must match the release tag (`v` + version) |
| `content.css` | Hides Shorts UI. **One selector per rule on purpose**, so one unsupported selector cannot drop the rest |
| `content.js` | Redirects `/shorts/ID` to `/watch?v=ID` and hides Shorts by link and visible text (fallback when YouTube renames elements) |
| `installer/` | Step-by-step guides for parents: `START-HERE.html` (English) and `START-TUTAJ.html` (Polish); Safari versions in `installer/safari/`. Keep them in sync |
| `scripts/build-store.sh` | Builds `dist/no-shorts-store-vX.Y.Z.zip` for the Chrome Web Store dashboard (manifest at the zip root) |
| `store/LISTING.md` | Texts, permission justifications and checklist for the Chrome Web Store listing |
| `PRIVACY.md` | Privacy policy (its URL is used in the store listing) |
| `scripts/build-safari.sh` | Builds `dist/no-shorts-safari-vX.Y.Z.zip` (guides + a folder to load as a temporary extension in Safari on macOS) and checks Apple's 112-character limit on the manifest description |
| `docs/safari-test.md`, `docs/safari-test.pl.md` | How to test the extension in Safari on a Mac. Keep them in sync |
| `scripts/build-release.sh` | Builds `dist/no-shorts-vX.Y.Z.zip` (guides + extension folder) |
| `.github/workflows/release.yml` | When a GitHub release is published, builds both install zips and attaches them |
| `.github/workflows/test.yml` | Runs both tests below on every pull request to `develop` and `main` |
| `tests/` | `e2e.py`: end-to-end test with Playwright against a simplified mock of YouTube. `check_manifest.py`: fails if `manifest.json` asks for a new permission or page |

## Installing on a child's profile

Chrome profiles supervised with Google Family Link block loading unpacked extensions (Developer mode is locked) and only allow extensions from the Chrome Web Store, so the store version is required for the main use case. Keep the guides and READMEs consistent with this.

## How YouTube works (gotchas)

- YouTube is a single-page app: navigation does not reload the page, so listen to `yt-navigate-*` events and use a `MutationObserver`.
- Home feed Shorts are `richSectionRenderer` > `richShelfRenderer` > `shortsLockupViewModel`. In the DOM they are wrapped in `ytd-rich-section-renderer`, so hide the whole section, not only the items.
- The sidebar data is loaded separately from the page source, so its markup can only be checked in the live DOM (DevTools).
- YouTube changes markup often. Prefer link- and text-based detection over element names.

## Testing

```
pip install playwright && playwright install chromium
python3 tests/check_manifest.py
python3 tests/e2e.py
```

The mock page (`tests/mock-youtube.html`) is a simplification. A passing test does not prove the live site is covered, so verify fixes on youtube.com and add the new case to the mock.

## Release process

1. Bump `version` in `manifest.json`
2. Merge to `main`
3. On GitHub: Releases -> Draft a new release -> new tag `vX.Y.Z` -> Publish. The workflow attaches the zips.

## Conventions

- Commits: Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`, `ci:`) in English, imperative mood
- Authorship: commits are authored by the repository owner. AI assistants must not add themselves as author or add `Co-Authored-By` trailers
- Code, README and issues in English. Guides for parents in Polish and English
- Keep pull requests small and focused; describe how you tested

## Open work

See the GitHub issues. Current themes: mobile support (Firefox for Android, parental-controls guide, Chrome/iOS research), age-profile popup with on/off toggle, channel allow-list, publishing to the Chrome Web Store (privacy policy, store listing, graphics).
