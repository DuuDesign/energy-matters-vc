#!/usr/bin/env python3
"""Test degli hook blocca-contesto.py e conferma-stato.py.

Lancia: python3 .claude/hooks/test_hooks.py
Lavora su un progetto finto in una cartella temporanea: non legge il contesto vero.
"""
import json
import os
import subprocess
import sys
import tempfile

HOOKS = os.path.dirname(os.path.abspath(__file__))
STATO = "# Stato dei lavori\n\n*Struttura da definire nella Tappa 6.*\n\n**Fase corrente:** {}\n"


def progetto(fase):
    root = os.path.realpath(tempfile.mkdtemp())
    for p in ("contesto/kit", "prototipi/sub"):
        os.makedirs(os.path.join(root, p))
    for p in ("contesto/tema.md", "contesto/kit/a.md", "contesto/pubblico-supporti.md",
              "prototipi/sub/p.html", "CLAUDE.md"):
        open(os.path.join(root, p), "w").write("x\n")
    open(os.path.join(root, "STATO.md"), "w").write(STATO.format(fase))
    return root


def esegui(hook, root, tool, inp, cwd=None):
    data = {"tool_name": tool, "tool_input": inp, "cwd": cwd or root}
    r = subprocess.run([sys.executable, os.path.join(HOOKS, hook)], input=json.dumps(data),
                       capture_output=True, text=True, env={**os.environ, "CLAUDE_PROJECT_DIR": root},
                       cwd=cwd or root)
    if r.returncode == 2:
        return "blocca"
    if r.stdout.strip() and json.loads(r.stdout)["hookSpecificOutput"]["permissionDecision"] == "ask":
        return "chiede"
    return "passa"


fallimenti = 0


def verifica(atteso, hook, root, tool, inp, cwd=None):
    global fallimenti
    ottenuto = esegui(hook, root, tool, inp, cwd)
    ok = ottenuto == atteso
    fallimenti += not ok
    print(f"{'ok ' if ok else 'NO '} {atteso:6} {tool:5} {json.dumps(inp, ensure_ascii=False)}"
          + ("" if ok else f"  -> {ottenuto}"))


B = "blocca-contesto.py"
C = "conferma-stato.py"

print("== blocca-contesto, fase aprire ==")
R = progetto("aprire")
parent = os.path.dirname(R)
for tool, inp in [
    ("Read", {"file_path": "contesto/tema.md"}),
    ("Read", {"file_path": f"{R}/contesto/tema.md"}),
    ("Read", {"file_path": "contesto/kit/a.md"}),
    ("Read", {"file_path": "contesto/./kit/a.md"}),
    ("Grep", {"pattern": "x"}),
    ("Grep", {"pattern": "x", "path": "."}),
    ("Grep", {"pattern": "x", "path": R}),
    ("Grep", {"pattern": "x", "path": "contesto"}),
    ("Grep", {"pattern": "x", "path": "contesto/"}),
    ("Grep", {"pattern": "x", "path": parent}),
    ("Glob", {"pattern": "**/*.md"}),
    ("Glob", {"pattern": "contesto/*"}),
    ("Glob", {"pattern": "*/*.md"}),
    ("Glob", {"pattern": "*.md", "path": "contesto"}),
    ("Bash", {"command": "cat contesto/tema.md"}),
    ("Bash", {"command": "cat contesto/*"}),
    ("Bash", {"command": "cat contesto/*.md"}),
    ("Bash", {"command": "ls contesto/kit"}),
    ("Bash", {"command": "cat contesto/./kit/a.md"}),
    ("Bash", {"command": "cat */*.md"}),
    ("Bash", {"command": "cat $(ls contesto/*)"}),
    ("Bash", {"command": "cd contesto && cat t*"}),
    ("Bash", {"command": "cd ./contesto"}),
    ("Bash", {"command": f"cd {R}/contesto; ls"}),
    ("Bash", {"command": "pushd contesto"}),
    ("Bash", {"command": "git -C contesto ls-files"}),
    ("Bash", {"command": "grep -r foo"}),
    ("Bash", {"command": "grep -rn foo ."}),
    ("Bash", {"command": "grep -R foo contesto"}),
    ("Bash", {"command": "grep --recursive foo ./"}),
    ("Bash", {"command": "grep -r -m 5 foo"}),
    ("Bash", {"command": "x=$(grep -r foo .)"}),
    ("Bash", {"command": "rg foo"}),
    ("Bash", {"command": "rg -g '*.md' foo"}),
    ("Bash", {"command": "rg foo ."}),
    ("Bash", {"command": "rg foo prototipi ."}),
    ("Bash", {"command": "ag foo"}),
    ("Bash", {"command": "git grep foo"}),
    ("Bash", {"command": "find ."}),
    ("Bash", {"command": "find -name '*.md'"}),
    ("Bash", {"command": "find contesto -type f"}),
    ("Bash", {"command": "fd md"}),
    ("Bash", {"command": "bash -c 'grep -r foo .'"}),
    ("Bash", {"command": "cd .. && grep -r foo ."}),
    ("Bash", {"command": f"grep -r foo {parent}"}),
]:
    verifica("blocca", B, R, tool, inp)
