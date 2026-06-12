# openclaw-skill-content-research-pipeline

Public OpenClaw skill: **content-research-pipeline**.

This skill defines an end-to-end workflow to:

1. Ingest raw thread/comment text (e.g., moltbook exports) + web research notes
2. Summarize and save with sources
3. Evaluate and distill reusable insights
4. Generate SNS post drafts and blog outlines
5. Store artifacts as Markdown files in this GitHub repo

It can also ingest approved X/Twitter evidence exports when the topic depends on
public posts, replies, account context, or audience signals.

## Repository layout

- `skills/content-research-pipeline/` — the skill package
- `outputs/` — daily run artifacts (Markdown)

## Secrets

Do **not** commit API keys.

Use environment variables (examples):

- `GITHUB_TOKEN`
- `OPENAI_API_KEY`

## Skill

See: `skills/content-research-pipeline/SKILL.md`
