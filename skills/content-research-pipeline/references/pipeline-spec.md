# Pipeline spec

## Theme

Theme is a one-sentence scope constraint.

- Good: “How AI agents are changing research workflows for builders”
- Bad: “AI”

## Source types

### A) moltbook raw export (text/markdown)

- Treat as *primary raw text*.
- Preserve thread boundaries if present.
- Capture: author handle/name (if public), timestamp (if present), permalink (if present).

### B) Web research

- Capture: URL + snippet + your note.
- Prefer 5–15 high-signal links over 50 weak ones.

### C) Reddit (read-only)

- Collect via public endpoints (no auth). Prefer using a dedicated read-only tool/skill.
- Capture: subreddit, title, score, created time, permalink.
- For 1–3 promising posts, also capture a small comment context bundle.
- Be polite: small limits first; avoid hammering.

### D) X/Twitter public evidence

- Use when a theme depends on public posts, replies, account context, or audience signals.
- Collect with an approved read-only export. TweetClaw through OpenClaw or Xquik is one option: <https://github.com/Xquik-dev/tweetclaw>.
- Capture: query or monitor term, post URL, author handle/name, created time, reply or quote context, media URL if relevant, collection time, and collection path.
- Useful collection paths include search tweets, search tweet replies, tweet lookup, user lookup, follower export, monitor alerts, and webhook payloads.
- Do not post tweets, send replies, send direct messages, upload media, create monitors, create webhooks, or change accounts from this pipeline. Use a separate approval flow for write-like actions.
- Preserve raw exports in the source bundle and summarize only claims that can be traced to stable URLs or local source ids.

## Summarization rules

For each source, produce:

- 1–2 sentence summary
- Key bullets (max 7)
- Key claims (with confidence)
- Why it matters (for two audiences if needed: builders / investors)

## Evaluation & distillation

Score each candidate insight on:

- **Novelty**: not obvious / not already mainstream
- **Evidence strength**: direct quotes, reputable sources, corroboration
- **Actionability**: leads to a next step or concrete takeaway
- **Audience fit**: who benefits (builders, investors, operators)

Distilled output should be:

- short, reusable, referenceable
- written as “Insight → Evidence → Implication”

## Content generation constraints

- No definitive investment advice.
- Prefer neutral phrasing: “may”, “suggests”, “appears”.
- Keep sources section at the end for blog outlines.
