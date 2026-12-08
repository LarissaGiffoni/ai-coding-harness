import argparse
import json
import urllib.request
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("file")
parser.add_argument("task")
parser.add_argument("--model", default="qwen3:8b")
parser.add_argument("--output", default="draft.txt")
args = parser.parse_args()

source = Path(args.file).read_text()
output = Path(args.output)

if output.exists():
    raise SystemExit("Output file already exists.")

data = {
    "model": args.model,
    "stream": False,
    "think": False,
    "messages": [{
        "role": "user",
        "content": args.task + "\n\n" + source
    }]
}

request = urllib.request.Request(
    "http://127.0.0.1:11434/api/chat",
    data=json.dumps(data).encode(),
    headers={"Content-Type": "application/json"}
)

print("Running local model...", flush=True)

with urllib.request.urlopen(request, timeout=600) as response:
    result = json.load(response)

with output.open("x", encoding="utf-8") as f:
    f.write(result["message"]["content"])

print("Input tokens:", result["prompt_eval_count"])
print("Output tokens:", result["eval_count"])
print("Time:", result["total_duration"] / 1e9, "seconds")
print("Result saved:", output)
