#!/usr/bin/env python3
"""Chiede conferma a Davide prima di cambiare la fase o di riscrivere STATO.md.

PreToolUse su Edit, MultiEdit, Write e Bash, in ogni fase.
- Edit / MultiEdit: simula la modifica; chiede conferma se cambia una riga
  "Fase corrente" o se sostituisce l'intero file. Le altre modifiche passano.
- Write su STATO.md: è sempre una riscrittura, chiede conferma.
- Bash che scrive su STATO.md (redirezioni, tee, sed -i, cp, mv, git restore...):
  da terminale non si può sapere quali righe cambiano, chiede conferma.
Se il hook va in errore su STATO.md, chiede conferma (fail-closed).
"""
import json
import os
import re
import sys

ROOT = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
STATO = os.path.join(ROOT, "STATO.md")
SCRITTURA_BASH = re.compile(
    r">>?\s*['\"]?[^\s;&|]*STATO\.md|\btee\b[^|;&]*STATO\.md|\bsed\b[^|;&]*\s-[A-Za-z]*i|\bperl\b[^|;&]*\s-[A-Za-z]*i|"
    r"\b(cp|mv|rsync|install|truncate|dd|ed|ex|vi|vim|nano|python3?|node|ruby|awk|gawk)\b|"
    r"\bgit\s+(checkout|restore|reset|stash|apply|am|cherry-pick|merge|rebase|pull)\b"
)


def chiedi(motivo):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": motivo,
        }
    }))
    return 0


def righe_fase(testo):
    return [l.strip() for l in testo.splitlines() if "fase corrente" in l.lower()]


def e_stato(p, cwd):
    if not p:
        return False
    p = os.path.expanduser(p)
    return os.path.realpath(p if os.path.isabs(p) else os.path.join(cwd, p)) == STATO


def main():
    data = json.load(sys.stdin)
    tool = data.get("tool_name", "")
    inp = data.get("tool_input") or {}
    cwd = os.path.realpath(data.get("cwd") or ROOT)

    if tool == "Bash":
        cmd = inp.get("command", "")
        if "STATO.md" in cmd and SCRITTURA_BASH.search(cmd):
            return chiedi("Comando da terminale che può scrivere su STATO.md: "
                          "per modifiche puntuali usa Edit. Confermi?")
        return 0

    if not e_stato(inp.get("file_path"), cwd):
        return 0

    if tool == "Write":
        return chiedi("Riscrittura completa di STATO.md. Confermi?")

    if tool in ("Edit", "MultiEdit"):
        with open(STATO, encoding="utf-8") as f:
            prima = f.read()
        edits = inp.get("edits") if tool == "MultiEdit" else [inp]
        dopo = prima
        for e in edits or []:
            old, new = e.get("old_string", ""), e.get("new_string", "")
            if not old or old not in dopo:
                return 0  # la modifica fallirà comunque
            if old.strip() == dopo.strip():
                return chiedi("La modifica sostituisce l'intero STATO.md. Confermi?")
            dopo = dopo.replace(old, new) if e.get("replace_all") else dopo.replace(old, new, 1)
        if righe_fase(prima) != righe_fase(dopo):
            return chiedi("La modifica cambia la fase corrente in STATO.md "
                          f"({' / '.join(righe_fase(prima)) or '—'} → "
                          f"{' / '.join(righe_fase(dopo)) or '—'}). Confermi?")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        sys.exit(chiedi(f"Controllo su STATO.md non riuscito ({e}). Confermi?"))
