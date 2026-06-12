# Storage schema (GitHub repo)

This pipeline stores artifacts as plain text/Markdown files inside a Git repository.

## Root

- Store under: `outputs/YYYY-MM-DD/<theme-slug>/`
- Keep filenames ordered with numeric prefixes.

Example:

```
outputs/
  2026-02-13/
    ai-agents-for-research/
      01_sources.md
      02_summaries.md
      03_distilled.md
      04_social_drafts.md
      05_blog_outline.md
      meta.json
```

## File responsibilities

- `01_sources.md`
  - Raw bundle pointers: (a) pasted moltbook export (text), (b) web links, (c) optional X/Twitter evidence export
  - Keep minimal structure, but preserve original wording when helpful.

- `02_summaries.md`
  - Per source: summary + key points + “why it matters”
  - Always include the URL (if web) or a stable local identifier (if text).

- `03_distilled.md`
  - “What we learned” as reusable insights
  - Rubrics: novelty, evidence strength, actionability, audience fit

- `04_social_drafts.md`
  - Multiple post options + hooks + variations
  - Include optional hashtags and CTA.

- `05_blog_outline.md`
  - Title options, outline, key bullets, references list

- `meta.json`
  - Minimal machine-readable metadata.

## meta.json (suggested)

```json
{
  "theme": "...",
  "theme_slug": "...",
  "date": "YYYY-MM-DD",
  "sources": {
    "moltbook": true,
    "web": true,
    "x_twitter": false
  }
}
```
