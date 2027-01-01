#!/usr/bin/env python3
"""Fase "aprire": tiene chiusi contesto/tema.md e contesto/kit/.

PreToolUse su Read, Grep, Glob e Bash. La fase si legge dalla riga
"**Fase corrente:** ..." di STATO.md; in ogni altra fase il hook non fa nulla.

Blocca:
- ogni riferimento a tema.md o a contesto/kit (anche in stringhe annidate);
- ogni percorso che, risolto o espanso come glob, cade su un file protetto
  (contesto/*, */*.md dalla radice, contesto/./kit/...);
- cd / pushd / -C dentro contesto;
- le ricerche (Grep, Glob, grep -r, rg, ag, ack, git grep, find, fd) senza
  percorso, sulla cartella principale, su contesto/ o su una cartella che
  contiene il progetto.

contesto/pubblico-supporti.md resta leggibile.
Se il hook va in errore durante la fase di apertura, blocca (fail-closed).
"""
import glob
import json
import os
import re
import shlex
import sys

ROOT = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
MSG = (
    "Fase di apertura: contesto/tema.md e contesto/kit/ non sono ancora accessibili, "
    "nemmeno attraverso percorsi generici o ricerche sull'intero progetto. "
    "Lavora con CLAUDE.md e con il seme di Davide; per cercare, indica una cartella precisa "
    "(contesto/pubblico-supporti.md resta leggibile). Si aprono quando Davide passa alla fase "
    "delle prove e la fase viene aggiornata in STATO.md."
)
GLOB_CHARS = re.compile(r"[*?\[]")
GREP_LIKE = {"rg", "ag", "ack", "ack-grep", "ug", "pt"}
SHELLS = {"bash", "sh", "zsh", "dash"}
WRAPPERS = {"sudo", "command", "builtin", "exec", "time", "nice", "nohup", "env"}
XARGS_VALUE_OPTS = {"-I", "-L", "-n", "-P", "-s", "-E", "-d", "-J", "-R"}


class Blocca(Exception):
    pass


def fase():
    try:
        with open(os.path.join(ROOT, "STATO.md"), encoding="utf-8") as f:
            for line in f:
                if "fase corrente" in line.lower():
                    return re.sub(r"\s", "", re.sub(r".*:\*\*", "", line)).lower()
    except OSError:
        pass
    return ""


def risolvi(p, cwd):
    p = os.path.expanduser(p)
    return os.path.realpath(p if os.path.isabs(p) else os.path.join(cwd, p))


def rel(abs_p):
    return os.path.relpath(abs_p, ROOT)


def protetto(abs_p):
    r = rel(abs_p)
    return r == "contesto/tema.md" or r == "contesto/kit" or r.startswith("contesto/kit/")


def ampio(abs_p):
    """Cartella che contiene file protetti: radice, contesto/ o un antenato del progetto."""
    r = rel(abs_p)
    return r in (".", "contesto") or ROOT.startswith(abs_p.rstrip(os.sep) + os.sep)


def controlla_percorso(p, cwd):
    if protetto(risolvi(p, cwd)):
        raise Blocca()


def controlla_ricerca(base, cwd):
    a = risolvi(base, cwd)
    if protetto(a) or ampio(a):
        raise Blocca()


# ---------- strumenti dedicati ----------

def controlla_glob_tool(inp, cwd):
    base = risolvi(inp.get("path") or cwd, cwd)
    pattern = inp.get("pattern") or ""
    full = pattern if os.path.isabs(pattern) else os.path.join(base, pattern)
    segmenti = full.split(os.sep)
    letterali = []
    for s in segmenti:
        if GLOB_CHARS.search(s) or "{" in s:
            break
        letterali.append(s)
    prefisso = os.path.realpath(os.sep.join(letterali) or os.sep)
    if protetto(prefisso):
        raise Blocca()
    if len(letterali) < len(segmenti) and ampio(prefisso):
        raise Blocca()
    for m in glob.glob(full, recursive=True):
        if protetto(os.path.realpath(m)):
            raise Blocca()


# ---------- Bash ----------

def tokenizza(cmd):
    cmd = cmd.replace("`", " ; ")
    try:
        lx = shlex.shlex(cmd, posix=True, punctuation_chars=True)
        lx.whitespace_split = True
        return list(lx)
    except ValueError:
        return cmd.split()


def e_separatore(t):
    return t != "" and all(c in "();<>|&" for c in t)


def segmenti(tokens):
    segs, cur, piped = [], [], False
    for t in tokens:
        if e_separatore(t):
            if cur:
                segs.append((cur, piped))
            cur = []
            piped = "|" in t and t != "||"
        else:
            if t in ("$", ""):
                continue
            cur.append(t.lstrip("$") if t.startswith("$") else t)
    if cur:
        segs.append((cur, piped))
    return segs


def normalizza(words):
    """Toglie assegnazioni, wrapper e xargs. Restituisce (parole, da_xargs)."""
    da_xargs = False
    i = 0
    while i < len(words):
        w = words[i]
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", w):
            i += 1
        elif w in WRAPPERS:
            i += 1
            while i < len(words) and words[i].startswith("-"):
                i += 1
        elif w == "xargs":
            da_xargs = True
            i += 1
            while i < len(words) and words[i].startswith("-"):
                i += 2 if words[i] in XARGS_VALUE_OPTS else 1
        else:
            break
    return words[i:], da_xargs


