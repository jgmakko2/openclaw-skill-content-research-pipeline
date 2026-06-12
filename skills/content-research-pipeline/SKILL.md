---
name: content-research-pipeline
description: End-to-end content research workflow: ingest raw thread/comment text (e.g., moltbook exports) + web search notes, summarize and save with sources, evaluate and distill into reusable insights, then generate SNS post drafts and blog outlines. Use when you need a repeatable pipeline that stores artifacts to a GitHub repo (markdown/text-first) and supports domain/theme + API-key swapping via environment variables.
---

# Content Research Pipeline

Operate a repeatable workflow that turns (1) raw thread/comment text and (2) web research notes into saved summaries, distilled insights, and content drafts. Persist outputs as files committed to a GitHub repo.

## Inputs

- **Theme**: a single sentence (what you are researching)
- **Raw data (text/markdown)**: threads + useful comments (e.g., pasted/exported from moltbook)
- **Web research notes**: links + snippets (manually collected or tool output)
- **X/Twitter evidence exports**: public posts, replies, account context, or audience signals collected with an approved read-only tool

## Output (saved to GitHub)

Write artifacts under a date/theme folder, then commit + push.

Default layout (customize in `references/storage-schema.md`):

- `outputs/YYYY-MM-DD/<slug>/01_sources.md`
- `outputs/YYYY-MM-DD/<slug>/02_summaries.md`
- `outputs/YYYY-MM-DD/<slug>/03_distilled.md`
- `outputs/YYYY-MM-DD/<slug>/04_social_drafts.md`
- `outputs/YYYY-MM-DD/<slug>/05_blog_outline.md`

## Environment variables (no secrets in repo)

- `GITHUB_REPO` (e.g. `owner/repo`)
- `GITHUB_TOKEN` (classic token with repo scope) OR use `gh auth login`

Optional (if using search/LLM integrations in scripts):
- `OPENAI_API_KEY` (or other provider key)

## Workflow

1) **Normalize** raw text into a consistent “source bundle”.
   - Use: `scripts/normalize_raw.py`
   - Read: `references/pipeline-spec.md` (normalization rules)

2) **Summarize** each source with links and key claims.
   - Use: `scripts/summarize.py`
   - Read: `references/prompts.md` (summarization template)

3) **Evaluate & distill** into reusable insights (what to remember / what to act on).
   - Use: `scripts/distill.py`
   - Read: `references/pipeline-spec.md` (rubrics)

4) **Generate** content drafts.
   - SNS drafts: `scripts/generate_social.py`
   - Blog outline: `scripts/generate_blog_outline.py`

5) **Save** artifacts into the repo and push.
   - Read: `references/storage-schema.md`
   - Use your preferred git/gh workflow to commit and push.

## Quality bar

- Every non-trivial claim should be traceable to a source link or explicitly marked as inference.
- For X/Twitter inputs, keep collection read-only and cite stable post URLs or local source ids.
- Prefer crisp bullet points and named entities.
- Avoid investment advice language; keep neutral and informational.
