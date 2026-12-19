# AGENTS.md — how to update this site

You are an AI agent asked to **add or update a paper** on James D. Paron's
research site. This file gets you up to speed. Read it fully, then follow the
procedure. **When something is ambiguous, ask the user — don't guess.**

## What this repo is

`jamesparon.github.io` is a machine-readable, search- and LLM-discoverable index
of James Paron's working papers, live at <https://jamesparon.github.io/>. The
goal is to **maximize discoverability** (Google, Google Scholar, AI crawlers)
while keeping **jamesparon.com** as the human landing page. Each paper's **PDF is
the definitive version**; the site links to it and funnels humans to jamesparon.com.

## Architecture — two stages

1. **`tex_to_content.py`** (runs LOCALLY; needs `sources/` + `pandoc`): converts
   each paper's final LaTeX manuscript → `content/<slug>.md` (text with math in
   TeX math mode, for LLMs) + `content/<slug>.html` (MathJax, for the page). It
   **verifies the output against the paper's PDF** (word overlap).
2. **`build.py`** (runs LOCALLY and in CI; needs neither sources nor pandoc):
   reads `papers.yaml` + `content/` + `pdfs/` → `site/`. Uses the PDF only for
   the abstract. Also emits BibTeX, OG preview images, sitemap, robots.txt, llms.txt.

Helpers: **`gen_supplement_bib.py`** fills citations missing from a paper's `.bib`
using its PDF reference list. **`check.py`** is the one-command health check.
Deploy: push to `main` → GitHub Actions builds and deploys to Pages.

## Hard rules — do not violate

- **Content comes from the FINAL manuscript `.tex`, verified against the final
  PDF** (word overlap should be ≥ ~0.8). The `.tex` must be the one that compiles
  to the posted PDF — **never** slides, notes, code, or older/other versions.
- **If the `.tex` doesn't match its PDF** (low overlap, or the tex has
  sections/citations the PDF lacks), **STOP and ask the user** which version is
  authoritative and whether they'll post an updated PDF.
- `sources/` and `*.zip` are **git-ignored and never deployed**. `content/`,
  `pdfs/`, `bib_supplements/`, `papers.yaml` **are committed**.
- Preserve legacy PDF URLs (`legacy_pdf` in papers.yaml) so old links don't break.

## Setup (once per machine)

```bash
python3 -m venv .venv
./.venv/bin/pip install -r requirements.txt
brew install pandoc     # macOS; or: sudo apt-get install pandoc  (only tex_to_content.py needs it)
```

## How the user uploads files

For each paper, the user drops a folder `sources/<slug>/` containing the **final
PDF**, the **main `.tex` + all its `\input` files** (unzipped, structure
preserved), and the **`.bib`**. Optionally also the main tex's **`.aux`** from the
build that made the PDF (plus the `.aux` of any `\externaldocument`, e.g. an online
appendix): then equation/section/table references print with the PDF's numbers
and displayed equations carry `\tag{n}`. Without it, pandoc leaves equation
references blank ("Equation  shows"). See `sources/README.md`.

## Procedure: add or update a paper

1. **Identify the paper + slug.** Keep existing slugs stable (see papers.yaml).
   In `sources/<slug>/`, find the main manuscript `.tex`: it has `\documentclass`
   or `\begin{document}` and its `\title` matches the PDF. **If there are several
   candidates or versions, ask the user which is final.**
2. **Place the PDF** in `pdfs/` and set `pdf` + `legacy_pdf` in papers.yaml.
3. **Edit `papers.yaml`** for the paper:
   - Metadata: `title`, `authors` (order matters), `date` (ISO) + `date_display`,
     `keywords`, `jel`, `status` (`working` or `forthcoming`), `venue` (if
     forthcoming), `pdf`, `legacy_pdf`.
   - `tex_dir`: the folder under `sources/` that **contains** the main tex
     (e.g. `sources/<slug>` or `sources/<slug>/paper`).
   - `tex_main`: the main tex filename, relative to `tex_dir`.
   - `supplements` (optional): extra PDFs linked from the paper (e.g. a
     codebook), each `{label, pdf: pdfs/<file>.pdf, file: <name>.pdf}`. Served
     at `papers/<slug>/<file>` with a button on the paper page and a link on the
     home page; no full text is extracted.
   - Home-page order = papers.yaml order; working papers list first, then a
     Publications section (papers with `status: forthcoming`).
4. **Convert:** `./.venv/bin/python tex_to_content.py <slug>`
   - Confirm printed `overlap` ≥ ~0.8 and `rawcite` = 0. **Low overlap ⇒ wrong or
     mismatched .tex — investigate or ask the user.**
