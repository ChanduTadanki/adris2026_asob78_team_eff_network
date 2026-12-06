# ADRIS PhD Research Wiki

This vault is a personal research wiki, built in the spirit of Karpathy's LLM-wiki idea: drop source material in, get an interlinked note graph out.  

## Workflow

- New source files (PDFs, or symlinks to PDFs kept in the user's external archive) appear in `sources/`.
- Check `.processed.log` for filenames already handled — never reprocess a file that's already listed. 
- For each unprocessed source: 
  1. Read it.
  2. Write a summary note in `summary/` using the **research-paper template** below, with `type: summary` frontmatter (see "Frontmatter properties" below). Filename must match the source filename exactly, with the extension(s) replaced by `.md` (e.g. source `2026-07-14a_Shared_Leadership_Rose2021_P323.pdf.lnk` → `summary/2026-07-14a_Shared_Leadership_Rose2021_P323.md`). This keeps a 1:1 audit trail back to the source file.
  3. If the paper contains figures that carry conceptual weight (a proposed model/framework diagram, a process/mechanism schematic, a moderation/mediation path diagram) — as opposed to routine statistical output like scree plots or correlation tables — extract those specific figures as images into `summary/assets/<source-name>_figN.png` using **`scripts/extract_figure.py`** (see below) and embed them in the summary under a "Key Figures" section with a one-line caption. Don't extract every figure/table indiscriminately — only ones that convey the paper's conceptual structure at a glance.
  4. Extract 3-10 atomic concepts (one idea per note — not one note per paper).
  5. For each concept, create or update a note in `notes/`, named after the concept with spaces replaced by underscores (e.g. `notes/Psychological_Safety.md`), with `type: concept` frontmatter (see "Frontmatter properties" below).
  6. Link the note to related existing notes using `[[Wikilink]]` syntax — search `notes/` for related concepts before creating a new one, to avoid near-duplicates.
  7. Add a short "Source" line at the bottom of the concept note, linking to its `summary/` note (use the summary filename without `.md`, e.g. `[[2026-07-14a_Shared_Leadership_Rose2021_P323]]`).
  8. If the concept is a new top-level topic, add a link to it under the "Topics" section of `index.md`.
  9. Append the source filename to `.processed.log`.
  10. Regenerate the link-metrics dashboard: `python scripts/compute_link_metrics.py`. Do this once at the end of a whole ingestion batch (not after every single source), since it's cheap to rerun and only the final state matters.

## Research-paper summary template (for `summary/`)

```markdown
# <Paper Title>

**Citation:** Full citation (authors, year, title, journal, volume/issue, pages, DOI if present)

**Research question / purpose:** What the paper set out to answer.

**Theoretical framework:** The model(s) or theory the paper is grounded in (name it, don't re-derive it).

**Method:** Design (experimental / quasi-experimental / survey / conceptual review), sample (N, composition, context), key measures/instruments used.

**Key findings:** Bullet list — the results that actually matter, including any null/unsupported hypotheses (these are often as important as the confirmed ones for a lit review).

**Key figures:** Any conceptually important diagrams (model/framework figures, process schematics), embedded as images from `summary/assets/`, each with a one-line caption. Omit this section if none qualify.

**Limitations:** As stated by the authors, or evident from the design (sample, generalizability, self-report bias, etc.).

**Relevance to my research:** Leave this section for me to fill in by hand — don't auto-generate it. This is where I note how the paper connects to my dissertation's argument.

**Feeds into:** `[[Wikilink]]` to each concept note this source contributed to.
```

## Figure extraction (`scripts/extract_figure.py`)

Use this script for the figure-extraction step above instead of writing one-off PDF code. It requires `pymupdf` (`pip install pymupdf` — install once if missing, it's a normal local dependency, not a system change).

Workflow:
1. `python scripts/extract_figure.py find "<pdf path>"` — lists every page mentioning "Figure"/"Fig." in its text, to locate the page a numbered figure lives on. (Vector-drawn diagrams don't show up via image detection, so text search is the reliable way to find them — don't bother checking `page.get_images()` first.)
2. `python scripts/extract_figure.py render "<pdf path>" <page> "<preview.png>"` — renders that full page with no crop, so you can view it (e.g. via the Read tool) and eyeball the figure's bounding box in PDF points.
3. `python scripts/extract_figure.py render "<pdf path>" <page> "summary/assets/<name>_fig1.png" --rect x0,y0,x1,y1 --zoom 4` — re-renders cropped to just the figure at high resolution. Check the crop by reading the output image; widen the rect and re-run if anything got clipped (e.g. a node/label cut off at an edge).

**Only fall back to writing new extraction code if this script actually fails** — a stack trace, an unsupported/corrupted PDF, a missing dependency it can't resolve, or a page structure it can't handle (e.g. it wasn't built to do OCR on scanned image-only pages). A crop rect being wrong on the first try is not a script failure — that's expected trial-and-error; just re-run `render` with adjusted numbers. If you do end up needing genuinely new logic to handle a failure, add that capability into `extract_figure.py` itself rather than writing a throwaway script elsewhere, so the fix accumulates instead of being re-derived next time.

## Link-metrics dashboard (`scripts/compute_link_metrics.py`)

`Dashboard.md` (vault root) is an auto-generated table showing, for every note in `notes/`, how many `[[wikilinks]]` it has to/from other concepts versus to/from paper summaries in `summary/` (`in_c`/`out_c`/`in_p`/`out_p`/`total`). It's a first-pass filter for identifying which concepts are genuinely central (heavily cross-referenced by other concepts) versus genuinely well-evidenced (cited by many independent papers) versus both — useful when scoping a paper topic out of the vault. `Team_Effectiveness` is the deliberate mega-hub and its numbers are structurally inflated; don't read it as a "candidate topic" signal the way other rows are.

Regenerate it with:
```
python scripts/compute_link_metrics.py
```
It overwrites `Dashboard.md` in place — **never hand-edit that file**, since the next regeneration will silently discard any manual changes. Run it as the last step of an ingestion batch (workflow step 10 above). No external dependencies (stdlib only), so no `pip install` needed.

The script only counts explicit `[[wikilinks]]`, not prose mentions of a paper by author/year — so `in_p`/`out_p` can undercount a note's true evidentiary breadth if a source is referenced by citation text without a link. Keep using real `[[wikilinks]]` when citing papers or connecting concepts, exactly as prescribed elsewhere in this file, both for the graph view and so this metric stays meaningful.

## Frontmatter properties

Every note in the vault starts with YAML frontmatter carrying a `type` property, so the Obsidian graph (and any future Dataview queries) can filter or color-code by it independent of folder location:

```markdown
---
type: concept
---
```

Values in use: `concept` (`notes/`), `summary` (`summary/`), `index` (`index.md`), `dashboard` (`Dashboard.md`). If a genuinely new kind of note gets added later, pick a new short lowercase value and note it here.

To filter the graph view to just one type without any property at all, the folder-based filter also works and needs no setup: type `path:notes` or `path:summary` into the graph's filter search box. The property exists for the Groups/color-coding use case and for future Dataview queries, not because folder filtering doesn't already work.

## Conventions

- One concept = one note. Prefer linking over duplicating.
- **No spaces in any filename** — notes, summaries, assets, everything. Use underscores instead (e.g. `Task_Reflexivity.md`, not `Task Reflexivity.md`). If a concept name naturally has spaces, keep the spaces in the link's display text via Obsidian's pipe syntax: `[[Task_Reflexivity|Task Reflexivity]]`.
- Notes are prose + `[[links]]`, not bullet-point dumps — this is what makes the Obsidian graph view meaningful.
- Don't touch `sources/` contents beyond reading them.
