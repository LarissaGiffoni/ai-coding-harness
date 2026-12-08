# Optimized hybrid orchestration

- GPT implements the inventory system.
- Delegate only unit test creation to Qwen.
- Use the local-vibes delegate tool once.
- Provide a short, self-contained instruction.
- Tell Qwen to read inventory.py locally.
- Do not retry failed delegations.
- Avoid repeated file inspections.
- GPT validates the final implementation.
- Work exclusively in the current directory.
- Do not access external projects, credentials or networks.
