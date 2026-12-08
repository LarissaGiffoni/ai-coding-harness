#!/bin/bash
npx --yes @openai/codex mcp remove local-vibes

npx --yes @openai/codex mcp add local-vibes \
  --env LOCAL_VIBES_BASE_URL=http://127.0.0.1:8001/v1 \
  --env LOCAL_VIBES_MODEL=qwen3.6-35b-a3b \
  --env LOCAL_VIBES_MAX_CONCURRENCY=1 \
  --env LOCAL_VIBES_ALLOW_BASH=0 \
  -- node "$HOME/harness-lab/local-vibes/dist/index.js"
