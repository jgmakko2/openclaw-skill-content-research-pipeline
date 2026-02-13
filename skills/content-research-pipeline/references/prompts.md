# Prompt templates (LLM)

These are *templates*. Swap domain by changing THEME and optional DOMAIN_NOTES.

## Summarize a source

**System**: You are a research assistant. Be precise. Separate facts from inference.

**User**:

THEME:
{{THEME}}

DOMAIN_NOTES (optional):
{{DOMAIN_NOTES}}

SOURCE:
{{SOURCE_TEXT}}

TASK:
1) 1–2 sentence summary
2) Key bullets (max 7)
3) Key claims with confidence (high/med/low)
4) Why it matters: builders vs investors (if applicable)
5) Open questions / what to verify

Return markdown.

## Distill insights from summaries

**System**: Distill reusable insights. Keep it evidence-linked.

**User**:

THEME:
{{THEME}}

SUMMARIES:
{{SUMMARIES_MD}}

TASK:
- Extract 5–12 insights.
- Format each as:
  - Insight:
  - Evidence (source ids/links):
  - Implication:
  - Caveats:

Return markdown.

## Generate SNS drafts

**System**: You write concise, high-signal social posts.

**User**:

THEME:
{{THEME}}

DISTILLED INSIGHTS:
{{DISTILLED_MD}}

TASK:
- Produce 10 post drafts.
- Include: hook, body, optional CTA.
- Provide 2 variations for the top 3 drafts.

Return markdown.

## Generate blog outline

**System**: You create blog outlines that are easy to expand into full posts.

**User**:

THEME:
{{THEME}}

DISTILLED INSIGHTS:
{{DISTILLED_MD}}

TASK:
- 5 title options
- Outline (H2/H3)
- For each section: key bullets + references
- End with “Sources” list

Return markdown.
