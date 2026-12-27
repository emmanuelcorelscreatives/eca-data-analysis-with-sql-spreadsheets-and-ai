#!/usr/bin/env python3
"""Run a privacy-first schema-aware SQL prompt against a local Ollama server
(http://localhost:11434/v1) OR an OpenAI-compatible endpoint (e.g. xAI when
XAI_API_KEY is set), after FIRST verifying ZERO PII leaks in the prompt.
"""
import json, os, re, subprocess, sys, urllib.request
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
PROMPT_FILE = LAB / "prompts/schema_aware_prompt.txt"
OUT_SQL = LAB / "sql/ai_generated_region_summary.sql"

# Step 1: Hard PII gate before ANY network/model call!
scan = subprocess.run([sys.executable, str(LAB / "scripts/scan_pii_leaks.py"), str(PROMPT_FILE)], capture_output=True, text=True)
print(scan.stdout.strip())
if scan.returncode != 0:
    raise SystemExit("BLOCKED: PII leak detected in prompt!")

prompt_text = PROMPT_FILE.read_text().strip()

# Step 2: Endpoint-agnostic OpenAI-compatible call (Ollama local first if running, else OPENAI_BASE_URL / xAI)
base_url = os.environ.get("OPENAI_BASE_URL")
api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("XAI_API_KEY", "")
model = os.environ.get("SQL_AI_MODEL")

if not base_url:
    # Check if local Ollama is reachable on localhost:11434
    try:
        urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=1.5)
        base_url = "http://127.0.0.1:11434/v1"
        model = model or "qwen2.5-coder:7b"
        api_key = "ollama"
    except Exception:
        base_url = "https://api.x.ai/v1"
        model = model or "grok-3-mini"

payload = json.dumps({
    "model": model,
    "temperature": 0.0,
    "messages": [
        {"role": "system", "content": "Return ONLY a single valid DuckDB SQL query with no markdown fences."},
        {"role": "user", "content": prompt_text},
    ],
}).encode("utf-8")

req = urllib.request.Request(
    f"{base_url.rstrip('/')}/chat/completions",
    data=payload,
    headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "User-Agent": "ECA-L29-SQL-Workflow/2027",
    },
    method="POST",
)
with urllib.request.urlopen(req, timeout=60) as resp:
    data = json.loads(resp.read().decode("utf-8"))

sql_raw = data["choices"][0]["message"]["content"].strip()
sql_clean = re.sub(r"^\s*```(?:sql)?\s*|\s*```\s*$", "", sql_raw, flags=re.I | re.S).strip()
if not sql_clean.endswith(";"):
    sql_clean += ";"

OUT_SQL.write_text("-- Generated live by schema-aware prompt (ZERO PII sent)\n.mode box\n" + sql_clean + "\n")
print(f"Live AI SQL saved to {OUT_SQL.relative_to(LAB)} (model={model}, endpoint={base_url})")
print(sql_clean)