5. **Unresolved citations** (`rawcite` > 0, i.e. `**key?**` in `content/<slug>.md`)
   mean the paper cites keys not in its `.bib` (often a shared master `.bib` that
   wasn't uploaded):
   - `./.venv/bin/python gen_supplement_bib.py <slug>` — parses the PDF reference
     list into `bib_supplements/<slug>.bib`.
   - It prints UNMATCHED keys; add those by hand to `bib_supplements/<slug>.bib`
     (they're usually well-known papers you can identify from context/the PDF).
   - Re-run `tex_to_content.py <slug>` until `rawcite` = 0.
6. **Verify:** `./.venv/bin/python check.py` → must end with **`✅ ALL CHECKS PASSED`**.
7. **Eyeball** `site/index.html` and `site/papers/<slug>/index.html`: math renders,
   citations are author-year, tables/text read cleanly.
8. **Deploy** (below).

## When to ASK the user (don't guess)

- Multiple `.tex` candidates/versions → which is the final manuscript.
- `.tex` doesn't match the PDF (low overlap, or tex has content the PDF lacks).
- Citations missing from the `.bib` and no shared/master `.bib` provided → OK to
  fill from the PDF, or do they have the bib?
- Metadata you can't infer: author order, status (working/forthcoming/published)
  and venue, keywords/JEL not in the PDF.
- Whether an upload is a NEW paper or an UPDATE to an existing slug.

## Deploy

```bash
git add papers.yaml pdfs/ content/ bib_supplements/   # sources/ is git-ignored
git commit -m "feat: add/update <paper>"
git push origin main
```

GitHub Actions ("Build and deploy site") builds + deploys. Watch it:
`gh run watch <run-id> --exit-status`.

**Transient deploy failures are common and are GitHub's fault, not the site's.**
If the **build** job succeeds but the **deploy** job fails with "Deployment
failed, try again later" (or gets stuck at "syncing_files"), just re-run it:
`gh run rerun <run-id> --failed`. It goes through on retry.

Verify live: `curl -s -o /dev/null -w "%{http_code}\n" https://jamesparon.github.io/papers/<slug>/`

## Known gotchas (handled in the pipeline; watch for new variants)

- **apacite `\citeA`/`\citeN`** → pandoc silently drops them (blank citations).
  `fix_tex` maps them to `\citet`. New citation macros → add to `fix_tex`.
- **Shared master `.bib`/macros** (e.g. `../../../shared/latex/jwstyle.tex`) may
  not be uploaded → citations/macros stay raw. Ask for the shared file, fill from
  the PDF (`gen_supplement_bib.py`), or add MathJax macros in `templates/paper.html`.
- **`tabularx`/`tabu`/`\resizebox` tables** are normalized in `fix_tex`
  (`_normalize_tables`, `_unwrap_n`). New table wrappers → extend those.
- **Custom layout macros can hang pandoc.** A paper macro that wraps `\input`
  with TeX arithmetic (e.g. wealth-of-stagnation's recursive `\fullwidthtable`)
  makes pandoc expand forever and eat memory. List such macros in
  `INPUT_WRAPPERS` (inlined like `\input`); rewrite other figure-layout macros
  in `fix_tex` with `_replace_macro`. `pandoc()` times out after
  `PANDOC_TIMEOUT` seconds instead of hanging.
- **Custom column types** (`\newcolumntype{Y}{...}` used in `tabular`) make
  pandoc drop the table and leave its `\ref` unnumbered ("Table presents…");
  `_normalize_tables` maps them to `c`.
- **`\autoref`/`\cref`/`\Cref`** print only with their name ("Figure 3") when the
  main `.aux` is uploaded; without it pandoc gives a bare "3" or a blank.
- **Tables can vanish silently** (`\makebox` wrappers, `@{}` in `\multicolumn`
  are handled; overlap stays high either way). Compare the count of `<table` in
  `content/<slug>.html` with `\begin{table}` in the tex.
- **`algorithm`/`algorithmic` boxes** become a titled nested list (`_algorithms`);
  pandoc alone drops their titles and loop conditions.
- **natbib `\cite`** is textual ("Hoover (1941)"), so `fix_tex` maps it to `\citet`.
- **Path macros in `\input`** (`\newcommand{\alarpath}{../experiment/}` then
  `\input{\alarpath tables/x.tex}`) are expanded by `flatten`; the files must be
  uploaded at that relative path.
- **Stale PDF builds.** A PDF compiled without the right shared `.bib` or without
  an online appendix's `.aux` prints "(?)" and "??". Check the final PDF for these
  (`pdftotext paper.pdf - | grep -c '??'`) and ask the user before publishing it.
  Also check the shared `.bib` is the version the PDF was built with.
- **Never use robots.txt to hide duplicate URLs** (legacy root PDFs, `index.md`).
  Google may index a disallowed URL without its content ("Indexed, though
  blocked by robots.txt"), and it warns against robots.txt for canonicalization.
  Search Console's "Duplicate without user-selected canonical" on those URLs is
  not an error: Google serves the canonical copy. The sitemap lists only
  canonical URLs (no legacy PDFs, no `index.md`); that's the duplicate signal
  GitHub Pages allows. See `write_robots`.
- **MathJax loads on first interaction** (scroll, tap, mouse move, key), with
  `ui/lazy`. Typesetting ~2,000 equations at page load made Google's renderer
  fail ("Something went wrong" in URL Inspection and the Rich Results Test), so
  Request indexing failed for the biggest papers. Google doesn't interact, so it
  indexes the TeX as text. Don't switch back to loading at page load. Plain lazy
  mode alone isn't enough: off-screen math becomes empty placeholders in the
  page Google renders. See `templates/paper.html`.
- **Figure images are not published** (only captions); the PDF is authoritative.
- **`sources/` is deleted after each update.** You can only regenerate a paper's
  content by re-uploading its sources. To fix a small committed-content artifact
  without sources, edit `content/<slug>.{md,html}` directly, then run `check.py`.

## File map

| Path | Role |
|------|------|
| `papers.yaml` | Metadata + manuscript paths — **the file you edit per paper** |
| `tex_to_content.py` | LaTeX → `content/` (local; needs pandoc + sources) |
| `gen_supplement_bib.py` | PDF reference list → `bib_supplements/<slug>.bib` |
| `build.py` | `content/` + `papers.yaml` → `site/` (local + CI) |
| `check.py` | Health check (rebuild + verify) |
| `templates/`, `static/style.css` | Jinja2 templates + styles |
| `content/` | Committed LaTeX-derived text (`.md` TeX math, `.html` MathJax) |
| `bib_supplements/` | Committed PDF-derived citation fills |
| `pdfs/` | Final PDFs (definitive; source of the abstract) |
| `sources/` | Raw uploads — git-ignored, never deployed |
| `.github/workflows/build.yml` | CI build + deploy |
