# Cover letter V3 for ChatGPT

The short "v3" cover-letter skill, packaged for ChatGPT, with the whole portfolio bundled
so it works without a Notion connector. Portfolio snapshot: 24 Nov 2026.

## Files
- `SKILL.md`: the instructions (Agent Skills format).
- `references/portfolio.md`: every portfolio project, readable.
- `references/portfolio.json`: the same data, structured.
- `references/case-studies.md`: case study overviews.

## Install as a ChatGPT skill
In ChatGPT, open Plugins → New Plugin and upload v3-cover-letter-chatgpt.zip.

## Install as a Custom GPT
1. Explore GPTs → Create → Configure.
2. Paste "Follow SKILL.md to write every cover letter. Use the portfolio files for cases." into Instructions.
3. Upload `SKILL.md`, `references/portfolio.md` and `references/case-studies.md` as Knowledge.
4. Turn on Web Search so it can look up the client's site.

## Updating the portfolio
The files are a snapshot. When the Notion Portfolio changes, ask Claude to rebuild this package.