def argomenti_ricerca(args):
    """Per grep/rg & co.: toglie il pattern (primo non-opzione) se non c'è -e/-f."""
    esplicito = any(
        a in ("-e", "-f", "--regexp", "--file") or a.startswith(("--regexp=", "--file="))
        for a in args
    )
    non_opz, dopo_dd = [], False
    for a in args:
        if a == "--":
            dopo_dd = True
            continue
        if not dopo_dd and a.startswith("-"):
            continue
        non_opz.append(a)
    return non_opz if esplicito else non_opz[1:]


def verifica_percorsi_ricerca(cands, cwd, piped_ok):
    trovati = False
    for c in cands:
        if GLOB_CHARS.search(c):
            continue  # un glob non vale come percorso esplicito
        a = risolvi(c, cwd)
        if protetto(a) or ampio(a):
            raise Blocca()
        if os.path.exists(a):
            trovati = True
    if not trovati and not piped_ok:
        controlla_ricerca(cwd, cwd)


def grep_ricorsivo(args):
    for i, a in enumerate(args):
        if a in ("--recursive", "--dereference-recursive", "--directories=recurse"):
            return True
        if a == "-d" and i + 1 < len(args) and args[i + 1] == "recurse":
            return True
        if re.match(r"^-[A-Za-z]*[rR]", a) and not a.startswith("--"):
            return True
    return False


def controlla_bash(cmd, cwd, profondita=0):
    if re.search(r"tema\.md|contesto/+kit", cmd):
        raise Blocca()
    tokens = tokenizza(cmd)

    # Ogni parola che, risolta o espansa, cade su un file protetto.
    for t in tokens:
        if e_separatore(t):
            continue
        t = t.split("=", 1)[1] if t.startswith("--") and "=" in t else t
        if GLOB_CHARS.search(t):
            for m in glob.glob(os.path.join(cwd, os.path.expanduser(t)), recursive=True):
                if protetto(os.path.realpath(m)):
                    raise Blocca()
        elif t:
            controlla_percorso(t, cwd)

    for words, piped in segmenti(tokens):
        words, da_xargs = normalizza(words)
        if not words:
            continue
        cmd0 = os.path.basename(words[0])
        args = words[1:]

        # -C <dir> (git, make, tar...) dentro contesto
        for i, a in enumerate(args):
            if a == "-C" and i + 1 < len(args):
                d = risolvi(args[i + 1], cwd)
                if rel(d) == "contesto" or protetto(d):
                    raise Blocca()

        if cmd0 in ("cd", "pushd"):
            dest = [a for a in args if not a.startswith("-")]
            nuovo = risolvi(dest[0], cwd) if dest else os.path.expanduser("~")
            if rel(nuovo) == "contesto" or protetto(nuovo):
                raise Blocca()
            cwd = nuovo
            continue

        if cmd0 in SHELLS and "-c" in args and profondita < 3:
            i = args.index("-c")
            if i + 1 < len(args):
                controlla_bash(args[i + 1], cwd, profondita + 1)
            continue
        if cmd0 == "eval" and profondita < 3:
            controlla_bash(" ".join(args), cwd, profondita + 1)
            continue

        if cmd0 in ("grep", "egrep", "fgrep") and grep_ricorsivo(args):
            verifica_percorsi_ricerca(argomenti_ricerca(args), cwd, da_xargs)
        elif cmd0 in GREP_LIKE:
            verifica_percorsi_ricerca(argomenti_ricerca(args), cwd, piped or da_xargs)
        elif cmd0 == "git" and "grep" in args:
            sub = args[args.index("grep") + 1:]
            verifica_percorsi_ricerca(argomenti_ricerca(sub), cwd, False)
        elif cmd0 in ("fd", "fdfind"):
            verifica_percorsi_ricerca(argomenti_ricerca(args), cwd, False)
        elif cmd0 == "find":
            radici = []
            for a in args:
                if a.startswith(("-", "(", "!", ",")):
                    break
                radici.append(a)
            if not radici:
                controlla_ricerca(cwd, cwd)
            for r in radici:
                if not GLOB_CHARS.search(r):
                    controlla_ricerca(r, cwd)


def main():
    if fase() != "aprire":
        return 0
    try:
        data = json.load(sys.stdin)
        tool = data.get("tool_name", "")
        inp = data.get("tool_input") or {}
        cwd = os.path.realpath(data.get("cwd") or ROOT)
        if tool == "Read":
            controlla_percorso(inp.get("file_path", ""), cwd)
        elif tool == "Grep":
            controlla_ricerca(inp.get("path") or cwd, cwd)
        elif tool == "Glob":
            controlla_glob_tool(inp, cwd)
        elif tool == "Bash":
            controlla_bash(inp.get("command", ""), cwd)
    except Blocca:
        print(MSG, file=sys.stderr)
        return 2
    except Exception as e:  # fail-closed
        print(f"Controllo del contesto non riuscito ({e}). " + MSG, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