verifica("blocca", B, R, "Bash", {"command": "cat tema.md"}, cwd=os.path.join(R, "contesto"))
verifica("blocca", B, R, "Grep", {"pattern": "x"}, cwd=os.path.join(R, "contesto"))

for tool, inp in [
    ("Read", {"file_path": "contesto/pubblico-supporti.md"}),
    ("Read", {"file_path": "CLAUDE.md"}),
    ("Grep", {"pattern": "x", "path": "prototipi"}),
    ("Grep", {"pattern": "x", "path": "contesto/pubblico-supporti.md"}),
    ("Glob", {"pattern": "prototipi/**/*.html"}),
    ("Glob", {"pattern": "contesto/pubblico-supporti.md"}),
    ("Glob", {"pattern": "**/*", "path": "prototipi"}),
    ("Bash", {"command": "cat contesto/pubblico-supporti.md"}),
    ("Bash", {"command": "cat contesto/pub*"}),
    ("Bash", {"command": "ls contesto"}),
    ("Bash", {"command": "grep -r foo prototipi"}),
    ("Bash", {"command": "rg foo prototipi"}),
    ("Bash", {"command": "find prototipi -name '*.html'"}),
    ("Bash", {"command": "cd prototipi && grep -r foo ."}),
    ("Bash", {"command": "cat STATO.md | grep -i fase"}),
    ("Bash", {"command": "git log --oneline | rg Tappa"}),
    ("Bash", {"command": "find prototipi | xargs grep foo"}),
    ("Bash", {"command": "grep foo CLAUDE.md"}),
    ("Bash", {"command": "git status"}),
    ("Bash", {"command": f"git -C {R} status"}),
]:
    verifica("passa", B, R, tool, inp)

print("\n== blocca-contesto, fase prove ==")
P = progetto("prove")
for tool, inp in [
    ("Read", {"file_path": "contesto/tema.md"}),
    ("Grep", {"pattern": "x"}),
    ("Glob", {"pattern": "**/*.md"}),
    ("Bash", {"command": "cat contesto/*"}),
    ("Bash", {"command": "cd contesto && cat tema.md"}),
    ("Bash", {"command": "grep -r foo ."}),
]:
    verifica("passa", B, P, tool, inp)

print("\n== conferma-stato ==")
for tool, inp in [
    ("Write", {"file_path": "STATO.md", "content": "x"}),
    ("Write", {"file_path": f"{R}/STATO.md", "content": "x"}),
    ("Edit", {"file_path": "STATO.md", "old_string": "aprire", "new_string": "prove"}),
    ("Edit", {"file_path": "STATO.md", "old_string": "**Fase corrente:** aprire", "new_string": "**Fase:** aprire"}),
    ("Edit", {"file_path": "STATO.md", "old_string": "Tappa 6.*\n\n**Fase", "new_string": "Tappa 6.*\n\n**Fase corrente:** prove\n\n**Fase"}),
    ("Edit", {"file_path": "STATO.md", "old_string": STATO.format("aprire"), "new_string": "nuovo"}),
    ("MultiEdit", {"file_path": "STATO.md", "edits": [
        {"old_string": "Tappa 6", "new_string": "Tappa 7"},
        {"old_string": "aprire", "new_string": "prove"}]}),
    ("Bash", {"command": "echo x > STATO.md"}),
    ("Bash", {"command": "echo x >> STATO.md"}),
    ("Bash", {"command": "echo x | tee STATO.md"}),
    ("Bash", {"command": "sed -i '' 's/aprire/prove/' STATO.md"}),
    ("Bash", {"command": "cp /tmp/x STATO.md"}),
    ("Bash", {"command": "git restore STATO.md"}),
]:
    verifica("chiede", C, R, tool, inp)

for tool, inp in [
    ("Edit", {"file_path": "STATO.md", "old_string": "*Struttura da definire nella Tappa 6.*", "new_string": "## Fatto\n- prova"}),
    ("Edit", {"file_path": "STATO.md", "old_string": "Tappa 6.*\n\n**Fase", "new_string": "Tappa 6.*\n\n## Prossimo passo\n\nqualcosa\n\n**Fase"}),
    ("Edit", {"file_path": "STATO.md", "old_string": "aprire\n", "new_string": "aprire\n\n## Riserve\n- una\n"}),
    ("Edit", {"file_path": "CLAUDE.md", "old_string": "x", "new_string": "**Fase corrente:** y"}),
    ("Write", {"file_path": "prototipi/nuovo.html", "content": "x"}),
    ("Bash", {"command": "cat STATO.md"}),
    ("Bash", {"command": "grep -i fase STATO.md 2>/dev/null"}),
    ("Bash", {"command": "git add STATO.md && git commit -m 'chiusura'"}),
]:
    verifica("passa", C, R, tool, inp)

print(f"\n{'Tutti i test passano.' if not fallimenti else f'{fallimenti} test falliti.'}")
sys.exit(1 if fallimenti else 0)
