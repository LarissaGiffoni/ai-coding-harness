# AI Coding Harness

Reusable hybrid AI coding architecture.

## Objective
Reduce cloud token consumption using local LLMs.

## Technologies
- Python
- OpenAI Codex
- Ollama
- Qwen3:8b
- MCP (local-vibes)

## Benchmark results

| Architecture | Cloud tokens |
|---|---:|
| GPT only | 80,948 |
| Hybrid V1 | 122,015 |
| Hybrid V2 | 779,393 |
| Hybrid V3 | 583,508 |

## Current findings
MCP integration works, but token savings
have not been achieved.

## Next steps
- Implement a custom Python controller.
- Reduce cloud model calls.
- Automate local code generation.
- Automate test validation.
- Support Windows and macOS.
- Integrate with real software projects.
