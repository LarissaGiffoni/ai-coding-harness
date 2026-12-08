# AI Coding Harness — Installation

## Requirements

- Python 3
- Node.js
- Git
- Ollama
- ChatGPT account with Codex access

## Local model

ollama pull qwen3:8b

## Windows (PowerShell)

Clone this repository and enter its directory.

$env:AI_CODING_HARNESS = (Resolve-Path .\harness.py).Path

$dir = "$HOME\.codex\skills\local-draft"

New-Item -ItemType Directory -Force $dir

Copy-Item .agents\skills\local-draft\SKILL.md $dir

npx.cmd --yes @openai/codex login

## macOS

From the harness repository:

export AI_CODING_HARNESS="$PWD/harness.py"

mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills/local-draft"

cp .agents/skills/local-draft/SKILL.md \
  "${CODEX_HOME:-$HOME/.codex}/skills/local-draft/"

## Usage

Keep the harness environment variable configured
when opening Codex in another project.

Use $local-draft to explicitly request local generation.
Codex can also select the skill automatically.

Review generated drafts before applying them.
Never send credentials or .env files.

## Status

Local generation and automatic routing validated on macOS.
Windows compatibility and overall cloud token savings
still require validation.
