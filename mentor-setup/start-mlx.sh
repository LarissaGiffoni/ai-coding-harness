#!/bin/bash
source "$HOME/.venvs/mlx/bin/activate"

mlx-openai-server launch \
  --model-type lm \
  --model-path inductiveML/Qwen3.6-35B-A3B-evolved-mxbit \
  --served-model-name qwen3.6-35b-a3b \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3_moe \
  --host 127.0.0.1 \
  --port 8001
