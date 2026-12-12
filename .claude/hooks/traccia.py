#!/usr/bin/env python3
"""Traccia automatica: una riga in log/traccia.log per ogni chiamata a uno strumento.

PostToolUse su tutti gli strumenti. Registra data e ora, strumento e bersaglio
(percorso, comando, URL, subagent, strumento Figma), troncato a una riga breve.
Mai il contenuto dei file. Esce sempre con 0, anche se non riesce a scrivere.
"""
import json
import os
import sys
from datetime import datetime

MAX = 140


def bersaglio(nome, inp):
    if not isinstance(inp, dict):
        return ""
    for k in ("file_path", "path", "notebook_path", "command", "url",
              "subagent_type", "fileKey", "query", "pattern", "skill", "description"):
        v = inp.get(k)
        if isinstance(v, str) and v:
            extra = ""
            if k == "fileKey" and isinstance(inp.get("description"), str):
                extra = " " + inp["description"]
            return v + extra
    return ""


def main():
    d = json.load(sys.stdin)
    nome = str(d.get("tool_name", "?"))
    b = bersaglio(nome, d.get("tool_input"))
    b = " ".join(b.split())
    if len(b) > MAX:
        b = b[:MAX - 1] + "…"
    root = os.environ.get("CLAUDE_PROJECT_DIR") or d.get("cwd") or os.getcwd()
    cartella = os.path.join(root, "log")
    os.makedirs(cartella, exist_ok=True)
    riga = f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\t{nome}\t{b}\n"
    with open(os.path.join(cartella, "traccia.log"), "a", encoding="utf-8") as f:
        f.write(riga)


try:
    main()
except BaseException:
    pass
sys.exit(0)
