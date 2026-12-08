---
name: local-draft
description: Use a local LLM for documentation, simple code drafts and repetitive tasks to reduce cloud token consumption.
---

# Local generation

- Use harness.py for suitable low-risk tasks.
- Resolve the controller from AI_CODING_HARNESS
  or harness.py in the current repository.
- Send only the necessary source file.
- Never send credentials or .env files.
- Save generated content as a separate draft.
- Do not overwrite existing source files.
- Do not use MCP local-vibes for these tasks.
- Do not repeatedly monitor the local model.
- Review the result before applying changes.
- Keep architecture, security and complex
  decisions with GPT.
- Report local token usage and execution time.
