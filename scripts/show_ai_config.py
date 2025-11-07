#!/usr/bin/env python3
"""
show_ai_config.py — verify AI guide linkage and print summary
"""

import json
from pathlib import Path

index_file = Path(__file__).resolve().parents[1] / ".meta" / "ai_index.json"

if not index_file.exists():
    print("❌ No .meta/ai_index.json found.")
    exit(1)

with open(index_file, "r", encoding="utf-8") as f:
    data = json.load(f)

print("\n📘 AI Configuration Summary\n" + "-" * 32)
print(f"Version: {data.get('version')}")
print("Guides:")
for key, path in data.get("guides", {}).items():
    print(f"  • {key.capitalize()}: {path}")
print("\nPolicy:")
for k, v in data.get("policy", {}).items():
    print(f"  {k}: {v}")
print("\nSupported Agents:", ", ".join(data.get("agents_supported", [])))
print("-" * 32)
print("✅ Configuration loaded successfully.")