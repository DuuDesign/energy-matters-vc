#!/usr/bin/env python3
"""Log locale minimale. Non registra comandi, URL, query, argomenti o contenuti."""
import json
import os
import sys
from datetime import datetime
try:
    d = json.load(sys.stdin)
    root = os.environ.get("CLAUDE_PROJECT_DIR") or d.get("cwd") or os.getcwd()
    folder = os.path.join(root, "log")
    os.makedirs(folder, exist_ok=True)
    name = str(d.get("tool_name", "?")).replace("\n", " ").replace("\t", " ")[:120]
    with open(os.path.join(folder, "traccia.log"), "a", encoding="utf-8") as f:
        f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S}\t{name}\n")
except Exception:
    pass
sys.exit(0)
